# Research journal and ledger update — DATE_WITHHELD

## Disposition

We constructed and locally tested a **new isolated candidate**, leaving the uploaded legacy spool and legacy peer messaging source archives unchanged. Legacy communication evidence is historic. No cross-machine delivery or controller admission is asserted.

## Entries

| ID | Type | Observation, rationale and counteraction |
|---|---|---|
| E-001 | Evidence | Uploaded legacy spool snapshot has manual `.payload.json`/`.ready.json` lanes, board receipts and a bounded manual processing contract. New schema **not equivalent**. |
| E-002 | Evidence | Uploaded legacy peer messaging has separate peer envelopes, rooms and ACK semantics. Do not conflate with legacy spool receipts. |
| D-001 | Decision (candidate) | Factory-based replaceable transport holons with no implicit authority. |
| D-002 | Decision (candidate) | Local/mounted file spool, AF_UNIX, AF_PIPE, AF_INET loopback, stdio are first adapter family. Remote tools are a guarded backlog. |
| D-003 | Decision (candidate) | Delivery, trust, epistemic and execution permissions remain orthogonal. |
| D-004 | Decision (candidate) | Explicit route; ambiguous send failure never automatically retries or switches pipes. |
| U-001 | Unknown | No verified mapping from `<OPERATOR_SPOOL_ROOT>` to historic `<HISTORICAL_SPOOL_ROOT>` or Linux mount. |
| U-002 | Unknown | Native Windows AF_PIPE viability, DACL and reparse behavior; socket tests pending. |
| U-003 | Unknown | AF_UNIX host runtime support (sandbox denied EPERM); retry in approved OS. |
| U-004 | Unknown | Legacy legacy spool bridge mapping, identity/ACK/reconciliation rules and operator ownership. |
| U-005 | Unknown | Semantic interpretation of radix-9 blocks; do not invent. |
| L-001 | Lesson | Versioned lane marker prevents accidental prototype/legacy spool mixing. |
| L-002 | Lesson | Local TCP byte handshake works in the test host; this says nothing about remote encrypted transport. |
| AL-001 | Anti-lesson | “All tests passed” is invalid if an OS-specific route was skipped; report 35 passed, 1 skipped. |
| NL-001 | Null-lesson | Lack of AF_UNIX observation is not a failure proof, and not support for it either. |
| P-001 | Pattern | Exclusive payload first, marker last preserves explicit readiness for manual intake. |
| AP-001 | Anti-pattern | Silent retry/failover can create duplicated downstream effects after an unknown send outcome. |
| ER-001 | Error caught | A test initially altered plaintext in a base64 envelope, so it did not actually tamper the encoded payload. Test corrected to change bytes and check digest. |
| ER-002 | Environment failure | Linux AF_UNIX socket creation was denied by execution host (`EPERM`), so test is skipped rather than misreported as pass. |
| AE-001 | Anti-error | A byte-perfect packet is not technically corrupted, yet can be epistemically false or contextually irrelevant. |
| NE-001 | Null-error | No live remote transport action occurred, so there is no send failure or send-success outcome to classify. |
| CB-001 | Composition hazard | Each pipe can validate bytes but entire route can still cause wrong interpretation or unauthorized controller mutation. Add end-to-end counter-test. |
| MB-001 | Motion-bias inventory | Urge to “continue” can bias toward promoting a prototype. Maintain explicit gates and unknowns. |
| MM-001 | Meta-monitor question | Do test counts conceal skips, test fixture limitations, or missing cross-OS observations? Audit summary against raw test log. |

## Research method tracker

First-pass review: done on source snapshots. Probe 1: done for protocol boundaries. Theory: candidate holonic multi-pipe. Probe 2: threat/mismatch and anti-information inventory. Refinement: implementation and local tests. Test 1 assessment: 35 pass/1 environment skip. Probe 3: partial—captured foreign lane risk, ambiguity after send, socket host restriction. Retest: local suite passed after changes. Test-informed cross-OS probe: **pending**. Dry-run first chunk: **not performed across machines**. Full operation: **not authorized**.

## Monitor discipline

Every research stage records `assumption`, `observation`, `counterevidence`, `environment`, `known_missing`, `bias`, `meta_monitor_audit`, `rollback_stage`, and `status`. Do not silently write settled values when state is unknown, accepted by convention or merely not refuted. All logs should be attributable and append-only, and the log monitor itself must be monitored.
