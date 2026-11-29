# Acquisition and scoped inspection

[Workflow atlas](README.md) · [Repository index](../README.md)

Use these maps when the first problem is access or evidence handling, rather than transforming a known input.

## Data acquisition: plan, capture, validate

The [data acquisition guide](../data-acquisition/README.md) supplies seven blank templates. The [workflow](../data-acquisition/WORKFLOW.md) describes a manual approval boundary, not an enforced access control.

```mermaid
flowchart TD
  A["Define outcome, source scope and handling rules"]
  D["Read-only discovery and small sample"]
  Q{"Is the exact batch approved?"}
  W["Record uncertainty; do not acquire"]
  C["Capture within scope; record locator, time and hash"]
  R["Keep raw bytes; derive separately"]
  V{"Do counts, locators and checks agree?"}
  P["Deliver the scoped batch and receipt"]
  H["Keep partials and document the gap"]
  A --> D --> Q
  Q -->|"no"| W
  Q -->|"yes"| C --> R --> V
  V -->|"yes"| P
  V -->|"no"| H
  H -.->|"resume only inside approved bounds"| C
```

Decide scope and handling before capture. Give each raw capture a stable identity and keep transformed output separate. A soft wall has a permitted retry or resume path; a hard wall stops dependent work. Keep completed evidence and say what remains unverified. Source-reported dates, capture time and content creation date are distinct.

## MAGE Core: inspection is not attachment

Start with the [MAGE Core inspection subset](../magecore-1.7/README.md). It declares 0.1.7-prealpha. The schema and blank configuration are shipped for review.

```mermaid
flowchart TD
  S["Inspect the contract and blank attachment"]
  Q{"Is there a separately approved local scope?"}
  I["Stay in inspection; no project is attached"]
  C["Identify approved core, project, input and output"]
  M["Evaluate a proposed mining stage"]
  H["Hold changes outside the stage boundary"]
  S --> Q
  Q -->|"no or unconfigured"| I
  Q -.->|"future approved use only"| C
  C --> M
  M -->|"scope or destination changes"| H
```

The retained reports describe static checks only. No helper execution, installation, inventory or runtime attachment is evidenced by that review. An actual attachment or mining stage could produce path-bearing local logs; do not treat them as covered by the public snapshot's privacy review.

