# Generalized lessons

Source-derived principles, generalized rather than copied as domain rules:

| Failure class | Reusable guard |
|---|---|
| Renaming without redesign | Derive authority decomposition from accepted requirements |
| Presentation used as identity | Stable identifiers independent of display order |
| Context leakage | Separate typed contexts and ownership |
| Premature consumers | Explicit readiness and generation barriers |
| Stale derived data | Complete dependency signatures and invalidation |
| Serialized data used as authority | Typed runtime model; validated interchange |
| Implicit side effects | Explicit commands and scope, preflight, journal and rollback where applicable |
| Silent fallback | Deny or quarantine unresolved requirements |
| Cross-authority patches | One primary owner; explicit dependencies |
| Static success mistaken for runtime acceptance | Separate structural, semantic and target evidence |
| Stale nested manifests | Exact inventory and recursive integrity where nested packages exist |
| Legacy coupling | Evidence-only historical artifacts; no implicit implementation reuse |

These are design prompts, not mandatory product features. Record applicability, evidence and disposition in each project. Historical names, counts, hashes, rules and source payloads have been omitted.
