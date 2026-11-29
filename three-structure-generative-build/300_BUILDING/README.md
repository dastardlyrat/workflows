# Building: receive verified product outputs

**Reserved, not populated.** This layer would hold output produced by separately implemented and independently authorized Shadow emission. The current bootstrap writes only to a disposable planning directory and has no emission receiver. The README files here are scaffold markers, not product artifacts.

| Zone | Intended role |
| --- | --- |
| [Generated source](GENERATED_SOURCE/README.md) | Product code linked to its producing packet |
| [Generated configuration](GENERATED_CONFIG/README.md) | Declared target configuration without ambient grants |
| [Generated tests](GENERATED_TESTS/README.md) | Future target test artifacts, not test receipts |
| [Generated reports](GENERATED_REPORTS/README.md) | Derived outputs tied to the exact input and generator |
| [External bindings](EXTERNAL_BINDINGS/README.md) | Separately governed integration inputs, not an unrestricted write destination |
| [Release candidates](RELEASE_CANDIDATES/README.md) | Reviewed candidate inventories and evidence; not promoted releases |

## What a future handoff must show

1. Match every path and digest to the reviewed [packet and emission record](../200_SHADOW/AUTHORITY/PACKET_AND_EMISSION.md).
2. Verify the scoped authorization separately. A declared destination or matching digest is not evidence of permission.
3. Require independent target tests, reproducibility and rollback evidence before promotion. Keep the candidate and predecessor separate.
4. On drift or missing evidence, hold admission and return the defect upstream. Do not patch the generated zone directly.

See the [worked acceptance outline](../examples/document-index/300_BUILDING/README.md) for a harmless plan with three named destinations and no emitted files.

[Project home](../README.md) · [Shadow](../200_SHADOW/README.md) · [Validation](../900_VALIDATION/README.md)
