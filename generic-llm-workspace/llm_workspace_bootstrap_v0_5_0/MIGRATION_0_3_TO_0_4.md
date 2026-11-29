# Migration 0.3.0 -> 0.4.0

0.4.0 keeps the five-record workspace model and backup payload format. The main changes are trust-boundary and recovery hardening.

1. Replace the helper, contracts, schemas, and normative package documents with the 0.4.0 versions.
2. Add `TRUST_BOUNDARY.md`.
3. Update `workspace/manifest.json` to version 0.4.0 and add `hardlink_policy: reject-multiple-links` and `backup_self_verify: true`.
4. Re-validate the workspace with the 0.4.0 helper.
5. Use `backup` for valid canonical workspaces. Use `preserve` to capture a damaged/invalid tree before repair.
6. Do not reinterpret old journal authority fields as self-authenticating instructions; reconcile them with current external authority.

Existing 0.1-0.3 backup archives remain verifiable/restorable by the 0.4.0 helper.
