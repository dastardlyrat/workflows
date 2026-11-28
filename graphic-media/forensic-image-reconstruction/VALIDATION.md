# Verification record

The tool was exercised with a synthetic 129 × 65 RGBA PNG and a synthetic 3 × 2048 JPEG. The fixtures were generated for validation.

- The archive restored both source containers byte for byte.
- A restore from an isolated copy of the archive recovered the PNG without access to the other generated rasters.
- A fully transparent pixel retained its original decoded RGB and alpha values in the swatch record.
- The previews retained their expected dimensions and fit rectangle. The edge tile retained the final row and column.
- Every generated output matched the build’s SHA-256 manifest.
- The smaller study index omitted the embedded source payload.
- The tool rejected a mismatched source hash, a point beyond the source bounds, and a restore over an existing file.

These checks apply to the exercised input files. The tool requires a single-frame image that Pillow can decode.
