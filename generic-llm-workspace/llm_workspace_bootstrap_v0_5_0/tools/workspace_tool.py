#!/usr/bin/env python3
"""Generic LLM workspace utility, hardened canonical 0.5.0 profile.

Standard-library only. Security-relevant operations fail closed.
"""
from __future__ import annotations

import argparse
from collections import Counter
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import tempfile
import unicodedata
import zipfile

VERSION = "0.5.0"
SUPPORTED_BACKUP_VERSIONS = {"0.1.0", "0.2.0", "0.3.0", "0.4.0", "0.5.0"}
RECORDS = ("INTENT_JOURNAL.md", "TODO.md", "NOTES.md", "LOG.md", "ERROR_LOG.md", "AI_ERROR_LOG.md", "STATE.md")
STATUS_VALUES = ("OPEN", "IN_PROGRESS", "BLOCKED", "DONE", "CANCELLED")
BACKUP_MANIFEST = "BACKUP_MANIFEST.json"
PACKAGE_MANIFEST = "PACKAGE_MANIFEST.json"
WORKSPACE_FORMAT = "generic-llm-workspace"
BACKUP_FORMAT = "generic-llm-workspace-backup"
PACKAGE_NAME = "generic-llm-workspace-bootstrap"
TODO_ID_RE = re.compile(r"T-[0-9]{3,}")
ERROR_ID_RE = re.compile(r"E-[0-9]{3,}")
AI_ERROR_ID_RE = re.compile(r"AE-[0-9]{3,}")
SHA256_RE = re.compile(r"[0-9a-f]{64}")

# Conservative defaults for untrusted ZIP input. Operators may raise them for a
# known-trusted large archive, but the default verifier will not consume an
# effectively unbounded archive.
DEFAULT_MAX_MEMBERS = 10_000
DEFAULT_MAX_FILE_BYTES = 2 * 1024**3
DEFAULT_MAX_TOTAL_BYTES = 16 * 1024**3
DEFAULT_MAX_COMPRESSION_RATIO = 1_000.0
MAX_MANIFEST_BYTES = 16 * 1024**2
MAX_SIDECAR_BYTES = 4096
ALLOWED_COMPRESSION = {zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED}
WINDOWS_RESERVED = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}

CANONICAL_MANIFEST = {
    "workspace_format": WORKSPACE_FORMAT,
    "version": VERSION,
    "records": {
        "intent_journal": "INTENT_JOURNAL.md",
        "todo": "TODO.md",
        "notes": "NOTES.md",
        "log": "LOG.md",
        "error_log": "ERROR_LOG.md",
        "ai_error_log": "AI_ERROR_LOG.md",
        "state": "STATE.md",
    },
    "backup_policy": {
        "format": "zip",
        "integrity": "sha256",
        "exclude_selected_backup_directory_from_snapshots": True,
        "symlink_policy": "reject",
        "hardlink_policy": "reject-multiple-links",
        "backup_self_verify": True,
        "restore_policy": "restore-to-new-location-before-promotion",
        "restore_only_manifested_files": True,
        "portable_archive_paths": True,
        "staged_restore": True,
    },
    "status_values": list(STATUS_VALUES),
}

INITIAL_FILES = {
    "INTENT_JOURNAL.md": """# Intent Journal\n\nPurpose: record why substantial work is being undertaken, what outcome is expected, what constraints govern it, and what prior intent is superseded when direction changes.\n\n## Entry format\n\n```text\n### YYYY-MM-DD HH:MM +ZZZZ — <short intent title>\nObjective:\nReason / context:\nExpected outcome:\nConstraints:\nAuthority / source:\nSupersedes:\nStatus: ACTIVE | SUPERSEDED | SATISFIED | ABANDONED\n```\n\n---\n\n### INITIAL — Workspace established\nObjective: Establish a generic LLM workspace with persistent operational records.\nReason / context: Provide a neutral starting state.\nExpected outcome: A usable workspace ready for project-specific content.\nConstraints: No project-specific assumptions.\nAuthority / source: Workspace bootstrap package.\nSupersedes: None\nStatus: ACTIVE\n""",
    "TODO.md": """# TODO\n\nAllowed status values:\n\n- `OPEN`\n- `IN_PROGRESS`\n- `BLOCKED`\n- `DONE`\n- `CANCELLED`\n\nA `DONE` transition requires explicit non-placeholder completion evidence. A `BLOCKED` item requires a concrete blocker. A `CANCELLED` transition requires a reason. IDs use `T-NNN` or a longer numeric suffix and are unique and durable.\n\n## Active items\n\n| ID | Status | Priority | Task | Dependency / Blocker | Evidence of Completion |\n|---|---|---|---|---|---|\n| T-001 | OPEN | NORMAL | Replace the initial generic state with project-specific intent and tasks. | None | Pending |\n\n## Completed items\n\n| ID | Status | Priority | Task | Dependency / Blocker | Evidence of Completion |\n|---|---|---|---|---|---|\n\n## Status history\n\n| Timestamp | ID | Previous | New | Evidence | Reason |\n|---|---|---|---|---|---|\n""",
    "NOTES.md": """# Notes\n\nUse this file for observations, research notes, references, hypotheses, rough structures, and other non-log working material.\n\nRecommended labels:\n\n- `OBSERVATION`\n- `REFERENCE`\n- `HYPOTHESIS`\n- `QUESTION`\n- `DECISION_CANDIDATE`\n- `UNVERIFIED`\n- `FOLLOW_UP`\n\n---\n\n### INITIAL — Workspace note\nLabel: `REFERENCE`\nSource: Workspace bootstrap package\nNote: The workspace is intentionally generic. Project-specific terminology and rules should be added only when supplied or established by the project.\n""",
    "LOG.md": """# Operational Log\n\nPurpose: append factual records of actions and outcomes.\n\nRecommended entry format:\n\n```text\n### YYYY-MM-DD HH:MM +ZZZZ — <action>\nActor:\nAction:\nInputs:\nResult:\nFiles changed:\nErrors / warnings:\nRelated TODO:\nRelated intent:\n```\n\n---\n\n### INITIAL — Bootstrap\nActor: package\nAction: Created initial generic workspace record set.\nInputs: bootstrap templates\nResult: Workspace initialized.\nFiles changed: INTENT_JOURNAL.md, TODO.md, NOTES.md, LOG.md, ERROR_LOG.md, AI_ERROR_LOG.md, STATE.md, manifest.json\nErrors / warnings: None.\nRelated TODO: T-001\nRelated intent: INITIAL — Workspace established\n""",
    "ERROR_LOG.md": "# Error Log\n\nPurpose: record project/workspace faults, incidents, validation failures, tool failures, damaged artifacts, unexpected results, and other errors that materially affect work.\n\nThis is the general error register. An error may exist here without being an AI error.\n\n## Entry format\n\n```text\n### E-NNN \u2014 YYYY-MM-DD HH:MM +ZZZZ \u2014 <short title>\nSeverity: LOW | MEDIUM | HIGH | CRITICAL\nStatus: OPEN | MITIGATED | RESOLVED | ACCEPTED\nCategory:\nComponent / surface:\nSummary:\nExpected:\nObserved:\nImpact:\nEvidence:\nCause / contributing factors:\nMitigation / recovery:\nRelated TODO:\nRelated operational log:\nRelated AI error:\n```\n\nRules:\n\n- Record observed facts separately from suspected causes.\n- Use `UNKNOWN` when root cause is not established.\n- Preserve failed attempts and partial recovery.\n- Do not mark `RESOLVED` without evidence that the error condition is no longer active.\n- If the error is attributable to LLM/assistant behavior, create or reference a corresponding `AE-NNN` entry in `AI_ERROR_LOG.md`.\n\n---\n\nNo project errors recorded yet.\n",
    "AI_ERROR_LOG.md": "# AI Error Log\n\nPurpose: record errors attributable specifically to an LLM/assistant's interpretation, reasoning, instruction handling, source/provenance handling, tool use, validation, artifact production, completion reporting, or response behavior.\n\nThis is not a catch-all system error log. Independent user-authored code defects, host failures, missing files, external service incidents, and hypothetical failure modes belong in `ERROR_LOG.md` unless an LLM/assistant action or claim is itself part of the error.\n\n## Recommended categories\n\n- `INTERPRETATION`\n- `AMBIGUITY_HANDLING`\n- `INSTRUCTION_AUTHORITY`\n- `SCOPE_DRIFT`\n- `SOURCE_PROVENANCE`\n- `FABRICATION`\n- `REASONING`\n- `TOOL_SELECTION`\n- `TOOL_EXECUTION`\n- `EXECUTION_REPORTING`\n- `FALSE_COMPLETION`\n- `VALIDATION`\n- `OUTPUT_ARTIFACT`\n- `STATE_CONTINUITY`\n- `OTHER`\n\n## Entry format\n\n```text\n### AE-NNN \u2014 YYYY-MM-DD HH:MM +ZZZZ \u2014 <short title>\nStatus: OPEN | MITIGATED | RESOLVED | ACCEPTED\nCategory:\nActor / model / session:\nTrigger / input:\nExpected behavior:\nObserved behavior:\nEvidence:\nImpact:\nCorrection:\nPreventive rule / lesson:\nRelated error:\nRelated TODO:\nRelated operational log:\nRelated intent:\n```\n\nRules:\n\n- Describe the observable failure before inferring why it happened.\n- Do not manufacture chain-of-thought as evidence.\n- Cite the actual response, artifact, command result, file, or validation evidence when available.\n- Distinguish an LLM error from an external failure the LLM merely reported.\n- Record false success/completion claims even when the underlying operation also failed.\n- Preserve correction and prevention lessons without silently rewriting the original error history.\n\n---\n\nNo AI errors recorded yet.\n",
    "STATE.md": """# Current State\n\nLast checkpoint: INITIAL\n\n## Current objective\n\nEstablish the project-specific purpose of this workspace.\n\n## Confirmed completed work\n\n- Generic workspace record structure exists.\n- Backup/recovery instructions and utility are available.\n\n## Open work\n\n- T-001 — Replace the initial generic state with project-specific intent and tasks.\n\n## Blocked work\n\nNone.\n\n## Current authoritative operational files\n\n- `INTENT_JOURNAL.md`\n- `TODO.md`\n- `NOTES.md`\n- `LOG.md`\n- `ERROR_LOG.md`\n- `AI_ERROR_LOG.md`\n- `STATE.md`\n- `manifest.json`\n\n## Next action\n\nRecord the project's first concrete intent, then create or revise TODO items accordingly.\n\n## Recovery note\n\nBefore destructive or bulk modification, create and verify a backup.\n""",
}


