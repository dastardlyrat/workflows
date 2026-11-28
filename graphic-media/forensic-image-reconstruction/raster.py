#!/usr/bin/env python3
"""Build or restore a self-contained 2D raster study."""
import argparse
import base64
import hashlib
import io
import json
from pathlib import Path

FORMAT = "forensic-image-reconstruction/1"
SIZES = (1024, 512, 64, 16)
PALETTE = ("#117c9a", "#97512d", "#8a467e", "#257455")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")


def check_annotation(study, width, height):
    def pair(p):
        return (isinstance(p, list) and len(p) == 2
                and all(type(v) is int for v in p) and 0 <= p[0] < width and 0 <= p[1] < height)

    seen = set()
    for group in ("regions", "landmarks", "swatches", "references"):
        for item in study[group]:
            key = item["id"]
            if not isinstance(key, str) or not key.strip() or key in seen:
                raise ValueError(f"Missing or repeated annotation ID {key!r}")
            seen.add(key)
            if group in ("landmarks", "swatches") and not pair(item["xy"]):
                raise ValueError(f"{key}: point outside the source image")
            if group == "regions":
                box = item["bbox_xyxy"]
                if not isinstance(box, list) or len(box) != 4 or any(type(v) is not int for v in box):
                    raise ValueError(f"{key}: expected four integer region coordinates")
                x0, y0, x1, y1 = box
                if not (0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height):
                    raise ValueError(f"{key}: region outside the source image")
            if group == "references" and item["evidence_class"] not in {
                "additional_source", "ai_generated", "interpretive"
            }:
                raise ValueError(f"{key}: unrecognized reference evidence class")


