# Kondar — Forensic 2D raster study

**Original artwork by Philippe L. Stuart, identified by the user as Kondar and attributed to the artist’s Facebook posting.** The separately supplied duplicate PNG has identical decoded RGBA pixels in a different PNG container. The included AI studies are derived references, preserved as supplied. The source PNG governs the image-plane observations and measurements.

![Kondar source with numbered landmarks and color-coded region guides](views/source_landmarks.png)

## Start here

[Download and reassemble the original study ZIP](../../downloads/kondar-forensic/README.md)

| Goal | Open |
| --- | --- |
| Inspect the original as supplied | [Exact source PNG](source/00_kondar_original.png) |
| Restore the image from JSON alone | [Self-contained raster archive](kondar_raster_archive.json) and [rebuild script](rebuild_2d.py) |
| Read or feed the observations to an LLM | [Readable study JSON](kondar_study.json) |
| Compare progression and angle studies | [Reference contact sheet](views/reference_contact_sheet.jpg) and the 15 individually indexed images in `references/` |
| Inspect framing, contours and masks | [512 px fit](rasters/0512_square_rgb.png), [native contour guide](rasters/native_contours.png), [tonal map](rasters/native_8_tones.png), and the remaining layers in `rasters/` |
| Inspect the previous measurements | [Composition](legacy/composition.json), [proportions](legacy/proportions.json), and [color theory](legacy/color_theory.json) |
| Verify package files | [SHA-256 checksums](SHA256SUMS) |

## What the original shows

### Face and head

The source places a pale rounded scalp almost against the top edge. A black goggle housing follows the forehead, with one large round blue-cyan optic visible near `(858, 66)` and a second blue sliver toward the upper right. The near eye sits separately below the lens at approximately `(858, 186)`. Its gaze and the sharply projecting nose turn toward image-right. Angular ink marks break up the temple and cheek, and a thin gold loop accents the exposed ear. The brow accents transition from rusty orange to red. A tight mouth reveals a narrow row of pale teeth above a sharply edged red chin form with a yellow-orange rim. These features are the face’s most useful registration points. The medium of the brow and chin accents, the meaning of the angular face marks, and the rear head contour remain open. [Head crop](views/crop_head.png)

### Torso and arms

Two tall pointed collars rise above a broad black shoulder silhouette. Blunt nubs break the sleeve outlines, especially along the shoulder arcs and outer forearms. The sleeves’ interiors contain very little separable detail. Narrow black bands cross the cream-pink upper chest, while two wider bands descend to warm circular fittings. The image-right ring is about five pixels higher in the drawing. The pale torso is divided by thin irregular branching lines, with more cream on image-left and more lilac and pink toward the center and image-right. A dense set of black straps wraps and forks across the waist and hips. The ivory waist crest has layered peaks, curved lateral forms, dark openings and an elongated split tip. Its silhouette reads as skull-like. The drawing leaves the sleeve material, the cause of the torso lines, and the crest’s construction unresolved. [Torso crop](views/crop_torso.png)

The image-left fist projects out of the sleeve in pink, with exposed sections of fingers wrapping across and under a dark handle. Jagged dark forms radiate near that grip. A narrow diagonal element continues down-right and crosses the large upper leg plate in the foreground. On the opposite side, the black cuff conceals the hand and interrupts a long shaft. The shaft descends to a broad hook silhouette with a white cutout and a thin light edge. [Image-left grip](views/crop_left_grip.png) · [Image-right cuff](views/crop_right_cuff.png) · [Right-side prop](views/crop_right_prop.png)

### Legs and crop

The leg on image-left reads as the nearer leg. Its dark thigh plate is broader, its knee has a large round boss, and stacked shin plates continue beyond the bottom edge. Four rounded red-edged projections are visible on this thigh. Two shorter projections peek out beyond the image-right thigh. The image-right leg has a higher apparent knee and ends in a narrow, outward-pointing armored boot with split tips. The black armor is modeled by strong gray highlight bands and muted olive-bronze facets. The exact foot position on the cropped leg and the true depth, thickness and interior of the armor remain unknown. [Leg crop](views/crop_legs.png)

### Palette and framing

Large black masses against the white field carry the silhouette. A cream-to-lilac range marks the face, torso and hand. Cool gray and muted bronze describe changes of plane in the armor. Cyan-blue in the raised optics and the red-orange brow and chin form the strongest local color accents. Duller reds repeat at thigh level, and warm gold rings sit between the cool chest and dark straps. The source background is flat white apart from small marks. It has no horizon or shadow plane, so the two visible prop silhouettes and the negative space around the sleeves and legs matter for registration.

These samples are literal 8-bit source RGB codes. The JSON records their coordinates and alpha.

