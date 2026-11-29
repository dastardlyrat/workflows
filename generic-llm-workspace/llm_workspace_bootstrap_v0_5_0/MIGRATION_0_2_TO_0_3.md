# Migration: 0.2.0 to 0.3.0

0.3.0 is a hardening release. Do not overwrite an active 0.2 workspace in place without a verified backup.

## Recommended process

1. Back up the 0.2 project with the 0.2 helper and verify the archive.
2. Preserve the 0.2 package and project unchanged as provenance.
3. Initialize a fresh 0.3 workspace.
4. Copy or transform project-specific historical records deliberately.
5. Replace `workspace/manifest.json` with the 0.3 canonical manifest only after record compatibility is checked.
6. Validate with the 0.3 helper.
7. Record migration intent, actions, exceptions, and evidence.
8. Create and verify a 0.3 backup.

## Behavioral changes

- TODO IDs are restricted to `T-` plus at least three digits.
- `BLOCKED` requires a concrete blocker; `CANCELLED` requires a reason.
- checkpoints no longer accept caller-supplied completed/open/blocked summaries; those sections are derived from TODO state.
- restore no longer supports destructive `--force` into a populated destination.
- ZIP paths are subject to portable-name and case-fold/Unicode collision checks.
- archive verification has resource-expansion limits.
- `--expected-sha256` can pin an out-of-band archive digest.
- `package-verify` validates an unpacked package against `PACKAGE_MANIFEST.json`.
- backup/verify/restore payload IO is streamed.
