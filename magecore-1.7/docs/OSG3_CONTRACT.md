# Initial OSG-3 — Overlay System Gestalt environment contract

## Status

`OSG` means **Overlay System Gestalt** by current direct user declaration. `OSG-3` is therefore the user-declared Overlay System Gestalt contract identifier. The full prior specification remains `UNRESOLVED`. This document defines the minimal interoperable contract for MAGE v0.1 and remains `PROPOSED` where it goes beyond direct declarations.

## User-declared meanings of `3`

The suffix is deliberately **multivalent**:

1. **Build identity:** it is the third build where the OSG expert-system identity held.
2. **Operating-system lineage:** it carries a third-OS meaning in the DOS–Windows–OS/2 lineage.
3. **Distinctness within lineage:** despite that lineage meaning, OSG-3 is a completely unique, disparate system.

All three statements are `USER_DECLARED`. “Lineage” must not be flattened into “derivative,” “compatible,” “the same implementation,” or “merely a composite.” The exact engineering meaning of “identity held,” the ordering represented by “third OS,” and the technical relationship among DOS, Windows, OS/2, and OSG-3 remain `UNRESOLVED` pending further declaration or inspected evidence.

## Environment planes

An attached OSG-3 environment separates six planes:

| Plane | Purpose | Required boundary |
|---|---|---|
| Purpose | User intent, scope, audience, and stopping conditions | Only an authorized human or governing project policy changes consequential purpose |
| Evidence | Sources, provenance, contradictions, confidence, and status | No silent promotion from artifact or inference to canon |
| Reasoning | Interpretation, comparison, planning, and proposals | Probabilistic output remains advisory |
| Capability | Available tools and bounded actions | Availability is distinct from authorization |
| Enforcement | Policy, capability grants, confirmation, expiration, and denial | Deterministic and outside the model where consequences matter |
| Audit and recovery | Immutable or protected records, checkpoints, rollback, and independent recovery | The acting component is not the only recovery authority |

## Required project descriptor

Every attached project has `.mage/project.json` conforming to `schemas/mage-project.schema.json`. The descriptor records:

- the attachment schema and OSG contract identifier;
- project identity and root;
- MAGE core path and pinned version;
- attachment mode;
- authority defaults;
- local state/output locations; and
- attachment time.

## Default authority posture

- deny unlisted external scope;
- require explicit authorization for destructive or external side effects;
- do not treat prompts as security controls;
- do not execute mined artifacts;
- do not follow mined links or reparse points by default;
- preserve source/output separation;
- keep secrets metadata-only during initial mining; and
- record proposals, approvals, executions, results, and failures as different events.

## Environment lifecycle

1. **Discover** the nearest project descriptor without searching outside the project boundary.
2. **Validate** the descriptor, core path, pinned version, and policy files.
3. **Admit** only the capabilities and source roots required for the current task.
4. **Operate** through typed, auditable proposals and project-local outputs.
5. **Checkpoint** meaningful progress, failures, open questions, and next safe actions.
6. **Detach or upgrade** explicitly; never mutate the pinned core version silently.

## Future recovery questions

- Is OSG-3 a successor to xOS-3, a project-facing projection of it, or a distinct environment layer?
- What exact invariant made the expert-system identity “hold” in the third build?
- Does “third OS” name a chronological position, a lineage branch, an overlay position, or another relationship to DOS, Windows, and OS/2?
- Which Three Magi/Heart roles are required in every environment versus optional mining/synthesis roles?
- Which MARS governance identifiers transfer to MAGE, and which remain system-specific?
- What constitutes an accepted environment state and a root halt in software-only projects?
