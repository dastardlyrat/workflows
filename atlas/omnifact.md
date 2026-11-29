# Omnifact lifecycle

[Workflow atlas](README.md) · [Repository index](../README.md)

[Omnifact v0.8.0](../omnifact/README.md) is a research reference for constructing and preserving governed artifacts. A native payload can keep its original format while the envelope records identity, authority and evidence.

## Compose, inspect and commit

In the bundled example the profile locks source retention, allows a narrower payload limit, and the request narrows it; the recipe names the artifact type.

```mermaid
flowchart TD
  I["Profile, recipe and construction request"]
  P["Resolve composition and inspect the plan"]
  Q{"Unambiguous plan and explicit scoped grants?"}
  H["Hold: resolve conflict or missing authority"]
  S["Stage construction in a disposable workspace"]
  V{"Staged validation and revision checks pass?"}
  C["Commit the generation with its evidence"]
  R["Do not treat a failed candidate as committed"]
  I --> P --> Q
  Q -->|"no"| H
  Q -->|"yes"| S --> V
  V -->|"yes"| C
  V -->|"no"| R
```

A resolved plan is not a committed generation. Planning may create local bookkeeping. In the reference example explicit grants apply to the disposable construction; they do not authenticate a production identity. Validation is scoped. A successful commit does not authorize publication.

## Recovery is not automatic admission

The current reference demonstrates bounded recovery paths. Full maximum salvage and independent external attestation remain future work.

```mermaid
flowchart TD
  D["Damage, divergent state or pending transaction"]
  Q{"Is there a tested recovery route for this state?"}
  R["Apply the matching bounded recovery procedure"]
  V["Validate recovered state against available evidence"]
  H["Preserve partials and record unresolved loss"]
  F["Future research: separate reconstruction and transmigration"]
  A["Separate review, attestation and admission"]
  D --> Q
  Q -->|"within tested scope"| R --> V
  Q -->|"not established"| H
  V -->|"insufficient evidence"| H
  H -.->|"not a shipped capability"| F
  V -.->|"bounded evidence only"| A
  F -.->|"would require new verification"| A
```

The documented reference covers such routes as roll-forward, rollback, witness reconstruction and SQLite rebuild, within its tested scope. The future recovery program would compare a reconstructed or transmigrated candidate with surviving originals, keep inferred material distinguishable, and require separate acceptance. Process-only isolation does not support arbitrary untrusted execution.

