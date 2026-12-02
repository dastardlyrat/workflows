# Workflows

**Public discovery:** [Research directory](https://dastardlyrat.github.io/research.html) · [Machine index](https://dastardlyrat.github.io/machine.html) · [Component map](https://dastardlyrat.github.io/repositories/workflows/index.json). Reference-only navigation; no execution or production authority.

**Keep the original. Make changes on a copy. Leave evidence someone else can check.**

This repository brings together practical tools, worked studies, and research references for handling digital artifacts. A source archive can prove that bytes survived. A visual comparison can show which details survived. A task log can explain what changed and why. None of those, by itself, gives someone permission to act.

[![Guides and templates](https://img.shields.io/badge/resources-guides%20and%20templates-2563eb)](#choose-a-starting-point)
[![Download checksums: SHA-256](https://img.shields.io/badge/downloads-SHA--256-475569)](#downloads-and-integrity)
[![Image fidelity: Kondar fixture checks](https://img.shields.io/badge/image%20fidelity-Kondar%20fixtures-0f766e)](graphic-media/kondar-fidelity-verifier/README.md)

[Project guides](#choose-a-starting-point) · [Project reading guides](project-guides/README.md) · [Illustrated atlas](atlas/README.md) · [Downloads and integrity](#downloads-and-integrity)

## Choose a starting point

| Your job | Go here | What you leave with |
| --- | --- | --- |
| Collect material and keep track of its source | [Capture and preserve](#capture-and-preserve) | A bounded capture, an exact source record, or a separately tested callable example |
| Keep a project or file collection inspectable | [Local records and catalogs](#local-records-and-catalogs) | Task history, searchable metadata, or a verified catalog snapshot |
| Review how a build, artifact, or action acquires evidence | [Governed construction and action review](#governed-construction-and-action-review) | A blocked build plan, a reference artifact generation, or a paper-only action review |
| Restore an image or evaluate a redraw | [Graphic media](#graphic-media) | A recoverable raster archive, annotated study, or same-view comparison |

These are **independent routes**, not an installed pipeline. Start with the guide for the result you actually need. For governed work, [compare the checks for a build plan, artifact generation, semantic candidate, and paper action review](atlas/governed-builds.md). A passing check is not permission to execute, deploy, or promote an artifact.

## Try it in the lab

Use copies, fictional records, or material you're authorized to handle. These are small experiments, not promises that the tools can settle every claim.

- **Put a good-looking plan on trial.** Compare the [Three-Structure bootstrap](three-structure-generative-build/README.md) with the [Agentic Control paper exercise](agentic-control/HOWTO.md). What would you put in the blocked queue? What evidence would you ask for next? Nothing in the exercise authorizes execution.
- **Make a field notebook someone else can check.** Capture two versions of a document you control with the [Data Acquisition templates](data-acquisition/README.md). Keep both originals and make a separate annotated copy. Can a second reader tell what you observed, changed, and left out?
- **Build a digital mystery.** Split a fictional clue into parts and borrow the [delivery atlas's verification rules](atlas/delivery.md). Give players a trusted reference digest up front. The puzzle is to recover the intended bytes, not to prove who wrote them.
- **Play spot the drift.** Use the [Kondar overlays](graphic-media/kondar-fidelity-verifier/README.md) to find a detail that moved, vanished, or lost contact with the frame. Then use the [synthetic same-view example](graphic-media/same-view-fidelity-workflow/README.md) as a starting point for your own authorized image.

<details>
<summary>Mini mystery: the clue matches its checksum. Is it authentic?</summary>

Not from that alone. A match to a separately trusted digest tells you that you recovered the expected bytes. If the clue and the digest came from the same untrusted handoff, they could have been replaced together. Neither kind of check tells you who wrote the clue or whether its story is true.

</details>

## Capture and preserve

### [Data acquisition](data-acquisition/README.md)

**Templates and procedure.** Use this when a batch needs a handoff that says what was collected, from where, what changed, and what was missed. Seven blank records cover job scope, source, batch plan, raw capture, transformation, exceptions, and validation. Start with the job setup and batch plan. The templates do not connect to sources or grant access.

### [MAGE Core](magecore-1.7/README.md)

**Sanitized inspection subset · 0.1.7-prealpha.** Review how project attachment, staged mining, and portability are specified under the OSG-3 contract. Start with the core definition, attachment schema, and blank template. No project or mining source is configured. The retained helpers may write local records if run; reading the package does not activate them.

### Callable registry: [exact extraction](callable-registry/extraction/README.md) and [local integration](callable-registry/integration/README.md)

**Two guides using the same registered source, with different checks.** The Python extraction route reconstructs all **1,138 lines** and verifies the bytes without executing JavaScript. The Node integration example uses the unchanged ES module to create, clone, and rebuild a callable. Follow the execution counts to see which local state changes. That example does not prove arbitrary descriptors safe or all forms of shared state preserved.

## Local records and catalogs

### [Todo Workspace Local](todo-workspace/README.md)

**Local task records · 1.0.0-local.1.** Keep source pins, task states, checklist synchronization, and master exports together. A checkbox is not implementation proof or permission. Start with the empty shipped workspace in a fresh directory. The optional mailbox and network component is not included. [Try the checkbox drift lab](project-guides/todo-workspace.md).

### [Generic LLM Workspace Bootstrap](generic-llm-workspace/README.md)

**Local continuity and recovery · 0.5.0.** Keep intent, task state, work evidence, and error records separate, then restore a verified snapshot into a new location. Unlike Todo Workspace, this covers the wider workspace record set. The package includes local Python utilities, not an LLM runtime. Archive integrity checked; bundled runtime tests not rerun.

### [Knowledge Core Alpha](knowledge-core/README.md)

**Local file catalog · 0.3.0a1.** Record where a file was encountered separately from which bytes it contained. Start with a metadata-only scan of the bundled sample, then decide explicitly whether you need content hashing or extraction. It can export, verify, and restore a catalog snapshot. It does not infer relationships or synthesize knowledge.

## Governed construction and action review

### [Software Stack Language](software-stack-language/README.md)

**Human-readable software specification example.** Describe system intent, component coordination, constraints, workflows, and equivalence without requiring source-code fragments. Start with the specification and the completed library-checkout example. Structural completeness does not establish implemented behavior, exact-code reconstruction, or behavioral equivalence.

### [Three-Structure Generative Build](three-structure-generative-build/README.md)

**Domain-neutral planning bootstrap · v1.0.** The **Scaffold** declares what may be built, the **Shadow** derives the plan and specifies how it would be checked, and the **Building** is where independently accepted outputs would go. The supplied bootstrap produces a normalized model, blueprint, and blocked queue. It does not emit product code or promote anything. Start with the [master build guide](three-structure-generative-build/000_MASTER_BUILD_GUIDE.md). Then try the [populated document-index example](three-structure-generative-build/examples/document-index/README.md).

### [Omnifact Reference](omnifact/README.md)

**Artifact lifecycle research prototype · v0.8.0.** A payload keeps its native format while an envelope records its identity, construction, validation, provenance, and recovery evidence. Start with the distinction between a resolved plan, a staged candidate, and a committed generation. Recovery demonstrations are bounded. A recorded commit is not permission to publish. See the [lifecycle map](atlas/omnifact.md).

### [Magic Box](magic-box/README.md)

**Offline JSON semantic processing · 0.8.0 research candidate.** Submit a registered JSON request to the offline mock and inspect the candidate result and its evidence. Live execution and production authorization are not established.

### [Agentic Control](agentic-control/README.md)

**v0.19 · frozen research · public documentation only.** The question is how to evaluate a proposed agent action without mistaking the proposal, a passing check, or a mock-effect record for authority. Use the [paper walkthrough](agentic-control/HOWTO.md).

> [!CAUTION]
> **Agentic Control: research only. Do not deploy.** Two high-severity release blockers remain open. The public Workflows entry includes no runtime, archive, or executable tests.

### [SF-family / multi-pipe staging review](sf-multipipe-staging-review/README.md)

**Sanitized review snapshot · v0.1.0.** Inspect a non-normative SF-family documentary reconstruction, a candidate crosswalk, and an isolated Python multi-pipe prototype. The snapshot preserves unresolved walls and pre-publication state labels; hosting it here does not grant canon, invocation authority, runtime admission, or production readiness.

## Graphic media

### [Forensic Image Reconstruction](graphic-media/forensic-image-reconstruction/README.md)

**Reusable 2D raster workflow.** Build a study from one authorized image: preserve the original container, record observations in source-pixel coordinates, and produce separate contours, tones, swatches, and previews. Start with the blank study template. The JSON archive can restore the original file byte for byte; that does not make the derived views or annotations part of the original.

### [Kondar forensic study](graphic-media/kondar-forensic/README.md)

**Worked study · original artwork by Philippe L. Stuart.** The study documents 39 regions and 24 landmarks. Its source PNG governs measurements; the separately retained AI reference images do not. Start with the landmark view and the raster archive. Use the [split-package guide](downloads/kondar-forensic/README.md) for the original study download.

### [Kondar fidelity verifier](graphic-media/kondar-fidelity-verifier/README.md) and [Same-view fidelity workflow](graphic-media/same-view-fidelity-workflow/README.md)

**Test the redraw, not just the file.** Kondar's exact-copy control passed ten named checks; the verifier rejected the supplied horizontal shift, loss of the shin's bottom-edge contact, and erased ear loop. The reusable workflow ships a separate synthetic fixture and lets you define a source-specific comparison profile. Both checks are bounded: they do not judge arbitrary new angles or overall artistic quality.

<a href="graphic-media/kondar-fidelity-verifier/README.md"><img src="graphic-media/kondar-fidelity-verifier/kondar-fidelity-evidence.png" alt="Kondar feature map and difference overlays for the copy and three deliberate changes" width="720"></a>

### [African grey study](graphic-media/african-grey-study/README.md)

**Five photographic views and a separate AI interpretation.** Explore the transparent cutouts, masks, landmarks, sampled colors, and source-view overlays. Each JSON archive restores its corresponding isolated cutout byte for byte. The AI portrait is not photographic evidence. [Personal use only; all rights reserved.](graphic-media/african-grey-study/README.md#usage-notice)

<a href="graphic-media/african-grey-study/README.md#photographic-views"><img src="graphic-media/african-grey-study/images/five-view-overview.png" alt="Five isolated photographic views of an African grey parrot" width="520"></a>
<a href="graphic-media/african-grey-study/README.md#ai-generated-portrait"><img src="graphic-media/african-grey-study/images/ai-generated-portrait.png" alt="Separate AI-generated interpretation of an African grey parrot on a branch" width="180"></a>

[Graphic Media index](graphic-media/README.md) · [Graphic Media atlas](atlas/graphic-media.md)

## Explore the workflow atlas

```mermaid
flowchart TD
  accTitle: Match the check to the claim
  accDescr: Compare bytes for identity, use a same-view control for fidelity, inspect state records for continuity, and check authorization separately. If evidence is missing, keep the claim open.
  Q{"What are you claiming?"}
  B["Same bytes<br/>Compare the stated hashes"]
  F["Same features<br/>Use a same-view control"]
  C["Known history<br/>Inspect states and records"]
  A["Permitted use<br/>Check authority separately"]
  H["Missing evidence?<br/>Keep the claim open"]
  Q --> B
  Q --> F
  Q --> C
  Q --> A
  B -.-> H
  F -.-> H
  C -.-> H
  A -.-> H
```

When a check falls short, preserve the source and note what is missing. Do not substitute a checksum for a fidelity check, or a passing validation for permission.

- **Preserve and inspect:** [Acquisition and MAGE Core](atlas/acquisition.md) · [Callable registry](atlas/callables.md) · [Graphic media](atlas/graphic-media.md)
- **Record and review:** [Local records and catalogs](atlas/records.md) · [Omnifact lifecycle](atlas/omnifact.md) · [Governed builds and action review](atlas/governed-builds.md)
- **Deliver and verify:** [Delivery and integrity](atlas/delivery.md)

## Downloads and integrity

| Package | Download or start |
| --- | --- |
| Data acquisition | [ZIP](downloads/generic-data-acquisition-workflow-2026-11-28.zip) |
| Callable source extraction | [ZIP](downloads/repeatable-callable-extraction-workflow-sanitized.zip) |
| Callable registry integration | [ZIP](downloads/callable-registry-integration-workflow-sanitized.zip) |
| MAGE Core | [Browse the retained subset](magecore-1.7/README.md) |
| Forensic Image Reconstruction | [ZIP](downloads/forensic-image-reconstruction.zip) |
| Kondar forensic study | [Sixteen parts and reassembly](downloads/kondar-forensic/README.md) |
| Kondar fidelity verifier | [ZIP and project checksums](graphic-media/kondar-fidelity-verifier/README.md) |
| Same-view fidelity workflow | [ZIP and project checksums](graphic-media/same-view-fidelity-workflow/README.md) |
| African grey study | [Six parts and reassembly](graphic-media/african-grey-study/README.md#download-the-study) |
| Generic LLM Workspace Bootstrap 0.5.0 | [ZIP](downloads/generic_llm_workspace_bootstrap_v0_5_0_hardened.zip) |
| Magic Box v0.8.0 (MIT) | [ZIP](downloads/magicbox-v0.8.0-public-mit.zip) |
| Todo Workspace Local | [ZIP](downloads/todo-workspace-1.0.0-local.1.zip) |
| Knowledge Core Alpha | [ZIP](downloads/knowledge-core-alpha-0.3.0a1-public-anonymous.zip) |
| Three-Structure Generative Build | [Bootstrap guide](three-structure-generative-build/README.md) and [package manifest](three-structure-generative-build/PACKAGE_MANIFEST.sha256); no separate ZIP in this repository |
| Omnifact Reference | [ZIP](downloads/omnifact_ref_v0_8_0_PUBLIC_ANONYMOUS.zip) |
| Agentic Control | [Read only; no package](agentic-control/README.md) |
| SF-family / multi-pipe staging review 0.1.0 | [Browse the preserved snapshot](sf-multipipe-staging-review/README.md) or [download the original ZIP](downloads/SF_MULTIPIPE_STAGING_REVIEW_v0_1_0.zip) |

From the repository root, verify the files listed in [downloads/SHA256SUMS](downloads/SHA256SUMS):

```sh
sha256sum --check downloads/SHA256SUMS
```

Or on Windows, compare an individual file's digest against its matching entry:

```powershell
Get-FileHash ./downloads/omnifact_ref_v0_8_0_PUBLIC_ANONYMOUS.zip -Algorithm SHA256
```

Use the relevant project's checksums for files outside the root list and follow the matching split-archive guide. The per-folder `MANIFEST.sha256` files and the Three-Structure build's `PACKAGE_MANIFEST.sha256` cover their respective listed package contents, not every file on this page. Checkout guides can differ from the copies inside preserved ZIPs. A matching digest confirms byte identity against the stated reference, not authorship, completeness, safety, or usage rights.

**Public access is not a license.** Check each project's terms. An archive labeled `public-anonymous` does not anonymize the hosting account or commit history.
