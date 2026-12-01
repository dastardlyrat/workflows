from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Iterable


REQUIRED_FILES = (
    "REFERENCE_STACK.md",
    "SYSTEM_INTENT.md",
    "COMPONENT_ORCHESTRATION.md",
    "CONSTRAINT_POLICY.md",
    "OPERATIONAL_WORKFLOW.md",
    "EQUIVALENCE_CROSSWALK.md",
)
STACK_IDS = tuple(f"SWSTACK-{number:03d}" for number in range(1, 20))
STACK_ID_SET = set(STACK_IDS)
METADATA_MARKERS = ("**Status:**", "**Reference:**", "**View role:**")
UNRESOLVED_MARKER = "[REPLACE:"

VIEW_REQUIREMENTS = {
    "SYSTEM_INTENT.md": {
        "SWSTACK-001",
        "SWSTACK-002",
        "SWSTACK-003",
        "SWSTACK-004",
        "SWSTACK-005",
        "SWSTACK-018",
    },
    "COMPONENT_ORCHESTRATION.md": {
        "SWSTACK-004",
        "SWSTACK-007",
        "SWSTACK-008",
        "SWSTACK-009",
        "SWSTACK-010",
        "SWSTACK-013",
        "SWSTACK-016",
    },
    "CONSTRAINT_POLICY.md": {
        "SWSTACK-003",
        "SWSTACK-004",
        "SWSTACK-011",
        "SWSTACK-012",
        "SWSTACK-013",
        "SWSTACK-014",
        "SWSTACK-015",
        "SWSTACK-016",
        "SWSTACK-017",
        "SWSTACK-018",
        "SWSTACK-019",
    },
    "OPERATIONAL_WORKFLOW.md": {
        "SWSTACK-006",
        "SWSTACK-007",
        "SWSTACK-010",
        "SWSTACK-012",
        "SWSTACK-013",
        "SWSTACK-014",
        "SWSTACK-015",
        "SWSTACK-016",
        "SWSTACK-017",
    },
}

ID_PATTERN = re.compile(r"\bSWSTACK-\d{3}\b")
HEADING_PATTERN = re.compile(r"^##\s+(SWSTACK-\d{3})\b", re.MULTILINE)
CROSSWALK_ROW_PATTERN = re.compile(r"^\|\s*(SWSTACK-\d{3})\s*\|", re.MULTILINE)


def _duplicates(values: Iterable[str]) -> list[str]:
    seen: set[str] = set()
    duplicates: set[str] = set()
    for value in values:
        if value in seen:
            duplicates.add(value)
        seen.add(value)
    return sorted(duplicates)


def _read_text(path: Path, errors: list[str]) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"{path.name}: file is not valid UTF-8")
    except OSError as exc:
        errors.append(f"{path.name}: cannot read file: {exc}")
    return None


def validate_package(package: Path) -> dict[str, object]:
    package = package.resolve()
    errors: list[str] = []
    texts: dict[str, str] = {}

    if not package.is_dir():
        return {
            "valid": False,
            "package": str(package),
            "required_files": len(REQUIRED_FILES),
            "required_elements": len(STACK_IDS),
            "errors": [f"package directory does not exist: {package}"],
        }

    for name in REQUIRED_FILES:
        path = package / name
        if not path.is_file():
            errors.append(f"{name}: required file is missing")
            continue
        text = _read_text(path, errors)
        if text is not None:
            texts[name] = text
            if UNRESOLVED_MARKER in text:
                errors.append(f"{name}: unresolved template marker remains")

    for name, text in texts.items():
        unknown = sorted(set(ID_PATTERN.findall(text)) - STACK_ID_SET)
        for identifier in unknown:
            errors.append(f"{name}: unknown stack identifier {identifier}")

    reference = texts.get("REFERENCE_STACK.md")
    if reference is not None:
        for marker in METADATA_MARKERS:
            if marker not in reference:
                errors.append(f"REFERENCE_STACK.md: missing metadata marker {marker}")
        headings = HEADING_PATTERN.findall(reference)
        duplicates = _duplicates(headings)
        for identifier in duplicates:
            errors.append(f"REFERENCE_STACK.md: duplicate requirement heading {identifier}")
        missing = sorted(STACK_ID_SET - set(headings))
        for identifier in missing:
            errors.append(f"REFERENCE_STACK.md: missing requirement heading {identifier}")

    for name, required in VIEW_REQUIREMENTS.items():
        text = texts.get(name)
        if text is None:
            continue
        for marker in METADATA_MARKERS:
            if marker not in text:
                errors.append(f"{name}: missing metadata marker {marker}")
        present = set(ID_PATTERN.findall(text))
        for identifier in sorted(required - present):
            errors.append(f"{name}: missing assigned element {identifier}")

    crosswalk = texts.get("EQUIVALENCE_CROSSWALK.md")
    if crosswalk is not None:
        for marker in METADATA_MARKERS:
            if marker not in crosswalk:
                errors.append(f"EQUIVALENCE_CROSSWALK.md: missing metadata marker {marker}")
        rows = CROSSWALK_ROW_PATTERN.findall(crosswalk)
        for identifier in _duplicates(rows):
            errors.append(f"EQUIVALENCE_CROSSWALK.md: duplicate crosswalk row {identifier}")
        for identifier in sorted(STACK_ID_SET - set(rows)):
            errors.append(f"EQUIVALENCE_CROSSWALK.md: missing crosswalk row {identifier}")
        for identifier in sorted(set(rows) - STACK_ID_SET):
            errors.append(f"EQUIVALENCE_CROSSWALK.md: unknown crosswalk row {identifier}")

    return {
        "valid": not errors,
        "package": str(package),
        "required_files": len(REQUIRED_FILES),
        "files_read": len(texts),
        "required_elements": len(STACK_IDS),
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate the structure of a human-readable software stack package."
    )
    parser.add_argument("package", type=Path)
    args = parser.parse_args()
    result = validate_package(args.package)
    print(json.dumps(result, indent=2))
    return 0 if result["valid"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
