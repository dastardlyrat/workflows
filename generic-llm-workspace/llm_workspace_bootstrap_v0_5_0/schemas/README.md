# Schemas

The package uses JSON Schema Draft 2020-12 for machine-readable contracts.

- `workspace_manifest.schema.json` — exact 0.5.0 workspace manifest.
- `package_manifest.schema.json` — exact 0.5.0 package manifest.
- `tool_contract.schema.json` — 0.5.0 tool vocabulary/implementation mapping.
- `backup_manifest.schema.json` — common backup shape for supported 0.1.0, 0.2.0, 0.3.0, 0.4.0, and 0.5.0 backup versions.

The standard-library CLI performs its own strict validation and does not require a third-party JSON Schema implementation. Security path rules (Unicode normalization, platform-name collisions, traversal restrictions) are intentionally enforced in executable code rather than represented only by regular expressions in the schemas.
