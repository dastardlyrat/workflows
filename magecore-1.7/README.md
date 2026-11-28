# MAGE Core: sanitized inspection subset

Use this subset to review how MAGE Core describes project attachment, staged mining, and portability. The source declares **0.1.7-prealpha** with the **OSG-3 Overlay System Gestalt** contract; the repository folder name is not a version upgrade.

## Review in this order

| Read | What to look for |
| --- | --- |
| [Core definition](docs/MAGE_CORE.md) and [OSG-3 contract](docs/OSG3_CONTRACT.md) | Terms, responsibilities, and what attachment means. |
| [Attachment schema](schemas/mage-project.schema.json) and [blank template](templates/mage-project.json) | The data a local attachment must supply. The example intentionally contains placeholders. |
| [Mining protocol](docs/MINING_PROTOCOL.md) and [portability contract](docs/PORTABILITY.md) | Scope, staged approval, source and output boundaries, and handoff expectations. |
| [Core descriptor](mage-core.json) and [skill adapter](adapters/codex/mage-core/SKILL.md) | The retained tools and the adapter’s interface. These files do not install or activate anything. |

## Keep inspection separate from operation

No project is attached, and no mining source is configured. Before operating the tools, determine the approved project, core, input, and output directories. Mining needs a separate local configuration and clearance. The retained attachment, installation, inventory, and audit helpers may write local descriptors, inventories, or path-bearing logs when run; those future records are outside this package’s privacy review.

## What was checked

The [validation record](VALIDATION.json) reports **352 static checks**, including JSON, Python and PowerShell syntax, references, integrity, and privacy patterns. It identifies **21 retained source files**, including **eight unchanged tools**. No tool was executed, no adapter was installed, no project was attached, and no inventory was run. The subset does not establish runtime compatibility or enforce the described contracts.

The original archive and working installation were preserved. This subset omits local configuration, inventories, pilot material, generated state, caches, nested packages, and source-specific utilities. Architectural terms remain for traceability; the subset is not guaranteed anonymous.

[Sanitization report](SANITIZATION_REPORT.md) · [Source provenance](SOURCE_PROVENANCE.json) · [Checkout checksums](MANIFEST.sha256) · [Back to Workflows](../README.md)
