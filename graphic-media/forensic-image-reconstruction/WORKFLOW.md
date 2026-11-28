# Study and reconstruction procedure

1. Choose one canonical image. Record its title or neutral label, supplied attribution, and permission or scope notes. Prefer a stable local copy from an authorized source. Review original metadata and visible identifiers before sharing any archive.
2. Study the source at native size. Describe framing, crop, negative space, pose, and silhouette. Record landmark points, local color samples, and the regions you can see. An overlap observation should identify which form interrupts the other.
3. Record references and their evidence classes. Give each its own stable label. Preserve the original as the basis for source measurements. If a generated angle shows a new surface, describe it as an interpretation of an occluded area. Keep reference images in a separate folder if you include them in your study deliverable.
4. Run the build command and check the boxes and points in `annotation_overlay.png`. Compare the contours with the original to identify strokes, texture, and edge artifacts. Record ambiguities in the annotation file and rebuild into a fresh folder.
5. Restore to a separate file using the archive alone. Compare the restored file with the canonical source byte for byte or compare their SHA-256 hashes. From inside the generated study directory, run `sha256sum -c SHA256SUMS` on systems with that command. In PowerShell, use `Get-FileHash restored.png -Algorithm SHA256` and compare with `source_bytes.sha256` in the JSON.

## Add annotations

The blank template can be used directly. The example below shows the entry shapes. The coordinates describe a hypothetical image at least 32 × 32 pixels.

```json
{
  "title": "Example study",
  "source_label": "Canonical drawing",
  "attribution": "Credit supplied by the source owner",
  "source_use_notes": "Private study copy",
  "composition": "The main form approaches the upper edge. Its lower contour exits the frame.",
  "regions": [
    {
      "id": "upper-form",
      "bbox_xyxy": [4, 3, 28, 27],
      "observation": "The dark outline interrupts a lighter neighboring plane.",
      "uncertainty": "The continuation behind the visible overlap is occluded."
    }
  ],
  "landmarks": [
    { "id": "corner", "xy": [15, 10], "observation": "Visible corner of the outline." }
  ],
  "swatches": [
    { "id": "light-plane", "xy": [20, 16] }
  ],
  "references": [
    {
      "id": "view-b",
      "evidence_class": "ai_generated",
      "label": "Alternate angle concept",
      "observation": "The rear contour is a generated proposal."
    }
  ],
  "unknowns": ["Reverse side", "Physical scale", "Continuation beyond the crop"]
}
```

Origin is the top-left pixel. X grows to the right and Y grows down. Point coordinates refer to visible source pixels. `bbox_xyxy` is `[x0, y0, x1, y1]` with exclusive maxima. Boxes can overlap and mark areas for inspection. Use distinct IDs for regions, landmarks, swatches, and references. Reference evidence classes are `additional_source`, `ai_generated`, and `interpretive`. The builder records reference annotations. Include separately supplied reference files yourself when permitted.

## Read the measurements

The archive records the original container bytes and the SHA-256 of decoded, row-major RGBA8. Exact recovery uses the former. Palette swatches sample the decoded RGBA8 grid. Previews and 64-pixel tile measurements composite alpha over white and use display codes. Source orientation stays in stored pixel order, so viewers that apply EXIF orientation can display a different rotation. The procedure preserves native color profiles in the archived file and does not apply an ICC transform to its derived layers.

The 8-tone image groups grayscale codes into eight ranges. The contour image is a filter response that can include texture, compression artifacts, and noise. Region boxes and landmark positions come from the study author. Depth, hidden anatomy, real-world dimensions, and material identity require independent evidence. The workflow records observations and produces 2D rasters.