def now_local() -> str:
    return datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %z")


def now_utc() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def workspace_dir(root: Path) -> Path:
    return root / "workspace"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_stream(stream) -> str:
    pos = stream.tell()
    stream.seek(0)
    h = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(chunk)
    stream.seek(pos)
    return h.hexdigest()


def sha256_file(path: Path) -> str:
    with path.open("rb") as f:
        return sha256_stream(f)


def fsync_directory(path: Path) -> None:
    if os.name == "nt":
        return
    try:
        fd = os.open(path, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    except OSError:
        pass


def atomic_write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() or path.is_symlink():
        st = path.lstat()
        if not stat.S_ISREG(st.st_mode) or stat.S_ISLNK(st.st_mode):
            raise SystemExit(f"Refusing to replace non-regular or symlink target: {path}")
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    temp = Path(temp_name)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(temp, path)
        fsync_directory(path.parent)
    finally:
        if temp.exists():
            temp.unlink()


def atomic_write_text(path: Path, content: str) -> None:
    atomic_write_bytes(path, content.encode("utf-8"))


def append_text(path: Path, text: str) -> None:
    payload = text.rstrip() + "\n"
    if path.is_symlink():
        raise SystemExit(f"Refusing to append through symlink: {path}")
    flags = os.O_WRONLY | os.O_CREAT | os.O_APPEND
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open(path, flags, 0o644)
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode):
            raise SystemExit(f"Append target is not a regular file: {path}")
        prefix = "\n" if st.st_size else ""
        os.write(fd, (prefix + payload).encode("utf-8"))
        os.fsync(fd)
    finally:
        os.close(fd)


def inline(value) -> str:
    if value is None:
        return ""
    return str(value).replace("\r\n", "<br>").replace("\r", "<br>").replace("\n", "<br>").strip()


def cell(value) -> str:
    return inline(value).replace("|", "&#124;")


def non_placeholder(value: str | None) -> bool:
    return bool(value and value.strip().lower() not in {"pending", "none", "n/a", "na", "unknown", "tbd"})


def is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def portable_path_key(name: str) -> str:
    return unicodedata.normalize("NFC", name).casefold()


def safe_member_name(name: str) -> bool:
    if not name or len(name) > 4096 or "\x00" in name or "\\" in name:
        return False
    if name.startswith("/") or re.match(r"^[A-Za-z]:", name):
        return False
    if unicodedata.normalize("NFC", name) != name:
        return False
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in name):
        return False
    segments = name.split("/")
    if any(part in {"", ".", ".."} for part in segments):
        return False
    for part in segments:
        if part.endswith((" ", ".")):
            return False
        if any(ch in '<>:"|?*' for ch in part):
            return False
        stem = part.split(".", 1)[0].upper()
        if stem in WINDOWS_RESERVED:
            return False
    return True


def path_prefix_conflicts(paths: list[str]) -> list[tuple[str, str]]:
    """Return file-vs-directory prefix conflicts under NFC+casefold semantics."""
    by_key = {portable_path_key(path): path for path in paths}
    conflicts = []
    for path in paths:
        parts = path.split("/")
        for i in range(1, len(parts)):
            prefix = "/".join(parts[:i])
            match = by_key.get(portable_path_key(prefix))
            if match is not None:
                conflicts.append((match, path))
    return conflicts

def validate_manifest(ws: Path) -> list[str]:
    errors: list[str] = []
    mp = ws / "manifest.json"
    if not mp.exists():
        return ["Missing manifest.json"]
    if mp.is_symlink():
        return ["manifest.json must not be a symlink"]
    try:
        m = json.loads(mp.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"Invalid manifest.json: {exc}"]
    if not isinstance(m, dict):
        return ["manifest.json root must be an object"]
    expected_keys = set(CANONICAL_MANIFEST)
    if set(m) != expected_keys:
        errors.append(f"manifest.json keys must be exactly {sorted(expected_keys)}")
    if m.get("workspace_format") != WORKSPACE_FORMAT:
        errors.append("Unsupported workspace_format")
    if m.get("version") != VERSION:
        errors.append(f"Unsupported workspace version: {m.get('version')!r}; expected {VERSION}")
    rec = m.get("records")
    if rec != CANONICAL_MANIFEST["records"]:
        errors.append("manifest.records does not match canonical record mapping")
    elif isinstance(rec, dict):
        for name in rec.values():
            path = ws / name
            if not path.is_file() or path.is_symlink():
                errors.append(f"Missing or unsafe record file: {name}")
    if m.get("status_values") != list(STATUS_VALUES):
        errors.append("manifest.status_values does not match canonical enum")
    if m.get("backup_policy") != CANONICAL_MANIFEST["backup_policy"]:
        errors.append("manifest.backup_policy does not match canonical policy")
    return errors


