"""Manual, non-destructive file-spool transport with explicit ready markers."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import stat
import uuid

from .wire import MAX_WIRE, Packet, ValidationError, decode, encode

MAX_READY = 4_096
MAX_ENTRIES = 2_000
SAFE_LANE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,79}$")
LANE_MARKER = "__multipipe_lane_v0_1.json"
LANE_SCHEMA = "staging.multipipe.lane/0.1"


class SpoolError(RuntimeError):
    pass


class Collision(SpoolError):
    pass


class NotReady(SpoolError):
    pass


class IntegrityError(SpoolError):
    pass


def _safe_dir(path: Path) -> None:
    """Prevent obvious link traversal; not a substitute for OS-level ACL isolation."""
    cursor = path.absolute()
    while True:
        if cursor.is_symlink():
            raise SpoolError("symlinked spool path refused")
        parent = cursor.parent
        if parent == cursor:
            return
        cursor = parent


def _file_bytes(path: Path, limit: int) -> bytes:
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(path, flags)
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise IntegrityError("non-regular spool entry")
        with os.fdopen(fd, "rb", closefd=False) as source:
            data = source.read(limit + 1)
        if len(data) > limit:
            raise IntegrityError("spool file exceeds limit")
        return data
    finally:
        os.close(fd)


def _write_exclusive(path: Path, data: bytes) -> None:
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(path, flags, 0o600)
    try:
        with os.fdopen(fd, "wb", closefd=False) as target:
            target.write(data)
            target.flush()
            os.fsync(fd)
    finally:
        os.close(fd)


class FileSpool:
    def __init__(self, root: str | Path, lane: str, *, create: bool = False):
        if not isinstance(lane, str) or not SAFE_LANE.fullmatch(lane) or lane in (".", ".."):
            raise SpoolError("invalid lane")
        self.root = Path(root).absolute()
        self.lane = lane
        self.path = self.root / lane
        _safe_dir(self.path)
        if self.path.exists() and not self.path.is_dir():
            raise SpoolError("lane is not a directory")
        if create:
            if self.path.exists() and not (self.path / LANE_MARKER).exists() and any(self.path.iterdir()):
                raise SpoolError("foreign or nonempty uninitialized lane refused")
            self.path.mkdir(parents=True, exist_ok=True, mode=0o700)
            _safe_dir(self.path)
            marker = self.path / LANE_MARKER
            if not marker.exists():
                data = json.dumps({"schema": LANE_SCHEMA, "lane": lane}, sort_keys=True).encode("ascii")
                try:
                    _write_exclusive(marker, data)
                except FileExistsError:
                    pass
        if self.path.exists():
            self._assert_owned_lane()

    def _assert_owned_lane(self) -> None:
        try:
            marker = json.loads(_file_bytes(self.path / LANE_MARKER, MAX_READY))
            if marker != {"schema": LANE_SCHEMA, "lane": self.lane}:
                raise ValueError("foreign lane metadata")
        except (FileNotFoundError, OSError, ValueError, IntegrityError) as ex:
            raise SpoolError("not a validated multipipe lane") from ex

    def publish(self, packet: Packet) -> str:
        """Write payload then exclusively publish ready; no remote action or auto-drain."""
        packet.validate()
        if not self.path.is_dir():
            raise SpoolError("lane directory missing; create explicitly")
        _safe_dir(self.path)
        self._assert_owned_lane()
        payload = encode(packet)
        payload_path = self.path / f"{packet.packet_id}.payload.json"
        ready_path = self.path / f"{packet.packet_id}.ready.json"
        if payload_path.exists() or ready_path.exists() or payload_path.is_symlink() or ready_path.is_symlink():
            raise Collision("packet id already occupies spool")
        ready = json.dumps({"schema": "staging.multipipe.ready/0.1", "packet_id": packet.packet_id, "length": len(payload), "sha256": hashlib.sha256(payload).hexdigest()}, sort_keys=True, separators=(",", ":")).encode("ascii")
        try:
            _write_exclusive(payload_path, payload)
        except FileExistsError as ex:
            raise Collision("payload collision") from ex
        try:
            _write_exclusive(ready_path, ready)
        except FileExistsError as ex:
            # Preserve the orphaned payload for manual investigation.
            raise Collision("ready collision; orphan payload preserved") from ex
        # File durability is requested; directory durability is filesystem dependent.
        if os.name == "posix":
            dirfd = os.open(self.path, os.O_RDONLY)
            try:
                os.fsync(dirfd)
            finally:
                os.close(dirfd)
        return packet.packet_id

    def read(self, packet_id: str) -> Packet:
        try:
            if str(uuid.UUID(packet_id)) != packet_id:
                raise ValueError("noncanonical id")
        except (ValueError, TypeError) as ex:
            raise ValidationError("invalid packet id") from ex
        _safe_dir(self.path)
        self._assert_owned_lane()
        ready_path = self.path / f"{packet_id}.ready.json"
        payload_path = self.path / f"{packet_id}.payload.json"
        if not ready_path.exists() or not payload_path.exists():
            raise NotReady("matching payload and marker required")
        try:
            ready_bytes = _file_bytes(ready_path, MAX_READY)
            marker = json.loads(ready_bytes.decode("utf-8"))
            if not isinstance(marker, dict) or set(marker) != {"schema", "packet_id", "length", "sha256"}:
                raise ValueError("unexpected marker fields")
            if marker["schema"] != "staging.multipipe.ready/0.1" or marker["packet_id"] != packet_id:
                raise ValueError("marker mismatch")
            if type(marker["length"]) is not int or not 0 <= marker["length"] <= MAX_WIRE:
                raise ValueError("marker length invalid")
            raw = _file_bytes(payload_path, MAX_WIRE)
            if len(raw) != marker["length"] or hashlib.sha256(raw).hexdigest() != marker["sha256"]:
                raise ValueError("ready digest mismatch")
            packet = decode(raw)
            if packet.packet_id != packet_id:
                raise ValueError("packet id mismatch")
            return packet
        except (OSError, ValueError, ValidationError, TypeError, UnicodeError) as ex:
            raise IntegrityError("spool integrity check failed") from ex

    def scan(self) -> list[dict[str, str]]:
        """Bounded inventory only. Never deletes, acknowledges, or executes data."""
        if not self.path.exists():
            return []
        _safe_dir(self.path)
        self._assert_owned_lane()
        names = sorted(os.listdir(self.path))
        if len(names) > MAX_ENTRIES:
            raise SpoolError("immediate lane enumeration limit exceeded")
        ids = set()
        for name in names:
            for suffix in (".payload.json", ".ready.json"):
                if name.endswith(suffix):
                    ids.add(name[:-len(suffix)])
        output = []
        for packet_id in sorted(ids):
            try:
                packet = self.read(packet_id)
                output.append({"packet_id": packet.packet_id, "state": "verified_not_admitted"})
            except NotReady:
                output.append({"packet_id": packet_id, "state": "incomplete"})
            except (IntegrityError, ValidationError):
                output.append({"packet_id": packet_id, "state": "quarantinable"})
        return output