def overview_images(display, output):
    from PIL import Image, ImageFilter, ImageOps

    layers = []
    for size in SIZES:
        scale = size / max(display.size)
        fitted = tuple(max(1, round(dimension * scale)) for dimension in display.size)
        fit = display.resize(fitted, Image.Resampling.LANCZOS)
        left, top = (size - fit.width) // 2, (size - fit.height) // 2
        canvas = Image.new("RGB", (size, size), "white")
        canvas.paste(fit, (left, top))
        mode = "RGB" if size >= 512 else "L"
        filename = f"fit_{size}_{mode.lower()}.png"
        canvas.convert(mode).save(output / filename)
        layers.append({"path": filename, "size_px": [size, size], "mode": mode,
                       "content_box_xyxy": [left, top, left + fit.width, top + fit.height]})

    gray = display.convert("L")
    gray.save(output / "grayscale.png")
    gray.point([(value // 32) * 255 // 7 for value in range(256)]).save(output / "tones.png")
    edge = ImageOps.invert(gray.filter(ImageFilter.FIND_EDGES))
    edge.paste(255, (0, 0, edge.width, 1))
    edge.paste(255, (0, edge.height - 1, edge.width, edge.height))
    edge.paste(255, (0, 0, 1, edge.height))
    edge.paste(255, (edge.width - 1, 0, edge.width, edge.height))
    edge.save(output / "contours.png")
    layers.extend({"path": name, "size_px": list(display.size), "mode": "L"}
                  for name in ("grayscale.png", "tones.png", "contours.png"))
    return layers


def annotate(display, study, output):
    from PIL import ImageDraw

    overlay = display.copy()
    draw = ImageDraw.Draw(overlay)
    width, height = display.size
    for index, region in enumerate(study["regions"]):
        x0, y0, x1, y1 = region["bbox_xyxy"]
        color = PALETTE[index % len(PALETTE)]
        draw.rectangle((x0, y0, x1 - 1, y1 - 1), outline=color, width=2)
        draw.text((x0 + 3, y0 + 3), region["id"], fill=color, stroke_width=2, stroke_fill="white")
    for point in study["landmarks"]:
        x, y = point["xy"]
        draw.ellipse((x - 4, y - 4, x + 4, y + 4), fill="black", outline="white")
        draw.text((x + 7, y + 3), point["id"], fill="black", stroke_width=2, stroke_fill="white")
    overlay.save(output / "annotation_overlay.png")
    return {"path": "annotation_overlay.png", "size_px": [width, height], "mode": "RGB"}


def tiles(display):
    from PIL import ImageStat

    for y in range(0, display.height, 64):
        for x in range(0, display.width, 64):
            box = [x, y, min(x + 64, display.width), min(y + 64, display.height)]
            stat = ImageStat.Stat(display.crop(box))
            yield {"bbox_xyxy": box, "mean_rgb": [round(value, 4) for value in stat.mean],
                   "min_rgb": [a for a, _ in stat.extrema], "max_rgb": [b for _, b in stat.extrema]}


def build(source, annotations, output):
    try:
        from PIL import Image
    except ImportError as exc:
        raise ValueError("Building requires Pillow. Install it with python -m pip install Pillow.") from exc

    study = json.loads(annotations.read_text(encoding="utf-8"))
    original = source.read_bytes()
    with Image.open(io.BytesIO(original)) as image:
        if getattr(image, "n_frames", 1) != 1:
            raise ValueError("Use a single-frame source image.")
        width, height = image.size
        check_annotation(study, width, height)
        native = {"format": image.format, "mode": image.mode, "size_px": [width, height],
                  "metadata_keys": sorted(image.info), "orientation": "Stored pixel order"}
        rgba = image.convert("RGBA")
    display = Image.new("RGB", rgba.size, "white")
    display.paste(rgba, (0, 0), rgba.getchannel("A"))
    for point in study["swatches"]:
        pixel = rgba.getpixel(tuple(point["xy"]))
        point["decoded_rgba8"] = list(pixel)
        point["rgb_hex"] = "#" + bytes(pixel[:3]).hex()

    output.mkdir()
    layers = overview_images(display, output)
    layers.append(annotate(display, study, output))
    archive = {
        "format": FORMAT,
        "canvas": native,
        "source_bytes": {"encoding": "base64", "byte_length": len(original),
                         "sha256": sha256(original), "data": base64.b64encode(original).decode("ascii")},
        "decoded_rgba8": {"layout": "row-major interleaved RGBA uint8", "sha256": sha256(rgba.tobytes())},
        "coordinates": "Origin top left; x right; y down; rectangle maxima exclusive",
        "display_basis": "Pillow RGBA conversion, composited on white; no ICC or EXIF orientation transform",
        "derived_layers": layers,
        "tile_statistics": {"tile_size_px": 64, "basis": "RGB display codes",
                            "tiles": list(tiles(display))},
        "study": study,
    }
    write_json(output / "raster_archive.json", archive)
    del archive["source_bytes"]["data"]
    write_json(output / "study_index.json", archive)
    records = sorted(p for p in output.iterdir() if p.is_file())
    (output / "SHA256SUMS").write_text(
        "".join(f"{sha256(p.read_bytes())}  {p.name}\n" for p in records), encoding="ascii")


def restore(archive_path, output):
    archive = json.loads(archive_path.read_text(encoding="utf-8"))
    if archive["format"] != FORMAT or archive["source_bytes"]["encoding"] != "base64":
        raise ValueError("Unknown archive format or source encoding.")
    source = archive["source_bytes"]
    raw = base64.b64decode(source["data"], validate=True)
    if len(raw) != source["byte_length"] or sha256(raw) != source["sha256"]:
        raise ValueError("Source length or SHA-256 mismatch.")
    with output.open("xb") as file:
        file.write(raw)
    print(f"Restored {len(raw)} bytes. SHA-256 {source['sha256']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    build_cmd = sub.add_parser("build", help="Analyze one image and preserve its original bytes.")
    build_cmd.add_argument("source", type=Path)
    build_cmd.add_argument("annotations", type=Path)
    build_cmd.add_argument("output", type=Path, help="New output directory")
    restore_cmd = sub.add_parser("restore", help="Recover the exact source file from JSON.")
    restore_cmd.add_argument("archive", type=Path)
    restore_cmd.add_argument("output", type=Path, help="New output file")
    args = parser.parse_args()
    try:
        if args.command == "build":
            build(args.source, args.annotations, args.output)
        else:
            restore(args.archive, args.output)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
