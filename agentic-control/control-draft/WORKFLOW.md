# Walk through the Control Draft questions

[Control Draft study](README.md) · [Validation boundary](VALIDATION_BOUNDARY.md) · [Agentic Control](../README.md)

> [!CAUTION]
> This is a paper walkthrough. Do not connect the questions to real tools, credentials, accounts, or irreversible actions.

## Move from intent to a reviewable draft

The workflow is left to right, but answers are not promoted merely because every box has text. Each answer first becomes source material. Deterministic rules may then propose candidates. A person reviews those candidates before any accepted transformation appears in the draft.

| Stage | Ask | Keep visible during review |
| --- | --- | --- |
| Outcome | What should be accomplished, and why does it matter? | Desired state, secondary goals, and non-goals |
| Inputs | What may be read or relied on? | Named sources, provenance, and precedence when sources disagree |
| Scope | What is inside and outside the task? | Included and excluded systems, files, environments, and decisions |
| Authority | What is allowed, denied, or approval-gated? | Capability, permission, prohibition, obligation, and human approval as separate claims |
| Method | Is there a required order? | Dependencies, checkpoints, and deliberately flexible steps |
| Outputs | What must be delivered? | Artifact, format, destination, and required evidence |
| Evidence | What proves the result is acceptable? | Machine checks, human acceptance, and limits of each check |
| Escalation | When must work stop? | Ambiguity, conflict, missing access, irreversible change, and unverifiable evidence |

## Review a fictional statement

Suppose a fictional answer says:

```text
The agent can publish the report after review.
```

Do not silently convert that sentence into a permission. A review should separate at least these possible claims:

| Candidate | What it could mean | Review status |
| --- | --- | --- |
| Capability | The modeled agent has a publishing mechanism. | Proposed, not established by the sentence alone |
| Permission | Publishing is allowed. | Ambiguous; requires an explicit authority decision |
| Approval rule | A reviewer must approve before publication. | Proposed; the reviewer and approval evidence are still unspecified |

If the reviewer selects only the approval-rule interpretation, the draft should not invent a publishing permission. If no permission is admitted, default deny remains in force.

## Record the transformation

For every accepted candidate, record enough information to trace the semantic change:

```text
Source reference:
Exact source span:
Candidate identifier:
Proposed target field:
Semantic change:
Reviewer decision:
Unresolved conflict:
```

One source statement can produce several candidates, but each admitted candidate needs its own transformation record. A compact interface may group the records visually; it must not erase their individual provenance.

## Decide whether the draft is ready for review

A draft can be structurally complete while still being unsafe or unauthorized. Before describing it as ready for human review, ask:

- Are critical questions answered or explicitly unresolved?
- Does every accepted field trace to an admitted candidate and source span?
- Are allow, deny, obligation, and approval rules mutually consistent?
- Does every obligation have the permission needed to perform it?
- Are success checks scoped to claims they can actually support?
- Are stop conditions preserved?

Passing these questions would support only a **reviewable draft** claim. It would not establish deployment readiness, permission to act, or completion in an external system.
