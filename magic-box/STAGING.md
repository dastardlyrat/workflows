# Public release staging — v0.8.0

Status: incomplete source transfer; documentation-only draft.

Prepared archive: magicbox-v0.8.0-public.zip
SHA-256: 244d7888fc8b6c7011605a50c98481145fb1618eadeabc0e768190d8128d1a0a

The archive contains 60 files. Its original source release was preserved and the original source manifest verified. Runtime code, schemas, operation definitions, fixtures, simulation, tests, dependency declaration, and full boundary specification are unchanged. Historical private working records and superseded README instructions are excluded. Selected Build 8 verification records and a regenerated public manifest are included. Pattern screening is not a comprehensive secret audit.

## Verification

| Check | Result |
| --- | --- |
| Original Build 8 regression methods | 124/124 across separate module runs |
| Original scripted simulation | 34/34 |
| Original fault matrix | 128/128 |
| Public-copy smoke test | completed, candidate authority |
| Public-copy boundary suite | 13/13 |
| Public archive integrity and manifest | pass |
| Live API calls | 0 |

The original combined regression run was interrupted. No complete public-copy regression rerun or independent attestation is claimed.

## Before merging

- Transfer the prepared public ZIP or its extracted, verified source tree.
- Verify archive digest and internal manifest after transfer.
- Ensure repository documentation links resolve and update the root project index.
- Review disclosure and licensing scope; do not enable live execution.
- Keep the original private release and historical records separate.

No source package is attached to this draft. Do not treat the documentation-only branch as a complete release.
