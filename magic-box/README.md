# Magic Box — bounded JSON semantic processing

**v0.8.0 · public research candidate · offline only. Do not deploy for live or billable execution.**

Magic Box separates semantic candidate generation from deterministic validation, execution control and external authority. A caller selects a registered, versioned operation rather than supplying arbitrary provider instructions. A schema-valid result is not proof of truth or permission.

**[Download the MIT-licensed ZIP](../downloads/magicbox-v0.8.0-public-mit.zip)** · [SHA-256 checksums](../downloads/SHA256SUMS) · [Magic Box license](LICENSE)

## Architecture

```mermaid
flowchart TD
 A[JSON request] --> B[Validation and pinned operation registry]
 B --> C[Mock or scripted provider]
 C --> D[Schema, identity and evidence checks]
 D --> E[Candidate JSON and provenance]
 B -.-> J[Optional governed journal]
 J -.-> W[Explicit witness adapter]
 E -.-> R[External admission: not implemented]
```

| Operation | Offline mock behavior |
| --- | --- |
| extract.atoms@0.1.0 | Literal observations |
| classify.fragments@0.1.0 | Unknown classifications |
| derive.relationships@0.1.0 | No inferred relationships |

The public inference contract remains v0.1. Model identity equality is not authentication; evidence membership is not entailment.

## Try the offline package

Extract the ZIP to a fresh directory. From its root, run in a clean Python environment:

```sh
python -m pip install 'jsonschema>=4.23,<5'
python -m magicbox < fixtures/request.json
python -m unittest discover -s tests -v
python -m magicbox.evaluate
python -m simulation.run
python -m simulation.matrix
```

Only jsonschema is needed for these offline exercises. No credentials or SDK are needed. On Windows use binary stdin redirection via cmd; Windows execution is unverified. The mock does not perform inference. The supported live CLI and real SDK construction paths are disabled.

## Governance

The journal formats are distinct, with no automatic migration. Format 1 records dispatch claims; format 2 adds scoped confirmation and simulated credit reservations; format 3 adds a local witness; format 4 uses an explicitly bound witness adapter. None establishes production authorization or actual spend control. A committed claim cannot be replayed automatically within the same intact journal. Joint rollback of journal and local witness remains undetected.

Offline batch commands plan, export, and reconcile Responses-format requests without submission. Batch exports contain source material; imported results remain unverified. Use synthetic fixtures.

## External authority

Read [Boundary overview](BOUNDARY.md). The three external adapter ports are deliberately unbound to production authority. Trusted host code only; no sandbox, automatic discovery, or implicit repair.

## Evidence and limits

[Verification and staging record](STAGING.md). The source release recorded 124 passing methods across nine separate module runs, 34 scripted simulation scenarios and 128 fault-matrix transactions. An interrupted combined run is not counted as a pass. Public-copy smoke test and 13 boundary tests passed. These are local reference tests, not independent attestation, live inference, model accuracy, billing or physical durability evidence.

The [MIT License](LICENSE) covers the Magic Box software and accompanying Magic Box documentation only. The license does not apply to the rest of Workflows or to third-party dependencies. The licensed ZIP was checked for byte integrity; no fresh runtime tests or live calls were made.
