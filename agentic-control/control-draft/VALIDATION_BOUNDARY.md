# Control Draft validation boundary

[Control Draft study](README.md) · [Question walkthrough](WORKFLOW.md) · [Agentic Control](../README.md)

## Reported development snapshot

A private development snapshot dated 2026-12-01 reported:

- 28 of 28 portable parser evaluations passing;
- 28 of 28 hardening-harness checks passing;
- desktop and narrow-screen layout review;
- left-to-right stage movement and synchronized draft review;
- keyboard movement with Left, Right, Home, and End;
- assistive announcements for the selected and adjacent stages.

No implementation, harness, test corpus, archive, immutable source identifier, or reproduction package is distributed in this public folder. A public reader therefore cannot reproduce those counts from this documentation alone. Treat them as a bounded report about a private snapshot, not as public attestation or a current release guarantee.

## What the reported checks covered

The development report described checks for:

- deterministic candidate generation on enumerated examples;
- exact source-text retention and source-span handling;
- visible ambiguity and authority conflicts;
- explicit human admission before draft projection;
- candidate-level transformation provenance;
- separation between the browser draft and an authoritative contract schema;
- local asset integrity and the documented workflow layout.

These are different claims. A parser example can test one interpretation rule. A provenance check can test whether a projected field traces to an accepted candidate. A layout review can test whether controls remain usable at specified viewport sizes. None substitutes for the others.

## What the checks do not establish

The reported checks do not establish:

- universal natural-language understanding;
- correctness outside the enumerated rule set;
- conformance to an authoritative Agentic Control schema;
- authentication, persistence, authorization, or runtime enforcement;
- security against hostile input or integration attacks;
- legal authority to redistribute the source specifications or derived implementation;
- repair of Agentic Control findings H55-E01 or H55-E02;
- permission to deploy or connect the study to real effects.

## Public release gates that remain closed

Before publishing executable material, require a separate review that resolves at least:

1. source and derived-work redistribution rights;
2. an explicit license for the material selected for release;
3. removal of private paths, hosted identifiers, source-document fingerprints, and deployment metadata;
4. tests that run from a clean public-only checkout without private sibling dependencies;
5. a threat review appropriate to any proposed runtime surface;
6. an explicit decision about whether the work remains a design study or becomes a separately governed implementation.

Until those gates are resolved, the strongest public claim is: **documentation describes a non-executing questionnaire design and reports bounded private-snapshot checks.**
