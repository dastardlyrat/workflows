# Local Library Checkout — Operational Workflow

**Status:** `PROPOSED` example  
**Reference:** `REFERENCE_STACK.md`  
**View role:** inputs, state transitions, ordered processing, outputs, failure, and recovery

## SWSTACK-006 — Input intake

The Command Interface accepts add-book, register-patron, checkout, return, view, and backup requests. Mutating requests identify the librarian role and include required identifiers and explicit UTC time where relevant.

## SWSTACK-007 — Working state

Workflows read books, patrons, loans, policy, and audit state. Mutations prepare new domain state without exposing it as committed until all required checks succeed.

## SWSTACK-010 — Ordered workflows

### Add book

Validate fields, confirm the book ID is absent, prepare an available book, commit, append success, and report the book.

### Register patron

Validate fields, confirm the patron ID is absent, prepare an active patron, commit, append success, and report the patron.

### Checkout

Validate fields and time, load book and patron, confirm availability and active status, count open loans, evaluate policy, derive due time, prepare loan plus book transition, commit atomically, append success, and report the loan.

### Return

Validate fields and time, load book and its open loan, confirm return time is not earlier than checkout, prepare returned loan plus available book, commit atomically, append success, and report the return.

### Backup

Confirm destination and readable state, take a consistent snapshot, write temporary archive and manifest, verify hashes, atomically place the completed backup, append result, and report its location and digest.

### Restore

Confirm recovery authority, verify archive and compatibility, create and verify pre-restore checkpoint, prepare restored state, commit, verify, append result, and retain the checkpoint.

## SWSTACK-012 — Preconditions and validation

Each workflow enforces the reference-stack preconditions before commitment. Restore adds authority, hash, version, checkpoint, and post-restore verification gates.

## SWSTACK-013 — Outputs and commitment

Every request returns a success or refusal result. Mutations commit local records and audit events; backup writes a local verified archive. Nothing is transmitted externally.

## SWSTACK-014 — Failure transitions

Precondition failure produces refusal without domain mutation. Preparation failure discards prepared state. Commit or audit failure rolls back. Unconfirmed rollback enters root halt. Restore failure preserves the pre-restore checkpoint and last verified backup.

## SWSTACK-015 — Repeatability controls

Time and identifiers are explicit inputs. Operation order is recorded. With equal initial state, policy, ordered inputs, and supplied times, behavior must be semantically equivalent.

## SWSTACK-016 — Execution boundary

All steps execute locally inside declared data, temporary, output, and recovery paths without network access.

## SWSTACK-017 — Recovery workflows

Ordinary refusals require no restore. Atomic failure rolls back. Unconfirmed state requires root halt and independent recovery-administrator review. Restore always begins with a preserved checkpoint and ends with verification.
