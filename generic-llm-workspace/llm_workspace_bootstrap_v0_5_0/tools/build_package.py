#!/usr/bin/env python3
"""Build a deterministic canonical bootstrap ZIP from PACKAGE_MANIFEST.json."""
from __future__ import annotations
import argparse, hashlib, json, os, stat, sys, tempfile, zipfile
from pathlib import Path
sys.dont_write_bytecode = True
from workspace_tool import package_manifest_errors, atomic_write_text, fsync_directory, is_within

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "PACKAGE_MANIFEST.json"
PREFIX = "llm_workspace_bootstrap_v0_5_0"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def zipinfo(name: str) -> zipfile.ZipInfo:
    info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
    info.compress_type = zipfile.ZIP_DEFLATED
    info.create_system = 3
    info.external_attr = (stat.S_IFREG | 0o644) << 16
    return info


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?", default=str(ROOT.parent / "generic_llm_workspace_bootstrap_v0_5_0_hardened.zip"))
    args = parser.parse_args()
    output = Path(args.output).resolve()
    if is_within(output, ROOT):
        raise SystemExit("Refusing to build the distribution inside the package source tree")
    errors = package_manifest_errors(ROOT)
    if errors:
        sys.stderr.write("INVALID package source\n- " + "\n- ".join(errors) + "\n")
        raise SystemExit("Package verification failed; build aborted")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    rels = sorted([item["path"] for item in manifest["files"]] + ["PACKAGE_MANIFEST.json"])
    output.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{output.name}.", suffix=".tmp", dir=output.parent)
    os.close(fd)
    temp = Path(temp_name)
    try:
        with zipfile.ZipFile(temp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9, allowZip64=True) as zf:
            for rel in rels:
                data = (ROOT / rel).read_bytes()
                zf.writestr(zipinfo(f"{PREFIX}/{rel}"), data)
        os.replace(temp, output)
        fsync_directory(output.parent)
    finally:
        if temp.exists():
            temp.unlink()
    digest = sha256_file(output)
    sidecar = output.with_suffix(output.suffix + ".sha256")
    atomic_write_text(sidecar, f"{digest}  {output.name}\n")
    print(output)
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
