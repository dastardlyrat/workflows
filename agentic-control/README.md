# Agentic Control v0.19

> [!CAUTION]
> ## SECURITY WARNING: RESEARCH ONLY. DO NOT DEPLOY.
>
> **Two high-severity release blockers remain open.** This prototype is not a security sandbox, production authorization gateway, or ready-made tool.
>
> **Do not connect it to real tools, accounts, credentials, personal data, production services, or irreversible operations.** The research uses synthetic inputs and mock effects. A passing test, signed record, or matching hash does not prove a real action was authorized or completed.
>
> This public folder contains **documentation only**. The frozen tranche 55 archive, source, executable tests, and detailed reproduction material are not distributed here.

## The research question

How can a system evaluate a machine-proposed action without treating the proposal, a passing check, or a signed record as authority on its own?

The prototype separates proposal, evidence, judgment, commitment, and completion. A contract and policy constrain the action; deterministic checks report what they found. The prototype studies whether a mock action can be recorded under those constraints. It does not establish control of real external effects.

| Stage | What it can establish | What it cannot establish |
| --- | --- | --- |
| Proposal inspection | Whether input matches a declared structure | Whether the action is permitted or safe |
| Evidence and judgment | Whether the supplied evidence meets the modeled criteria | Whether the evidence is complete beyond the model or authorizes a real action |
| Mock-effect record | What the reference model recorded | Whether anything happened in an external system |

## Why release is on hold

- **H55-E01:** The final witness does not reliably bind validation and commitment to the same predecessor state.
- **H55-E02:** The prototype does not fully enforce separation between signing roles.

Neither finding is repaired by this documentation. Source redistribution terms for the frozen archive have not been settled.

## Separate tools

The Action Envelope Inspector is a separate, offline structure checker, not an installer or reduced runtime for Agentic Control. Its private review build is not included here. A valid envelope or its fingerprint is never permission to act.

[Back to Workflows](../README.md) · [Related: the Omnifact lifecycle](../atlas/omnifact.md)
