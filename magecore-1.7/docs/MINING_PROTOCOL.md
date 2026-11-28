# Source mining and canon admission protocol

## Objective

Mine the explicitly configured source corpus for reusable MAGE concepts, contracts, architecture, governance, implementation evidence, tests, terminology, conflicts, and provenance. Do not use this workstream to create a personality dossier.

## Source protection

- Read only from explicitly configured roots.
- Write only beneath the configured output root.
- Do not execute source files, import source code into the running process, follow links, unpack archives in the first pass, upload content, or contact embedded URLs.
- Treat likely credentials, keys, cookies, wallets, environment files, and authentication stores as metadata-only.
- Preserve exact paths, hashes when configured, errors, duplicates, versions, and source status.

## Stages and gates

### Stage 0 — preflight

Validate source roots, output separation, exclusions, reparse policy, hash mode, secret patterns, extraction limit, and deferred-format policies. Present the resolved report before scanning.

### Stage 1 — physical inventory

Record directory/file coverage, bytes, extensions, access failures, reparse points, hashes, and exact duplicates. Do not extract content.

### Stage 2 — objective file-object classification

Classify each object as content document, structured data, source code, database, media, archive, executable/library, application-generated data, system data, link/shortcut, encrypted/opaque, or unknown. Produce an initial extraction manifest and review queues.

### Stage 3 — bounded extraction

Extract only approved manifest entries with local parsers. Keep parser failures and unsupported formats visible. Separate code, structured data, generated exports, assistant output, and ordinary prose.

### Stage 4 — MAGE candidate mining

Search extracted records for environment contracts, authority, roles, capabilities, threat models, recovery, provenance, terminology, tests, and prior versions. Create atomic candidate records before synthesis.

### Stage 5 — comparison and reconciliation

Connect duplicates, derivations, corrections, contradictions, and version lineage. Separate project-specific canon from cross-project transfer candidates.

### Stage 6 — admission proposal

Propose MAGE changes with source IDs, status, confidence, counterevidence, scope, security effect, compatibility effect, and tests. Nothing becomes accepted core canon without explicit review.

## Candidate status rules

- A direct current instruction may be `USER_DECLARED`.
- Reading a file supports `INSPECTED_ARTIFACT`, not truth or current acceptance.
- Passing a bounded test supports `DEMONSTRATED_IN_THIS_WORK` only within that test boundary.
- Agreement among independent sources may support `CORROBORATED`; exact duplicates and repeated AI text are not independent.
- A reusable idea from MARS/xOS/mMARrs begins as `TRANSFER_CANDIDATE`.
- New architecture remains `PROPOSED`.
- Material ambiguity remains `UNRESOLVED`.

## Initial mining themes

The first candidate pass should include `MAGE`, `OSG-3`, `OSG3`, `Overlay System Gestalt`, `xOS-3`, `xOS3`, `gestalt`, `mMARrs`, `MARS`, `Three Magi`, `Heart`, `alpha lock`, `root halt`, `least privilege`, `deny-all`, `capability broker`, `attestation`, `measured boot`, `audit`, `recovery`, `provenance`, `canon`, `guarded environment`, and close morphological variants.
