# Migration 0.4.0 -> 0.5.0

0.5.0 adds two canonical append-oriented records:

- `workspace/ERROR_LOG.md`
- `workspace/AI_ERROR_LOG.md`

Migration steps:

1. Preserve or back up the 0.4.0 workspace.
2. Add both record files using the 0.5.0 templates.
3. Add `error_log` and `ai_error_log` to `workspace/manifest.json`.
4. Change the workspace manifest version to `0.5.0`.
5. Review prior operational logs and notes only for clearly documented errors. Do not invent historical errors merely to populate the new registers.
6. When a documented historical error was specifically caused by LLM/assistant behavior, create an `AE-NNN` record and cross-reference the corresponding `E-NNN` record where appropriate.
7. Validate the migrated workspace with the 0.5.0 tool.

The new files are historical evidence stores. They do not change authority precedence or turn an error report into governing instruction.
