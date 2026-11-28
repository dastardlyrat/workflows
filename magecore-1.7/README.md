# MAGE Core sanitized subset

This package retains the source-declared MAGE Core version **0.1.7-prealpha** and its **OSG-3 Overlay System Gestalt** contract. It is a source-derived, sanitized subset for inspection and controlled reuse. It is not an attached environment or an operational/security validation of the core.

The original archive and working installation were not changed. Local inventories, configurations, pilot material, generated state, caches, nested packages and source-specific utilities are excluded. MAGE and the architectural terminology are retained for traceability; sanitization is not a guarantee of anonymity or unlinkability.

## Contents

- [mage-core.json](mage-core.json): source identity, version, contract and retained tool references.
- [Core definition](docs/MAGE_CORE.md), [OSG-3 contract](docs/OSG3_CONTRACT.md), [mining protocol](docs/MINING_PROTOCOL.md) and [portability contract](docs/PORTABILITY.md).
- [Project schema](schemas/mage-project.schema.json) and [unconfigured attachment template](templates/mage-project.json).
- [Skill adapter](adapters/codex/mage-core/SKILL.md) and eight general attachment, validation, installation, inventory and audit tools.
- [Sanitization report](SANITIZATION_REPORT.md), [provenance](SOURCE_PROVENANCE.json), [validation](VALIDATION.json) and MANIFEST.sha256.

## Configure before use

No project is attached and no mining source is configured. The attachment template intentionally uses placeholders. Do not infer permission to inventory a source from the presence of a tool or from a historical stage label.

Review the contracts and the exact project/source/output boundaries. Supply an explicitly approved project and core directory before considering attachment. Mining requires a separately prepared local configuration and staged approval under the mining protocol; the original local configuration files are not included.

The retained tools are unchanged from the archive. If used later, they can create project descriptors, local outputs and path-bearing audit records as part of their documented operation. Protect those generated records separately; this package's privacy review does not cover future runtime data.

For an explicitly approved attachment operation, the source tools provide these PowerShell entry points. Replace the placeholder with the reviewed local project directory; these commands were not run while preparing this package:

```powershell
pwsh -NoProfile -File ./tools/Attach-MageCore.ps1 -ProjectPath "<project-directory>"
pwsh -NoProfile -File ./tools/Test-MageCore.ps1 -ProjectPath "<project-directory>"
```

The installation helper can link the adapter into a skills directory and is not invoked automatically. No script should be executed merely because its instructions are present in this archive.

## Validation boundary

The package checks retained-text privacy patterns, JSON parsing, Python AST parsing, PowerShell syntax parsing when available, internal references, retained tool identity, archive integrity and preservation. They do not run MAGE scripts, attach a project, collect an inventory or repeat historical operational claims. See VALIDATION.json for actual results.

Source claims, user-declared terminology, proposals and unresolved architectural questions remain labelled in the retained contracts. This subset does not admit new canon, prove independent enforcement or establish runtime compatibility. It is distinct from any previously documented sanitized release.
