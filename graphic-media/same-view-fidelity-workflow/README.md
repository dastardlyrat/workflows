# Same-view fidelity workflow

Check whether a redraw preserves the framing, silhouette, and selected details of a canonical image. The verifier keeps comparisons in the source pixel frame and records geometry measurements and difference overlays.

[Download the workflow ZIP](same-view-fidelity-workflow.zip) · [Open the example evidence](evidence-sheet.png) · [SHA-256 checksums](SHA256SUMS)

![Synthetic example showing the exact-copy control and three deliberate changes](evidence-sheet.png)

## Try the included example

Extract the ZIP, then run these commands from the extracted directory with Python 3.10 or later.

```sh
python -m pip install -r requirements.txt
python verify.py validate --source example/fixtures/source.png --profile example/fixtures/profile.json --fixtures example/fixtures/fixtures.json --output example-run
```

The example accepts an exact copy and rejects a shifted figure, lost frame crop, and erased detail. The ZIP includes the verifier, a profile and fixture manifest, overlays, and setup instructions for registering your own source. The silhouette detector is designed for a dominant connected subject on a near-white or transparent field.

[Graphic Media index](../README.md) · [Kondar case study](../kondar-fidelity-verifier/README.md)
