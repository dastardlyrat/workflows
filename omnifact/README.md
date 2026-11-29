# Omnifact — Universal Artifact Lifecycle Architecture

**Reference implementation v0.8.0 · Python 3.11+ · research prototype**

Omnifact provides a governed lifecycle around digital artifacts without requiring their payloads to adopt a universal file format. A document, dataset, configuration, source tree or binary can remain in its native representation while a common envelope records identity, construction, authority, validation, provenance, migration and recovery evidence.

The objective is persistent intelligibility: an artifact should remain inspectable even when its original tools or operating environment are no longer available.

[Download the anonymous reference ZIP](../downloads/omnifact_ref_v0_8_0_PUBLIC_ANONYMOUS.zip) · [SHA-256 checksums](../downloads/SHA256SUMS) · [Workflow index](../README.md)

This copy is publicly downloadable from Workflows. The archive omits personal author attribution; this does not anonymize hosting accounts or commit metadata.

## Pick the receipt that answers your question

| Question | Inspect first | Do not infer |
| --- | --- | --- |
| What would be constructed? | The resolved plan and its profile, recipe, and grants | That a generation was written |
| What was committed? | The generation, payload identity, and its validation evidence | That the payload is correct for every use or approved for release |
| What survived a failure? | The recovery record and the resulting generation's checks | That recovery proves independent attestation or grants admission |

The [illustrated lifecycle](../atlas/omnifact.md) shows the hold paths when composition, authority, or recovery evidence is incomplete.

## Architecture

```text
Profile + Recipe + ConstructionRequest
                  |
                  v
     composition / capability resolution
                  |
                  v
       authority + validation gates
                  |
                  v
          staged construction
                  |
                  v
       verified generation commit
                  |
                  v
       native payload + lifecycle evidence
```

The core distinguishes identity from filenames, capability from permission, validation from trust, and provenance from authorship. A successful operation is not by itself proof of correctness or authority to publish.

| Subsystem | Reference capability |
| --- | --- |
| Artifact kernel | UUID identity, native payload references, generation manifests, lifecycle metadata |
| Composition | Profiles, recipes, construction requests, configuration lineage, deterministic plan digests, explicit conflict handling |
| Registry and loader | Inert probing, capability/dependency resolution, ambiguous-provider refusal |
| Authority and transactions | Explicit permissions, immutable requests, prepared mutations, revision checks, staged validation and commit |
| Persistence | Filesystem generations, SQLite operational state, digest-chained coordination journal |
| Recovery | Roll-forward, rollback, lateral witness reconstruction, recovery-of-recovery, SQLite rebuild, ordered pending-transaction recovery within the tested scope |
| Migration | Directional compatibility, explicit contracts, copy-forward generations, loss accounting and unknown-field preservation |
| Provenance | Append-oriented claims, evidence, actors, occurrences and scoped attestations |
| Execution | Bounded out-of-process declarative JSON transformations; canonical commit remains controlled by Core |
| Interfaces | CLI with JSON output and local read-oriented HTTP/UI inspection |

## Why use it?

- **Research packages:** preserve source references, processing configuration and validation evidence alongside results.
- **Configuration workflows:** bind declared dependencies and reject ambiguous or conflicting construction requirements.
- **AI-assisted production:** preserve explicit actor roles, claims, evidence and corrections without granting authority merely because a model produced output.
- **Long-lived archives:** retain generations and migration loss records, detect unexplained divergence and investigate recoverable state.

These are application patterns, not claims of domain-specific certification or completed integrations.

## Quick start

Extract the archive into a fresh directory. From that directory, use Python 3.11 or newer. Install into an isolated virtual environment if desired.

```sh
python -m pip install -e .
omnifact --help
```

The example below uses the bundled research profile, recipe and request. The profile locks source retention and allows the payload limit to be narrowed; the request narrows that limit from 16 to 8. The recipe identifies the artifact type.

### 1. Plan without committing a generation

```sh
omnifact --workspace ./demo --json compose-plan examples/composition/recipe_research.json examples/composition/request_research.json --profile examples/composition/profile_research.json
```

Expected status: `RESOLVED`. Inspect the plan and its configuration lineage before continuing. Planning does not publish an artifact; workspace initialization can still create local bookkeeping files.

### 2. Generate into the disposable demo workspace

```sh
omnifact --workspace ./demo --json compose-generate examples/composition/recipe_research.json examples/composition/request_research.json --profile examples/composition/profile_research.json --grant ARTIFACT_CREATE --grant CONSTRUCTION_GENERATE
```

Expected status: `COMMITTED`. The generation records the construction plan in `construction/plan.json`, with plan and payload digests and configuration lineage. The grants are explicit reference-implementation controls; they are not production identity authentication.

### 3. Validate the committed generation

```sh
omnifact --workspace ./demo --json validate-current
```

Expected status: `PASS` within the reference validator's scope. These three operations were checked against a fresh extraction of the anonymous archive.

### 4. Run the included tests

```sh
python -m pip install pytest
python -m pytest -q
python run_harness.py
```

## Evidence and versioning

The archive contains the source, examples, tests, validation policies, coverage and gap ledgers, release manifest, validation status, anonymization report and historical engineering records.

Recorded v0.8.0 release results:

| Check | Recorded result |
| --- | ---: |
| Deterministic pytest | 141 / 141 PASS |
| Reference harness | 55 / 55 PASS |
| Final-source randomized cases | 1,617 |
| Randomized hard failures/findings | 0 |

These are scoped historical release results, not independent external certification. The randomized suite is separate from this reference ZIP.

The product version is **0.8.0**, the Omnifact envelope specification is **0.5.0**, and composition and generator version domains are **0.1.0**. The historical README inside the unchanged archive begins with a v0.7.0 heading and contains a later v0.8.0 section; package metadata identifies the actual release.

Verify the archive from the repository root:

```powershell
Get-FileHash ./downloads/omnifact_ref_v0_8_0_PUBLIC_ANONYMOUS.zip -Algorithm SHA256
```

Expected SHA-256:

```text
1a56b97d3aaba26efed4fcea3792f56f67f1f824d85f06a166473f7ac7be3e34
```

After extraction, use the included `RELEASE_MANIFEST.json` to inspect file-level integrity. A digest match establishes byte identity against the reference, not correctness, authenticity or authorization.

## Recovery and future direction

The longer-term architecture extends beyond restoring known-good state:

```text
maximum salvage / damage and loss reporting
  -> reconstruction
  -> transmigration into a separate operating sphere
  -> comparison against surviving original material
  -> data and semantic validation
  -> optional tightly isolated behavioral validation
  -> scoped attestation and explicit admission
```

Recovered form is never trusted merely because recovery succeeded. Reconstructed or inferred material must remain distinguishable from original material. Independent schematic-based attestation and integrity reconstruction are intended to be performed by a separate external toolset.

**Not established in this release:** full maximum-salvage recovery, reconstruction/transmigration, original-to-transmigrated semantic or behavioral comparison, generative expert reconstruction, independent external attestation, cryptographic signer verification, strong arbitrary-code sandboxing, external Profile/Recipe admission, full persistent profile inheritance, or general domain-specific representation generation.

The worker's demonstrated isolation is `PROCESS_ONLY`; arbitrary external/native entrypoints remain blocked. Use disposable workspaces and do not treat this reference as a production security, backup or compliance boundary.

## Distribution

This is an anonymous reference snapshot, not a claim of anonymous hosting. The linked ZIP is preserved byte-for-byte. This repository guide is maintained separately. No additional license grant is asserted by this README.

[Back to Workflows](../README.md)
