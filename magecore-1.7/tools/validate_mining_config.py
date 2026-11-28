from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


PLACEHOLDER_MARKERS = ("PATH\\TO", "PATH/TO", "<", ">")
HASH_MODES = {"all", "candidate_duplicates", "none"}
DEFER_POLICIES = {"defer", "catalog_only"}


def resolve_path(raw: str, project_root: Path) -> Path:
    candidate = Path(raw).expanduser()
    if not candidate.is_absolute():
        candidate = project_root / candidate
    return candidate.resolve(strict=False)


def is_within(child: Path, parent: Path) -> bool:
    try:
        child.relative_to(parent)
        return True
    except ValueError:
        return False


def has_placeholder(raw: str) -> bool:
    upper = raw.upper()
    return any(marker in upper for marker in PLACEHOLDER_MARKERS)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate a MAGE mining configuration without scanning its source roots."
    )
    parser.add_argument("--config", required=True)
    args = parser.parse_args()

    config_path = Path(args.config).resolve()
    project_root = config_path.parent.parent
    errors: list[str] = []
    warnings: list[str] = []

    try:
        config: dict[str, Any] = json.loads(config_path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        print(
            json.dumps(
                {"valid": False, "errors": [f"Could not read configuration: {type(exc).__name__}: {exc}"]},
                indent=2,
            )
        )
        return 2

    project = config.get("project") or {}
    if project.get("offline_only") is not True:
        errors.append("project.offline_only must be true for Workbench mining.")
    if project.get("objective") != "architecture_and_canon_mining":
        warnings.append("project.objective is not architecture_and_canon_mining.")

    roots = config.get("source_roots")
    if not isinstance(roots, list) or not roots:
        errors.append("source_roots must contain at least one entry.")
        roots = []

    seen_ids: set[str] = set()
    resolved_sources: list[dict[str, Any]] = []
    for index, entry in enumerate(roots):
        if not isinstance(entry, dict):
            errors.append(f"source_roots[{index}] must be an object.")
            continue
        if entry.get("enabled") is False:
            continue
        root_id = str(entry.get("root_id") or "").strip()
        raw_path = str(entry.get("path") or "").strip()
        if not root_id:
            errors.append(f"source_roots[{index}] has no root_id.")
        elif root_id in seen_ids:
            errors.append(f"Duplicate root_id: {root_id}")
        else:
            seen_ids.add(root_id)
        if not raw_path:
            errors.append(f"source_roots[{index}] has no path.")
            continue
        if has_placeholder(raw_path):
            errors.append(f"Source root contains a placeholder: {raw_path}")
        path = resolve_path(raw_path, project_root)
        if not path.exists():
            errors.append(f"Source root does not exist: {path}")
        elif not path.is_dir():
            errors.append(f"Source root is not a directory: {path}")
        resolved_sources.append(
            {
                "root_id": root_id,
                "configured_path": raw_path,
                "resolved_path": str(path),
                "exists": path.exists(),
            }
        )

    raw_output = str(config.get("output_root") or "").strip()
    if not raw_output:
        errors.append("output_root is required.")
        output_path = project_root / ".local" / "mining"
    else:
        if has_placeholder(raw_output):
            errors.append(f"output_root contains a placeholder: {raw_output}")
        output_path = resolve_path(raw_output, project_root)

    for source in resolved_sources:
        source_path = Path(source["resolved_path"])
        if is_within(output_path, source_path) or is_within(source_path, output_path):
            errors.append(f"Source and output paths overlap: source={source_path}; output={output_path}")

    inventory = config.get("inventory") or {}
    hash_mode = str(inventory.get("hash_mode") or "candidate_duplicates").lower()
    if hash_mode not in HASH_MODES:
        errors.append(f"inventory.hash_mode must be one of {sorted(HASH_MODES)}; got {hash_mode!r}.")
    if inventory.get("follow_reparse_points") is True:
        errors.append("follow_reparse_points must remain false unless a new bounded authority is recorded.")
    secret_patterns = inventory.get("metadata_only_filename_patterns") or []
    if not secret_patterns:
        errors.append("At least one metadata-only secret pattern is required.")

    extraction = config.get("extraction") or {}
    try:
        max_file_bytes = int(extraction.get("max_file_bytes"))
        if max_file_bytes <= 0:
            raise ValueError
    except (TypeError, ValueError):
        errors.append("extraction.max_file_bytes must be a positive integer.")
        max_file_bytes = 0

    policies: dict[str, str] = {}
    for key in ("archive_policy", "ocr_policy", "audio_transcription_policy", "video_transcription_policy"):
        value = str(extraction.get(key) or "defer").lower()
        policies[key] = value
        if value not in DEFER_POLICIES:
            errors.append(f"{key} must be one of {sorted(DEFER_POLICIES)}; got {value!r}.")

    overlap = any(
        is_within(output_path, Path(source["resolved_path"]))
        or is_within(Path(source["resolved_path"]), output_path)
        for source in resolved_sources
    )
    result = {
        "valid": not errors,
        "stage": "STAGE_0_PREFLIGHT_ONLY",
        "scan_performed": False,
        "config_path": str(config_path),
        "project_root": str(project_root),
        "objective": project.get("objective"),
        "offline_only": project.get("offline_only"),
        "source_roots": resolved_sources,
        "output_root": str(output_path),
        "output_outside_all_sources": not overlap,
        "hash_mode": hash_mode,
        "follow_reparse_points": bool(inventory.get("follow_reparse_points", False)),
        "excluded_directory_names": inventory.get("exclude_directory_names") or [],
        "metadata_only_filename_patterns": secret_patterns,
        "max_file_bytes": max_file_bytes,
        "deferred_format_policies": policies,
        "warnings": warnings,
        "errors": errors,
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if not errors else 2


if __name__ == "__main__":
    raise SystemExit(main())

