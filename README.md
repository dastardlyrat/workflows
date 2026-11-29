# Workflows

Start here when you need to collect data without losing its provenance, preserve source text exactly, or evaluate a reference implementation against its recorded checks. Pick the workflow that fits your task.

**Public repository.** The guides and downloads in this repository are publicly accessible. Where a ZIP is labeled `public-anonymous`, that describes the package contents; it does not anonymize the GitHub account or commit history.

[![Guides and templates](https://img.shields.io/badge/resources-guides%20and%20templates-2563eb)](#choose-a-starting-point)
[![Download checksums: SHA-256](https://img.shields.io/badge/downloads-SHA--256-475569)](#downloads-and-integrity)
[![Image fidelity: Kondar fixture checks](https://img.shields.io/badge/image%20fidelity-Kondar%20fixtures-0f766e)](graphic-media/kondar-fidelity-verifier/README.md)

## From source to a checkable result

```mermaid
flowchart TD
  A["1. Set the scope and preserve the input"]
  B["2. Work on a copy or create a separate artifact"]
  C["3. Check the result against the original or a stated baseline"]
  A --> B --> C
```

Use this as a reading map, not a single runnable pipeline. Start with [data acquisition](data-acquisition/README.md) for scope and intake, [source extraction](callable-registry/extraction/README.md) for exact text, or [image reconstruction](graphic-media/forensic-image-reconstruction/README.md) for exact original bytes and separate visual derivatives. Match the check to the claim: a matching download hash confirms the archive bytes, while the [Kondar fidelity verifier](graphic-media/kondar-fidelity-verifier/README.md) checks whether selected visual features survive a same-view reconstruction. Its results are limited to the documented features and fixtures.

## Choose a starting point

| If you need to… | Start here | What to expect |
| --- | --- | --- |
| Maintain local task records and explicit state history | [Todo Workspace Local](todo-workspace/README.md) | An empty Python workflow with source pins, checklist alignment, reports, and master export. No network transport is bundled. |
| Collect and hand off a bounded set of data | [Data acquisition](data-acquisition/README.md) | Seven blank templates for scope, raw captures, transformations, exceptions, and validation. No connector or dataset is bundled. |
| Preserve and verify exact source text | [Callable source extraction](callable-registry/extraction/README.md) | All 1,138 lines of the registered source, with an independent byte-for-byte reconstruction check. The JavaScript is not executed. |
| Try callable creation, cloning, and reconstruction | [Callable registry integration](callable-registry/integration/README.md) | An unchanged ES module and a small Node example that demonstrates independent state. |
| Inspect MAGE Core’s project attachment and mining contracts | [MAGE Core](magecore-1.7/README.md) | A sanitized prealpha subset with an unconfigured template and static validation. |
| Build and restore a local catalog | [Knowledge Core Alpha 0.3.0a1](knowledge-core/README.md) | A Python CLI with opt-in content reads and verified snapshot restore. |
| Evaluate artifact construction and governance | [Omnifact Reference v0.8.0](omnifact/README.md) | A Python reference for provenance, validation, authority, and profile/recipe composition. |
| Archive and reconstruct an image from JSON | [Forensic image reconstruction](graphic-media/forensic-image-reconstruction/README.md) | Original-byte recovery, point and region annotations, and derived 2D rasters. |

The two callable guides use the same registered source. Read **extraction** for evidence that the source bytes were preserved. Read **integration** to see what the local example does with those bytes. Their validation results answer different questions.

## African grey study

<a href="graphic-media/african-grey-study/README.md#photographic-views"><img src="graphic-media/african-grey-study/images/five-view-overview.png" alt="Five isolated photographic views of an African grey parrot" width="520"></a>
<a href="graphic-media/african-grey-study/README.md#ai-generated-portrait"><img src="graphic-media/african-grey-study/images/ai-generated-portrait.png" alt="AI-generated portrait of an African grey parrot perched on a branch" width="180"></a>

[Study and download instructions](graphic-media/african-grey-study/README.md) · [All rights reserved. Personal use only.](graphic-media/african-grey-study/README.md#usage-notice)

## Downloads and integrity

| Package | Download |
| --- | --- |
| Todo Workspace Local 1.0.0-local.1 | [ZIP](downloads/todo-workspace-1.0.0-local.1.zip) |
| Data acquisition | [ZIP](downloads/generic-data-acquisition-workflow-2026-11-28.zip) |
| Callable source extraction | [ZIP](downloads/repeatable-callable-extraction-workflow-sanitized.zip) |
| Callable registry integration | [ZIP](downloads/callable-registry-integration-workflow-sanitized.zip) |
| MAGE Core | [Browse the retained subset](magecore-1.7/) |
| Knowledge Core Alpha 0.3.0a1 | [ZIP](downloads/knowledge-core-alpha-0.3.0a1-public-anonymous.zip) |
| Omnifact Reference v0.8.0 | [ZIP](downloads/omnifact_ref_v0_8_0_PUBLIC_ANONYMOUS.zip) |
| Forensic image reconstruction | [ZIP](downloads/forensic-image-reconstruction.zip) |
| Kondar forensic 2D raster study | [ZIP parts and reassembly](downloads/kondar-forensic/README.md) |

From a checkout at the repository root, verify the downloads against [SHA256SUMS](downloads/SHA256SUMS):

```sh
sha256sum --check downloads/SHA256SUMS
```

Or in PowerShell, hash an individual archive and compare its result with the corresponding entry:

```powershell
Get-FileHash ./downloads/omnifact_ref_v0_8_0_PUBLIC_ANONYMOUS.zip -Algorithm SHA256
```

The [download checksums](downloads/SHA256SUMS) cover the original ZIP bytes. The per-folder `MANIFEST.sha256` files cover the corresponding repository checkout. A revised guide here does not change the copy inside a ZIP. A hash match confirms byte identity against the stated reference; it does not establish authorship, completeness, or permission to use source material.
