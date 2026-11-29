# Scaffold: declare what may be built

The Scaffold is the project authority surface. Its [PROJECT.json](PROJECT.json) is the bootstrap's declared input, but a declaration is not real-world authorization.

| Part | Owns | Example |
| --- | --- | --- |
| [Basement](100_BASEMENT.md) | Workspace boundaries, registries, toolchain, evidence and packaging obligations | Pin the compiler and keep disposable outputs out of controlled zones |
| [Ground floor](200_GROUND_FLOOR.md) | Decisions, ownership, contracts, dependencies and tests | Declare the inventory contract and record a remote-discovery idea as quarantined |
| [Delivery floors](300_FLOOR_OUTLINE.md) | Groupings for proposed deliverables | Foundation and evidence floors; dependencies, not floor numbers, decide order |

Start with the [populated example](../examples/document-index/100_SCAFFOLD/README.md) before copying the empty template. `UNCONFIGURED` means all registries are empty; use `DECLARED` for a populated model. The [schema](PROJECT.schema.json) describes record shape; the compiler also checks cross-record references and consistency. IDs are ASCII tokens, independent of presentation order.

Each contract cites accepted decisions and names one owner and its resources. Each unit names its owner, phase, floor, contracts, explicit dependencies, and distinct output destinations. Map at least one positive and one negative test to each unit. A quarantined decision may be recorded but must not be referenced by a unit or contract. Human-readable notes can explain decisions; prose outside the declared input is not compiled authority.

**Handoff:** Pass the exact declaration to the [Shadow](../200_SHADOW/README.md). If a requirement is missing or contested, keep it unresolved here instead of relying on the compiler or a generator to choose for you.

[Project home](../README.md)