def parse_todo_rows(path: Path) -> list[dict]:
    rows: list[dict] = []
    section = None
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("## "):
            section = line[3:].strip()
        if re.match(r"^\|\s*T-[^|]+\|", line):
            parts = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(parts) != 6:
                rows.append({"lineno": lineno, "raw": line, "parse_error": True, "section": section})
                continue
            rows.append(dict(zip(("id", "status", "priority", "task", "dependency", "evidence"), parts), lineno=lineno, raw=line, section=section))
    return rows


def parse_status_history(path: Path) -> list[dict]:
    rows = []
    section = None
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if section != "Status history" or not line.startswith("|") or line.startswith("|---") or "| Timestamp |" in line:
            continue
        parts = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(parts) != 6:
            rows.append({"lineno": lineno, "parse_error": True})
            continue
        rows.append(dict(zip(("timestamp", "id", "previous", "new", "evidence", "reason"), parts), lineno=lineno))
    return rows

def validate_workspace(root: Path) -> tuple[list[str], list[str]]:
    ws = workspace_dir(root)
    errors: list[str] = []
    warnings: list[str] = []
    if not ws.is_dir() or ws.is_symlink():
        return ["Missing or unsafe workspace directory"], warnings
    for name in RECORDS:
        path = ws / name
        if not path.is_file() or path.is_symlink():
            errors.append(f"Missing or unsafe record: {name}")
    errors.extend(validate_manifest(ws))
    todo = ws / "TODO.md"
    if todo.exists():
        rows = parse_todo_rows(todo)
        history = parse_status_history(todo)
        for item in history:
            if item.get("parse_error"):
                errors.append(f"Malformed TODO status-history row at line {item['lineno']}")
        seen: set[str] = set()
        for r in rows:
            if r.get("parse_error"):
                errors.append(f"Malformed TODO row at line {r['lineno']}")
                continue
            if not TODO_ID_RE.fullmatch(r["id"]):
                errors.append(f"Invalid TODO ID format: {r['id']}")
            if r["id"] in seen:
                errors.append(f"Duplicate TODO ID: {r['id']}")
            seen.add(r["id"])
            if r["status"] not in STATUS_VALUES:
                errors.append(f"Invalid TODO status {r['status']} for {r['id']}")
            expected = "Completed items" if r["status"] in {"DONE", "CANCELLED"} else "Active items"
            if r["section"] != expected:
                errors.append(f"{r['id']} status {r['status']} is under {r['section']!r}, expected {expected!r}")
            if r["status"] == "DONE" and not non_placeholder(r["evidence"]):
                errors.append(f"DONE TODO lacks completion evidence: {r['id']}")
            if r["status"] == "BLOCKED" and not non_placeholder(r["dependency"]):
                errors.append(f"BLOCKED TODO lacks a concrete blocker: {r['id']}")
            if r["status"] in {"DONE", "CANCELLED"}:
                transitions = [h for h in history if not h.get("parse_error") and h.get("id") == r["id"] and h.get("new") == r["status"]]
                if not transitions:
                    errors.append(f"{r['status']} TODO lacks matching status-history evidence: {r['id']}")
                elif r["status"] == "CANCELLED" and not any(non_placeholder(h.get("reason")) for h in transitions):
                    errors.append(f"CANCELLED TODO lacks cancellation reason in status history: {r['id']}")
    return errors, warnings


def ensure_workspace(root: Path) -> Path:
    raw_root = Path(root)
    if raw_root.is_symlink():
        raise SystemExit("Project root must not be a symlink")
    root = raw_root.resolve()
    errors, _ = validate_workspace(root)
    if errors:
        raise SystemExit("Invalid workspace:\n- " + "\n- ".join(errors))
    return workspace_dir(root)


def todo_ids(path: Path) -> set[str]:
    return {r["id"] for r in parse_todo_rows(path) if not r.get("parse_error")}


def next_prefixed_id(path: Path, prefix: str) -> str:
    pattern = re.compile(rf"\\b{re.escape(prefix)}-([0-9]{{3,}})\\b")
    maximum = 0
    if path.exists():
        for match in pattern.finditer(path.read_text(encoding="utf-8")):
            maximum = max(maximum, int(match.group(1)))
    return f"{prefix}-{maximum + 1:03d}"


def next_todo_id(path: Path) -> str:
    nums = [int(tid[2:]) for tid in todo_ids(path) if TODO_ID_RE.fullmatch(tid)]
    return f"T-{(max(nums) if nums else 0) + 1:03d}"


def insert_row_in_section(text: str, heading: str, row: str) -> str:
    marker = f"## {heading}"
    start = text.find(marker)
    if start < 0:
        raise SystemExit(f"Missing TODO section: {heading}")
    after = start + len(marker)
    nxt = text.find("\n## ", after)
    end = len(text) if nxt < 0 else nxt
    block = text[start:end].rstrip()
    return text[:start] + block + "\n" + row + "\n\n" + text[end:].lstrip("\n")


def remove_todo_row(text: str, tid: str) -> tuple[str, str]:
    lines = text.splitlines()
    found = None
    out = []
    for line in lines:
        if re.match(rf"^\|\s*{re.escape(tid)}\s*\|", line):
            if found is not None:
                raise SystemExit(f"Duplicate TODO ID: {tid}")
            found = line
            continue
        out.append(line)
    if found is None:
        raise SystemExit(f"TODO not found: {tid}")
    return "\n".join(out).rstrip() + "\n", found


def cmd_init(args) -> None:
    raw_root = Path(args.root)
    if raw_root.is_symlink():
        raise SystemExit("Project root must not be a symlink")
    root = raw_root.resolve()
    ws = root / "workspace"
    backups = root / "backups"
    for path in (ws, backups):
        if path.exists() and path.is_symlink():
            raise SystemExit(f"Refusing symlink directory: {path}")
        path.mkdir(parents=True, exist_ok=True)
    for name, content in INITIAL_FILES.items():
        p = ws / name
        if not p.exists():
            atomic_write_text(p, content)
    mp = ws / "manifest.json"
    if not mp.exists():
        atomic_write_text(mp, json.dumps(CANONICAL_MANIFEST, indent=2) + "\n")
    errors, _ = validate_workspace(root)
    if errors:
        raise SystemExit("Initialized files but validation failed:\n- " + "\n- ".join(errors))
    print(f"Initialized: {root}")


def cmd_validate(args) -> None:
    raw_root = Path(args.root)
    if raw_root.is_symlink():
        print("INVALID")
        print("- Project root must not be a symlink")
        raise SystemExit(2)
    root = raw_root.resolve()
    errors, warnings = validate_workspace(root)
    for warning in warnings:
        print(f"WARNING: {warning}")
    if errors:
        print("INVALID")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(2)
    print("VALID")


def cmd_journal(args) -> None:
    ws = ensure_workspace(Path(args.root))
    entry = f"""### {now_local()} — {inline(args.title)}\nObjective: {inline(args.objective)}\nReason / context: {inline(args.reason) or 'None stated'}\nExpected outcome: {inline(args.expected) or 'None stated'}\nConstraints: {inline(args.constraints) or 'None stated'}\nAuthority / source: {inline(args.authority)}\nSupersedes: {inline(args.supersedes) or 'None'}\nStatus: {args.status}"""
    append_text(ws / "INTENT_JOURNAL.md", entry)
    print("Intent entry appended.")


def cmd_todo_add(args) -> None:
    ws = ensure_workspace(Path(args.root))
    path = ws / "TODO.md"
    tid = args.id or next_todo_id(path)
    if not TODO_ID_RE.fullmatch(tid):
        raise SystemExit("TODO ID must match T-NNN with at least three digits")
    if tid in todo_ids(path):
        raise SystemExit(f"TODO ID already exists: {tid}")
    row = f"| {cell(tid)} | OPEN | {cell(args.priority)} | {cell(args.task)} | {cell(args.dependency or 'None')} | Pending |"
    text = insert_row_in_section(path.read_text(encoding="utf-8"), "Active items", row)
    atomic_write_text(path, text)
    print(tid)


