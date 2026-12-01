# Software Stack Language Generalization — Test Report

**Date:** 2026-11-29  
**Status:** `DEMONSTRATED_IN_THIS_WORK` for the bounded structural checks recorded here  
**Project:** `software-stack-language`  
**MAGE:** `0.1.7-prealpha`  
**Contract:** `OSG-3`  
**Canon status:** example only; not admitted into MAGE Core canon

## 1. Approved scope

The user approved a software-only generalization of the earlier example, rejected the previous metaphorical generalized names, authorized selection of appropriate software-native names, approved a library checkout example, and directed that the result remain an example.

The resulting views are:

- System Intent;
- Component Orchestration;
- Constraint and Policy Model; and
- Operational Workflow.

The scope included human-readable documents, templates, one library-checkout example, a dependency-free structural validator, bounded tests, and this report. It excluded Workbench mining, corpus parsing, databases, external dependencies, application-code generation, deployment, publication, and MAGE canon admission.

## 2. Produced structure

The language defines nineteen stable requirements, `SWSTACK-001` through `SWSTACK-019`, spanning identity, purpose, provenance, authority, users, inputs, state, components, interfaces, workflows, constraints, validation, outputs, failures, equivalence, operational boundary, audit/recovery, acceptance evidence, and exact-backup posture.

A completed package contains six documents:

1. `REFERENCE_STACK.md`;
2. `SYSTEM_INTENT.md`;
3. `COMPONENT_ORCHESTRATION.md`;
4. `CONSTRAINT_POLICY.md`;
5. `OPERATIONAL_WORKFLOW.md`; and
6. `EQUIVALENCE_CROSSWALK.md`.

The reference stack controls. Supporting views are complementary, not independent authorities.

## 3. Positive validation result

The approved library-checkout example passed structural validation:

- required files: 6;
- files read: 6;
- required stack elements: 19;
- missing elements: 0;
- duplicate crosswalk rows: 0;
- unresolved template markers: 0;
- validation errors: 0.

The MAGE project attachment also passed with no warnings or errors.

## 4. Test suite

Nine deterministic standard-library tests passed:

1. public documents use the selected software-native names;
2. reference and crosswalk templates cover all nineteen elements;
3. the complete library example is structurally valid;
4. a missing required document is rejected;
5. an unresolved template marker is rejected;
6. a missing reference requirement heading is rejected;
7. a missing assigned view element is rejected;
8. a duplicate crosswalk row is rejected; and
9. an unknown stack identifier is rejected.

The final run reported `Ran 9 tests` and `OK`.

## 5. Naming decision validation

A case-insensitive bounded scan of `README.md`, `docs/`, `templates/`, and `examples/` found none of the rejected metaphor names. The generalized public language consistently uses System Intent, Component Orchestration, Constraint and Policy Model, and Operational Workflow.

This check does not apply to the private decision record, which necessarily records what was rejected and why.

## 6. Key artifact hashes

| Artifact | SHA-256 |
|---|---|
| `docs/SOFTWARE_STACK_SPECIFICATION.md` | `67C6E1A5488C45F0BA0E700365E0A215F1DC0F4C8810F7EEA0A6F8959F0704DF` |
| `docs/AUTHORING_GUIDE.md` | `B095AF1D1CFC5EE5B56411B6829C028205FBE40C7C753A71934A2CD454A80D0A` |
| `docs/VALIDATION_RULES.md` | `64B8FD321B2D02423AF23F3D987EB994BE824C5CE828BAF823AB997C1C41A410` |
| `templates/REFERENCE_STACK.md` | `3C120AAC50BEEA5391B01E549362C61FAEEF4FD24508AABF6FF396137D562204` |
| `templates/EQUIVALENCE_CROSSWALK.md` | `05EB0C817252BA4F2D165540F56C34C7B490C4926F41D8F45E83676A01174EEB` |
| `examples/library-checkout/REFERENCE_STACK.md` | `1AA5374ECFC269657607F0E9575BE61CB4C9DE9B509EE66E9F585DFDCBB77C48` |
| `examples/library-checkout/EQUIVALENCE_CROSSWALK.md` | `32526AEFE47B5DE943E93DE7768CCFBA1810CB81AC2EE30D25FBEBE842526912` |
| `tools/validate_stack_package.py` | `D08969540C05383A7DEA541C85E81F5D188349748F7E4135DDC4C042BE5C1F6F` |
| `tests/test_validate_stack_package.py` | `A06E988C7DDB561C68899C96AA6D3A67ED52F66F6D5CE0DFE4DDB26538F05A3B` |
| `tests/test_project_language.py` | `C4823F118C240E2F8EF83369D87219692B2C2434E850501388268E34F3287F64` |

## 7. Proof boundary

The following are demonstrated within this work:

- a valid thin MAGE attachment;
- a human-readable software-only stack language with nineteen explicit elements;
- reusable templates using software-native names;
- one complete library-checkout example;
- deterministic acceptance of the valid example;
- deterministic rejection of selected structural defects; and
- absence of the rejected names from the generalized public materials.

The following are not demonstrated:

- that the nineteen-element language is complete for every class of software;
- that the proposed library policies are suitable for a real library;
- that the documents are semantically unambiguous to every reviewer;
- that any library checkout application has been implemented;
- behavioral equivalence of any implementation;
- production security, privacy, performance, accessibility, or compliance;
- exact source or binary recovery; or
- acceptance into MAGE canon.

## 8. Next gate

The next material scope would require separate production approval. Possible next scopes include human review and revision of the language, use of the templates for another software example, generation of an implementation from the library stack, or proposal of selected concepts for MAGE canon admission. None is authorized by this report.
