# Multipipe ↔ SF-family: review-only interface crosswalk

**Every row is a candidate collaboration point, not a semantic alias, implementation claim, or authority grant.**

| Existing multipipe capability | SF-family concerns it touches | Missing work before integration |
|---|---|---|
| `Packet` UUID and SHA256 envelope | `sf-ObjectID`, `sf-Bounds`, sf-Identity, sf-Context | Object identity is location-independent and distinct from transport packet ID; verify complete representation and metadata; no automatic mapping |
| `FileSpool.publish` writes bounded `.payload` and `.ready` | `sf-EstablishSourceBoundary`, `sf-DivertWrite`, `sf-CompleteIO`, `sf-copy`, evidence | New file-spool is **not** a protected forensic acquisition system; need exact storage contract, ACL, durability, non-target scope, retention and failure proof |
| `FileSpool.scan/read` verifies marker/hash | `sf-BoundedSourceRead`, `sf-RecordAcquisitionGaps`, `sf-SealEvidence`, `sf-Forensics-ValidateAndAttest` | Scanning a lane is not complete acquisition; digest does not attest original source completeness, identity or truth |
| Router selects a named pipe and records `delivery_unknown` | `sf-fallthrough`, `sf-fallback`, `sf-Fail`, `sf-Exception`, `sf-Error`, `sf-Warning` | These are different controls; unknown delivery does not classify possible execution effect. Do not auto retry or install alias |
| Local IPC HMAC key possession | Independent provider and sf-Contract | HMAC is not an independently attested provider, persistent monotonic state, issuer identity or production permission |
| Stdio framing and protocol decode | `sf-Functionality`, `sf-Program-Access`, interpretation/demonstration/execution outputs | Wire accept is not program access; no execution path or competency mode should be inferred |
| Optional `HashJournal` | `sf-Log`, `sf-Logger`, `sf-Logging`, forensic validation | Single-writer local SHA chain is not an independent anchor, redaction regime or trusted attestation |
| Draft `HolonSpec` capability registry | `sf-Codeless-Stack`, sf-Contract, sf-State, sf-Assurance | Registry alone does not rehydrate programs or establish safe execution; full codeless stack unresolved |
| Proposed Windows/Linux path adapters | `NO_STORAGE_IO`, `NO_TARGET_STORAGE_IO`, `BOUNDED_SOURCE_READ`, `EMERGENCY_COMPOSITE_IO` | Path mapping/OS permission does not prove physical or logical source protection; cannot conflate contracts |
| CLI `dry-run`, `stage`, `inspect` | `sf-Functionality`, `sf-https-server`, `sf-text`, protected presentation | CLI is an ordinary operator interface, not demonstrated to meet inert presentation; no UI interpretation becomes execution automatically |

## Candidate location in the holonic engine ecology

SF-family controls should be considered at **every operation boundary**: construction, capability admission, object identity and contract validation, execution or symbolic demonstration, evidence production, error/failure classification, and recovery/promotion.

This is *not* a fixed linear pipeline `transport → SF wrapper → controller`. Such a pipeline would miss preconstruction guarantees, protected source attachment, independently held authority and recovery gates. Instead each holon may declare an SF-relevant contract and an independently reviewed enforcement provider. An expert-system planner can check contracts but cannot become its own trust root.

## Seven recent control identifiers: non-equivalence

| Identifier | Recovered proposed intent | Mandatory distinction |
|---|---|---|
| `sf-drop` | Reject inadmissible input with audit disposition | Not SAFE-DELETE, erasure or board admission |
| `sf-halt` | Stop transitions at mandatory boundary | Not automatic recovery or restart |
| `sf-catch` | Contain unknown/exhausted route | Not suppression or downgrade to warning |
| `sf-fallthrough` | Select independently authorized next alternative | Not unrestricted route fallback |
| `sf-fallback` | Restricted predefined substitute | Not dummy competence output as real result |
| `sf-recovery` | Check eligibility for exact committed-byte restore | Not recovery promotion or admission |
| `sf-copy` | Bounded inert byte preservation and digest | Not authority copying, source attestation or unrestricted retention |

Only the source-reported `sf-NewEditor → sf-BaseEditor` rename is recorded; no general rewriter is authorized. `SAFE-IF-WHAT` versus `sf-IfWhat` remains unresolved. In particular **do not turn multipipe's plain `Router.submit_once` into `sf-fallthrough` by renaming it**.