def cmd_todo_update(args) -> None:
    ws = ensure_workspace(Path(args.root))
    path = ws / "TODO.md"
    rows = [r for r in parse_todo_rows(path) if not r.get("parse_error") and r["id"] == args.id]
    if len(rows) != 1:
        raise SystemExit(f"Expected exactly one TODO {args.id}; found {len(rows)}")
    old = rows[0]
    new_status = args.status
    evidence = cell(args.evidence) if args.evidence is not None else old["evidence"]
    dependency = cell(args.dependency) if args.dependency is not None else old["dependency"]
    reason = cell(args.reason or "")
    if new_status == "DONE" and not non_placeholder(evidence):
        raise SystemExit("DONE requires explicit non-placeholder completion evidence")
    if new_status == "BLOCKED" and not non_placeholder(dependency):
        raise SystemExit("BLOCKED requires a concrete dependency/blocker")
    if new_status == "CANCELLED" and not non_placeholder(reason):
        raise SystemExit("CANCELLED requires an explicit reason")
    if new_status == old["status"] and evidence == old["evidence"] and dependency == old["dependency"]:
        raise SystemExit("Refusing no-op TODO update")
    row = f"| {cell(old['id'])} | {new_status} | {cell(old['priority'])} | {old['task']} | {dependency} | {evidence} |"
    text, _ = remove_todo_row(path.read_text(encoding="utf-8"), args.id)
    target = "Completed items" if new_status in {"DONE", "CANCELLED"} else "Active items"
    text = insert_row_in_section(text, target, row)
    hist = f"| {cell(now_local())} | {cell(args.id)} | {cell(old['status'])} | {cell(new_status)} | {evidence} | {reason} |"
    text = insert_row_in_section(text, "Status history", hist)
    atomic_write_text(path, text)
    print(f"{args.id}: {old['status']} -> {new_status}")


def cmd_note(args) -> None:
    ws = ensure_workspace(Path(args.root))
    entry = f"""### {now_local()} — {inline(args.title)}\nLabel: {inline(args.label)}\nSource: {inline(args.source) or 'Unspecified'}\nNote: {inline(args.text)}"""
    append_text(ws / "NOTES.md", entry)
    print("Note appended.")


def cmd_log(args) -> None:
    ws = ensure_workspace(Path(args.root))
    entry = f"""### {now_local()} — {inline(args.title)}\nActor: {inline(args.actor or 'unspecified')}\nAction: {inline(args.action)}\nInputs: {inline(args.inputs) or 'None stated'}\nResult: {inline(args.result)}\nFiles changed: {inline(args.files) or 'None stated'}\nErrors / warnings: {inline(args.errors or 'None')}\nRelated TODO: {inline(args.todo) or 'None'}\nRelated intent: {inline(args.intent) or 'None'}"""
    append_text(ws / "LOG.md", entry)
    print("Log entry appended.")


def cmd_error_log(args) -> None:
    ws = ensure_workspace(Path(args.root))
    path = ws / "ERROR_LOG.md"
    eid = args.id or next_prefixed_id(path, "E")
    if not ERROR_ID_RE.fullmatch(eid):
        raise SystemExit("Error ID must match E-NNN with at least three digits")
    if re.search(rf"\\b{re.escape(eid)}\\b", path.read_text(encoding="utf-8")):
        raise SystemExit(f"Error ID already exists: {eid}")
    entry = f"""### {eid} — {now_local()} — {inline(args.title)}
Severity: {args.severity}
Status: {args.status}
Category: {inline(args.category) or 'GENERAL'}
Component / surface: {inline(args.component) or 'UNKNOWN'}
Summary: {inline(args.summary)}
Expected: {inline(args.expected) or 'UNKNOWN'}
Observed: {inline(args.observed)}
Impact: {inline(args.impact) or 'UNKNOWN'}
Evidence: {inline(args.evidence) or 'None recorded'}
Cause / contributing factors: {inline(args.cause) or 'UNKNOWN'}
Mitigation / recovery: {inline(args.mitigation) or 'None recorded'}
Related TODO: {inline(args.todo) or 'None'}
Related operational log: {inline(args.log_ref) or 'None'}
Related AI error: {inline(args.ai_error) or 'None'}"""
    append_text(path, entry)
    print(eid)


def cmd_ai_error_log(args) -> None:
    ws = ensure_workspace(Path(args.root))
    path = ws / "AI_ERROR_LOG.md"
    aid = args.id or next_prefixed_id(path, "AE")
    if not AI_ERROR_ID_RE.fullmatch(aid):
        raise SystemExit("AI error ID must match AE-NNN with at least three digits")
    if re.search(rf"\\b{re.escape(aid)}\\b", path.read_text(encoding="utf-8")):
        raise SystemExit(f"AI error ID already exists: {aid}")
    entry = f"""### {aid} — {now_local()} — {inline(args.title)}
Status: {args.status}
Category: {inline(args.category)}
Actor / model / session: {inline(args.actor) or 'UNKNOWN'}
Trigger / input: {inline(args.trigger) or 'UNKNOWN'}
Expected behavior: {inline(args.expected)}
Observed behavior: {inline(args.observed)}
Evidence: {inline(args.evidence) or 'None recorded'}
Impact: {inline(args.impact) or 'UNKNOWN'}
Correction: {inline(args.correction) or 'None recorded'}
Preventive rule / lesson: {inline(args.prevention) or 'None recorded'}
Related error: {inline(args.error_ref) or 'None'}
Related TODO: {inline(args.todo) or 'None'}
Related operational log: {inline(args.log_ref) or 'None'}
Related intent: {inline(args.intent) or 'None'}"""
    append_text(path, entry)
    print(aid)


def todo_summary(path: Path) -> tuple[str, str, str]:
    rows = [r for r in parse_todo_rows(path) if not r.get("parse_error")]
    completed = [f"- {r['id']} — {r['task']} — Evidence: {r['evidence']}" for r in rows if r["status"] == "DONE"]
    opened = [f"- {r['id']} [{r['status']}] — {r['task']}" for r in rows if r["status"] in {"OPEN", "IN_PROGRESS"}]
    blocked = [f"- {r['id']} — {r['task']} — Blocker: {r['dependency']}" for r in rows if r["status"] == "BLOCKED"]
    return "\n".join(completed) or "None recorded.", "\n".join(opened) or "None recorded.", "\n".join(blocked) or "None recorded."


def cmd_checkpoint(args) -> None:
    ws = ensure_workspace(Path(args.root))
    completed, opened, blocked = todo_summary(ws / "TODO.md")
    content = f"""# Current State\n\nLast checkpoint: {now_local()}\n\n## Current objective\n\n{inline(args.objective)}\n\n## Confirmed completed work\n\n{completed}\n\n## Open work\n\n{opened}\n\n## Blocked work\n\n{blocked}\n\n## Current authoritative operational files\n\n- `INTENT_JOURNAL.md`\n- `TODO.md`\n- `NOTES.md`\n- `LOG.md`\n- `ERROR_LOG.md`\n- `AI_ERROR_LOG.md`\n- `STATE.md`\n- `manifest.json`\n\n## Next action\n\n{inline(args.next_action) or 'Review TODO.md and current intent.'}\n\n## Recovery note\n\nBack up before destructive, bulk, migratory, or high-risk changes.\n"""
    atomic_write_text(ws / "STATE.md", content)
    print("STATE.md updated from TODO evidence.")


