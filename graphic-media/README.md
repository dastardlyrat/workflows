# Graphic media workflows

Preserve an image, map visible details in pixel coordinates, and verify that the original file can be recovered from JSON. Start with the reusable workflow for your own artwork or other authorized material. Use the Kondar study to see what a completed archive looks like.

| Start here | What you’ll find | Download |
| --- | --- | --- |
| [Forensic Image Reconstruction](forensic-image-reconstruction/README.md) | A blank annotation template and a Python tool to build a 2D raster study and restore the original image. | [Workflow ZIP](../downloads/forensic-image-reconstruction.zip) |
| [Kondar forensic study](kondar-forensic/README.md) | A completed study of the artwork by Philippe L. Stuart, with 39 annotated regions, 24 landmarks, and 15 AI reference images. | [Original study ZIP parts and reassembly](../downloads/kondar-forensic/README.md) |
| [African grey study](african-grey-study/README.md) | Five photographic cutouts, measured 2D features, and a separate AI-generated portrait. | [ZIP parts and reassembly](african-grey-study/README.md#download-the-study) |
| [Kondar fidelity verifier](kondar-fidelity-verifier/README.md) | Ten same-view geometry checks with an exact-copy control and three deliberate failures. | [Verifier ZIP](kondar-fidelity-verifier/kondar-fidelity-verifier.zip) · [Evidence sheet](kondar-fidelity-verifier/kondar-fidelity-evidence.png) |
| [Same-view fidelity workflow](same-view-fidelity-workflow/README.md) | A configurable comparison tool with source pinning, geometry probes, and a synthetic validation example. | [Workflow ZIP](same-view-fidelity-workflow/same-view-fidelity-workflow.zip) · [Example evidence](same-view-fidelity-workflow/evidence-sheet.png) |

For the broader process that connects source registration, visual examination, preservation, and controlled reconstruction, see the [Visual Analysis Workflow research preview](https://github.com/dastardlyrat/visual-analysis-workflow). The examples above remain independent starting points.

## Decide what you need to verify

- **Exact restoration:** pin an authorized original and compare the restored file's encoded bytes.
- **Evidence classes:** keep the original, photographic views, measured derivatives, and generated interpretations distinguishable.
- **Same-view fidelity:** choose named features and a fixed pixel frame. Check the positive and negative controls before scoring a new candidate.

The [illustrated Graphic Media chapter](../atlas/graphic-media.md) shows the separate routes, which checks belong to each, and when to stop.

## Which output should travel?

Send the **study index** when the reader only needs observations. Keep or transfer the **raster archive** when the job actually requires exact-byte recovery and the recipient may receive the embedded original. For a proposed redraw, send the **measurements and overlays** with the named controls. Never use a visual pass as proof that bytes match, or a hash match as proof that an interpretation is faithful.

## Make a study

1. Choose one canonical image. Record its attribution and the scope of your use. Note the crop, silhouette, visible overlaps, and features the view conceals.
2. Fill in the [blank study template](forensic-image-reconstruction/templates/study.json) with region boxes, landmarks, and color sample points. Record reference views and label AI-generated surfaces as interpretations.
3. Build the raster archive and inspect the overlay, grayscale, tonal, and contour layers against the source. Restore the original from the JSON and compare its SHA-256 with the source file’s hash.

The workflow produces 2D image data. The full raster archive embeds the original file and any metadata it carries. Use the smaller study index for reading and annotation, and review the source before sharing the full archive.

[Back to Workflows](../README.md)
