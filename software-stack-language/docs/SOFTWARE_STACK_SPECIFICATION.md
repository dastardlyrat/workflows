# Software Stack Language Specification

**Language version:** 0.1  
**Status:** `PROPOSED` example language  
**Domain:** software systems only  
**Authority:** human-readable reference stack controls  
**MAGE relation:** attached example; not MAGE Core canon

## 1. Purpose

The Software Stack Language describes a software system well enough for people to review its intent, structure, constraints, operation, evidence, and recovery without requiring source-code fragments.

It can support behavioral reimplementation or generation of new code, but a language document is not itself an executable program. Generated software requires deterministic implementation checks and behavioral tests.

## 2. Package structure

Every completed stack package contains:

| File | Function |
|---|---|
| `REFERENCE_STACK.md` | Complete controlling specification. |
| `SYSTEM_INTENT.md` | Purpose, stakeholders, authority, users, outcomes, and non-goals. |
| `COMPONENT_ORCHESTRATION.md` | Components, capabilities, interfaces, dependencies, and coordination. |
| `CONSTRAINT_POLICY.md` | Provenance, invariants, permissions, privacy, validation, boundaries, failures, audit, and recovery. |
| `OPERATIONAL_WORKFLOW.md` | Inputs, state changes, ordered processing, outputs, failure transitions, and recovery transitions. |
| `EQUIVALENCE_CROSSWALK.md` | Maps every required element to its controlling and supporting sections. |

The supporting views clarify the reference; they do not independently override it. If two views disagree, record the conflict as `UNRESOLVED` and use neither disputed interpretation for consequential implementation until an authorized human resolves it.

## 3. Required stack elements

Every `REFERENCE_STACK.md` and `EQUIVALENCE_CROSSWALK.md` contains all nineteen identifiers.

| Identifier | Element | Required content |
|---|---|---|
| `SWSTACK-001` | Identity and version | Stable name, identifier, version, and revision relationship. |
| `SWSTACK-002` | Purpose and non-goals | Intended outcomes, excluded purposes, and stopping conditions. |
| `SWSTACK-003` | Provenance and status | Source locator and controlled status for consequential declarations and proposals. |
| `SWSTACK-004` | Roles and authority | Who may define purpose, operate, approve, release, halt, and recover. |
| `SWSTACK-005` | Users and recipients | Intended users, audiences, consumers, and affected parties. |
| `SWSTACK-006` | Inputs | Accepted information, events, commands, formats, ranges, and origins. |
| `SWSTACK-007` | State and data | Retained records, relationships, lifecycle, privacy, and deletion or retention behavior. |
| `SWSTACK-008` | Components and capabilities | Logical components, permitted actions, and explicit capability limits. |
| `SWSTACK-009` | Interfaces and dependencies | Boundaries among components and admitted external or internal dependencies. |
| `SWSTACK-010` | Workflow and transitions | Ordered operations, state transitions, dependencies, and concurrency assumptions. |
| `SWSTACK-011` | Constraints and policy | Invariants, permissions, prohibitions, privacy, security, and resource limits. |
| `SWSTACK-012` | Validation and preconditions | Checks required before accepting input, acting, committing state, or releasing output. |
| `SWSTACK-013` | Outputs and side effects | Artifacts, messages, state changes, external effects, and destinations. |
| `SWSTACK-014` | Failure and halt behavior | Refusals, errors, partial failures, invalidation, retry, and root-halt conditions. |
| `SWSTACK-015` | Behavioral equivalence and determinism | Observable equivalence target, controlled variables, nondeterminism, and repeatability. |
| `SWSTACK-016` | Operational boundary | Local/external scope, network, filesystem, tools, dependencies, secrets, and environment. |
| `SWSTACK-017` | Audit and recovery | Events retained, checkpoints, rollback, independent recovery, and failure ownership. |
| `SWSTACK-018` | Acceptance evidence | Tests, examples, properties, thresholds, reviewers, and evidence needed for acceptance. |
| `SWSTACK-019` | Exact backup choice | Whether exact implementation preservation is absent, optional, or required, and what it contains. |

## 4. View ownership

The views are complementary:

| View | Primary responsibility |
|---|---|
| System Intent | `SWSTACK-001` through `SWSTACK-005`, plus the human meaning of `SWSTACK-018`. |
| Component Orchestration | `SWSTACK-004`, `SWSTACK-007` through `SWSTACK-010`, `SWSTACK-013`, and `SWSTACK-016`. |
| Constraint and Policy | `SWSTACK-003`, `SWSTACK-004`, `SWSTACK-011` through `SWSTACK-019`. |
| Operational Workflow | `SWSTACK-006`, `SWSTACK-007`, `SWSTACK-010`, `SWSTACK-012` through `SWSTACK-017`. |

An element may appear in multiple views. The crosswalk names one primary controlling section and any supporting sections.

## 5. Human-readable authoring rules

1. Use ordinary prose, tables, enumerated requirements, and concrete examples.
2. Define specialized terms before relying on them.
3. Give each consequential rule a stable identifier or connect it to a `SWSTACK` element.
4. State unknowns and conflicts; do not fill them with plausible guesses.
5. Separate user declarations, inspected evidence, deductions, proposals, demonstrations, and rejected interpretations.
6. Distinguish capability from authority and authority from successful execution.
7. State privacy, external effects, destructive actions, and release conditions explicitly.
8. Make failure behavior as specific as success behavior.
9. Describe behavioral acceptance independently of implementation style.
10. Keep exact source or binary preservation separate from behavioral equivalence.

## 6. Equivalence rule

Two implementations are behaviorally equivalent only relative to a declared observation boundary and acceptance suite. Equivalent does not mean identical source, identical internal architecture, identical performance, or identical undocumented behavior unless those properties are explicitly required.

The reference stack must state:

- observable inputs and outputs;
- relevant state transitions;
- errors and refusal behavior;
- timing, ordering, and performance constraints when material;
- controlled environmental inputs such as time or randomness;
- accepted deviations; and
- the deterministic evidence required to decide equivalence.

## 7. Proof boundary

Structural validation can show that required documents and identifiers are present. Semantic review can show that the documents appear coherent to authorized reviewers. Behavioral tests can demonstrate bounded implementation behavior. Exact backup can preserve selected bytes. None of these transitions should be silently substituted for another.