def write_regular_file_to_zip_no_symlink(zf: zipfile.ZipFile, path: Path, rel: str) -> dict:
    before = path.lstat()
    if not stat.S_ISREG(before.st_mode):
        raise SystemExit(f"Backup only supports regular files: {path}")
    if getattr(before, "st_nlink", 1) != 1:
        raise SystemExit(f"Hard-linked files are not supported in backups: {path}")
    flags = os.O_RDONLY
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open(path, flags)
    h = hashlib.sha256()
    size = 0
    try:
        opened = os.fstat(fd)
        if not stat.S_ISREG(opened.st_mode):
            raise SystemExit(f"File changed type while backing up: {path}")
        if getattr(opened, "st_nlink", 1) != 1:
            raise SystemExit(f"File became hard-linked while backing up: {path}")
        if (before.st_dev, before.st_ino) != (opened.st_dev, opened.st_ino):
            raise SystemExit(f"File changed identity while backing up: {path}")
        with zf.open(canonical_zipinfo(rel), "w", force_zip64=True) as out:
            while True:
                chunk = os.read(fd, 1024 * 1024)
                if not chunk:
                    break
                out.write(chunk)
                h.update(chunk)
                size += len(chunk)
        final = os.fstat(fd)
        if (opened.st_size, opened.st_mtime_ns) != (final.st_size, final.st_mtime_ns):
            raise SystemExit(f"File changed while backing up: {path}")
        if size != final.st_size:
            raise SystemExit(f"File size changed while backing up: {path}")
        return {"path": rel, "size": size, "sha256": h.hexdigest()}
    finally:
        os.close(fd)


def hash_zip_member(zf: zipfile.ZipFile, rel: str) -> tuple[int, str]:
    h = hashlib.sha256()
    size = 0
    with zf.open(rel, "r") as src:
        while True:
            chunk = src.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
            size += len(chunk)
    return size, h.hexdigest()


def atomic_copy_zip_member(zf: zipfile.ZipFile, rel: str, target: Path, expected_size: int, expected_sha256: str) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{target.name}.", suffix=".restore.tmp", dir=target.parent)
    temp = Path(temp_name)
    h = hashlib.sha256()
    size = 0
    try:
        with os.fdopen(fd, "wb") as out, zf.open(rel, "r") as src:
            while True:
                chunk = src.read(1024 * 1024)
                if not chunk:
                    break
                out.write(chunk)
                h.update(chunk)
                size += len(chunk)
                if size > expected_size:
                    raise SystemExit(f"Restore member exceeded manifested size: {rel}")
            out.flush()
            os.fsync(out.fileno())
        if size != expected_size:
            raise SystemExit(f"Post-write size mismatch during restore: {rel}")
        if h.hexdigest() != expected_sha256:
            raise SystemExit(f"Post-write hash mismatch during restore: {rel}")
        os.replace(temp, target)
        fsync_directory(target.parent)
    finally:
        if temp.exists():
            temp.unlink()

def collect_backup_files(root: Path, exclude_roots: list[Path]):
    root = root.resolve()
    excluded = [p.resolve() for p in exclude_roots]
    seen_portable: dict[str, str] = {}
    for dirpath, dirnames, filenames in os.walk(root, topdown=True, followlinks=False):
        current = Path(dirpath)
        keep_dirs = []
        for name in sorted(dirnames):
            raw = current / name
            if raw.is_symlink():
                raise SystemExit(f"Symlink directories are not supported in backups: {raw.relative_to(root)}")
            rp = raw.resolve()
            if any(is_within(rp, excluded_root) for excluded_root in excluded):
                continue
            keep_dirs.append(name)
        dirnames[:] = keep_dirs
        for name in sorted(filenames):
            p = current / name
            if p.is_symlink():
                raise SystemExit(f"Symlink files are not supported in backups: {p.relative_to(root)}")
            rp = p.resolve()
            if any(is_within(rp, excluded_root) for excluded_root in excluded):
                continue
            if not is_within(rp, root):
                raise SystemExit(f"File resolves outside workspace: {p}")
            rel = p.relative_to(root).as_posix()
            if not safe_member_name(rel):
                raise SystemExit(f"Non-portable backup path: {rel}")
            key = portable_path_key(rel)
            if key in seen_portable and seen_portable[key] != rel:
                raise SystemExit(f"Cross-platform path collision: {seen_portable[key]} vs {rel}")
            for prefix_len in range(1, len(rel.split("/"))):
                prefix = "/".join(rel.split("/")[:prefix_len])
                previous = seen_portable.get(portable_path_key(prefix))
                if previous is not None:
                    raise SystemExit(f"File/directory path collision: {previous} vs {rel}")
            rel_prefix = key + "/"
            for previous_key, previous in seen_portable.items():
                if previous_key.startswith(rel_prefix):
                    raise SystemExit(f"File/directory path collision: {rel} vs {previous}")
            seen_portable[key] = rel
            yield p, rel


def canonical_zipinfo(name: str) -> zipfile.ZipInfo:
    info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
    info.compress_type = zipfile.ZIP_DEFLATED
    info.create_system = 3
    info.external_attr = (stat.S_IFREG | 0o644) << 16
    return info


def create_snapshot(root_input: Path, backup_input: Path | None, prefix: str, require_valid_workspace: bool) -> Path:
    if root_input.is_symlink():
        raise SystemExit("Workspace root must not be a symlink")
    root = root_input.resolve()
    if not root.is_dir():
        raise SystemExit("Snapshot source must be an existing directory")
    source_name = root.name
    if (
        not source_name
        or len(source_name) > 255
        or any(ch in source_name for ch in "/\\\x00")
        or any(ord(ch) < 32 or ord(ch) == 127 for ch in source_name)
    ):
        raise SystemExit("Snapshot source directory name is not safe for the manifest")
    if require_valid_workspace:
        ensure_workspace(root_input)
    default_backup_dir = root / "backups"
    backup_input = backup_input if backup_input is not None else default_backup_dir
    if backup_input.is_symlink():
        raise SystemExit("Backup directory must not be a symlink")
    backup_dir = backup_input.resolve()
    if backup_dir == root or is_within(root, backup_dir):
        raise SystemExit("Backup directory must not be the workspace root or an ancestor of it")
    backup_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().astimezone().strftime("%Y%m%d_%H%M%S_%f")
    archive = backup_dir / f"{prefix}_{stamp}.zip"
    excludes = [default_backup_dir]
    if is_within(backup_dir, root):
        excludes.append(backup_dir)
    records = []
    fd, temp_name = tempfile.mkstemp(prefix=f".{prefix}_", suffix=".zip.tmp", dir=backup_dir)
    os.close(fd)
    temp_archive = Path(temp_name)
    try:
        with zipfile.ZipFile(temp_archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9, allowZip64=True) as zf:
            for p, rel in collect_backup_files(root, excludes):
                records.append(write_regular_file_to_zip_no_symlink(zf, p, rel))
            if not records:
                raise SystemExit("Refusing to create an empty snapshot payload")
            manifest = {
                "format": BACKUP_FORMAT,
                "version": VERSION,
                "created_utc": now_utc(),
                "source_name": source_name,
                "files": records,
            }
            zf.writestr(canonical_zipinfo(BACKUP_MANIFEST), json.dumps(manifest, indent=2, sort_keys=True) + "\n")
        os.replace(temp_archive, archive)
        fsync_directory(backup_dir)
    finally:
        if temp_archive.exists():
            temp_archive.unlink()
    digest = sha256_file(archive)
    sidecar = archive.with_suffix(archive.suffix + ".sha256")
    atomic_write_text(sidecar, f"{digest}  {archive.name}\n")
    ok, errors, _, _ = verify_archive(archive, require_sidecar=True, expected_sha256=digest)
    if not ok:
        raise SystemExit("New snapshot failed self-verification:\n- " + "\n- ".join(errors))
    print(str(archive))
    print(f"sha256: {digest}")
    print("verification: VALID")
    return archive


