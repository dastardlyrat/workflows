#!/usr/bin/env python3
"""Verify and assemble the six African grey study parts."""
import argparse
from hashlib import sha256
from pathlib import Path

ARCHIVE = "african-grey-anonymous-study-kit.zip"
ARCHIVE_SIZE = 25003653
ARCHIVE_SHA256 = "01e728697733dba43c856278cec4a9a5ffd2b34845f3fc1e9a4dc89e1b9f36cb"
PARTS = (
    ("african-grey-anonymous-study-kit.zip.part01", 4500000, "59eeca8f02eb1a3bf4e0b3069605a175ab8c5cec53ed370ffd4528354f9c8395"),
    ("african-grey-anonymous-study-kit.zip.part02", 4500000, "6bb10895669eb60567395a69f409b948020072a0b9d7d693a62a0db4fbeeee87"),
    ("african-grey-anonymous-study-kit.zip.part03", 4500000, "f344ec8768cc27022c35327132e23ba6b0acdabdf43eb9f3a6c8ea8100442d0e"),
    ("african-grey-anonymous-study-kit.zip.part04", 4500000, "d1ea2824e8d646ee404226160ab0231bb12ddba0123d99444d16a9f29827efeb"),
    ("african-grey-anonymous-study-kit.zip.part05", 4500000, "7ea9d30a5f20b841f3a7dcb0897e68cb267a8af299bea792a98e9979e101bbed"),
    ("african-grey-anonymous-study-kit.zip.part06", 2503653, "68379a3731b3e1162d8e97f9f64dc5b335fc2de56fd4ff13f87853d49a54b4fd"),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parts", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--output", type=Path, default=Path(ARCHIVE))
    args = parser.parse_args()

    try:
        content = bytearray()
        for name, size, digest in PARTS:
            path = args.parts / name
            if not path.exists():
                path = args.parts / "parts" / name
            part = path.read_bytes()
            if len(part) != size or sha256(part).hexdigest() != digest:
                parser.error(f"Size or checksum differs for {name}.")
            content.extend(part)

        if len(content) != ARCHIVE_SIZE or sha256(content).hexdigest() != ARCHIVE_SHA256:
            parser.error("The assembled archive has an unexpected size or checksum.")

        with args.output.open("xb") as handle:
            handle.write(content)
    except OSError as error:
        parser.error(str(error))
    print(f"Wrote {args.output} ({ARCHIVE_SIZE:,} bytes). SHA-256 {ARCHIVE_SHA256}")


if __name__ == "__main__":
    main()
