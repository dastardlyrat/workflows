# Knowledge Core Alpha 0.3.0a1

## Access and release status - 2026-11-28

This repository and its [Knowledge Core download](../downloads/knowledge-core-alpha-0.3.0a1-public-anonymous.zip) are **private staging**. The archive filename's `public-anonymous` label describes the supplied build, not anonymous public accessibility. Unauthenticated visitors cannot download it from this private repository. Artifact-level anonymization does not itself publish a release or change access permissions. No separate public release is established by this index; publication would require its own approved destination and verified public readback.

This directory indexes the **privately staged anonymous Knowledge Core Alpha 0.3.0a1** package stored in the repository's download area.

## Download

- [Knowledge Core Alpha 0.3.0a1 anonymous ZIP](../downloads/knowledge-core-alpha-0.3.0a1-public-anonymous.zip)
- Repository checksum index: [downloads/SHA256SUMS](../downloads/SHA256SUMS)

SHA-256:

```text
ad51c823dfe696e94d0d3191fab4603399e59aae6509ca6267e3fa56769745fd
```

## Implemented alpha surface

The package provides a local CLI vertical slice with:

- filesystem inventory and append-preserved scan observations;
- separate occurrence UUIDs and SHA-256 content versions;
- metadata-only scanning by default, with explicit content-read/index flags;
- metadata search and SQLite FTS5 text search;
- append-only user assertions;
- structured extraction for supported text, JSON, CSV, HTML, XML, DOCX and ZIP-inventory cases;
- SQLite, JSONL and XML snapshot representations;
- independent snapshot verification and fresh-database restore.

The executable is not the full Knowledge Core architecture and does not implement canonical `hexdocID`, signed provenance, remote replication, multiwriter operation, semantic/vector retrieval, or automatic semantic derivation.

## Verification boundary

The supplied package receipts record:

- **51/51 runtime tests passing**;
- clean-install smoke: **PASS**;
- **23/23** internal release-manifest files verified;
- package-level identifier/path sanitization checks.

Windows compatibility was not executed in the recorded release validation. Snapshot verification establishes internal agreement with the package manifest, not independently authenticated historical origin.

## Privacy boundary

This is the artifact-level anonymous build. Direct personal/account identifiers, private paths, repository handles and exact build-host fingerprints were removed from the supplied evidence package. The package does not claim protection against stylometric linkage or comparison with separately published development history.
