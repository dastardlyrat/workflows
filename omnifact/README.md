# Omnifact Reference v0.8.0

Omnifact is a research reference for governing an artifact throughout its lifecycle. The payload keeps its native format. The surrounding records track identity, provenance, authority, validation, generation history, and recovery evidence.

## Download and verify

[Omnifact Reference v0.8.0 anonymous ZIP](../downloads/omnifact_ref_v0_8_0_PUBLIC_ANONYMOUS.zip) · [Archive checksums](../downloads/SHA256SUMS)

```text
SHA-256  1a56b97d3aaba26efed4fcea3792f56f67f1f824d85f06a166473f7ac7be3e34
Bytes    174428
```

This is a privately staged copy of the anonymous release candidate. The archive's label describes the package, not access to this repository or anonymity of the hosting account or commit history.

## What v0.8.0 adds

Profiles and recipes, together with an explicit construction request, produce a plan for Omnifact-GEN. The reference preserves configuration lineage, flags unresolved conflicts, refuses ambiguous capability bindings, and records the plan and payload digests when validation permits a commit. Profiles and recipes can require authority but cannot grant it.

## Inspect the reference

The package targets Python 3.11 or later. Start with `VALIDATION_STATUS.md` for v0.8.0 scope, `examples/composition/` for sample inputs, and `RELEASE_MANIFEST.json` for internal file hashes. The extracted `README.md` carries an older heading; the release manifest and package metadata identify this archive as v0.8.0.

The supplied receipts record 141 pytest passes and 55 reference harness passes. Those receipts cover the documented reference behavior. They do not establish production isolation, full loss recovery and maximum salvage, reconstruction and transmigration, or independent external attestation.
