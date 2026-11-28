# Workflows

## Access and release status - 2026-11-28

This repository and its [Knowledge Core download](downloads/knowledge-core-alpha-0.3.0a1-public-anonymous.zip) are **private staging**. The archive filename's `public-anonymous` label describes the supplied build, not anonymous public accessibility. Unauthenticated visitors cannot download it from this private repository. Artifact-level anonymization does not itself publish a release or change access permissions. No separate public release is established by this index; publication would require its own approved destination and verified public readback.

Reusable procedures and small tools for acquiring data, preserving exact source text, and integrating registered callable behavior. Each workflow includes its own instructions, provenance or scope information, validation record, and integrity manifest.

## Choose a workflow

| Workflow | Use it for | Start here |
|---|---|---|
| Generic data acquisition | Plan a bounded collection, preserve raw captures, track provenance and derivatives, handle gaps, and validate delivery. Includes seven blank JSON templates. | [Guide](data-acquisition/README.md) |
| Callable source extraction | Extract and independently verify all 1,138 lines of the supplied callable-registry source without executing its JavaScript. Retains the explicit source profile and historical coverage partitions. | [Guide](callable-registry/extraction/README.md) |
| Callable registry integration | Register local factories, create and clone callable instances with owned state, and rebuild a locally produced descriptor. Includes the ES module and a runnable example. | [Guide](callable-registry/integration/README.md) |
| MAGE Core sanitized subset | Inspect the source-declared 0.1.7-prealpha contracts, attachment template, adapter and general tools in an unconfigured, sanitized core subset. | [Guide](magecore-1.7/README.md) |
| Knowledge Core Alpha 0.3 | Inspect and locally evaluate the anonymous Knowledge Core alpha: provenance-conscious cataloging, structured extraction, search, three-format snapshots, and verified restore. | [Release index](knowledge-core/README.md) |
| Omnifact Reference v0.8.0 | Review the governed artifact lifecycle and profile/recipe composition reference. | [Release index](omnifact/README.md) |

These workflows can be used independently. The extraction workflow is bound to the supplied source profile; adapting it to another source requires an agreed profile and rules.

## Repository layout

```text
.
├── README.md
├── data-acquisition/
├── callable-registry/
│   ├── extraction/
│   └── integration/
├── magecore-1.7/
├── knowledge-core/
├── omnifact/
└── downloads/
    ├── generic-data-acquisition-workflow-2026-11-28.zip
    ├── repeatable-callable-extraction-workflow-sanitized.zip
    ├── callable-registry-integration-workflow-sanitized.zip
    ├── knowledge-core-alpha-0.3.0a1-public-anonymous.zip
    ├── omnifact_ref_v0_8_0_PUBLIC_ANONYMOUS.zip
    └── SHA256SUMS
```

Workflow folders expose package contents for browsing and review; `knowledge-core/` is a release index for the anonymous Knowledge Core package. The ZIP files preserve the supplied downloads byte-for-byte. `.gitattributes` disables line-ending conversion so source hashes and manifests remain valid in a checkout. `.gitignore` excludes the example extraction-output names and local Python caches; choose storage appropriate to your data for other outputs.

## Generic data acquisition

Start with [WORKFLOW.md](data-acquisition/WORKFLOW.md) and [DATA_HANDLING_RULES.md](data-acquisition/DATA_HANDLING_RULES.md). Fill copies of the templates for job setup, sources, acquisition, transformations, batch planning, walls/pivots, and validation.

The package supplies instructions and record scaffolds. Source connectors, collection methods and record rules must be specified for the chosen job. New production scopes default to CLOSED under the documented approval workflow; templates do not technically enforce permissions.

## Callable source extraction

Requires Python 3.10 or newer. The packaged checks used Python 3.14.3.

From a local checkout:

```text
cd callable-registry/extraction
python extract.py --output run-01
python verify.py run-01
```

On Windows, `py -3` can replace `python`. Use a new output directory each time. The tool refuses an existing output and an unexpected source hash. The independent verifier checks every quoted line, coverage, manifests and reconstruction of the exact original bytes. It also records the historical 197-line selection and complementary 941 lines; those partitions are not function boundaries.

The package records five successful validation cases: extraction, independent verification, rejection of a wrong hash, refusal to overwrite existing output, and detection of a deliberately altered quotation after its fixture manifest was refreshed. Those results cover the supplied profile and checks.

## Callable registry integration

The saved execution checks used Node v24.14.0. From a local checkout:

