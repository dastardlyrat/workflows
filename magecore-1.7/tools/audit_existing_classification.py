from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable


CATALOG_REQUIRED_FIELDS = {
    "RecordId",
    "Bytes",
    "ObjectClass",
    "CorpusRelationshipSuggestion",
    "ExtractionDisposition",
}


def csv_rows(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        yield from csv.DictReader(handle)


def normalized_counter(value: dict[str, Any]) -> dict[str, int]:
    return {str(key): int(count) for key, count in sorted(value.items())}


def count_jsonl(path: Path) -> tuple[int, int]:
    rows = 0
    blank_lines = 0
    with path.open("rb") as handle:
        for line in handle:
            if line.strip():
                rows += 1
            else:
                blank_lines += 1
    return rows, blank_lines


def inspect_csv(
    path: Path,
    predicate: Callable[[dict[str, str]], bool] | None = None,
) -> dict[str, Any]:
    rows = 0
    byte_total = 0
    predicate_violations = 0
    header: list[str] = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        header = list(reader.fieldnames or [])
        for row in reader:
            rows += 1
            byte_total += int(row.get("Bytes") or 0)
            if predicate is not None and not predicate(row):
                predicate_violations += 1
    return {
        "file": path.name,
        "header": header,
        "rows": rows,
        "bytes": byte_total,
        "predicate_violations": predicate_violations,
    }


def inspect_catalog(path: Path) -> dict[str, Any]:
    rows = 0
    byte_total = 0
    record_ids: set[str] = set()
    duplicate_record_ids = 0
    blank_record_ids = 0
    class_counts: Counter[str] = Counter()
    class_bytes: Counter[str] = Counter()
    relationship_counts: Counter[str] = Counter()
    relationship_bytes: Counter[str] = Counter()
    disposition_counts: Counter[str] = Counter()
    disposition_bytes: Counter[str] = Counter()

    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        header = list(reader.fieldnames or [])
        for row in reader:
            rows += 1
            size = int(row.get("Bytes") or 0)
            byte_total += size
            record_id = row.get("RecordId") or ""
            if not record_id:
                blank_record_ids += 1
            elif record_id in record_ids:
                duplicate_record_ids += 1
            else:
                record_ids.add(record_id)

            object_class = row.get("ObjectClass") or ""
            relationship = row.get("CorpusRelationshipSuggestion") or ""
            disposition = row.get("ExtractionDisposition") or ""
            class_counts[object_class] += 1
            class_bytes[object_class] += size
            relationship_counts[relationship] += 1
            relationship_bytes[relationship] += size
            disposition_counts[disposition] += 1
            disposition_bytes[disposition] += size

    return {
        "file": path.name,
        "header": header,
        "required_fields_present": CATALOG_REQUIRED_FIELDS.issubset(header),
        "rows": rows,
        "bytes": byte_total,
        "unique_record_ids": len(record_ids),
        "blank_record_ids": blank_record_ids,
        "duplicate_record_ids": duplicate_record_ids,
        "object_class_counts": normalized_counter(class_counts),
        "object_class_bytes": normalized_counter(class_bytes),
        "relationship_counts": normalized_counter(relationship_counts),
        "relationship_bytes": normalized_counter(relationship_bytes),
        "disposition_counts": normalized_counter(disposition_counts),
        "disposition_bytes": normalized_counter(disposition_bytes),
    }


def summary_inventory_totals(manifest_path: Path) -> dict[str, Any] | None:
    summary_path = manifest_path.parent / "inventory_summary.json"
    if not summary_path.exists():
        return None
    data = json.loads(summary_path.read_text(encoding="utf-8-sig"))
    totals = data.get("totals", {})
    return {
        "summary_path": str(summary_path),
        "files": int(totals.get("files", -1)),
        "bytes": int(totals.get("bytes", -1)),
        "completed_utc": data.get("completed_utc"),
    }


def audit_package(label: str, directory: Path) -> dict[str, Any]:
    summary_path = directory / "object_classification_summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8-sig"))
    catalog = inspect_catalog(directory / "file_object_catalog.csv")
    jsonl_rows, jsonl_blank_lines = count_jsonl(directory / "file_object_catalog.jsonl")

    queue_specs: dict[str, tuple[Callable[[dict[str, str]], bool], int, int]] = {
        "initial_extraction_manifest.csv": (
            lambda row: row.get("ExtractionDisposition") == "INCLUDE_INITIAL_EXTRACTION",
            int(summary["disposition_counts"].get("INCLUDE_INITIAL_EXTRACTION", 0)),
            int(summary["disposition_bytes"].get("INCLUDE_INITIAL_EXTRACTION", 0)),
        ),
        "external_program_data_queue.csv": (
            lambda row: row.get("ExtractionDisposition") == "DEFER_EXTERNAL_PROGRAM_DATA",
            int(summary["disposition_counts"].get("DEFER_EXTERNAL_PROGRAM_DATA", 0)),
            int(summary["disposition_bytes"].get("DEFER_EXTERNAL_PROGRAM_DATA", 0)),
        ),
        "link_and_shortcut_queue.csv": (
            lambda row: row.get("ObjectClass") == "LINK_OR_SHORTCUT",
            int(summary["object_class_counts"].get("LINK_OR_SHORTCUT", 0)),
            int(summary["object_class_bytes"].get("LINK_OR_SHORTCUT", 0)),
        ),
        "program_and_system_queue.csv": (
            lambda row: row.get("ObjectClass")
            in {"EXECUTABLE_OR_LIBRARY", "OPERATING_SYSTEM_OR_MACHINE_DATA"},
            int(summary["object_class_counts"].get("EXECUTABLE_OR_LIBRARY", 0))
            + int(summary["object_class_counts"].get("OPERATING_SYSTEM_OR_MACHINE_DATA", 0)),
            int(summary["object_class_bytes"].get("EXECUTABLE_OR_LIBRARY", 0))
            + int(summary["object_class_bytes"].get("OPERATING_SYSTEM_OR_MACHINE_DATA", 0)),
        ),
        "unknown_object_queue.csv": (
            lambda row: row.get("ObjectClass")
            in {"UNKNOWN_OBJECT", "ENCRYPTED_OR_OPAQUE_BINARY"},
            int(summary["object_class_counts"].get("UNKNOWN_OBJECT", 0))
            + int(summary["object_class_counts"].get("ENCRYPTED_OR_OPAQUE_BINARY", 0)),
            int(summary["object_class_bytes"].get("UNKNOWN_OBJECT", 0))
            + int(summary["object_class_bytes"].get("ENCRYPTED_OR_OPAQUE_BINARY", 0)),
        ),
    }
    queues: dict[str, Any] = {}
    queue_checks: dict[str, bool] = {}
    for filename, (predicate, expected_rows, expected_bytes) in queue_specs.items():
        details = inspect_csv(directory / filename, predicate)
        details["expected_rows"] = expected_rows
        details["expected_bytes"] = expected_bytes
        queues[filename] = details
        queue_checks[f"{filename}:row_count"] = details["rows"] == expected_rows
        queue_checks[f"{filename}:byte_total"] = details["bytes"] == expected_bytes
        queue_checks[f"{filename}:membership"] = details["predicate_violations"] == 0

    manifest_path = Path(summary["physical_manifest"])
    inventory_totals = summary_inventory_totals(manifest_path)
    claimed_files = int(summary["files"])
    claimed_bytes = int(summary["bytes"])
    checks: dict[str, bool] = {
        "summary_object_class_counts_sum": sum(summary["object_class_counts"].values()) == claimed_files,
        "summary_object_class_bytes_sum": sum(summary["object_class_bytes"].values()) == claimed_bytes,
        "summary_relationship_counts_sum": sum(summary["relationship_counts"].values()) == claimed_files,
        "summary_relationship_bytes_sum": sum(summary["relationship_bytes"].values()) == claimed_bytes,
        "summary_disposition_counts_sum": sum(summary["disposition_counts"].values()) == claimed_files,
        "summary_disposition_bytes_sum": sum(summary["disposition_bytes"].values()) == claimed_bytes,
        "catalog_required_fields": bool(catalog["required_fields_present"]),
        "catalog_row_count": catalog["rows"] == claimed_files,
        "catalog_byte_total": catalog["bytes"] == claimed_bytes,
        "catalog_record_ids_populated": catalog["blank_record_ids"] == 0,
        "catalog_record_ids_unique": catalog["duplicate_record_ids"] == 0,
        "catalog_object_class_counts": catalog["object_class_counts"] == normalized_counter(summary["object_class_counts"]),
        "catalog_object_class_bytes": catalog["object_class_bytes"] == normalized_counter(summary["object_class_bytes"]),
        "catalog_relationship_counts": catalog["relationship_counts"] == normalized_counter(summary["relationship_counts"]),
        "catalog_relationship_bytes": catalog["relationship_bytes"] == normalized_counter(summary["relationship_bytes"]),
        "catalog_disposition_counts": catalog["disposition_counts"] == normalized_counter(summary["disposition_counts"]),
        "catalog_disposition_bytes": catalog["disposition_bytes"] == normalized_counter(summary["disposition_bytes"]),
        "jsonl_row_count": jsonl_rows == claimed_files,
        "jsonl_has_no_blank_lines": jsonl_blank_lines == 0,
        "physical_manifest_exists": manifest_path.exists(),
        "config_exists": Path(summary["config_path"]).exists(),
    }
    if inventory_totals is not None:
        checks["inventory_summary_file_count"] = inventory_totals["files"] == claimed_files
        checks["inventory_summary_byte_total"] = inventory_totals["bytes"] == claimed_bytes
    checks.update(queue_checks)

    return {
        "label": label,
        "classification_dir": str(directory),
        "valid": all(checks.values()),
        "checks": checks,
        "summary": {
            "completed_utc": summary.get("completed_utc"),
            "config_path": summary.get("config_path"),
            "physical_manifest": summary.get("physical_manifest"),
            "files": claimed_files,
            "bytes": claimed_bytes,
            "warning": summary.get("warning"),
            "object_class_counts": summary["object_class_counts"],
            "object_class_bytes": summary["object_class_bytes"],
            "relationship_counts": summary["relationship_counts"],
            "relationship_bytes": summary["relationship_bytes"],
            "disposition_counts": summary["disposition_counts"],
            "disposition_bytes": summary["disposition_bytes"],
        },
        "inventory_summary": inventory_totals,
        "catalog": catalog,
        "jsonl": {
            "file": "file_object_catalog.jsonl",
            "rows": jsonl_rows,
            "blank_lines": jsonl_blank_lines,
        },
        "queues": queues,
    }


def parse_package(value: str) -> tuple[str, Path]:
    if "=" not in value:
        raise argparse.ArgumentTypeError("package must be LABEL=PATH")
    label, raw_path = value.split("=", 1)
    if not label.strip() or not raw_path.strip():
        raise argparse.ArgumentTypeError("package must be LABEL=PATH")
    return label.strip(), Path(raw_path).resolve()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit existing objective file-classification metadata without emitting source records."
    )
    parser.add_argument("--package", action="append", required=True, type=parse_package)
    parser.add_argument("--output")
    args = parser.parse_args()

    packages = [audit_package(label, directory) for label, directory in args.package]
    result = {
        "status": "INSPECTED_ARTIFACT",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "valid": all(package["valid"] for package in packages),
        "scope_note": (
            "Aggregate integrity audit of existing classification metadata only. "
            "No source records are emitted, extracted, executed, repaired, uploaded, or followed."
        ),
        "packages": packages,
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
