# Knowledge Core Alpha 0.3.0a1

Knowledge Core is a local catalog that records where a file was observed separately from which bytes it contained. This alpha can search catalogued metadata, perform opt-in content operations, and export, verify, and restore a snapshot. It does not synthesize knowledge or infer relationships.

[Download the anonymous ZIP](../downloads/knowledge-core-alpha-0.3.0a1-public-anonymous.zip) · [Archive checksums](../downloads/SHA256SUMS). This copy is publicly downloadable here. Anonymization applies to the archive, not the hosting account or commit history.

## Try it on the bundled sample

Extract the ZIP, then open a terminal in the extracted package. Use Python **3.11+** with SQLite **FTS5** support; no third-party package is required. Start with a fresh test database and keep it outside the scanned directory.

```sh
python tools/verify_install.py
python kc.py init --db sample.sqlite3
python kc.py scan --db sample.sqlite3 examples/corpus
python kc.py search --db sample.sqlite3 "sample.md"
```

This sequence catalogs metadata without requesting file-content hashes or text indexing. On Windows use `py -3` if appropriate; Windows was not exercised in the recorded release validation. Use the included README for content-read flags, explicit schema migration, supported formats, snapshot commands, and filesystem requirements.

## Read the first result

Treat the search result as an observation of a path, not an attestation about its bytes. For example, if a sample is renamed, the path to inspect changes; a metadata-only scan has not established that the underlying content stayed the same. Decide whether you need that extra claim before enabling hashing. Keep the database outside the scanned tree and use a fresh database for a restore.

## Choose how much data to retain

- **Metadata only:** record file occurrences and search the catalog without retaining file text.
- **Content fingerprint and extraction:** hashing is opt-in. Extraction requires a catalogued hash and an explicit content read, and rejects a source whose current bytes no longer match. Retaining or indexing extracted text requires a separate flag. ZIP extraction is member inventory only.
- **Snapshot handoff:** the archive carries SQLite, JSONL, and XML representations with an internal manifest. Export requires explicit permission, including a separate content-export flag when text has been retained. Verification checks snapshot consistency; restore uses a fresh database.

The packaged receipts report **51 runtime tests passing**, a clean-install smoke pass, and **23 internal manifest files verified**. That evidence does not establish historical authenticity, hostile-file safety, or production crash durability. Semantic derivation, vector retrieval, remote replication, multiwriter operation, signed provenance, and canonical `hexdocID` are outside this alpha. Package sanitization does not guarantee unlinkability to other history.

[Back to Workflows](../README.md)
