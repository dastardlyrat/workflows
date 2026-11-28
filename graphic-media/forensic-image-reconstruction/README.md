# Forensic image reconstruction

Use this workflow to preserve an artwork or reference image, document visible features in pixel coordinates, and recover the exact input file from a single JSON archive. It is a generic 2D workflow for your own or otherwise authorized material.

[Blank study template](templates/study.json) · [Workflow and annotation format](WORKFLOW.md) · [Tool](raster.py) · [Verification record](VALIDATION.md)

## Make your first study

Use Python 3.10 or newer. Save a copy of the blank template as `notes.json` and keep one single-frame image as your source. Start with the blank template to see the measured layers, then add your observations and build into a new folder.

```sh
python -m pip install Pillow
python raster.py build source.png notes.json study
python raster.py restore study/raster_archive.json restored.png
```

Use the original file extension for the restored copy. The restore command uses only Python’s standard library. It decodes and checks the original container bytes, so an input JPEG comes back as the original JPEG and a PNG comes back as the original PNG. On Windows, use `py -3` in place of `python` if needed.

| Output | Use |
| --- | --- |
| `raster_archive.json` | Exact source payload, source hash, decoded pixel hash, annotations, swatches, and tile measurements |
| `study_index.json` | Readable version for people and language models, with the exact source payload omitted |
| `fit_*.png` | Aspect-fit previews at 1024, 512, 64, and 16 pixels |
| `grayscale.png`, `tones.png`, `contours.png` | Image-space inspection of values and edges |
| `annotation_overlay.png` | Visual check of your own region boxes and landmark positions |
| `SHA256SUMS` | Hashes of the generated files |

Before sharing a study, review the intended audience. The JSON archive embeds the full original file, including any embedded metadata. If a shareable copy requires metadata removal, sanitize and verify a separate source first, then build its own archive. Keep your original in private storage and record the transformation.

## Use the study with an LLM

Give it the source image, the smaller `study_index.json`, and only the comparison images relevant to the question. Ask it to describe the composition and named regions, cite source coordinates, and flag uncertain or occluded features. For a new 2D rendition, ask it to retain pose, crop, asymmetry, and visible overlaps. Compare the rendition against the source overlay. Use `raster_archive.json` and the restore command for exact file recovery.
