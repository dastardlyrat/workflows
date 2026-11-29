# How to review Agentic Control without deploying it

> [!CAUTION]
> **RESEARCH ONLY. DO NOT DEPLOY.** This is a paper walkthrough. It requires no installation, keys, accounts, tools, or services. Do not translate the example into an executable action. Both release blockers described in the [README](README.md#why-release-is-on-hold) remain open.

**Goal:** Decide what a piece of evidence actually supports: a well-formed proposal, a supported judgment inside a model, or a record of a mock effect. These are not interchangeable.

## 1. Write down a fictional proposal

Use only made-up values. The following object is illustrative, not an instruction, approval, or test vector from the frozen prototype:

```json
{
  "principal": "demo-reviewer",
  "effect": "inspect",
  "resource": "demo:paper-note",
  "cost": 1
}
```

At this stage you can check the field names and types. Do not infer that the principal exists, controls the resource, or has permission to inspect it. A fingerprint would identify the proposal's contents within a named format; it would not settle any of those questions.

## 2. Separate the evidence from the claim

Imagine a fictional review card with a shape check, a stated policy scope, and a required review record. Walk all three routes by hand. These are **reader labels**, not prototype return codes or observed test results.

| Paper scenario | What to write in the review | What to do next |
| --- | --- | --- |
| The proposal is malformed or incomplete | **Structure does not check out.** | Stop. Record the missing or invalid field. |
| The shape checks out, but the required review record is missing or contradicts the stated scope | **Evidence does not support the modeled judgment.** | Stop. Record the gap or conflict without assuming it can be waived. |
| The fictional records agree and a mock-effect record is shown | **The model recorded a mock effect.** | End the exercise. Do not report real authorization, execution, or completion. |

## 3. Capture a short review note

Copy this into your own notes and fill it in. Mark missing information `NOT_SHOWN` rather than assuming it was checked.

```text
Claim being reviewed:
Evidence shown:
Evidence missing or conflicting:
What the evidence supports:
What it does not support:
Disposition: STOP / MORE EVIDENCE NEEDED / MOCK RECORD ONLY
```

For the missing-record scenario, the disposition is **MORE EVIDENCE NEEDED**, not “approved pending review.” For the third scenario, **MOCK RECORD ONLY** is the strongest claim the paper example supports.

## 4. Stop at the research boundary

Do not try to fix a missing record by connecting a service, using a real credential, or supplying a real account. Use the [release blockers](README.md#why-release-is-on-hold) to understand why the research does not clear deployment. If you need the broader distinction between planning, commitment, and admission, see the [Omnifact lifecycle](../atlas/omnifact.md).

[Back to the Agentic Control README](README.md)
