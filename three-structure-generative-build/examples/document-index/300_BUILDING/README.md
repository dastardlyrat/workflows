# Building: acceptance outline, not generated product

**Nothing is emitted to this structure.** The blueprint names the following *reserved destinations*, not files that exist in this checkout.

| Reserved output | Owner | Future reviewer checks |
| --- | --- | --- |
| `GENERATED_CONFIG/inventory.json` | Inventory | Stable, distinct synthetic IDs. Duplicate IDs denied. |
| `GENERATED_REPORTS/document-index.md` | Reporting | A stable ordering and explicit `NOT_SHOWN` for omitted fields. No invented metadata. |
| `GENERATED_TESTS/review-cases.json` | Reporting | Positive and negative review fixtures. A count mismatch holds acceptance. |

## If implementation is proposed later

1. Require a separately reviewed generator, destination binding, and authorization scoped to the exact input and intended outputs.
2. Check the emitted inventory against the plan and run independent positive and negative tests. The template expectations are not receipts.
3. Record reproduction and rollback evidence before considering promotion. If evidence is missing or differs from the plan, keep the candidate separate and return the issue to its owning layer. Do not patch around it in the Building.

This example supplies no emitter, credentials, promotion runner, or rollback procedure.

[Example home](../README.md) · [Shadow review](../200_SHADOW/README.md)
