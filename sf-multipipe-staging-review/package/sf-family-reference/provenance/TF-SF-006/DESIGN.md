# TF-SF-006 — Provider admission and seven-mechanism hard-wall adapter

Private experimental proposal. Production LOCKED; public transfer HOLD. No original candidate changed. All 40 historical failed assertions remain open. The original SF-005 baseline was retained in private lineage; withheld from staging. This package does not implement a trusted provider, deploy an anchor, execute an alternative or perform actual durable containment.

## Mechanism registry (provisional semantics)

| Identifier | Proposed purpose | Prohibited interpretation |
|---|---|---|
| sf-drop | Reject an inadmissible subject and retain the audit disposition | Erase mandatory evidence or accept a result |
| sf-halt | Stop further transition on a mandatory boundary | Automatically restart or grant authority |
| sf-catch | Terminal containment of unknown or exhausted paths | Suppress the original defect |
| sf-fallthrough | Select an approved next alternative | Bypass admission or increase authority |
| sf-fallback | Select a predefined restricted substitute | General dispatch or unrestricted retry |
| sf-recovery | Check eligibility to restore exact committed bytes | Reset incident, budget, key epoch or terminal state |
| sf-copy | Copy bounded inert evidence and compute a digest | Duplicate authority or certify trust |

The operator supplied the additional five names. Their semantics, ordering and implementation remain proposals. In the model fallthrough and fallback have distinct route identities but identical one-attempt accounting. No real execution or proof of route admission is provided.

## Precedence and model boundary

An invalid state or event denies new activity. A terminal incident is absorbing; replay cannot authorize execution. The immutable state in this model is a historical fixture, not a durable authenticated receipt. Trust or durable-commit loss halts without claiming durable containment. Otherwise mandatory halt precedes drop, drop precedes unknown catch, unknown catch precedes checked alternative result, then eligible fallthrough followed by fallback. Exhaustion catches. Checked results are permitted only after a modeled route. Both route types consume the same two-attempt ceiling; each route can appear once. Defect status remains open throughout. A malformed state returns a conservative halt sentinel with exhausted budget; its used-route tuple is not evidence of real attempts.

Recovery and copy are orthogonal read-only checks. Recovery compares SHA-256 of the supplied bytes with the supplied commitment and checks two fixture grant/anchor flags. It does not verify a signed grant, deserialize a snapshot or write a state. Copy returns immutable bytes, digest and size, without destination write or new authority. Copy is not sanitization, secret scanning or redistribution permission. Only pre-approved inert evidence would be eligible in a real integration. Both have a proposed 256 KiB bound. All model flags are hypothetical, including `durable_commit`, `checked` and `trust_ok`. They must not be accepted as caller-controlled authorization in a real system.

## Provider admission

The offline review checklist distinguishes missing, claimed, fixture-pass and reviewed. A reviewed label is not authenticated evidence. All-reviewed permits only an offline review-ready indication; the actual hard-wall adapter always denies execution. No provider calls, provider keys, external endpoints or hardware access are included. Do not replace denial with a checklist test. Live admission requires a separately approved integration and independent evidence under the actual sf-Contract and PG-001.

See PROVIDER_CONTRACT.md for candidate acceptance obligations. Joint rollback of the simulated anchor and local state remains unmitigated. There is no simulated substitute for the independent root. No durable catch is asserted if persistence is unavailable.

## Reproduction

Python standard library, tested on 3.13.5. The original validation tool (withheld) was reported to verify 75 baseline entries, runs ordinary and optimized tests, and applies 14 isolated one-site mutations to disposable model copies. The routing grid covers 5 nonterminal fixture states x 256 event combinations; the review grid covers 1024 reviewed/missing subsets. These counts are finite coverage, not proofs of distributed behavior. See the historical VALIDATION.json; raw logs are withheld. The previous 38-test suite was not rerun; inherited files were hash-checked.