def cmd_backup(args) -> None:
    backup_input = Path(args.backup_dir) if args.backup_dir else None
    create_snapshot(Path(args.root), backup_input, "workspace_backup", require_valid_workspace=True)


def cmd_preserve(args) -> None:
    """Preserve a possibly damaged/invalid project tree without normalizing it."""
    backup_input = Path(args.backup_dir) if args.backup_dir else None
    create_snapshot(Path(args.root), backup_input, "preservation_snapshot", require_valid_workspace=False)


def validate_backup_manifest(manifest) -> tuple[list[str], list[dict]]:
    errors: list[str] = []
    if not isinstance(manifest, dict):
        return ["Manifest root must be an object"], []
    expected_keys = {"format", "version", "created_utc", "source_name", "files"}
    if set(manifest) != expected_keys:
        errors.append(f"Manifest keys must be exactly {sorted(expected_keys)}")
    if manifest.get("format") != BACKUP_FORMAT:
        errors.append("Unsupported backup format")
    if manifest.get("version") not in SUPPORTED_BACKUP_VERSIONS:
        errors.append(f"Unsupported backup version: {manifest.get('version')}")
    created = manifest.get("created_utc")
    if not isinstance(created, str):
        errors.append("created_utc must be a string")
    else:
        try:
            parsed_created = datetime.fromisoformat(created.replace("Z", "+00:00"))
            if parsed_created.tzinfo is None:
                raise ValueError("timezone required")
        except ValueError:
            # Legacy 0.1 test fixtures were permissive. Real backups use ISO.
            if manifest.get("version") != "0.1.0":
                errors.append("created_utc must be ISO-8601")
    source = manifest.get("source_name")
    if (
        not isinstance(source, str)
        or not source
        or len(source) > 255
        or any(ch in source for ch in "/\\\x00")
        or any(ord(ch) < 32 or ord(ch) == 127 for ch in source)
    ):
        errors.append("Invalid source_name")
    files = manifest.get("files")
    if not isinstance(files, list):
        errors.append("Manifest files must be a list")
        return errors, []
    for item in files:
        if not isinstance(item, dict):
            errors.append("Invalid manifest file entry")
            continue
        if set(item) != {"path", "size", "sha256"}:
            errors.append("Manifest file entries must contain exactly path, size, sha256")
            continue
        rel = item.get("path")
        if not isinstance(rel, str) or not safe_member_name(rel) or portable_path_key(rel) == portable_path_key(BACKUP_MANIFEST):
            errors.append(f"Unsafe manifest path: {rel!r}")
        if not isinstance(item.get("size"), int) or isinstance(item.get("size"), bool) or item["size"] < 0:
            errors.append(f"Invalid size: {rel}")
        if not isinstance(item.get("sha256"), str) or not SHA256_RE.fullmatch(item["sha256"]):
            errors.append(f"Invalid sha256: {rel}")
    return errors, [item for item in files if isinstance(item, dict)]


def archive_limits_from_args(args):
    return {
        "max_members": getattr(args, "max_members", DEFAULT_MAX_MEMBERS),
        "max_file_bytes": getattr(args, "max_file_bytes", DEFAULT_MAX_FILE_BYTES),
        "max_total_bytes": getattr(args, "max_total_bytes", DEFAULT_MAX_TOTAL_BYTES),
        "max_ratio": getattr(args, "max_ratio", DEFAULT_MAX_COMPRESSION_RATIO),
    }


def check_sidecar(path: Path, archive_digest: str, require_sidecar: bool) -> list[str]:
    errors = []
    sidecar = path.with_suffix(path.suffix + ".sha256")
    if not sidecar.exists():
        if require_sidecar:
            errors.append("Missing companion .sha256")
        return errors
    try:
        st = sidecar.lstat()
        if not stat.S_ISREG(st.st_mode) or st.st_size > MAX_SIDECAR_BYTES:
            return ["Companion .sha256 must be a small regular file"]
        lines = sidecar.read_text(encoding="utf-8").splitlines()
        if len(lines) != 1:
            return ["Companion .sha256 must contain exactly one line"]
        match = re.fullmatch(r"([0-9a-fA-F]{64})  (.+)", lines[0])
        if not match:
            return ["Invalid companion .sha256 format"]
        if match.group(2) != path.name:
            errors.append("Companion .sha256 filename does not match archive")
        if match.group(1).lower() != archive_digest:
            errors.append("Companion .sha256 mismatch")
    except Exception as exc:
        errors.append(f"Companion .sha256 error: {exc}")
    return errors


def inspect_open_archive(zf: zipfile.ZipFile, limits: dict) -> tuple[list[str], dict | None]:
    errors: list[str] = []
    manifest = None
    infos = zf.infolist()
    if len(infos) > limits["max_members"]:
        return [f"Archive has too many members: {len(infos)} > {limits['max_members']}"], None
    names = [info.filename for info in infos]
    duplicates = sorted(name for name, count in Counter(names).items() if count > 1)
    if duplicates:
        errors.append("Duplicate archive member(s): " + ", ".join(duplicates[:20]))
    portable_seen: dict[str, str] = {}
    total_size = 0
    for info in infos:
        name = info.filename
        if info.is_dir():
            errors.append(f"Unexpected directory member: {name}")
        if not safe_member_name(name):
            errors.append(f"Unsafe or non-portable archive path: {name}")
        key = portable_path_key(name)
        if key in portable_seen and portable_seen[key] != name:
            errors.append(f"Cross-platform archive path collision: {portable_seen[key]} vs {name}")
        else:
            portable_seen[key] = name
        mode = (info.external_attr >> 16) & 0xFFFF
        if stat.S_ISLNK(mode):
            errors.append(f"Symlink archive member: {name}")
        if info.flag_bits & 0x1:
            errors.append(f"Encrypted archive member is unsupported: {name}")
        if info.compress_type not in ALLOWED_COMPRESSION:
            errors.append(f"Unsupported compression method for {name}: {info.compress_type}")
        if info.file_size > limits["max_file_bytes"]:
            errors.append(f"File exceeds uncompressed size limit: {name}")
        total_size += info.file_size
        if total_size > limits["max_total_bytes"]:
            errors.append("Archive exceeds total uncompressed size limit")
            break
        if info.file_size and info.compress_size == 0:
            errors.append(f"Invalid compression ratio for {name}")
        elif info.compress_size:
            ratio = info.file_size / info.compress_size
            if ratio > limits["max_ratio"]:
                errors.append(f"Compression ratio exceeds limit for {name}: {ratio:.1f}")
    if BACKUP_MANIFEST not in names:
        errors.append(f"Missing {BACKUP_MANIFEST}")
    if errors:
        return errors, None
    manifest_info = zf.getinfo(BACKUP_MANIFEST)
    if manifest_info.file_size > MAX_MANIFEST_BYTES:
        return ["Backup manifest exceeds size limit"], None
    try:
        manifest = json.loads(zf.read(BACKUP_MANIFEST).decode("utf-8"))
    except Exception as exc:
        return [f"Manifest error: {exc}"], None
    manifest_errors, files = validate_backup_manifest(manifest)
    errors.extend(manifest_errors)
    mpaths = [item.get("path") for item in files if isinstance(item.get("path"), str)]
    if len(mpaths) != len(set(mpaths)):
        errors.append("Duplicate manifest path")
    portable_manifest = Counter(portable_path_key(p) for p in mpaths if safe_member_name(p))
    if any(count > 1 for count in portable_manifest.values()):
        errors.append("Cross-platform manifest path collision")
    payload = sorted(name for name in names if name != BACKUP_MANIFEST)
    if sorted(mpaths) != payload:
        errors.append("Archive payload does not exactly match manifest paths")
    for parent_file, descendant in path_prefix_conflicts(payload):
        errors.append(f"File/directory archive path collision: {parent_file} vs {descendant}")
    if errors:
        return errors, manifest
    by_path = {item["path"]: item for item in files}
    for rel in payload:
        item = by_path[rel]
        try:
            size, digest = hash_zip_member(zf, rel)
        except Exception as exc:
            errors.append(f"Read/CRC failure for {rel}: {exc}")
            continue
        if size != item["size"]:
            errors.append(f"Size mismatch: {rel}")
        if digest != item["sha256"]:
            errors.append(f"Hash mismatch: {rel}")
    return errors, manifest


