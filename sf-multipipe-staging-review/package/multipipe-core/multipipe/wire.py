"""Opaque, validated wire envelopes. Hints are never authentication claims."""

from __future__ import annotations

import base64
import binascii
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import re
import uuid

MAX_PAYLOAD = 65_536
MAX_WIRE = 100_000
SCHEMA = "staging.multipipe.envelope/0.1"
LABEL = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}$")


class ValidationError(ValueError):
    """Malformed, unsupported, or tampered envelope."""


def _label(value: str, name: str) -> str:
    if not isinstance(value, str) or not LABEL.fullmatch(value) or value in (".", ".."):
        raise ValidationError(f"invalid {name}")
    return value


@dataclass(frozen=True)
class Packet:
    packet_id: str
    origin_hint: str
    destination_hint: str
    payload: bytes
    kind: str = "opaque"

    @classmethod
    def create(cls, origin_hint: str, destination_hint: str, payload: bytes, kind: str = "opaque") -> "Packet":
        return cls(str(uuid.uuid4()), origin_hint, destination_hint, payload, kind)

    def validate(self) -> None:
        try:
            uuid_obj = uuid.UUID(self.packet_id)
            if str(uuid_obj) != self.packet_id or uuid_obj.version != 4:
                raise ValueError("not canonical uuid4")
        except (ValueError, TypeError) as ex:
            raise ValidationError("invalid packet_id") from ex
        for name in ("origin_hint", "destination_hint", "kind"):
            _label(getattr(self, name), name)
        if not isinstance(self.payload, bytes) or len(self.payload) > MAX_PAYLOAD:
            raise ValidationError("invalid or oversized payload")


def encode(packet: Packet) -> bytes:
    packet.validate()
    body = {
        "schema": SCHEMA,
        "packet_id": packet.packet_id,
        "origin_hint": packet.origin_hint,
        "destination_hint": packet.destination_hint,
        "kind": packet.kind,
        "length": len(packet.payload),
        "sha256": hashlib.sha256(packet.payload).hexdigest(),
        "payload_b64": base64.b64encode(packet.payload).decode("ascii"),
    }
    result = json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
    if len(result) > MAX_WIRE:
        raise ValidationError("oversized wire packet")
    return result


def _reject_duplicate_keys(pairs: list[tuple[str, object]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValidationError("duplicate JSON key")
        result[key] = value
    return result


def decode(data: bytes) -> Packet:
    if not isinstance(data, bytes) or len(data) > MAX_WIRE:
        raise ValidationError("invalid or oversized wire bytes")
    try:
        body = json.loads(data.decode("utf-8"), object_pairs_hook=_reject_duplicate_keys)
        expected = {"schema", "packet_id", "origin_hint", "destination_hint", "kind", "length", "sha256", "payload_b64"}
        if not isinstance(body, dict) or set(body) != expected or body["schema"] != SCHEMA:
            raise ValidationError("unsupported schema or fields")
        if type(body["length"]) is not int or not 0 <= body["length"] <= MAX_PAYLOAD:
            raise ValidationError("invalid declared length")
        if not isinstance(body["payload_b64"], str) or len(body["payload_b64"]) > 4 * ((MAX_PAYLOAD + 2) // 3):
            raise ValidationError("invalid payload encoding")
        payload = base64.b64decode(body["payload_b64"], validate=True)
        if len(payload) != body["length"] or hashlib.sha256(payload).hexdigest() != body["sha256"]:
            raise ValidationError("payload integrity mismatch")
        packet = Packet(body["packet_id"], body["origin_hint"], body["destination_hint"], payload, body["kind"])
        packet.validate()
        return packet
    except (UnicodeError, json.JSONDecodeError, KeyError, TypeError, binascii.Error) as ex:
        raise ValidationError("invalid wire encoding") from ex
