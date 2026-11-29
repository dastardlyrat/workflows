# Toolset Contract

The package separates **conceptual host capabilities** from operations implemented by `workspace_tool.py`.

| Operation | Purpose | CLI |
|---|---|---|
| `journal` | Append intent | `journal` |
| `todo_add` | Add active work | `todo-add` |
| `todo_update` | Change TODO lifecycle with evidence | `todo-update` |
| `note` | Append provisional/observational material | `note` |
| `log` | Append factual action evidence | `log` |
| `error_log` | Append a general error/incident record | `error-log` |
| `ai_error_log` | Append an LLM/assistant-specific error record | `ai-error-log` |
| `checkpoint` | Rebuild derived state from TODO | `checkpoint` |
| `backup` | Stream a closed-boundary snapshot of a valid workspace | `backup` |
| `preserve` | Snapshot a damaged/invalid tree before repair without normalization | `preserve` |
| `verify` | Strictly verify backup structure and bytes | `verify` |
| `restore` | Staged restore to new/empty destination | `restore` |
| `package_verify` | Verify unpacked bootstrap package | `package-verify` |
| `validate` | Validate active workspace invariants | `validate` |
| `status` | Show basic workspace status | `status` |

Conceptual operations such as host file read/list/search/edit/copy/move/delete remain host-mapped; the contract does not claim the bundled CLI implements them.

## Security semantics

- Mutating structured files use atomic replacement; append records use append+fsync.
- Backup/preserve read regular single-link files without following symlinks and stream them into ZIP.
- New snapshots self-verify against their generated sidecar and digest before reporting success.
- Backup rejects a destination that is the workspace root or an ancestor.
- Verification requires exact archive/manifest path equality and streams hashes.
- Archive paths must be portable and collision-free under NFC+casefold comparison.
- Verification applies default resource-expansion limits and rejects encrypted/unsupported-compression members.
- `--expected-sha256` pins a digest obtained through another trust channel.
- Restore has no populated-destination force mode; it stages, verifies written bytes, then promotes.
- `package-verify` rejects symlinks, unlisted files, missing files, and size/hash mismatches.

The authoritative machine mapping is `tools/tool_contract.json`.
