# Agentic Control v0.19

> [!CAUTION]
> ## SECURITY WARNING: RESEARCH ONLY. DO NOT DEPLOY.
>
> **Two high-severity release blockers remain open.** This prototype is not a sandbox, a production authorization gateway, or a ready-made tool.
>
> **Do not connect it to real tools, accounts, credentials, personal data, production services, or irreversible operations.** The research uses synthetic inputs and mock effects only.
>
> This folder contains **documentation only**. No frozen archive, runtime, executable tests, reproduction material, or inspector package is distributed here.

**Status:** frozen at tranche 55 · production release on hold · public reading guide only

## Start here

- **New to the project?** Read the [system boundary](#system-boundary) to see where a proposal stops being just data and where this research stops short of real effects.
- **Reviewing a claim or handoff?** Use the [how-to](HOWTO.md) to work through a paper example and record what the evidence can support.
- **Considering deployment?** Stop at the [release blockers](#why-release-is-on-hold). Neither this guide nor the standalone inspector clears them.

## System boundary

Agentic Control asks what evidence is needed before a machine-proposed action can be recorded as a **mock effect**, without treating the proposal or any single check as authority. The contract and policy state the modeled constraints. Deterministic checks report evidence; judgment evaluates it. Even a mock commitment and a mock-effect record are different claims.

```text
Proposal (data)
  → Structure inspection
  → Contract, policy and evidence review
      ├─ Missing, conflicting or insufficient → Stop and record the gap
      └─ Meets the modeled criteria → Candidate judgment
           → Mock commitment and mock-effect record, if modeled
           ║ Research boundary: no real-world action
```

This is a conceptual map, not an executable pipeline. Proposal inspection checks shape. Review asks whether the supplied evidence meets the modeled criteria. A mock record describes what the model recorded, not what happened in an external system. A passing check, matching hash, or signed record is not proof of authority, correctness, or completion.

## What to write in the review

A useful review note separates the claim from the record. If all you have is a well-formed proposal, record **structure checked; authority not shown**. If the required review evidence is missing or conflicts with the declared scope, stop there. If a fictional record shows a mock effect, report only what the model recorded. The [paper walkthrough](HOWTO.md) includes all three cases and a copyable note. No setup or execution is part of it.

## Why release is on hold

| Finding | Unresolved concern |
| --- | --- |
| **H55-E01** | The final witness does not reliably bind validation and commitment to the same predecessor state. |
| **H55-E02** | The prototype does not fully enforce separation between signing roles. |

Neither finding is repaired by this documentation. Source redistribution terms for the frozen archive have not been settled.

## Separate tools and related reading

The Action Envelope Inspector is a separate offline structure checker. It is not an installer or a reduced Agentic Control runtime, and its review build is not distributed here. A valid envelope or fingerprint is never permission to act.

The [Control Draft questionnaire study](control-draft/README.md) is a separate documentation-only exploration of how eight plain-language questions could produce reviewable semantic candidates and a non-executing draft. It is not part of the frozen v0.19 runtime, does not repair the release blockers, and distributes no parser, schema, test corpus, archive, or deployable interface.

[How to review an example without running anything](HOWTO.md) · [Back to Workflows](../README.md) · [Related: the Omnifact lifecycle](../atlas/omnifact.md)
