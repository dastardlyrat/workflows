# Local Library Checkout — Reference Stack

**Stack version:** 0.1  
**Status:** `PROPOSED` example  
**Reference:** this document  
**View role:** complete controlling specification

## SWSTACK-001 — Identity and version

The system is **Local Library Checkout**, identifier `library-checkout`, stack version `0.1`. Later revisions must identify their predecessor and list behavioral changes.

## SWSTACK-002 — Purpose and non-goals

The system records books, patrons, checkouts, returns, and current loan status for one local library. It supports librarian-operated circulation without network services.

It does not calculate fines, process money, verify identity, send notifications, manage interlibrary loans, provide public internet access, or decide library policy.

## SWSTACK-003 — Provenance and status

The example scope was approved by the user on 2026-11-29. The detailed rules in this package are `PROPOSED` educational content created in this work. Structural validation results may become `DEMONSTRATED_IN_THIS_WORK`; they do not make the application implemented or accepted.

## SWSTACK-004 — Roles and authority

- **Library policy owner:** approves circulation rules and acceptance criteria.
- **Librarian:** registers patrons, adds books, checks books out, records returns, and views records.
- **Recovery administrator:** restores a verified backup after a recorded failure; this role is independent from ordinary operation.
- **Patron:** receives a loan but does not directly operate this version.

Only the policy owner changes maximum-loan or loan-duration rules. Only a librarian performs circulation operations. Only the recovery administrator restores state.

## SWSTACK-005 — Users and recipients

The direct user is a librarian at one library. Patrons are affected parties and receive books under recorded loans. The library policy owner reviews reports and tests. No public or remote recipient exists in version 0.1.

## SWSTACK-006 — Inputs

Accepted operations are:

- add a book with book ID, title, and at least one author;
- register a patron with patron ID and display name;
- check out a book using book ID, patron ID, and an explicitly supplied operation time;
- return a book using book ID and an explicitly supplied operation time;
- view a book, patron, loan, or current-loans listing; and
- request a local backup export.

Identifiers are non-empty text of at most 64 characters. Titles and display names are at most 200 characters. Each author name is at most 200 characters. Times use explicit UTC date-time values.

## SWSTACK-007 — State and data

The retained state consists of:

- books: book ID, title, authors, and current availability;
- patrons: patron ID, display name, and active/inactive status;
- loans: loan ID, book ID, patron ID, checkout time, due time, optional return time, and status;
- policy: maximum five open loans per patron and a fourteen-day loan duration; and
- audit events: event ID, operation time, actor role, operation, target identifiers, result, and reason.

Book IDs, patron IDs, loan IDs, and event IDs are unique. Records are not silently deleted. Version 0.1 contains no addresses, birth dates, identity documents, payment data, or passwords.

## SWSTACK-008 — Components and capabilities

- **Command Interface:** receives librarian operations and renders results; it does not bypass validation.
- **Circulation Service:** coordinates operations; it cannot change policy.
- **Policy Evaluator:** evaluates loan limits, duration, patron status, and availability; it does not write state.
- **Catalog Repository:** owns book records.
- **Patron Repository:** owns patron records.
- **Loan Repository:** owns loan records.
- **Audit Ledger:** appends operation outcomes and does not edit prior events during normal operation.
- **Backup Exporter:** creates a local verified snapshot and cannot restore it.
- **Recovery Utility:** restores a verified snapshot only for the recovery administrator.

## SWSTACK-009 — Interfaces and dependencies

The command interface calls the circulation service. The circulation service reads repositories, asks the policy evaluator for a decision, commits an approved state transition, and appends an audit result. The backup exporter reads a consistent snapshot from all repositories and the audit ledger.

Version 0.1 admits only the local runtime and local filesystem. It has no network, email, payment, cloud, identity-provider, or package-registry dependency.

## SWSTACK-010 — Workflow and transitions