@contextmanager
def opened_verified_archive(path: Path, require_sidecar: bool, limits: dict, expected_sha256: str | None = None):
    raw_path = Path(path)
    if raw_path.is_symlink():
        yield None, ["Archive must not be a symlink"], None, None
        return
    path = raw_path.resolve()
    try:
        st = path.lstat()
    except FileNotFoundError:
        yield None, ["Archive does not exist"], None, None
        return
    except OSError as exc:
        yield None, [f"Cannot stat archive: {exc}"], None, None
        return
    if not stat.S_ISREG(st.st_mode):
        yield None, ["Archive must be a regular file"], None, None
        return
    with path.open("rb") as raw:
        initial_digest = sha256_stream(raw)
        pre_errors = check_sidecar(path, initial_digest, require_sidecar)
        if expected_sha256 is not None:
            expected = expected_sha256.lower()
            if not SHA256_RE.fullmatch(expected):
                pre_errors.append("Expected SHA-256 must be exactly 64 hexadecimal characters")
            elif expected != initial_digest:
                pre_errors.append("Archive SHA-256 does not match --expected-sha256")
        if pre_errors:
            yield None, pre_errors, None, initial_digest
            return
        raw.seek(0)
        try:
            zf = zipfile.ZipFile(raw, "r")
        except Exception as exc:
            yield None, [f"Archive error: {exc}"], None, initial_digest
            return
        with zf:
            try:
                errors, manifest = inspect_open_archive(zf, limits)
            except Exception as exc:
                errors, manifest = [f"Archive verification error: {exc}"], None
            if errors:
                yield None, errors, manifest, initial_digest
                return
            yield zf, [], manifest, initial_digest
            final_digest = sha256_stream(raw)
            if final_digest != initial_digest:
                raise SystemExit("Archive changed while it was being verified or restored")

def verify_archive(path: Path, require_sidecar: bool = False, limits: dict | None = None, expected_sha256: str | None = None):
    limits = limits or {
        "max_members": DEFAULT_MAX_MEMBERS,
        "max_file_bytes": DEFAULT_MAX_FILE_BYTES,
        "max_total_bytes": DEFAULT_MAX_TOTAL_BYTES,
        "max_ratio": DEFAULT_MAX_COMPRESSION_RATIO,
    }
    try:
        with opened_verified_archive(path, require_sidecar, limits, expected_sha256) as (_, errors, manifest, digest):
            return not errors, errors, manifest, digest
    except (OSError, SystemExit) as exc:
        return False, [str(exc)], None, None


def cmd_verify(args) -> None:
    ok, errors, _, _ = verify_archive(Path(args.archive), args.require_sidecar, archive_limits_from_args(args), args.expected_sha256)
    if ok:
        print("VALID")
        return
    print("INVALID")
    for error in errors:
        print(f"- {error}")
    raise SystemExit(2)


def cmd_restore(args) -> None:
    archive_input = Path(args.archive)
    dest_input = Path(args.destination)
    if archive_input.is_symlink():
        raise SystemExit("Archive must not be a symlink")
    if dest_input.is_symlink():
        raise SystemExit("Restore destination must not be a symlink")
    archive = archive_input.resolve()
    dest = dest_input.resolve()
    if dest.exists() and not dest.is_dir():
        raise SystemExit("Restore destination exists and is not a directory")
    if dest.exists() and any(dest.iterdir()):
        raise SystemExit("Destination is not empty. Hardened restore requires a new or empty destination.")
    dest_parent = dest.parent
    if dest_parent.exists() and dest_parent.is_symlink():
        raise SystemExit("Restore parent must not be a symlink")
    dest_parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=f".{dest.name}.restore-", dir=dest_parent))
    promoted = False
    try:
        limits = archive_limits_from_args(args)
        with opened_verified_archive(archive, args.require_sidecar, limits, args.expected_sha256) as (zf, errors, manifest, _):
            if errors or zf is None or manifest is None:
                for error in errors:
                    print(f"ERROR: {error}", file=sys.stderr)
                raise SystemExit("Backup verification failed; restore aborted.")
            for item in manifest["files"]:
                rel = item["path"]
                target = stage / PurePosixPath(rel)
                resolved_parent = target.parent.resolve()
                if not is_within(resolved_parent, stage.resolve()):
                    raise SystemExit(f"Unsafe restore target: {rel}")
                atomic_copy_zip_member(zf, rel, target, item["size"], item["sha256"])
        if dest.exists():
            dest.rmdir()  # succeeds only if it remained empty
        os.replace(stage, dest)
        promoted = True
        fsync_directory(dest_parent)
    finally:
        if not promoted and stage.exists():
            import shutil
            shutil.rmtree(stage, ignore_errors=True)
    print(f"Restored to: {dest}")

def package_manifest_errors(root: Path) -> list[str]:
    errors: list[str] = []
    manifest_path = root / PACKAGE_MANIFEST
    if not manifest_path.is_file() or manifest_path.is_symlink():
        return [f"Missing or unsafe {PACKAGE_MANIFEST}"]
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"Invalid {PACKAGE_MANIFEST}: {exc}"]
    if not isinstance(manifest, dict) or set(manifest) != {"package", "version", "files"}:
        errors.append("Package manifest must contain exactly package, version, files")
        return errors
    if manifest.get("package") != PACKAGE_NAME:
        errors.append("Unexpected package name")
    if manifest.get("version") != VERSION:
        errors.append(f"Unexpected package version: {manifest.get('version')}")
    files = manifest.get("files")
    if not isinstance(files, list):
        return errors + ["Package files must be a list"]
    listed = []
    portable_seen = {}
    for item in files:
        if not isinstance(item, dict) or set(item) != {"path", "size", "sha256"}:
            errors.append("Invalid package file entry")
            continue
        rel = item.get("path")
        if not isinstance(rel, str) or not safe_member_name(rel) or rel == PACKAGE_MANIFEST:
            errors.append(f"Invalid package path: {rel!r}")
            continue
        key = portable_path_key(rel)
        if key in portable_seen and portable_seen[key] != rel:
            errors.append(f"Cross-platform package path collision: {portable_seen[key]} vs {rel}")
        portable_seen[key] = rel
        listed.append(rel)
        path = root / PurePosixPath(rel)
        try:
            st = path.lstat()
        except FileNotFoundError:
            errors.append(f"Missing package file: {rel}")
            continue
        if not stat.S_ISREG(st.st_mode):
            errors.append(f"Package entry is not a regular file: {rel}")
            continue
        if getattr(st, "st_nlink", 1) != 1:
            errors.append(f"Package entry is multiply linked: {rel}")
            continue
        if st.st_size != item.get("size"):
            errors.append(f"Package size mismatch: {rel}")
        if not isinstance(item.get("sha256"), str) or not SHA256_RE.fullmatch(item["sha256"]):
            errors.append(f"Invalid package hash declaration: {rel}")
        elif sha256_file(path) != item["sha256"]:
            errors.append(f"Package hash mismatch: {rel}")
    if len(listed) != len(set(listed)):
        errors.append("Duplicate package manifest path")
    for parent_file, descendant in path_prefix_conflicts(listed):
        errors.append(f"File/directory package path collision: {parent_file} vs {descendant}")
    actual = []
    for path in root.rglob("*"):
        if path.is_symlink():
            errors.append(f"Symlink present in package tree: {path.relative_to(root).as_posix()}")
            continue
        if path.is_file():
            rel = path.relative_to(root).as_posix()
            if rel != PACKAGE_MANIFEST:
                actual.append(rel)
    if sorted(actual) != sorted(listed):
        unlisted = sorted(set(actual) - set(listed))
        missing = sorted(set(listed) - set(actual))
        if unlisted:
            errors.append("Unlisted package file(s): " + ", ".join(unlisted[:20]))
        if missing:
            errors.append("Manifest-only package file(s): " + ", ".join(missing[:20]))
    return errors


