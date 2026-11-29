# Master build guide

```
outer control plane: naming | ordering | packaging | lifecycle | evidence
  100_SCAFFOLD  (declarative authority)
      | accepted, immutable snapshot
  200_SHADOW    (normalization, prototype, validation, generation)
      | approved, sealed emission packet
  300_BUILDING  (generated implementation, tests, release candidates)
      | independent acceptance and promotion
```

Scaffold contains the basement (workspace, registry, toolchain, packaging services), ground floor (project decisions, authority, contracts and tests), and an outline of delivery floors. Floors group deliverables; explicit dependencies determine ordering. Shadow contains the generative counterpart, not a second source of product decisions. Building owns no design authority. Feedback returns to the owning layer; no direct product patches.

## Sequence

1. Inventory input, resolve or quarantine uncertainty, record accepted authority and immutable snapshot.
2. Compile declared records, rejecting duplicates, unknown references and cycles. Derive deterministic ordering and one primary owner per generation unit.
3. Bind each unit to accepted decisions, contracts, dependencies, output paths and tests. Verify actual entry gates separately.
4. Prototype in a disposable Shadow zone; independently assess behavior, denial, determinism and boundary compliance.
5. Seal an approved packet against the complete input, compiler, generator, template, dependency and test evidence digests. A digest alone is not authorization.
6. Emit only to declared Building destinations through a reviewed adapter; independently verify file inventory and contents. Never promote prototype code by copying it.
7. Compile or otherwise validate for the target, run required positive and negative tests, establish reproducibility and rollback, then independently approve promotion.

This release implements steps 1–2 for structured input and the blocked planning part of step 3. Steps 4–7 are contracts, not executable capabilities. Neither accepted records nor compile success grant permission to emit.
