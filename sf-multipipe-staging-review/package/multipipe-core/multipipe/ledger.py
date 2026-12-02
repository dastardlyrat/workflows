"""Independent single-writer, hash-chained diagnostic journal (candidate)."""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path


class JournalError(RuntimeError):
    pass


def _canonical(data: dict) -> bytes:
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")


class HashJournal:
    """Single-writer only; require external locking for concurrent processes."""

    def __init__(self, path: str | Path):
        self.path = Path(path)

    def verify(self) -> tuple[int, str]:
        previous = "0" * 64
        count = 0
        if not self.path.exists():
            return 0, previous
        with self.path.open("rb") as file:
            for line in file:
                try:
                    record = json.loads(line)
                    if not isinstance(record, dict) or set(record) != {"index", "timestamp", "kind", "subject", "detail", "previous", "hash"}:
                        raise ValueError("unknown record")
                    claimed_hash = record.pop("hash")
                    if record["index"] != count or record["previous"] != previous:
                        raise ValueError("sequence/chain mismatch")
                    actual = hashlib.sha256(_canonical(record)).hexdigest()
                    if actual != claimed_hash:
                        raise ValueError("hash mismatch")
                    previous = claimed_hash
                    count += 1
                except (json.JSONDecodeError, TypeError, ValueError) as ex:
                    raise JournalError(f"journal corruption at entry {count}") from ex
        return count, previous

    def append(self, *, kind: str, subject: str, detail: dict) -> str:
        if not kind or not subject or not isinstance(detail, dict):
            raise ValueError("invalid journal event")
        count, previous = self.verify()
        record = {
            "index": count,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "kind": kind,
            "subject": subject,
            "detail": detail,
            "previous": previous,
        }
        record["hash"] = hashlib.sha256(_canonical(record)).hexdigest()
        # Append is non-atomic across writers: this prototype requires one writer.
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("ab") as file:
            file.write(_canonical(record) + b"\n")
            file.flush()
            import os
            os.fsync(file.fileno())
        return record["hash"]
