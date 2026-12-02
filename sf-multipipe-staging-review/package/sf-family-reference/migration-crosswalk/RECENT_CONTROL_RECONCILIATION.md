# Seven recent mechanisms — non-equivalence crosswalk

All relationships are proposed review links, not authorized aliases. Preserve literal identifiers. Source: historical excavation §§2–6, 9–12; TF-SF-006 DESIGN.md.

| Recent identifier | Related historical terms | Difference | Review obligation |
|---|---|---|---|
| sf-drop | sf-Fail; sf-Error; SAFE-DELETE; SAFE-PURGE | Rejecting input is not failure enforcement, deletion or purging. Evidence retention must not authorize copying restricted data. | Define discard scope; do not alias or infer erasure. |
| sf-halt | sf-Fail; sf-Exception | Stopping transitions and enforcing non-success differ; exceptional transfer need not be failure. | Define halt scope and external recovery authority; no auto-restart. |
| sf-catch | sf-Exception; sf-Error; sf-Fail | Catch must preserve observed condition, not turn an unknown into a warning. | Bind error evidence and non-success separately; no automatic retry. |
| sf-fallthrough | sf-Contract (historical proposed stack); sf-Fail | Alternate routing needs independently admitted authorization; failure alone cannot grant it. | Block EFFECT_UNKNOWN; distinguish route selection from execution. |
| sf-fallback | sf-Functionality; sf-Fail | A dummy competency output is not a real substitute operation or verified result. | Define substitute registry, request binding and no privilege expansion. |
| sf-recovery | sf-Recover; sf-Restore; sf-Reconstruct; sf-Recovery (historical proposed stack) | Eligibility check in TF-SF-006 is not governed recovery. Historical restore ends RECOVERED_NOT_ADMITTED. | Separate eligibility, isolated restore, validation, attestation, authorization and promotion; no alias. |
| sf-copy | sf-Snapshot; sf-Backup; sf-Log | Byte copy is not snapshot, backup, validated evidence, or authority. | Bound copy scope; enforce data access contract and retention before copying. |

No automatic migration of SAFE-* or lowercase sf-*; the only explicitly reported rename is sf-NewEditor -> sf-BaseEditor (lines 218–225). Retain both identities and verify original authorization before any registry migration.
