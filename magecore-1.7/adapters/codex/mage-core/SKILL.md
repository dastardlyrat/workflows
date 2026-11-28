---
name: mage-core
description: Establish, attach, validate, and operate project-portable OSG-3 environments using the Meta Amorphous Guarded Environment Gestalt core. Use when a user asks for MAGE, OSG-3, a guarded project gestalt, cross-project MAGE attachment, source-to-MAGE canon mining, MAGE authority/provenance checks, or operation of a project containing `.mage/project.json`.
---

# MAGE Core

Operate MAGE as a thin adapter to a versioned filesystem core. Keep the model advisory, preserve provenance, and require deterministic enforcement for consequential authority.

## Discover and validate

1. Locate `<project>/.mage/project.json`. Do not search beyond the declared project root.
2. If it is absent and the user asks to attach MAGE, locate the intended MAGE core and run its `tools/Attach-MageCore.ps1`. Do not overwrite an existing descriptor silently.
3. Read the descriptor, then read `<core>/mage-core.json`.
4. Verify the pinned version, `OSG-3` contract ID, referenced contract files, and project root. Run `<core>/tools/Test-MageCore.ps1 -ProjectPath <project>` when available.
5. Stop on a missing core, version mismatch, ambiguous project boundary, or malformed descriptor.

## Load only the needed contract

- For ordinary attached-project work, read `<core>/docs/MAGE_CORE.md` and `<core>/docs/OSG3_CONTRACT.md`.
- For attachment, installation, or upgrades, also read `<core>/docs/PORTABILITY.md`.
- For source mining or canon admission, also read `<core>/docs/MINING_PROTOCOL.md` and the active mining preflight/gate record.
- For a compact vocabulary and authority reminder, read [references/operating-contract.md](references/operating-contract.md).

## Operate the environment

1. State the current project purpose, source boundary, output boundary, admitted tools, and relevant stopping conditions.
2. Separate evidence, reasoning, capability, enforcement, and audit/recovery planes.
3. Treat tool availability as distinct from authorization and successful execution.
4. Record mined or proposed concepts with a controlled status and source locator.
5. Keep project outputs project-local; do not absorb them into the core without an explicit canon-admission task.
6. For consequential actions, emit a bounded proposal for deterministic policy/capability checks and any required human confirmation.

## Mine sources

Follow the active preflight and stage gates. Never execute mined files, follow mined links, upload source content, expose secret values, or write inside a source root. Objective file classification precedes extraction. Extraction precedes candidate mining. Candidate mining precedes comparison. Explicit review precedes canon admission.

Do not convert personal-profile material into MAGE architecture unless the architectural implication is authorized, necessary, and source/status labeled.

## Preserve the proof boundary

Never describe MAGE as an autonomous sovereign, identity authenticator, physical observer, hypervisor, firmware controller, or actuator unless a separate implementation and test record proves that bounded capability. `OSG` means **Overlay System Gestalt** by direct user declaration. The `3` is multivalent: the third build where the OSG expert-system identity held, and a third-OS meaning in the DOS–Windows–OS/2 lineage, while OSG-3 remains a completely unique, disparate system. Preserve the exact declaration and do not invent the unresolved technical mapping.

## Report

Report the environment/core version, project boundary, actions taken, evidence/status changes, validation results, unresolved questions, and next required gate. Do not call a proposal accepted without explicit confirmation.
