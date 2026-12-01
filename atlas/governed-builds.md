# Governed builds and action review

[Workflow atlas](README.md) · [Repository index](../README.md)

Start by naming what you need to establish: **a software specification, a build plan, an artifact generation, a semantic candidate, or a review of an action claim.** These routes separate evidence from permission, but they are independent projects, not successive stages of a bundled pipeline.

## Choose the route by its output

```mermaid
flowchart TD
  accTitle: Choose a workflow by the result you need
  accDescr: A software specification goes to the Software Stack Language example, a build proposal goes to the Three-Structure bootstrap, an artifact generation goes to Omnifact, a registered JSON request goes to offline Magic Box, and an action claim goes to a paper-only Agentic Control review. None grants permission to deploy.
  Q{"What needs to be reviewed?"}
  S["Software specification<br/>Software Stack Language"]
  B["Build proposal<br/>Three-Structure bootstrap"]
  O["Artifact generation<br/>Omnifact reference"]
  M["Semantic candidate<br/>Magic Box offline reference"]
  A["Action claim<br/>Agentic Control paper review"]
  Q -->|"what the software must do"| S
  Q -->|"what could be built"| B
  Q -->|"what was staged or committed"| O
  Q -->|"what a mock returns with evidence"| M
  Q -->|"what the evidence supports"| A
```

| Route | Inspect | Stop when |
| --- | --- | --- |
| [Software Stack Language](../software-stack-language/README.md) | A written account of intent, components, constraints, and operating steps. The validator checks the structure of those documents. | Someone claims the software exists, behaves as written, or matches another implementation. No license is supplied with the example. |
| [Three-Structure Generative Build](../three-structure-generative-build/README.md) | The normalized Scaffold, the derived Shadow blueprint, and the blocked queue. The bootstrap does not emit product code to the Building. | A declaration or dependency is unresolved, or someone treats a compiled blueprint as permission to emit or promote. |
| [Omnifact lifecycle](omnifact.md) | The difference between a resolved plan, a staged candidate, a committed generation, and a separately reviewed recovery. | A grant is missing, verification fails, or recovery evidence does not support admission. A commit is not permission to publish. |
| [Magic Box offline reference](../magic-box/README.md) | A registered JSON operation, its candidate response, and schema, identity, and evidence membership checks. | Someone needs semantic admission, independent authorization, or live execution. Passing structure checks does not establish truth. |
| [Agentic Control paper how-to](../agentic-control/HOWTO.md) | The difference between a well-formed proposal, evidence supporting a modeled judgment, and a record of a mock effect. | Evidence is missing, or the claim is about real authorization or completion. **Research only; do not deploy.** |

## Worked example: Local Library Checkout

Read the [reference stack](../software-stack-language/examples/library-checkout/REFERENCE_STACK.md) to see how a simple circulation system is described before any code is built. The example declares what librarians can do, what records the system keeps, and what it leaves out, such as fines and networking. A structural pass says the specification covers its required parts. Showing that a checkout or return actually works would require an implementation and separate behavioral evidence. This is a project-local MAGE example, not MAGE Core canon or a required input to Three-Structure.

## Worked review: “The plan validated, so the action is approved”

Imagine a handoff that includes a build blueprint and a note reading “checks passed.” Nothing is run in this exercise. Ask which check was performed and what it can support before accepting the note.

```mermaid
flowchart TD
  accTitle: What passing evidence can support
  accDescr: Identify the exact record, then report only the corresponding planning, artifact integrity, offline candidate, or mock-effect claim. If the scope is missing, keep the claim open. None establishes authority for a real action.
  R["Identify the check, its scope and its record"]
  Q{"What can you actually inspect?"}
  B["A build plan<br/>Record planning status only"]
  O["An artifact check<br/>Record the exact verified claim"]
  M["A semantic candidate<br/>Report only check scope"]
  A["A paper mock record<br/>Report no real effect"]
  H["No adequate record<br/>Leave the claim open"]
  R --> Q
  Q -->|"blueprint"| B
  Q -->|"scoped artifact evidence"| O
  Q -->|"structured offline response"| M
  Q -->|"fictional effect record"| A
  Q -->|"unclear or missing"| H
```

A successfully compiled blueprint can support a **planning** claim. It cannot attest that product files were generated. An artifact hash can support an **identity** claim, not a claim that the artifact is authorized or correct. A schema-valid Magic Box result supports a **candidate** claim only. Matching evidence IDs show that the reference exists, not that it entails the result. A paper mock record can support **only the modeled result**. If the handoff cannot name its check or supply its record, preserve what was received and ask for the missing evidence. Do not substitute a check from another route.

For the implementation boundary, see the [master build guide](../three-structure-generative-build/000_MASTER_BUILD_GUIDE.md). For the public research limitations, see the [Agentic Control warning](../agentic-control/README.md#why-release-is-on-hold).
