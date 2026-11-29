# Three-Structure Generative Build

**Give the plan, the machinery that derives it, and the product three separate places to live.** The Scaffold says what may be built. The Shadow derives and checks a plan. The Building would receive only separately authorized, verified outputs. A decision in one layer does not silently grant authority to the next.

> [!IMPORTANT]
> **Planning bootstrap only.** This checkout can normalize a project declaration, derive order, and report blocked work. It does not generate, run, promote, or roll back product code.

[Worked document-index example](examples/document-index/README.md) · [Master build guide](000_MASTER_BUILD_GUIDE.md) · [Pinned v1.0 snapshot](https://github.com/dastardlyrat/workflows/tree/611e2321746a8ba65bd66e8f3a3693a9a0567949/three-structure-generative-build)

## Work through the three structures

| Layer | What belongs there | What to inspect first |
| --- | --- | --- |
| [Scaffold](100_SCAFFOLD/README.md) | Infrastructure constraints, decisions, owners, contracts, dependencies, and declared tests | Which requirements are accepted, which are quarantined, and who owns each output |
| [Shadow](200_SHADOW/README.md) | Normalized input, derived ordering, planned destinations, and review evidence | What the compiler really produced, and what remains blocked |
| [Building](300_BUILDING/README.md) | Reserved destinations for a future, independently accepted product | What would have to exist before a candidate could be accepted; nothing is emitted now |
| [Validation](900_VALIDATION/README.md) | Evidence about the bootstrap and requirements for later target validation | Which claims were checked and which remain unsupported |

```mermaid
flowchart TD
  accTitle: The current planning boundary and the future product boundary
  accDescr: The Scaffold declares the project. Shadow emits three planning records and keeps the queue blocked. A future Building would require separate authorization, implementation and evidence.
  S["Scaffold: declare decisions and contracts"]
  N["Shadow: normalize and derive the plan"]
  R["Model, blueprint, blocked queue"]
  H["Stop here in the current bootstrap"]
  B["Future Building: verified product outputs"]
  S --> N --> R --> H
  H -.->|"Separate implementation, evidence and authorization"| B
```

## Try the populated example

Use Python 3.10+ (standard library only). From this project directory, pick a fresh output directory outside all three controlled structures:

```sh
python -B 200_SHADOW/TOOLS/pipeline.py compile --scaffold examples/document-index/100_SCAFFOLD/PROJECT.json --out work/document-index-plan
python -B 200_SHADOW/TOOLS/pipeline.py verify --scaffold examples/document-index/100_SCAFFOLD/PROJECT.json --out work/document-index-plan
python -B -m unittest discover -s 200_SHADOW/TESTS -v
```

Expect three planning records, three blocked units, and no Building files. The [example review](examples/document-index/200_SHADOW/README.md) explains how to read each record and try a refusal on a copy. For your own project, copy the [empty Scaffold](100_SCAFFOLD/PROJECT.json) and populate it explicitly; don't overwrite the example or the baseline. For a sealed payload, keep disposable work outside that payload.

## Where to send a correction

A missing requirement returns to the **Scaffold**. A wrong derived order returns to the **Shadow** compiler. A mismatched future output blocks **Building** acceptance and returns upstream; it does not justify a direct patch to a generated zone. See [authority and correction routing](010_AUTHORITY_AND_FLOW.md), [naming and packaging](020_NAMING_AND_PACKAGING.md), and [validation and promotion](030_VALIDATION_AND_PROMOTION.md).

## Versions and verification

This is a **documentation refresh of the v1.0 bootstrap**, not a new emitter or release. The [checkout manifest](PACKAGE_MANIFEST.sha256) describes the refreshed project files, including the worked example. The [pinned v1.0 snapshot and original manifest](https://github.com/dastardlyrat/workflows/tree/611e2321746a8ba65bd66e8f3a3693a9a0567949/three-structure-generative-build) remain available unchanged. From the project directory, `sha256sum --check PACKAGE_MANIFEST.sha256` checks the listed bytes; also compare the file inventory when verifying a sealed package. A hash is not signer identity or permission.
