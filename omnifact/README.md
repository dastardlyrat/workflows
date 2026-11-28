# Omnifact Reference v0.8.0

Omnifact is a research implementation for governing artifacts across their lifecycle. It keeps the payload in its native format and records identity, provenance, authority, validation, generation history, and recovery evidence alongside it.

[Download the anonymous ZIP](../downloads/omnifact_ref_v0_8_0_PUBLIC_ANONYMOUS.zip) · [Archive checksums](../downloads/SHA256SUMS). This copy is staged in a private repository. Its filename does not imply public access or hide hosting account metadata.

## Start with one construction plan

Extract the ZIP and look under `examples/composition/`. Follow the three inputs in order:

1. **Profile:** supplies configuration and constraints.
2. **Recipe:** specifies a construction and what it requires.
3. **Construction request:** provides explicit choices for a particular plan.

Read the sample inputs beside `VALIDATION_STATUS.md`. v0.8.0 preserves configuration lineage, reports conflicts instead of silently picking a winner, refuses ambiguous capability bindings, and records plan and payload digests when a construction is committed. Profiles and recipes can declare required authority; they cannot grant it. Planning and committing are separate.

## Inspect the evidence

The reference targets **Python 3.11+**. Use `RELEASE_MANIFEST.json` to verify the extracted payload. The package metadata and manifest identify v0.8.0; the README inside the unchanged ZIP still has a v0.7.0 heading.

The package records **141 pytest passes** and **55 reference harness passes**. That evidence covers the documented reference scope. It does not establish production isolation, full Loss Recovery / Maximum Salvage, Reconstruction / Transmigration, or an independent external attester.

[Back to Workflows](../README.md)
