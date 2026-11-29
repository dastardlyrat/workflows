# Graphic media

[Workflow atlas](README.md) · [Repository index](../README.md)

The maps distinguish observation, exact restoration and feature fidelity. The [Graphic Media index](../graphic-media/README.md) remains the download and example directory.

## Build a study and restore the source

The [forensic image reconstruction guide](../graphic-media/forensic-image-reconstruction/README.md) separates the self-contained raster archive from the smaller reading index.

```mermaid
flowchart TD
  S["Canonical image and approved attribution"]
  A["Mark crop, regions, overlaps and landmarks"]
  B["Build archive and separate reading index"]
  V["Inspect annotations and derived rasters"]
  R["Restore container bytes into a new file"]
  Q{"Restored bytes match the canonical source?"}
  P["Record an exact restoration result"]
  H["Keep the source and preserve the mismatch"]
  S --> A --> B
  B --> V
  B --> R --> Q
  V -.->|"annotate again in a fresh run"| A
  Q -->|"yes"| P
  Q -->|"no"| H
```

Start with the authorized canonical source. Use overlays to check what was annotated; use the original container bytes, not the decoded pixel digest, to establish exact restoration. Preview rasters are derived. A full archive carries the source payload and may retain its metadata; review that separately before sharing.

## Keep the studies and evidence classes separate

Compare the [Kondar study](../graphic-media/kondar-forensic/README.md) and the [African grey study](../graphic-media/african-grey-study/README.md) without conflating their sources.

```mermaid
flowchart TD
  Q{"What is the basis of this observation?"}
  K["Kondar: measure against the supplied original view"]
  P["African grey: track each photographic cutout separately"]
  G["Generated references or portrait: interpretation"]
  R["Record evidence class and source identity"]
  U["Leave occluded or off-frame details unresolved"]
  Q --> K --> R
  Q --> P --> R
  Q --> G --> R
  R -->|"not visible in the source"| U
```

The Kondar study preserves the original drawing, annotations and separately indexed AI references. The African grey kit restores each isolated cutout and includes a separate generated portrait. Neither generated view adds source observations. Follow the studies' attribution and, for African grey, its personal-use notice; downloadable does not mean redistributable.

## Same-view fidelity: challenge the measurement

Choose the [configurable workflow](../graphic-media/same-view-fidelity-workflow/README.md) for your own profile or the [Kondar verifier](../graphic-media/kondar-fidelity-verifier/README.md) for the ten-feature case study.

```mermaid
flowchart TD
  S["Pin source, pixel frame and measured features"]
  C["Run exact-copy and deliberate-difference controls"]
  Q{"Do controls behave as expected?"}
  N["Do not score a new candidate; review the profile"]
  V["Measure the same-view candidate"]
  D{"Which named features differ?"}
  R["Report scores, overlays and remaining unknowns"]
  S --> C --> Q
  Q -->|"no"| N
  N -.->|"new profile revision"| S
  Q -->|"yes"| V --> D --> R
```

The supplied examples accept the exact copy and reject a shifted subject, a lost crop contact and an erased detail. Interpret a new result only against its declared anchors and thresholds. Alignment is not a substitute for preserving framing. No same-view result establishes that a generated alternate angle, hidden surface, or whole object is correct.

