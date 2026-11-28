# Portability contract

## One core, thin attachments

The authoritative MAGE core should exist once. A host project receives a small descriptor rather than a copied, silently diverging core. The descriptor pins the core path and version so upgrades are explicit.

## Discovery order

Tools and the Codex adapter discover MAGE in this order:

1. `<project>\.mage\project.json`;
2. an explicitly supplied descriptor path; or
3. an explicitly supplied MAGE core path.

Do not crawl parent directories beyond the declared project root or search unrelated user directories for configuration.

## Attachment behavior

`tools/Attach-MageCore.ps1`:

- resolves and validates the project and core paths;
- creates `.mage` if absent;
- writes a version-pinned descriptor;
- refuses silent overwrite; and
- does not modify project source, existing instructions, or dependency manifests.

## Codex availability

The canonical skill is `adapters/codex/mage-core`. It may be installed or linked into the user Codex skills directory so any Codex project can invoke `$mage-core`. The skill is an adapter, not the source of authority: it reads the attached project's descriptor and the versioned core contract.

## Upgrade rule

An attached project's `core.version` is a pin. If the live core version differs, report the mismatch and require an explicit attach/upgrade operation. Never claim compatibility merely because a newer core exists.

