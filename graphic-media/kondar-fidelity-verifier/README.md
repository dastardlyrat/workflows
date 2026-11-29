# Kondar fidelity verifier

Compare a same-view candidate against ten features of the [original Kondar study](../kondar-forensic/README.md). Artwork by Philippe L. Stuart.

[Download the verifier ZIP](kondar-fidelity-verifier.zip) · [Open the full-size evidence sheet](kondar-fidelity-evidence.png) · [SHA-256 checksums](SHA256SUMS)

![Kondar feature map and difference overlays for the copy, shifted figure, lost shin crop, and erased ear loop](kondar-fidelity-evidence.png)

The exact-copy control passed all ten features. The verifier rejected a 64-pixel horizontal shift, loss of the shin's bottom-edge contact, and erasure of the ear loop. The ZIP includes the Python tool, feature profile, fixture reports, annotated overlays, and guidance for testing new candidates. The checks have been validated on these fixtures.

## Walk the evidence sheet

| Fixture | What it tests |
| --- | --- |
| Exact copy | The baseline must pass all ten checks before other results mean anything. |
| Shifted figure | The correct-looking figure can still fail source-frame alignment. |
| Lost shin crop | The bottom-frame contact is a measurable part of the composition. |
| Erased ear loop | A small, named detail can be lost without removing the figure. |

Start with the supplied fixtures, then use the [generic same-view guide](../same-view-fidelity-workflow/README.md) if you need a new profile. Do not score a different viewpoint with this source-specific profile. The [forensic study](../kondar-forensic/README.md) is the reference for the original and separately retained derived images.

[Graphic Media index](../README.md)
