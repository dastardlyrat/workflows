# Historical migration: 0.1.0 to 0.2.0

This file is retained for provenance. For the current release, also read `MIGRATION_0_2_TO_0_3.md`.

# Migration from 0.1.0 to 0.2.0

Do not overwrite the only 0.1.0 workspace in place.

1. Create and verify a 0.1.0 backup with the original tool.
2. Preserve the original workspace and source package unchanged.
3. Initialize a separate 0.2.0 project root with the 0.2.0 helper.
4. Copy historical intent, log, notes, and TODO content deliberately into the new workspace, retaining provenance.
5. Normalize TODO rows into the 0.2.0 Active/Completed tables and append a migration note to Status history when statuses are transformed.
6. Record the migration in `LOG.md` and `NOTES.md`.
7. Run `validate` on the new workspace.
8. Create and verify a 0.2.0 backup.
9. Restore that backup into another fresh location and validate it before promotion.

## Relevant compatibility changes

- Backup manifest field is canonically `source_name` (matching the 0.1.0 executable behavior rather than its mismatched template).
- Workspace manifests now carry the full backup policy and status enum whether created by `init` or shipped in the package.
- TODO IDs are unique; `DONE` requires evidence; status transitions are recorded.
- Backup rejects symlinks and excludes the selected backup directory.
- Verification rejects traversal paths, duplicate ZIP names, unmanifested extra payload files, size/hash mismatches, and bad companion digests.
- Restore materializes only verified manifest-listed files.
- Internal authority/precedence and JSON Schemas are explicit.
