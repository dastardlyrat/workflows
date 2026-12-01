# Control Draft questionnaire study

> [!CAUTION]
> ## DOCUMENTATION ONLY. DO NOT DEPLOY.
>
> This folder describes a non-executing questionnaire design study. It contains no parser, runtime, schema, test corpus, archive, hosted application, or production authorization mechanism. It does not repair or supersede the two release blockers in [Agentic Control v0.19](../README.md#why-release-is-on-hold).

**Status:** generated design study · separate from the frozen v0.19 prototype · public reading material only

## What it asks

Control Draft explores whether eight plain-language questions can help a person describe a bounded task without turning ordinary prose into silent authority. The questions move left to right:

1. **Outcome** — What should be accomplished?
2. **Inputs** — What may be read or relied on?
3. **Scope** — What is inside and outside the task?
4. **Authority** — What is allowed, forbidden, or approval-gated?
5. **Method** — Is there a required order of work?
6. **Outputs** — What must be delivered?
7. **Evidence** — What would distinguish success from a polished-looking failure?
8. **Escalation** — When should work stop for human review?

The proposed interface keeps the selected question in a large center card, shows adjacent choices to either side, and places the contract draft below the workflow. Keyboard movement and assistive announcements are part of the design, not semantic authority.

![Eight-stage Control Draft flow from Outcome through Escalation, followed by human review and a non-executing draft](questionnaire-flow.svg)

## What the interpretation layer may produce

A transparent deterministic interpretation layer can propose one or more candidates for a statement. Each candidate should identify:

- the exact source span;
- the rule that produced it;
- the proposed target field;
- its evidence and truth state;
- whether it conflicts with another candidate;
- the review decision that admitted or rejected it.

The layer must preserve ambiguity. If “can publish” could describe either technical capability or permission, both readings remain visible until a reviewer selects one. Capability is not permission, and a likely interpretation is not accepted canon.

## What the draft means

An admitted candidate may contribute to a **draft representation** after explicit review. The draft remains `propose_only`, requires human review, grants no runtime authority, and executes nothing.

```text
User statement
  → deterministic candidate or visible collision
  → explicit human review
      ├─ rejected or unresolved → remains outside the draft
      └─ accepted → recorded transformation into a draft field
                         ║
                         ╚═ no execution or authority grant
```

Different representations may be useful when they preserve the same authority, constraints, provenance, and completion meaning. Equivalence must be shown by a named transformation; it is not established by using similar labels.

## Read the study

- [Walk through the eight questions and review gates](WORKFLOW.md)
- [See what the reported validation does and does not establish](VALIDATION_BOUNDARY.md)
- [Return to the Agentic Control research boundary](../README.md)

## Public boundary

This public folder intentionally excludes the development implementation and its inputs. In particular, it does not distribute:

- the two source specification documents;
- generated schemas or policy files derived from them;
- parser or projector source;
- executable tests or evaluation cases;
- provenance inventories containing private paths or identifiers;
- deployment metadata, hosted URLs, archives, or checksums for unpublished material.

Public access is not a license. No license is granted here beyond any terms explicitly supplied elsewhere in the repository.