Adding a book moves from no book with that ID to one available book. Registering a patron moves from no patron with that ID to one active patron. Checkout moves one available book and one eligible patron to one open loan and an unavailable book. Return moves one open loan to returned and its book to available.

Each mutation follows: accept request, validate structure, read relevant state, evaluate policy, prepare one transition, commit atomically, append the result, and report the observable outcome.

## SWSTACK-011 — Constraints and policy

- IDs are unique and immutable.
- A book has at most one open loan.
- A patron must be active to receive a checkout.
- A patron has at most five open loans.
- A due time equals the supplied checkout time plus fourteen days.
- A return applies only to the book's current open loan.
- Failed operations do not change catalog, patron, or loan state.
- Every attempted mutation produces an audit result after its outcome is known.
- No operation contacts an external service or sends a notification.

## SWSTACK-012 — Validation and preconditions

Input lengths and required values are checked before state access. Duplicate IDs are refused. Checkout additionally requires an existing available book, an existing active patron, fewer than five open loans for that patron, and a valid supplied time. Return requires an existing book with exactly one open loan and a valid supplied time not earlier than checkout.

Backup export requires a consistent readable snapshot. Restore requires a valid manifest, matching hashes, compatible stack version, explicit recovery-administrator authority, and a preserved pre-restore checkpoint.

## SWSTACK-013 — Outputs and side effects

Operations return a structured success or refusal result with relevant identifiers and human-readable reason. Successful mutations change local state and append an audit event. Failed mutations leave domain state unchanged and append a refusal or failure event when the audit ledger remains writable.

Backup creates a local snapshot plus manifest and hashes at an explicitly supplied destination. No output is transmitted externally.

## SWSTACK-014 — Failure and halt behavior

Invalid input, unknown IDs, duplicates, inactive patrons, unavailable books, loan-limit violations, invalid returns, and unauthorized recovery are refused without domain-state mutation.

If atomic state commitment cannot be established, the operation halts before presenting success. If the audit result cannot be durably appended after a prepared mutation, the entire mutation rolls back. If rollback cannot be confirmed, ordinary mutation operations enter a root halt pending independent recovery review.

## SWSTACK-015 — Behavioral equivalence and determinism

Behavior is observed through operation results, committed books/patrons/loans, audit events, and backup contents. Given the same initial state, policy, ordered operations, explicitly supplied times, and identifiers, equivalent implementations must produce the same domain state and semantically equivalent results and audit events.

Internal source, storage layout, and component technology may differ. Byte-identical output is required only for an exact-backup format that separately declares canonical serialization.

## SWSTACK-016 — Operational boundary

Version 0.1 operates on one local machine in one declared project data directory. It uses no network and reads or writes no path outside the declared data, output, temporary-write, and recovery-checkpoint locations. Secrets are outside scope. The application does not execute content stored in book or patron text fields.

## SWSTACK-017 — Audit and recovery

Audit records distinguish request, decision, commitment, refusal, failure, backup, restore proposal, restore authorization, restore execution, and restore result. A restore never erases the pre-restore checkpoint. Recovery authority is independent of ordinary circulation operation.

The last verified backup and pre-restore checkpoint provide independent recovery paths. A failed restore leaves the prior state and checkpoint available for review.

## SWSTACK-018 — Acceptance evidence

Acceptance requires deterministic tests for adding and viewing records, duplicate refusal, successful checkout, inactive-patron refusal, unavailable-book refusal, five-loan limit, due-time calculation, successful return, invalid return, state invariants, atomic rollback, audit coverage, backup verification, restore authorization, restore failure recovery, local-only scope, and equivalence under repeated controlled inputs.

Structural document validation is necessary but not sufficient. An authorized policy owner must review the rules before implementation acceptance.

## SWSTACK-019 — Exact backup choice

Exact implementation backup is optional. If selected, it contains the stack package, implementation source, tests, dependency and runtime declarations, build instructions, artifact hashes, and canonical backup-format description. Behavioral reimplementation remains possible from the stack without exact source recovery.
