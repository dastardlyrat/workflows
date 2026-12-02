# Contradiction and hard-wall register

These are **open review obligations**, not established code defects. Child 002 closed none.

| ID | Subject | Status | Required next evidence |
|---|---|---|---|
| C01 | Historical `sf-<TypedCamelName>` versus lowercase names | OPEN | Explicit alias/migration adjudication; preserve spellings |
| C02 | Recovery eligibility versus authorized admission | OPEN | Independent restore/promotion contract; `RECOVERED_NOT_ADMITTED` invariant |
| C03 | Ambiguous execution effect | OPEN | Durable `EFFECT_UNKNOWN` handling across replay, retries, recovery and promotion |
| C04 | Failure/error/exception/warning versus halt/drop/catch | OPEN | Distinct state types, enforcement and evidence |
| C05 | Evidence byte copy versus truth/attestation | OPEN | Source/master/derivative separation and independent validation |
| C06 | Demonstration versus execution | OPEN | Typed results, blocked original operation and test evidence |
| C07 | Object versus ticket/store/deployment identities | OPEN | Full `sf-ObjectID` layout, bounds, UUID size and independent attestation |
| C08 | Storage contracts and protection before acquisition | OPEN | Actual enforcement test for four separate access contracts |
| C09 | Inert `sf-text` and HTTPS presentation | OPEN | Proven passive UI binding; no click-to-execution conflation |
| C10 | `SAFE-IF-WHAT` and `sf-IfWhat` | OPEN | No alias until semantic reconciliation |
| C11 | Independent trust root and joint rollback | **HARD_WALL** | Independent monotonic authenticated provider, protected keys, CAS, anti-rollback and third-party assessment |
| C12 | Structural-null upper 4K units and object layout | OPEN | Original specification and explicit units |
| C13 | Incomplete source revision and authority inventory | OPEN | Obtain six remaining originals, reattest and reconcile seven referenced artifacts |

Additional multipipe gaps:

- `M01`: No native Windows AF_PIPE run or Windows named-pipe DACL/reparse validation.
- `M02`: AF_UNIX listener creation blocked by current test sandbox; needs approved Linux run.
- `M03`: No authenticated end-to-end application receipt, persistent dedup, replay resolution or independent provider.
- `M04`: UNC/SMB/NFS/WSL/SSH/SFTP/WinRM/mTLS not established as active routes.
- `M05`: Spool lane marker and hash check do not prove storage protection, atomic cross-host visibility or forensic completeness.
- `M06`: No SF-family validator, dispatcher, admission engine or public/production release path integrated.
- `M07`: No compositional adversarial SF-family end-to-end test; earlier 35/36 tests only verify the isolated multipipe candidate.
- `M08`: No verified live spool location or mapping of user-stated `<OPERATOR_SPOOL_ROOT>` to historical legacy spool source paths.

**Stop conditions:** missing authority, ambiguous route effect, incompatible schema, unresolved source identity, incomplete protected storage contract, failed safety invariant, unknown original behavior, provider trust loss or an inconsistency between locally passing stages. Return to the earliest necessary research/test stage, then rerun affected dependent checks. Do not erase original evidence or silently reopen terminal incidents.