| Sample | XY | RGB |
| --- | --- | --- |
| White field | 1410, 350 | `#ffffff` |
| Scalp cream | 702, 115 | `#f0e5d1` |
| Chest lilac | 782, 573 | `#ead0ed` |
| Black sleeve | 473, 390 | `#000000` |
| Optic cyan | 849, 67 | `#0addeb` |
| Chin warm rim | 811, 330 | `#fdb801` |
| Chin red | 871, 334 | `#c20000` |
| Crest ivory | 799, 974 | `#f3f1f2` |
| Steel highlight | 611, 1230 | `#a8a8a8` |
| Bronze panel | 727, 1414 | `#796b48` |

## What the AI references contribute

![Contact sheet showing the exact original, its duplicate, and all 15 supplied AI references](views/reference_contact_sheet.jpg)

| References | What they explore | Where the original stays authoritative |
| --- | --- | --- |
| AI01–AI06 · Full figure and progression | A sequence from graphic shading toward naturalistic skin, textiles and metallic reflections. | Use the original for the frame, crop, spacing, silhouette and colors. The three-panel progression compares treatments of a similar pose. |
| AI07–AI09 · Head | Shaved stubble, weathered skin, lens housing, a strap that wraps around the head, and a nearer profile. | The initial image-plane face holds the ear, gaze, red accents, and the relationship between goggle and eye. Profile depth and unseen contours are generated proposals. |
| AI10–AI12 · Torso and arms | A possible black bolero-like garment, leather-like straps, sleeve loops, overlapping fasteners, and projected depth at side angles. | The drawing provides the visible collar points, strap crossing, ring positions, outline nubs, pale branching lines and cuff occlusion. |
| AI13–AI15 · Legs | Curved plates, mounting hardware and canister-like readings of the tabs. | Keep the number of visible tabs, apparent knee heights, crop and boot silhouette from the original. The hardware construction is a generated interpretation. |

The source angle is the only observed view. The angle sheets can guide a new 2D interpretation. They are uncalibrated and do not establish physical proportions or a consistent unseen side.

## Rebuild the source from JSON

Unzip the bundle. With Python 3 installed, open a terminal in the extracted folder and run:

```sh
python3 rebuild_2d.py kondar_raster_archive.json kondar_restored.png
```

The script reads the Base64 PNG bytes from the JSON, validates their length, SHA-256 and PNG header, and writes the original container byte for byte. It requires only the standard library. The separate original PNG is convenient for comparing results. Running `sha256sum -c SHA256SUMS` checks every packaged file listed in the manifest.

The archive also contains compressed byte arrays for the 512×512 RGB, 64×64 grayscale and 16×16 grayscale rasters under `embedded_derived_rasters`. Decode Base64, then zlib, and read row-major interleaved unsigned bytes. The placement rectangle records the fit and white side padding. To write one directly, run `python3 rebuild_2d.py kondar_raster_archive.json kondar_512.png --layer square_512_rgb`. The archive’s PNG payload preserves all 3,145,728 source pixels, including the white field, faint marks, alpha channel and cut edge.

## Working with the raster layers

- Coordinates are zero-based, with the origin at top-left. X increases right and Y increases down. Rectangle maxima are exclusive. The 24 landmarks, 39 region windows and nine distances or offsets describe the image plane and are approximate. Region windows can overlap.
- The native label bits represent overlapping region guides. Each pixel can combine head `1`, torso `2`, arms `4`, legs `8`, and props `16`. Use bitwise AND to read membership. Each guide intersects a broad hand-drawn polygon with a nonwhite pixel threshold. Check the source when tracing a fine edge or resolving overlap.
- The 768 native 64×64 tiles store channel statistics, exact-white counts, relative luminance and intersecting region boxes. The luminance calculation assumes sRGB for the untagged input. The 8-bit PNG does not contain HDR or physical luminance measurements.
- The grayscale, contour and eight-tone maps are derived views. The contour map responds to texture and speckles as well as outlines. The tonal map describes grayscale code ranges. Both are most useful beside the full-color original.

## Use with an LLM or image generator

1. Upload the exact source PNG and `kondar_study.json`. The lighter JSON gives the model the observations and coordinates without the large embedded PNG payload.
2. For a faithful 2D restaging, give the original highest priority and attach one relevant AI reference if you want its surface treatment. Ask for the same crop, pose, screen direction and proportions. Compare the result against the source using the landmark view at equal scale.
3. For a close study, provide the corresponding source crop, the named regions in the JSON, and one AI detail study. Request a description of visible features, a list of occluded areas and a labeled 2D rendering proposal where needed.
4. For a new 2D angle, give the source and a relevant AI turnaround. Ask the model to identify which landmarks are carried through the new angle and label the appearance of previously hidden surfaces as inferred. Keep the generated angle distinct from the archival source.

Example prompt

> Study Kondar using the original image and the region coordinates in the JSON. Keep the original silhouette, head turn, asymmetric expression, black shoulder shapes, strap and ring placement, ivory crest, and cropped near shin. Use the AI reference for surface treatment only. Describe the visible head, torso, hands and armor by their source positions. Mark any ambiguous material or hidden feature as unresolved. Keep the result in 2D.
