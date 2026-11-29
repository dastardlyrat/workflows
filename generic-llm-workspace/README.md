# Generic LLM Workspace Bootstrap — 0.5.0 Hardened

A project-agnostic, filesystem-based workflow for preserving intent, task state, observations, performed actions, general errors, AI-specific errors, and resumable checkpoints. The Python utility implements local record handling and manifested backup, preservation and staged restoration; no LLM runtime or external host integration is bundled.

- [Original source and reading order](llm_workspace_bootstrap_v0_5_0/README.md)
- [Trust boundary](llm_workspace_bootstrap_v0_5_0/TRUST_BOUNDARY.md)
- [Bootstrap](llm_workspace_bootstrap_v0_5_0/BOOTSTRAP.md)
- [Toolset](llm_workspace_bootstrap_v0_5_0/tools/TOOLSET.md)
- [Recovery](llm_workspace_bootstrap_v0_5_0/backup/BACKUP_RECOVERY.md)
- [Download original ZIP](../downloads/generic_llm_workspace_bootstrap_v0_5_0_hardened.zip)
- [Validation evidence](VALIDATION.json)
- [Checkout manifest](MANIFEST.sha256)

The original archive is unchanged. Independent checks covered ZIP CRCs, payload closure, all 41 manifested lengths and SHA-256 digests, and Python syntax. Bundled programs and regression tests were not executed. The included historical hardening report is not an independent runtime validation of this version. Package contents are identity-neutral on targeted review; repository ownership and history are public. Hashes establish byte consistency, not provenance or permission to redistribute.

ZIP SHA-256: `695e631fa517d8af8080dfc4999335524d29f158076b768ca74e81b4e7c02305`.
