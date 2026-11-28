from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


def first_segment(relative_path: str) -> str:
    normalized = relative_path.replace("/", "\\").lstrip("\\")
    return normalized.split("\\", 1)[0] if normalized else "<root>"


def csv_rows(path: Path):
    if not path.exists() or path.stat().st_size == 0:
        return
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        yield from csv.DictReader(handle)


def main() -> int:
    parser = argparse.ArgumentParser(description="Reconcile a completed MAGE physical inventory.")
    parser.add_argument("--inventory-dir", required=True)
    parser.add_argument("--output")
    args = parser.parse_args()

    directory = Path(args.inventory_dir).resolve()
    summary_path = directory / "inventory_summary.json"
    summary: dict[str, Any] = json.loads(summary_path.read_text(encoding="utf-8-sig"))

    manifest_count = 0
    manifest_bytes = 0
    readable = 0
    nonreadable = 0
    metadata_only = 0
    hashed = 0
    duplicate_marked = 0
    top_level: dict[str, dict[str, int]] = defaultdict(
        lambda: {"files": 0, "bytes": 0, "readable": 0, "metadata_only": 0, "hashed": 0, "duplicate_marked": 0}
    )

    for row in csv_rows(directory / "file_manifest.csv") or ():
        manifest_count += 1
        size = int(row.get("Bytes") or 0)
        manifest_bytes += size
        status = row.get("AccessStatus") or ""
        is_readable = status == "readable"
        is_metadata = (row.get("MetadataOnly") or "").lower() == "true"
        is_hashed = bool(row.get("SHA256"))
        is_duplicate = bool(row.get("DuplicateGroupId"))
        readable += int(is_readable)
        nonreadable += int(not is_readable)
        metadata_only += int(is_metadata)
        hashed += int(is_hashed)
        duplicate_marked += int(is_duplicate)
        bucket = top_level[first_segment(row.get("RelativePath") or "")]
        bucket["files"] += 1
        bucket["bytes"] += size
        bucket["readable"] += int(is_readable)
        bucket["metadata_only"] += int(is_metadata)
        bucket["hashed"] += int(is_hashed)
        bucket["duplicate_marked"] += int(is_duplicate)

    directory_statuses: Counter[str] = Counter()
    directory_count = 0
    for row in csv_rows(directory / "directory_access.csv") or ():
        directory_count += 1
        directory_statuses[row.get("AccessStatus") or ""] += 1

    duplicate_rows = 0
    duplicate_groups: dict[str, dict[str, Any]] = {}
    duplicate_integrity_errors: list[str] = []
    for row in csv_rows(directory / "duplicate_groups.csv") or ():
        duplicate_rows += 1
        group_id = row.get("DuplicateGroupId") or ""
        signature = (row.get("SHA256") or "", int(row.get("Bytes") or 0))
        state = duplicate_groups.setdefault(group_id, {"signature": signature, "count": 0})
        if state["signature"] != signature:
            duplicate_integrity_errors.append(group_id)
        state["count"] += 1
    undersized_groups = sorted(group_id for group_id, state in duplicate_groups.items() if state["count"] < 2)

    error_rows = sum(1 for _ in (csv_rows(directory / "inventory_errors.csv") or ()))
    root_rows = list(csv_rows(directory / "root_registry.csv") or ())

    expected = summary["totals"]
    checks = {
        "manifest_file_count": manifest_count == int(expected["files"]),
        "manifest_byte_total": manifest_bytes == int(expected["bytes"]),
        "readable_file_count": readable == int(expected["readable_files"]),
        "nonreadable_file_count": nonreadable == int(expected["unreadable_or_error_files"]),
        "metadata_only_count": metadata_only == int(expected["metadata_only_files"]),
        "hashed_file_count": hashed == int(expected["hashed_files"]),
        "directory_record_count": directory_count == int(expected["directories_reported"]),
        "duplicate_group_count": len(duplicate_groups) == int(expected["duplicate_groups"]),
        "duplicate_row_count": duplicate_rows == int(expected["files_in_duplicate_groups"]),
        "manifest_duplicate_marks": duplicate_marked == duplicate_rows,
        "error_count": error_rows == int(expected["errors"]),
        "duplicate_signatures_consistent": not duplicate_integrity_errors,
        "duplicate_groups_have_multiple_files": not undersized_groups,
        "one_root_registry_row": len(root_rows) == 1,
    }

    result = {
        "valid": all(checks.values()),
        "inventory_dir": str(directory),
        "summary_completed_utc": summary.get("completed_utc"),
        "checks": checks,
        "reconciled": {
            "directory_records": directory_count,
            "directory_statuses": dict(sorted(directory_statuses.items())),
            "files": manifest_count,
            "bytes": manifest_bytes,
            "readable_files": readable,
            "nonreadable_files": nonreadable,
            "metadata_only_files": metadata_only,
            "hashed_files": hashed,
            "duplicate_groups": len(duplicate_groups),
            "files_in_duplicate_groups": duplicate_rows,
            "errors": error_rows,
        },
        "top_level": dict(sorted(top_level.items())),
        "duplicate_integrity_error_groups": sorted(set(duplicate_integrity_errors))[:100],
        "undersized_duplicate_groups": undersized_groups[:100],
    }

    rendered = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output:
        output_path = Path(args.output).resolve()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0 if result["valid"] else 2


if __name__ == "__main__":
    raise SystemExit(main())

