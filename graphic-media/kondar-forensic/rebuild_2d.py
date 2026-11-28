#!/usr/bin/env python3
"""Restore Kondar's exact source PNG or an embedded 2D raster from JSON."""
import argparse
import base64
import hashlib
import json
import struct
import zlib
from pathlib import Path


def recover_source(archive):
    source = archive["source_png"]
    if source["encoding"] != "base64":
        raise ValueError("Unsupported source encoding")
    data = base64.b64decode(source["data"], validate=True)
    if len(data) != source["byte_length"]:
        raise ValueError("Source byte length mismatch")
    if hashlib.sha256(data).hexdigest() != source["sha256"]:
        raise ValueError("Source SHA-256 mismatch")
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError("Missing PNG signature or header")
    width, height, depth, color_type = struct.unpack(">IIBB", data[16:26])
    if [width, height] != archive["canvas"]["size_px"] or (depth, color_type) != (8, 6):
        raise ValueError("Source geometry or channel format mismatch")
    return data


def png_chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))


def recover_layer(layer):
    if layer["encoding"] != "zlib+base64":
        raise ValueError("Unsupported layer encoding")
    raw = zlib.decompress(base64.b64decode(layer["data"], validate=True))
    width, height = layer["size_px"]
    channels, color_type = {"RGB": (3, 2), "L": (1, 0)}[layer["mode"]]
    stride = width * channels
    if len(raw) != layer["byte_length"] or len(raw) != stride * height:
        raise ValueError("Layer byte length mismatch")
    if hashlib.sha256(raw).hexdigest() != layer["sha256"]:
        raise ValueError("Layer SHA-256 mismatch")
    header = struct.pack(">IIBBBBB", width, height, 8, color_type, 0, 0, 0)
    scanlines = b"".join(b"\x00" + raw[i:i + stride] for i in range(0, len(raw), stride))
    return (b"\x89PNG\r\n\x1a\n" + png_chunk(b"IHDR", header)
            + png_chunk(b"IDAT", zlib.compress(scanlines)) + png_chunk(b"IEND", b""))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--layer", choices=("square_512_rgb", "square_64_l", "square_16_l"),
                        help="Restore a reference raster instead of the original PNG")
    args = parser.parse_args()
    archive = json.loads(args.archive.read_text(encoding="utf-8"))
    if args.layer:
        layer = archive["embedded_derived_rasters"][args.layer]
        args.output.write_bytes(recover_layer(layer))
        print(f"Wrote {args.output}. Decoded pixel SHA-256 {layer['sha256']}")
    else:
        args.output.write_bytes(recover_source(archive))
        print(f"Wrote {args.output}. Original PNG SHA-256 {archive['source_png']['sha256']}")


if __name__ == "__main__":
    main()
