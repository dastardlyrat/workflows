# Local Library Checkout — Component Orchestration

**Status:** `PROPOSED` example  
**Reference:** `REFERENCE_STACK.md`  
**View role:** components, responsibilities, interfaces, dependencies, and coordination

## SWSTACK-004 — Authority entry points

Librarian commands enter through the Command Interface. Policy changes require the policy owner outside ordinary circulation. Restore enters only through the Recovery Utility under recovery-administrator authority.

## SWSTACK-007 — State ownership

Catalog, patron, loan, and audit state have distinct logical owners. No component silently duplicates authoritative ownership. A coordinated commit preserves cross-record invariants.

## SWSTACK-008 — Components and capabilities

The Command Interface presents operations. The Circulation Service coordinates. The Policy Evaluator decides against fixed rules. Three repositories own domain records. The Audit Ledger appends outcomes. The Backup Exporter reads snapshots. The Recovery Utility restores verified snapshots.

## SWSTACK-009 — Interfaces and dependencies

All interfaces are local. The Circulation Service invokes repositories and the Policy Evaluator through declared operations. Backup reads a consistent repository and audit snapshot. Recovery writes only after verification and authorization.

## SWSTACK-010 — Coordination

Mutation coordination follows validation, state read, policy decision, prepared transition, atomic commit, audit append, and result. Commit and audit success form one recoverable unit.

## SWSTACK-013 — Component outputs and side effects

Repositories commit domain records, the Audit Ledger appends events, and the Backup Exporter writes snapshots and manifests. No component sends external messages.

## SWSTACK-016 — Deployment and dependency boundary

Every component executes locally and is restricted to declared project data paths. No component has an admitted network, cloud, email, payment, or identity-provider capability.
