# Changelog

## 0.5.0 — explicit error evidence

- Added canonical `ERROR_LOG.md` for general workspace/project faults and incidents.
- Added canonical `AI_ERROR_LOG.md` for failures attributable specifically to LLM/assistant behavior.
- Added durable `E-NNN` and `AE-NNN` identifiers and append-only CLI operations `error-log` and `ai-error-log`.
- Added templates, manifest/schema bindings, startup/read-order guidance, and tool-contract entries for both registers.
- Defined AI-error scope so independent software, host, external-service, or user-authored defects are not mislabeled as AI failures merely because an assistant encountered them.
- Required observed behavior/evidence to remain distinct from inferred cause and prohibited invented hidden chain-of-thought as diagnostic evidence.
- Preserved cross-references between general errors, AI errors, TODOs, operational logs, and intent.


## 0.4.0 — trust-boundary and recovery hardening

- Added an explicit instruction/data trust boundary for LLM use and clarified that workspace text cannot self-grant authority.
- Added least-privilege tool guidance and secret-persistence restrictions.
- Added `preserve` for byte-preserving snapshots of invalid/damaged project trees before repair.
- Added snapshot self-verification before backup/preserve success is reported.
- Rejected multiply-linked files from hardened snapshots.
- Hardened append/rewrite targets against symlink/non-regular targets and rejected symlink project roots consistently.
- Added an explicit restore streaming size guard.
- Hardened deterministic package building by removing subprocess verification, using unique temporary output, preventing source-tree contamination, and atomically writing the sidecar.

## 0.3.0 — hardening and cleanup

- Reworked the CLI into a fail-closed 0.3 profile while retaining the five-record evidence model.
- Added atomic rewrites for derived/structured record files and fsync-backed append/write paths.
- Streamed backup, verification, and restore payload IO.
- Added portable ZIP path validation, case-fold/Unicode collision rejection, Windows device-name checks, and NFC enforcement.
- Added ZIP expansion limits, encryption rejection, supported-compression enforcement, and strict backup manifest shape checks.
- Rejected backup destinations equal to or above the project root.
- Added staged restore with per-file post-write size/SHA-256 verification; removed destructive populated-destination restore.
- Added optional out-of-band `--expected-sha256` verification.
- Added package-tree self-verification and deterministic package building.
- Tightened TODO identifiers and transition evidence.
- Made checkpoints fully derived from TODO evidence.
- Added explicit security/trust documentation and expanded regression/adversarial tests.

## 0.2.0 — canonicalization

- Added authority precedence, strict workspace manifest, schemas, durable TODO IDs, TODO update semantics, completion evidence, exact manifest/payload backup verification, symlink rejection, selected-backup-directory exclusion, manifest-only restore, and regression tests.

## 0.1.0 — initial package

- Initial generic workspace records, helper, backup/restore procedure, and conceptual tool contract.
