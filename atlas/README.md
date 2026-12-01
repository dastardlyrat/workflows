# Workflows atlas

[Repository index](../README.md) · [Graphic Media](../graphic-media/README.md)

Choose the map by the question you need to answer. These workflows share a concern for source identity, bounded changes, and evidence, but are not a single product or installed pipeline. The maps explain the current public guides; they do not activate tools, add permissions, establish a license, or replace package-specific instructions.

| I need to… | Use this map | Know when to stop |
| --- | --- | --- |
| Collect a bounded batch or carry out a scoped inspection | [Acquisition and MAGE Core](acquisition.md) | New access, changed batch scope, or no approved route |
| Prove exact source bytes or understand callable state | [Callable registry](callables.md) | Hash, quotation, identity, or state witness fails |
| Preserve an image, annotate it, or test a redraw | [Graphic media](graphic-media.md) | Identity mismatch, unsupported view, failed control, or uncertain rights |
| Record task state, hand off a catalog, or recover a local workspace | [Local records and catalogs](records.md) | Unreviewed source-pin change, interrupted write, or failed verification |
| Compose and recover a governed artifact | [Omnifact lifecycle](omnifact.md) | Ambiguous input, missing grant, failed validation, or unproven recovery |
| Describe software before building it | [Software Stack Language example](governed-builds.md#worked-example-local-library-checkout) | A document check is mistaken for a working implementation or proof of equivalence |
| Choose a route for a proposed build, artifact, semantic candidate, or action claim | [Governed builds and action review](governed-builds.md) | Blocked generation, missing artifact grant, or a claim that needs live execution or independent authority |
| Verify a download or rebuild split parts | [Delivery and integrity](delivery.md) | Missing part, checksum mismatch, or sharing outside the approved scope |

## Which kind of check do you need?

```mermaid
flowchart TD
  Q{"What must the handoff establish?"}
  B["Identity: compare exact bytes"]
  P["Fidelity: measure agreed properties"]
  H["Continuity: inspect states and receipts"]
  A["Permission: consult separate authority"]
  Q -->|"same file"| B
  Q -->|"same relevant features"| P
  Q -->|"what changed and why"| H
  Q -->|"may I use or share it"| A
```

A byte match answers *which bytes*. A fidelity score answers *which measured properties survived*. A history answers *what was recorded*. None of those establishes permission, authorship, or truth. When evidence is missing, record that state rather than substituting a different check.

### Reading convention

A rectangle is a record or operation; a diamond is a question. A dotted arrow identifies a conditional retry, review, or future path. Labels carry meaning without color. Every diagram has a prose equivalent. The operative instructions, validation coverage, source rights, and version limits remain in the linked guides. Archived package files and their original diagrams or prose remain unchanged.
