# Reconciliation ledger

These are review obligations, not proven implementation defects.

| ID | Topic | Status | Observation | Required review |
|---|---|---|---|---|
| C01 | NAMING | OPEN | Historical sf-<TypedCamelName> vs recent lowercase literals, and historical exceptions sf-text and sf-https-server. | No automatic renaming or aliasing; unknown/malformed runtime ID fails closed. |
| C02 | RECOVERY | OPEN | TF-SF-006 checks recovery eligibility only; historical recovered object is RECOVERED_NOT_ADMITTED. Earlier SF-005 committed-state restoration is not live admission. | Require separate admission; never let locked instance authorize replacement. |
| C03 | UNKNOWN_EFFECT | OPEN | TF-SF-006 unknown Boolean is not an explicit EFFECT_UNKNOWN classification across retry/replay/recovery/promotion. | Introduce explicit unknown-effect obligation before future integration; no blind retry. |
| C04 | AUTHORITY | OPEN | Historical draft separates error, failure, warning, exception; recent halt/drop/catch terminal phases do not implement those distinctions. | Retain separate failure and authority decisions; no downgrade into warning. |
| C05 | EVIDENCE | OPEN | Digest and log existence are not truth, attestation or authorization; TF-SF-006 copy is bounded byte preservation only. | Evidence lifecycle, access, redaction and independent validation remain separate. |
| C06 | DEMONSTRATION | OPEN | sf-Functionality competency requests block real operation; alternate computation is not automatically a permitted demonstration. | Separate demonstration and execution output types; no promotion of dummy output. |
| C07 | IDENTITY | OPEN | Store-bound ticket identity is not sf-ObjectID location-independent object identity. | Separate object, store, incident, subject and deployment identity; UUID mismatch invokes sf-Fail in recovered profile. |
| C08 | STORAGE | OPEN | SQLite and byte-copy reference designs cannot satisfy NO_STORAGE_IO by assumption. | Select one explicit storage contract; protection must precede target acquisition. |
| C09 | PRESENTATION | OPEN | No verified binding to inert sf-text or mouse-only HTTPS; interpretation is not execution. | Do not route UI events directly into execution. |
| C10 | MIGRATION | OPEN | SAFE-IF-WHAT vs sf-IfWhat is unresolved; other SAFE distinctions preserved. | AMBIGUOUS_OPERATION; no automatic semantic migration. |
| C11 | TRUST_ROOT | HARD_WALL | Joint authority rollback and compromised issuer remain unmitigated; no independent provider. | Keep deny-only adapter; no simulated trust substitution. |
| C12 | UNITS | OPEN | Upper structural-null 4K unit unspecified; complete OID layout and editor relations absent. | Preserve literal units and uncertainty; no inferred layout. |
| C13 | SOURCE_AUTHORITY | OPEN | Seven named source artifacts are references only; unified authoritative registry unverified. | Retrieve originals, compare revisions, check contradictions, re-attest before canonical adoption. |
