# Local Library Checkout — Equivalence Crosswalk

**Status:** `PROPOSED` example  
**Reference:** `REFERENCE_STACK.md`  
**View role:** coverage, ownership, conflict, and acceptance mapping

| Identifier | Reference section | Primary view | Supporting views | Acceptance evidence | Conflict status |
|---|---|---|---|---|---|
| SWSTACK-001 | Identity and version | System Intent | none | Identity/version review | resolved |
| SWSTACK-002 | Purpose and non-goals | System Intent | Constraint and Policy | Non-goal boundary tests | resolved |
| SWSTACK-003 | Provenance and status | System Intent | Constraint and Policy | Status/provenance review | resolved |
| SWSTACK-004 | Roles and authority | System Intent | Component Orchestration; Constraint and Policy | Role authorization tests | resolved |
| SWSTACK-005 | Users and recipients | System Intent | none | User/recipient review | resolved |
| SWSTACK-006 | Inputs | Operational Workflow | none | Input validation tests | resolved |
| SWSTACK-007 | State and data | Component Orchestration | Operational Workflow | State and privacy tests | resolved |
| SWSTACK-008 | Components and capabilities | Component Orchestration | none | Capability-boundary tests | resolved |
| SWSTACK-009 | Interfaces and dependencies | Component Orchestration | Constraint and Policy | Dependency and no-network tests | resolved |
| SWSTACK-010 | Workflow and transitions | Operational Workflow | Component Orchestration | Workflow transition tests | resolved |
| SWSTACK-011 | Constraints and policy | Constraint and Policy | Operational Workflow | Invariant and prohibition tests | resolved |
| SWSTACK-012 | Validation and preconditions | Constraint and Policy | Operational Workflow | Preconditions and refusal tests | resolved |
| SWSTACK-013 | Outputs and side effects | Operational Workflow | Component Orchestration; Constraint and Policy | Output and side-effect tests | resolved |
| SWSTACK-014 | Failure and halt behavior | Constraint and Policy | Operational Workflow | Failure, rollback, and halt tests | resolved |
| SWSTACK-015 | Behavioral equivalence and determinism | Constraint and Policy | Operational Workflow | Controlled replay comparison | resolved |
| SWSTACK-016 | Operational boundary | Constraint and Policy | Component Orchestration; Operational Workflow | Filesystem and no-network tests | resolved |
| SWSTACK-017 | Audit and recovery | Constraint and Policy | Operational Workflow | Audit, checkpoint, and restore tests | resolved |
| SWSTACK-018 | Acceptance evidence | System Intent | Constraint and Policy | Acceptance-suite review | resolved |
| SWSTACK-019 | Exact backup choice | Constraint and Policy | System Intent | Backup-policy review | resolved |
