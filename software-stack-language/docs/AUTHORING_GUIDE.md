# Authoring Guide for Non-Programmers

**Status:** `PROPOSED` teaching guide  
**Reference:** `SOFTWARE_STACK_SPECIFICATION.md`

## Start with the outcome, not the technology

Write one sentence describing the useful result. Then write one sentence describing what the software must not become. Do not begin by choosing a programming language, database, cloud service, or interface framework unless that choice is genuinely part of the requirement.

## Author in five passes

### Pass 1 — Reference stack

Answer all nineteen `SWSTACK` elements in `REFERENCE_STACK.md`. Short answers are acceptable when the system is small, but “not applicable” must include a reason.

### Pass 2 — System Intent

Explain the software to a person who will decide whether it should exist. Name the users, responsible humans, intended outcome, non-goals, and acceptance authority.

### Pass 3 — Component Orchestration

Describe the participating software components as responsibilities rather than source files. Explain what each component knows, may do, receives, emits, and depends on.

### Pass 4 — Constraint and Policy Model

Write the rules that must remain true. Include authority, privacy, security, validation, limits, failure stops, audit, rollback, external scope, and exact-backup posture.

### Pass 5 — Operational Workflow

Walk through each user-visible operation from input to final state. Include preconditions, intermediate state, success, failure, recovery, and observable output.

## Perform the crosswalk

For every `SWSTACK` identifier:

1. cite the controlling section in `REFERENCE_STACK.md`;
2. name the primary supporting view;
3. cite any other supporting views;
4. identify unresolved conflicts; and
5. identify the acceptance evidence that would test it.

## Review questions

- Can a reviewer tell who is allowed to make each consequential decision?
- Can a reviewer distinguish stored data from public output?
- Are unavailable tools or dependencies accidentally treated as permitted?
- Are success, refusal, partial failure, and recovery all described?
- Could two implementers make materially different choices from the same wording?
- If so, is that flexibility intended, accepted, or unresolved?
- Does the acceptance suite observe everything that “equivalent” is meant to cover?
- Is exact backup optional, required, or outside scope?

## Completion rule

A stack package is ready for implementation review when structural validation passes and authorized reviewers resolve all consequential `UNRESOLVED` entries. It is not behaviorally demonstrated until an implementation passes the declared acceptance evidence.
