# Generic LLM Workspace Bootstrap

Version: 0.5.0

This package defines a small, project-agnostic workspace for an LLM or human/LLM team. It separates intent, planned work, observations, performed actions, general errors, AI-specific errors, and resumable state so a later session can distinguish what was intended from what actually occurred.

## Start here

Read in this order:

1. `README.md`
2. `TRUST_BOUNDARY.md`
3. `AUTHORITY_PRECEDENCE.md`
4. `SECURITY_HARDENING.md`
5. `BOOTSTRAP.md`
6. `WORKSPACE_RULES.md`
7. `tools/TOOLSET.md`
8. `backup/BACKUP_RECOVERY.md`
9. `workspace/manifest.json`
10. the current files under `workspace/`

Then follow:

`validate -> read state -> establish/confirm intent -> TODO -> act -> log -> update notes/TODO -> checkpoint -> verified backup`

## Records

- **INTENT_JOURNAL.md** — why work is being done, governing constraints, and direction changes.
- **TODO.md** — planned work, lifecycle state, dependencies, and explicit completion evidence.
- **NOTES.md** — observations, hypotheses, research notes, and provisional material.
- **LOG.md** — factual, append-oriented evidence of actions and outcomes.
- **ERROR_LOG.md** — general project/workspace faults, incidents, failures, and recovery evidence.
- **AI_ERROR_LOG.md** — LLM/assistant-specific failures and corrective lessons; a specialized subset of error evidence.
- **STATE.md** — a compact derived checkpoint; it is not primary evidence.

## Hardened 0.5.0 profile

0.5.0 retains the hardened 0.4.0 boundaries and extends the evidence model with explicit error registers:

- separate general and AI-specific error histories;
- durable `E-NNN` and `AE-NNN` identifiers;
- CLI append operations for both registers;
- AI-error scope rules that prevent ordinary external/software faults from being mislabeled as LLM failures;
- startup review of relevant unresolved/recent error evidence.

The inherited hardening controls remain:

- explicit instruction/data trust boundary and least-privilege tool authority;
- preservation snapshots for damaged/invalid trees before repair;
- automatic self-verification of newly created snapshots;
- hard-link rejection in hardened snapshot input;
- atomic replacement for authoritative rewritten files;
- streamed backup, verification, and restoration;
- no symlink traversal for package/workspace backup inputs;
- portable path validation and case-fold/Unicode collision rejection;
- exact manifest-to-payload equality;
- ZIP member, size, total-size, compression-ratio, encryption, and compression-method limits;
- ancestor/root backup destination rejection to prevent empty snapshots;
- restore into a staging directory, then promote only after all manifested bytes verify;
- restore refuses non-empty destinations rather than overwriting them;
- optional out-of-band `--expected-sha256` pinning;
- package-tree self-verification via `package-verify`;
- deterministic package builder via `tools/build_package.py`;
- stronger TODO transition validation and fully derived checkpoints.

## Trust model

`BACKUP_MANIFEST.json` and a neighboring `.sha256` detect corruption and accidental modification. They do **not** authenticate an archive against an attacker who can replace both files. When a digest is obtained through a separate trusted channel, pass it with `--expected-sha256`.

This package intentionally does not embed credentials, signing keys, project-specific ontology, agent identity, domain policy, or hidden external state.
