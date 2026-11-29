# Backup and Recovery

## Backup output

The canonical helper creates a timestamped ZIP, `BACKUP_MANIFEST.json` inside it, SHA-256/size metadata for every payload file, and a neighboring `<archive>.sha256` file.

Backups are streamed and self-verified before success is reported. Workspace symlinks and multiply-linked files are rejected. The default `backups/` tree is excluded; a custom in-workspace backup directory is also excluded. Root/ancestor destinations are rejected.

## Preserve damaged/invalid state

Canonical `backup` requires a valid workspace. If the project may already be damaged, preserve it without normalizing it:

```bash
python tools/workspace_tool.py preserve ROOT
```

The preservation snapshot receives the same safe-path, link, exact-manifest, hash, and self-verification controls as a normal backup, but workspace semantic validation is skipped. A restored preservation snapshot may therefore remain intentionally invalid until repaired.

## Verify

```bash
python tools/workspace_tool.py verify BACKUP.zip --require-sidecar
```

A valid archive must have unique safe portable paths, no symlink/encrypted members, supported compression, bounded expansion, an exact payload/manifest match, and matching payload size/SHA-256 values.

For a digest obtained independently:

```bash
python tools/workspace_tool.py verify BACKUP.zip --expected-sha256 <digest>
```

The sidecar alone is not an authenticity mechanism.

### Default resource limits

- `--max-members 10000`
- `--max-file-bytes 2147483648`
- `--max-total-bytes 17179869184`
- `--max-ratio 1000`

Raise limits only for known-trusted archives that legitimately require them.

## Restore

```bash
python tools/workspace_tool.py restore BACKUP.zip /path/to/new-copy --require-sidecar
```

The destination must be absent or empty. Restore uses a sibling staging directory, materializes only manifest-listed files, verifies the bytes written, and promotes the stage only after successful completion. There is no destructive `--force` mode in the hardened profile.

## Recovery sequence

```text
1. Stop destructive edits.
2. Preserve the damaged workspace with `preserve` (or an equivalent byte-preserving external copy).
3. Select a plausible backup.
4. Verify it; pin an independently known SHA-256 when available.
5. Restore into a new/empty location.
6. Validate the restored workspace with the version-appropriate tool.
7. Inspect STATE, TODO, LOG, and key artifacts.
8. Compare restored and damaged states.
9. Recover newer valid work deliberately.
10. Promote only after inspection.
11. Log recovery and create a new verified backup.
```

A workspace backup cannot preserve remote systems or external state unless those bytes were first exported into the project root.