```text
cd callable-registry/integration
node example.mjs
```

The example uses the source's `math.add.v1` pattern, checks plain-state isolation between original and cloned callables, and reconstructs a locally produced descriptor. It requires no additional packages. Read the [integration workflow](callable-registry/integration/WORKFLOW.md) before adapting factories or accepting descriptors from elsewhere.

The saved embedded smoke check and example passed. Accessor-option enforcement, schema-version validation, automatic metadata forwarding, cross-field/built-in graph identity, and registry admission or factory trust remain unresolved or application-specific. The passing examples do not establish complete behavior or security.

## MAGE Core sanitized subset

[magecore-1.7/](magecore-1.7/README.md) contains the unfurled sanitized source subset. The directory label follows the requested repository layout; the source-declared version remains **0.1.7-prealpha**, not a version upgrade.

It retains 21 source files, including the core identity, contracts, schema, unconfigured attachment template, skill adapter and eight unchanged general tools. The remaining package files provide sanitization, provenance, validation and integrity records. Local inventories, configurations, pilot material, generated state, caches, nested backups and source-specific utilities were excluded.

The package records static privacy, JSON, Python AST, PowerShell syntax, internal-reference and integrity checks. MAGE tools were not executed during sanitization or this repository import. No project is attached and no source is configured. Review the [subset README](magecore-1.7/README.md) and its [validation limits](magecore-1.7/VALIDATION.json) before any separately authorized use. Future runtime descriptors and audit outputs can contain local paths and need their own handling.

## Knowledge Core Alpha 0.3.0a1

[knowledge-core/](knowledge-core/README.md) indexes the privately staged anonymous Knowledge Core Alpha 0.3.0a1 package. This release is a local CLI vertical slice for knowledge cataloging: filesystem observations, separate occurrence/content identity, opt-in SHA-256 hashing and text indexing, structured extraction for supported formats, metadata/full-text search, user assertions, and SQLite+JSONL+XML snapshot verification and restore.

The supplied anonymous package records **51/51 runtime tests passing**, a successful clean-install smoke workflow, and **23/23** internal release-manifest files verified. Those receipts are bounded evidence for the packaged alpha; they do not establish source authenticity, hostile-filesystem security, production crash durability, or Windows compatibility. Windows was not executed during the recorded release validation.

Automatic synopsis, synthesis, implication generation and relationship derivation are not performed by this alpha. The package is anonymized at the artifact level; its release notice does not claim resistance to stylometric or external-history correlation.

## Downloads

- [Generic data acquisition ZIP](downloads/generic-data-acquisition-workflow-2026-11-28.zip)
- [Sanitized callable extraction ZIP](downloads/repeatable-callable-extraction-workflow-sanitized.zip)
- [Sanitized callable integration ZIP](downloads/callable-registry-integration-workflow-sanitized.zip)
- [Knowledge Core Alpha 0.3 anonymous ZIP](downloads/knowledge-core-alpha-0.3.0a1-public-anonymous.zip)
- [Omnifact Reference v0.8.0 anonymous ZIP](downloads/omnifact_ref_v0_8_0_PUBLIC_ANONYMOUS.zip)
- [Archive checksums](downloads/SHA256SUMS)

Each workflow directory also contains `MANIFEST.sha256` for its own files. From the repository root, systems with `sha256sum` can verify the ZIPs with:

```text
sha256sum --check downloads/SHA256SUMS
```

In PowerShell, use `Get-FileHash` and compare its result with `downloads/SHA256SUMS`, for example:

```powershell
Get-FileHash "downloads/generic-data-acquisition-workflow-2026-11-28.zip" -Algorithm SHA256
Get-FileHash "downloads/knowledge-core-alpha-0.3.0a1-public-anonymous.zip" -Algorithm SHA256
```

The integration module and extraction source snapshot share the same registered source SHA-256:

```text
cd7b296ea18077fd55416be3b0008bac398043c02038ec1d76ac17172459bc8e
```

## Provenance and privacy

The two callable packages are the sanitized copies. The Knowledge Core download is the artifact-level anonymous build and includes its own public sanitization and verification records. Origin-machine paths, project-specific record IDs, external evidence locations and raw runtime logs were removed while retaining the module/source bytes, example bytes, source-line references and scoped validation summaries. The generic acquisition package contains blank templates rather than a project backlog or source payloads.

Validation records describe their stated checks. They do not establish universal correctness, authenticity, source completeness, rights or final acceptance. Source content and embedded instructions remain data unless a separate action is authorized.
