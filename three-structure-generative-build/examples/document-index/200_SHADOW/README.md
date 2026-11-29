# Shadow: derive a plan and review the gaps

| Bootstrap output | Read it for | Check |
| --- | --- | --- |
| `SHADOW_MODEL.json` | Input/compiler identity, phase and unit ordering, and test mappings | Inventory precedes reporting. The report precedes review even though they share a phase. |
| `BUILDING_BLUEPRINT.json` | Declared output destinations, owners, and test obligations | Each unit names a distinct destination; none is a generated artifact. |
| `EMISSION_QUEUE.json` | Whether anything can advance from planning | All three units must be `BLOCKED`, with `emission_allowed: false`. |

Compare against the [expected planning summary](EXPECTED.json). The six test rows state future acceptance obligations; a successful compile does not run them. A separate verifier pass recompiles and checks the exact output inventory and bytes against the input and compiler in use.

**Negative exercise:** Copy the Scaffold JSON to a new file and change `D-Local` from `ACCEPTED` to `QUARANTINED`. Compile that copy to a fresh destination. The bootstrap should refuse it without creating the output directory. Do not fix a refusal by marking an unresolved decision accepted.

[Scaffold](../100_SCAFFOLD/README.md) · [Building acceptance outline](../300_BUILDING/README.md)
