# Local Library Checkout — Constraint and Policy Model

**Status:** `PROPOSED` example  
**Reference:** `REFERENCE_STACK.md`  
**View role:** provenance, authority, invariants, validation, boundaries, failure, audit, and recovery

## SWSTACK-003 — Provenance rules

User-approved example scope remains distinct from proposed detailed rules and demonstrated structural checks. No proposed circulation rule becomes real library policy without policy-owner review.

## SWSTACK-004 — Authority rules

Librarians circulate items; policy owners change rules; recovery administrators restore. Tool availability does not transfer those authorities.

## SWSTACK-011 — Invariants and prohibitions

Identifiers are unique. A book has no more than one open loan. Active patrons have no more than five open loans. Failed operations do not change domain state. No external transmission, fine, payment, notification, or identity-verification behavior is permitted.

## SWSTACK-012 — Validation gates

Structure, identifiers, state existence, availability, patron status, loan limits, time, backup integrity, version compatibility, and recovery authorization are checked at their declared gates.

## SWSTACK-013 — Permitted side effects

Permitted effects are local state commitment, local audit append, local output rendering, local backup creation, and authorized local restore with a preserved checkpoint.

## SWSTACK-014 — Failure and halt policy

Expected invalid conditions are refused without domain mutation. Unconfirmed atomicity or unconfirmed rollback causes root halt. Root halt requires independent recovery review before mutation resumes.

## SWSTACK-015 — Equivalence policy

Equivalence covers operation results, domain state, audit semantics, and verified backup behavior under controlled initial state, policy, ordering, identifiers, and supplied time.

## SWSTACK-016 — Operational boundary

Operation is local to one declared machine and project data boundary. Network and secrets are outside scope. Stored text is data, never executable content.

## SWSTACK-017 — Audit and recovery policy

Decisions and executions are separate audit events. Restore authority is independent. Pre-restore checkpoints and the last verified backup remain available after attempted recovery.

## SWSTACK-018 — Acceptance policy

Deterministic tests plus policy-owner review are required. Structural validation does not establish implementation behavior.

## SWSTACK-019 — Exact backup policy

Exact implementation backup is optional and, if chosen, must include source, stack, tests, dependencies, build instructions, and hashes. It is not required for behavioral reimplementation.
