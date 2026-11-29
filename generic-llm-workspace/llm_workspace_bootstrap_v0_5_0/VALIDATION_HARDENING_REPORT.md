# Validation and Hardening Report

Reviewed input: `generic_llm_workspace_bootstrap_v0_3_0_hardened.zip`

Input SHA-256: `9c621ff7d494f38863d3d6345e4503bc3bc9dbb83b4ac72c87164fbed779dac7`

Hardened output profile: `0.4.0`

## Baseline 0.3.0 validation

Observed checks:

- ZIP opened successfully and contained 34 members.
- No absolute paths or `..` traversal members were present.
- No ZIP symlink members were present.
- `PACKAGE_MANIFEST.json` matched the unpacked declared payload exactly; all declared size/SHA-256 values matched.
- `workspace/manifest.json`, `tools/tool_contract.json`, `PACKAGE_MANIFEST.json`, and the backup-manifest template validated against their shipped JSON Schemas.
- `python tools/workspace_tool.py package-verify .` returned `VALID` on the unpacked baseline.
- Static review found no shell execution in `workspace_tool.py`. The 0.3 package builder used a local Python subprocess only to invoke package verification.
- The deterministic-builder regression test passed when run in isolation. A combined test invocation in the audit environment hit the execution timeout while entering that test; therefore the combined invocation is not counted as a functional pass or failure.

## Hardening gaps identified

### 1. Instruction/data authority boundary

The baseline precedence model could be read as allowing authority recorded inside an intent entry to function as authority. For an LLM workspace, this is too permissive because imported/project content may contain prompt-like text. 0.4.0 makes workspace/imported/retrieved content data by default and states that it cannot self-grant authority.

### 2. Damaged-state preservation gap

Canonical `backup` first validates the workspace. This correctly prevents blessing an invalid workspace as canonical, but it also means `backup` cannot perform the recovery procedure's first preservation step when the workspace itself is damaged. 0.4.0 adds `preserve`, which snapshots the bytes without semantic normalization while retaining the same path/link/hash/archive checks.

### 3. Snapshot completion assurance

0.3.0 creates an archive and sidecar but does not automatically run the verifier before reporting backup creation. 0.4.0 self-verifies every newly created backup/preservation snapshot before success is reported.

### 4. Filesystem-boundary hardening

0.4.0 rejects multiply-linked files from hardened snapshots, rejects symlink project roots consistently across workspace commands, and hardens append/rewrite targets against symlink/non-regular targets.

### 5. Restore stream bound

0.4.0 aborts a restore member immediately if streamed output exceeds the manifested size, in addition to the pre-extraction ZIP metadata limits and final hash/size checks.

### 6. Package-builder isolation

0.4.0 removes subprocess verification from the package builder, rejects output inside the package source tree, uses a unique temporary output, atomically promotes the ZIP, atomically writes the checksum sidecar, and suppresses bytecode generation during in-process verification so the source tree remains closed.

## 0.4.0 validation performed

Observed smoke tests:

- source-tree `package-verify`: `VALID`;
- all four shipped JSON artifacts validate against their 0.4.0 schemas;
- initialize -> validate -> backup -> automatic self-verify -> explicit verify -> staged restore -> validate: passed;
- damaged manifest: canonical backup rejected as intended;
- damaged manifest: `preserve` created a self-verified snapshot; restore reproduced the invalid bytes; restored workspace remained invalid as intended;
- symlink project root: validation rejected;
- multiply-linked file: hardened backup rejected;
- deterministic package build: two independently built ZIPs were byte-identical in the audit environment.

## Residual limitations

- No signature/key-management system is bundled. SHA-256 becomes an authenticity/tamper-resistance anchor only when the expected digest is obtained through a separately trusted channel.
- No multi-process transactional locking is supplied.
- A privileged local actor can still alter files between separate invocations.
- Backups cover only bytes inside the selected project tree; external services, credentials, databases, and unexported chat/account state require separate handling.
- Hard-link rejection is deliberately conservative and may require copying a legitimate linked file to an ordinary single-link file before snapshotting.
- The package cannot make arbitrary human/LLM prose intrinsically trustworthy; the trust-boundary rules govern how such content is interpreted.
