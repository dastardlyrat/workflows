# MAGE Core sanitization report

Status: sanitized source subset; no activation or operational validation.

## Retained

21 source files retained; 5 explanatory files edited; eight tools unchanged. Core identity/version, schema, attachment placeholders and the OSG-3 contract are preserved.

## Excluded

- Local inventories and generated state: 12 file members.
- Machine-specific configuration: 3 file members.
- Pilot code, fixtures, outputs and nested backup: 33 file members.
- Source-specific utilities: 9 file members.
- Compiled caches: 8 file members.

Excluded payloads were not decoded or mined. Category counts come from the archive directory. Detailed exclusion names are kept in a separate private ledger and are not packaged.

## Changes

- docs/MINING_PROTOCOL.md: Remove workspace-specific wording or unnecessary attribution chronology; technical distinctions and unresolved status retained.
- docs/MAGE_CORE.md: Remove workspace-specific wording or unnecessary attribution chronology; technical distinctions and unresolved status retained.
- adapters/codex/mage-core/SKILL.md: Remove workspace-specific wording or unnecessary attribution chronology; technical distinctions and unresolved status retained.
- TODO.md: Remove workspace-specific wording or unnecessary attribution chronology; technical distinctions and unresolved status retained.
- README.md: Replace local-project history and private paths with a subset-specific, unconfigured guide and explicit validation limits.

## Limits

The subset is unconfigured. Runtime tools retain their original behavior, including project-local path and audit output when explicitly used later. Those future records require separate handling. No attachment, installation, inventory or source tool was executed for this package.

The source-declared name, version and architecture are retained. This is a bounded privacy review, not an assurance of anonymity or unrestricted publication. It is a newly prepared subset rather than a recovered copy of an earlier sanitized artifact.
