# Proposed provider acceptance obligations

All obligations are OPEN for a real provider. Offline labels are not authorization; the production gate remains locked.

| Requirement | Evidence needed before independent review |
|---|---|
| Independent monotonic state | Protected persistent state outside local rollback domain; demonstrate stale/clone/joint host restore rejection |
| Authenticated transport | Deployment-bound authenticated channel, freshness, replay rejection and peer identity tests |
| Protected key custody | Nonexportable or independently controlled keys, role separation and audited lifecycle |
| Trusted incident issuance | Stable incident identifiers; duplicate origins cannot renew budget; revocation and issuance audit |
| Atomic compare-and-swap | Linearizable conditional commit, concurrent writers and ambiguous response tests |
| Durable exact snapshot backup | Committed bytes recoverable by digest and lineage; restoration cannot rewind counters or reopen terminal state |
| Emergency revocation | Revoke without compromised service key; deny stale credentials and late results |
| Rollback and power-loss tests | Crash and restart fault injection at every reservation and terminal commit boundary; prove only permitted recovery |
| Deployment identity binding | Reviewed provider version, configuration, environment and trust-root identity tied to evidence |
| Independent assessment | Review by an authorized party independent of provider self-claims; retain signed evidence and limitations |

## Proposed protocol obligations (no implementation)

Read authenticated fresh head; verify identity, sequence, epoch and committed digest. Before execution reserve the admitted ceiling with CAS. Bind every execution to the committed reservation. For ambiguous CAS outcomes, stop and reconcile authoritative state; never repeat execution automatically. Commit a terminal receipt only after fresh subject-bound checks. Back up exact committed bytes under independently protected retention. A split-commit failure denies execution until exact authorized recovery. If the root or authoritative state is unavailable, deny without claiming durable catch. Terminal states are never reopened. Copy may preserve an approved evidence artifact but never create a runnable identity.

Admission must additionally bind authorization to the actual provider and request, not boolean flags. Actual wall-clock, CPU, memory, cancellation and side-effect isolation are separate engineering obligations. Independent trust must be established externally; no local substitute is admitted.
