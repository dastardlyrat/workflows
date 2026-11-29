# Shadow: derive and verify a plan

The Shadow translates an explicit Scaffold declaration into a reviewable plan. It cannot add requirements, clear permission, or write into the Building. The [planning bootstrap](TOOLS/pipeline.py) implements normalization and plan verification only.

| Planning record | What you can check |
| --- | --- |
| `SHADOW_MODEL.json` | Input and compiler digests, declared project, derived phase and unit order, test assignments |
| `BUILDING_BLUEPRINT.json` | Proposed owner, destination and test obligations for each unit; the paths are not created |
| `EMISSION_QUEUE.json` | Every unit is blocked; none is marked emission-ready |

Open the [worked review](../examples/document-index/200_SHADOW/README.md) and compare those records with its expected order. The verify command recomputes the records and checks the inventory and bytes. It does not run the declared product tests or make an approval decision.

## Keep the evidence in the right place

- [Prototypes](PROTOTYPES/README.md) are disposable experiments, not product output.
- [Generated](GENERATED/README.md) is a reserved workspace for future Shadow proposals, not a live emitter.
- [Evidence](EVIDENCE/README.md) records what was observed, by which method and against which revision.
- The [constitution](AUTHORITY/CONSTITUTION.md), [packet contract](AUTHORITY/PACKET_AND_EMISSION.md) and inert templates describe future interfaces, not executable authority. Do not run historical or untrusted code during intake.

**Stop** if a decision is unresolved, references disagree, a path is out of scope, or verification drifts. Return missing intent to the [Scaffold](../100_SCAFFOLD/README.md), compiler defects to the Shadow, and keep the [Building](../300_BUILDING/README.md) untouched.

[Project home](../README.md) · [Validation](../900_VALIDATION/README.md)
