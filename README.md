# Workflows

A collection of independent research workflows, developer tools, reference implementations and templates for reproducible development, governed code generation, artifact provenance, data acquisition, knowledge management and digital preservation. Start with the workflow that fits your task and inspect its evidence and limitations.

**Scope and authority.** These projects are at different stages of maturity. A passing check is not permission to execute, deploy or promote an artifact. The Three-Structure Generative Build is a planning bootstrap with production emission blocked; Agentic Control is paper-review research only. See [governed builds and action review](atlas/governed-builds.md) for the distinction between a validated plan, artifact evidence and an action claim.

**Public repository.** The guides and downloads in this repository are publicly accessible. Where a ZIP is labeled `public-anonymous`, that describes the package contents; it does not anonymize the GitHub account or commit history.

[![Guides and templates](https://img.shields.io/badge/resources-guides%20and%20templates-2563eb)](#choose-a-starting-point)
[![Download checksums: SHA-256](https://img.shields.io/badge/downloads-SHA--256-475569)](#downloads-and-integrity)
[![Image fidelity: Kondar fixture checks](https://img.shields.io/badge/image%20fidelity-Kondar%20fixtures-0f766e)](graphic-media/kondar-fidelity-verifier/README.md)

## Explore the workflow atlas

The [illustrated atlas](atlas/README.md) covers the whole repository. Pick a chapter by the decision you need to make:

| Route | What the diagrams make explicit |
| --- | --- |
| [Acquisition and MAGE Core](atlas/acquisition.md) | Scope approval, raw capture, in-scope retries, and the boundary between inspection and operation |
| [Callable registry](atlas/callables.md) | Exact source reconstruction versus local behavior and state independence |
| [Graphic media](atlas/graphic-media.md) | Exact restoration, evidence classes, and same-view controls |
| [Local records and catalogs](atlas/records.md) | Task checkpoints, optional content retention, and verified snapshot handoff |
| [Omnifact lifecycle](atlas/omnifact.md) | Plan versus commit, authority checks, recovery, and later admission |
| [Governed builds and action review](atlas/governed-builds.md) | Choose between a build plan, an artifact lifecycle, and a paper-only action review |
| [Delivery and integrity](atlas/delivery.md) | Checkout checks, single ZIPs, and split-archive assembly |

## From source to a checkable result

```mermaid
flowchart TD
  S["Scope the job and preserve the source"]
  Q{"What needs to survive the handoff?"}
  B["Exact bytes: preserve or reconstruct"]
  D["Visual features: create a separate derivative"]
  T["Task state: keep local records and history"]
  E["Read the evidence next to the result"]
  X["Keep the source; document what did not verify"]
  S --> Q
  Q -->|"source or package"| B
  Q -->|"same-view image"| D
  Q -->|"ongoing work"| T
  B -->|"compare bytes or SHA-256"| E
  D -->|"check named features"| E
  T -->|"inspect history and export"| E
  E -->|"missing evidence or mismatch"| X
  X -.->|"rescope or retry on a copy"| S
```

Start with [data acquisition](data-acquisition/README.md) if scope or provenance is still missing. Then choose the check that fits the claim:

| If your handoff needs… | Use | What the check can tell you |
| --- | --- | --- |
| Exact source or download bytes | [Callable extraction](callable-registry/extraction/README.md) or [download checksums](#downloads-and-integrity) | Whether the reconstruction or archive matches its stated byte reference |
| Recognizable features in a reconstructed view | [Forensic image reconstruction](graphic-media/forensic-image-reconstruction/README.md) and the [Kondar verifier](graphic-media/kondar-fidelity-verifier/README.md) | Whether selected visual features survive a same-view reconstruction, within the documented checks |
| A handoff of ongoing local work | [Todo Workspace Local](todo-workspace/README.md) | What the recorded task history and master export contain |
| A governed build proposal or action claim | [Governed builds and action review](atlas/governed-builds.md) | Which planning, artifact or paper-review evidence supports the claim; not authorization to execute |

These are independent routes, not one bundled pipeline. A hash match does not establish visual fidelity, and a feature match does not establish byte identity. If the relevant check fails or evidence is missing, keep the source intact and record the gap before trying again on a copy.

## Choose a starting point

| If you need to… | Start here | What to expect |
| --- | --- | --- |
| Maintain local task records and explicit state history | [Todo Workspace Local](todo-workspace/README.md) | An empty Python workflow with source pins, checklist alignment, reports, and master export. No network transport is bundled. |
| Collect and hand off a bounded set of data | [Data acquisition](data-acquisition/README.md) | Seven blank templates for scope, raw captures, transformations, exceptions, and validation. No connector or dataset is bundled. |
| Preserve and verify exact source text | [Callable source extraction](callable-registry/extraction/README.md) | All 1,138 lines of the registered source, with an independent byte-for-byte reconstruction check. The JavaScript is not executed. |
| Try callable creation, cloning, and reconstruction | [Callable registry integration](callable-registry/integration/README.md) | An unchanged ES module and a small Node example that demonstrates independent state. |
| Inspect MAGE Core’s project attachment and mining contracts | [MAGE Core](magecore-1.7/README.md) | A sanitized prealpha subset with an unconfigured template and static validation. |
| Build and restore a local catalog | [Knowledge Core Alpha 0.3.0a1](knowledge-core/README.md) | A Python CLI with opt-in content reads and verified snapshot restore. |
| Study how a proposed agent action is evaluated without carrying it out | [Agentic Control v0.19](agentic-control/README.md) | Research notes only. Two high-severity release blockers remain open. Do not deploy. |
| Evaluate artifact construction and governance | [Omnifact Reference v0.8.0](omnifact/README.md) | A Python reference for provenance, validation, authority, and profile/recipe composition. |
| Plan governed generative development | [Three-Structure Generative Build v1.0](three-structure-generative-build/README.md) | Domain-neutral Scaffold → Shadow → Building reference bootstrap. Production code emission and promotion are blocked; not a production execution system. |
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
| Three-Structure Generative Build v1.0 | [Browse the source and package manifest](three-structure-generative-build/) (no separate ZIP in this repository) |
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

The [download checksums](downloads/SHA256SUMS) cover the original ZIP bytes. The per-folder `MANIFEST.sha256` files and the Three-Structure build's `PACKAGE_MANIFEST.sha256` cover their respective package contents. A revised guide here does not change the copy inside a ZIP. A hash match confirms byte identity against the stated reference; it does not establish authorship, completeness, or permission to use source material.