def cmd_package_verify(args) -> None:
    raw_root = Path(args.package_root)
    if raw_root.is_symlink():
        print("INVALID")
        print("- Package root must not be a symlink")
        raise SystemExit(2)
    root = raw_root.resolve()
    errors = package_manifest_errors(root)
    if errors:
        print("INVALID")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(2)
    print("VALID")


def cmd_status(args) -> None:
    root = Path(args.root).resolve()
    ws = ensure_workspace(root)
    print(f"Workspace: {root}")
    for name in RECORDS:
        print(f"{name}: {(ws / name).stat().st_size} bytes")
    backups = root / "backups"
    count = len(list(backups.glob("workspace_backup_*.zip"))) if backups.exists() else 0
    print(f"Backups: {count}")


def add_archive_limit_args(parser) -> None:
    parser.add_argument("--max-members", type=int, default=DEFAULT_MAX_MEMBERS)
    parser.add_argument("--max-file-bytes", type=int, default=DEFAULT_MAX_FILE_BYTES)
    parser.add_argument("--max-total-bytes", type=int, default=DEFAULT_MAX_TOTAL_BYTES)
    parser.add_argument("--max-ratio", type=float, default=DEFAULT_MAX_COMPRESSION_RATIO)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Generic LLM workspace utility")
    p.add_argument("--version", action="version", version=VERSION)
    sub = p.add_subparsers(dest="command", required=True)

    s = sub.add_parser("init")
    s.add_argument("root")
    s.set_defaults(func=cmd_init)

    s = sub.add_parser("validate")
    s.add_argument("root")
    s.set_defaults(func=cmd_validate)

    s = sub.add_parser("journal")
    s.add_argument("root")
    s.add_argument("--title", required=True)
    s.add_argument("--objective", required=True)
    s.add_argument("--reason")
    s.add_argument("--expected")
    s.add_argument("--constraints")
    s.add_argument("--authority", required=True)
    s.add_argument("--supersedes")
    s.add_argument("--status", choices=("ACTIVE", "SUPERSEDED", "SATISFIED", "ABANDONED"), default="ACTIVE")
    s.set_defaults(func=cmd_journal)

    s = sub.add_parser("todo-add")
    s.add_argument("root")
    s.add_argument("--task", required=True)
    s.add_argument("--priority", default="NORMAL")
    s.add_argument("--dependency")
    s.add_argument("--id")
    s.set_defaults(func=cmd_todo_add)

    s = sub.add_parser("todo-update")
    s.add_argument("root")
    s.add_argument("--id", required=True)
    s.add_argument("--status", required=True, choices=STATUS_VALUES)
    s.add_argument("--evidence")
    s.add_argument("--dependency")
    s.add_argument("--reason")
    s.set_defaults(func=cmd_todo_update)

    s = sub.add_parser("note")
    s.add_argument("root")
    s.add_argument("--title", required=True)
    s.add_argument("--label", default="OBSERVATION")
    s.add_argument("--source")
    s.add_argument("--text", required=True)
    s.set_defaults(func=cmd_note)

    s = sub.add_parser("log")
    s.add_argument("root")
    s.add_argument("--title", required=True)
    s.add_argument("--actor")
    s.add_argument("--action", required=True)
    s.add_argument("--inputs")
    s.add_argument("--result", required=True)
    s.add_argument("--files")
    s.add_argument("--errors")
    s.add_argument("--todo")
    s.add_argument("--intent")
    s.set_defaults(func=cmd_log)

    s = sub.add_parser("error-log")
    s.add_argument("root")
    s.add_argument("--title", required=True)
    s.add_argument("--summary", required=True)
    s.add_argument("--observed", required=True)
    s.add_argument("--severity", choices=("LOW", "MEDIUM", "HIGH", "CRITICAL"), default="MEDIUM")
    s.add_argument("--status", choices=("OPEN", "MITIGATED", "RESOLVED", "ACCEPTED"), default="OPEN")
    s.add_argument("--category")
    s.add_argument("--component")
    s.add_argument("--expected")
    s.add_argument("--impact")
    s.add_argument("--evidence")
    s.add_argument("--cause")
    s.add_argument("--mitigation")
    s.add_argument("--todo")
    s.add_argument("--log-ref")
    s.add_argument("--ai-error")
    s.add_argument("--id")
    s.set_defaults(func=cmd_error_log)

    s = sub.add_parser("ai-error-log")
    s.add_argument("root")
    s.add_argument("--title", required=True)
    s.add_argument("--category", required=True)
    s.add_argument("--expected", required=True)
    s.add_argument("--observed", required=True)
    s.add_argument("--status", choices=("OPEN", "MITIGATED", "RESOLVED", "ACCEPTED"), default="OPEN")
    s.add_argument("--actor")
    s.add_argument("--trigger")
    s.add_argument("--evidence")
    s.add_argument("--impact")
    s.add_argument("--correction")
    s.add_argument("--prevention")
    s.add_argument("--error-ref")
    s.add_argument("--todo")
    s.add_argument("--log-ref")
    s.add_argument("--intent")
    s.add_argument("--id")
    s.set_defaults(func=cmd_ai_error_log)

    s = sub.add_parser("checkpoint")
    s.add_argument("root")
    s.add_argument("--objective", required=True)
    s.add_argument("--next-action")
    s.set_defaults(func=cmd_checkpoint)

    s = sub.add_parser("backup")
    s.add_argument("root")
    s.add_argument("--backup-dir")
    s.set_defaults(func=cmd_backup)

    s = sub.add_parser("preserve")
    s.add_argument("root")
    s.add_argument("--backup-dir")
    s.set_defaults(func=cmd_preserve)

    s = sub.add_parser("verify")
    s.add_argument("archive")
    s.add_argument("--require-sidecar", action="store_true")
    s.add_argument("--expected-sha256")
    add_archive_limit_args(s)
    s.set_defaults(func=cmd_verify)

    s = sub.add_parser("restore")
    s.add_argument("archive")
    s.add_argument("destination")
    s.add_argument("--require-sidecar", action="store_true")
    s.add_argument("--expected-sha256")
    add_archive_limit_args(s)
    s.set_defaults(func=cmd_restore)

    s = sub.add_parser("package-verify")
    s.add_argument("package_root", nargs="?", default=str(Path(__file__).resolve().parents[1]))
    s.set_defaults(func=cmd_package_verify)

    s = sub.add_parser("status")
    s.add_argument("root")
    s.set_defaults(func=cmd_status)

    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    for name in ("max_members", "max_file_bytes", "max_total_bytes"):
        if hasattr(args, name) and getattr(args, name) <= 0:
            parser.error(f"--{name.replace('_', '-')} must be > 0")
    if hasattr(args, "max_ratio") and args.max_ratio <= 0:
        parser.error("--max-ratio must be > 0")
    args.func(args)


if __name__ == "__main__":
    main()
