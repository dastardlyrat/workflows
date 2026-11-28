#!/usr/bin/env python3
"""Verify the numbered parts and reassemble the original Kondar ZIP."""
import argparse
from hashlib import sha256
from pathlib import Path

ARCHIVE = "kondar_forensic_2d_raster_study.zip"
SIZE = 47_916_623
EXPECTED_SHA256 = "6808ad4c0dbaa682b2a14b5923d19a232415db072c6f854b11aed05423c8f90c"
PART_NAMES = tuple(f"{ARCHIVE}.part{number:02d}" for number in range(1, 17))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(ARCHIVE), help="New ZIP file")
    args = parser.parse_args()
    folder = Path(__file__).resolve().parent
    try:
        checksums = {}
        for row in (folder / "SHA256SUMS").read_text(encoding="ascii").splitlines():
            digest, name = row.split("  ", 1)
            checksums[name] = digest
        pieces = []
        for name in PART_NAMES:
            part = (folder / name).read_bytes()
            if sha256(part).hexdigest() != checksums.get(name):
                raise ValueError(f"Checksum mismatch for {name}")
            pieces.append(part)
        archive = b"".join(pieces)
        if len(archive) != SIZE or sha256(archive).hexdigest() != EXPECTED_SHA256:
            raise ValueError("The reassembled ZIP failed its size or SHA-256 check.")
        with args.output.open("xb") as handle:
            handle.write(archive)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
    print(f"Verified {len(PART_NAMES)} parts and wrote {args.output}.")


if __name__ == "__main__":
    main()
