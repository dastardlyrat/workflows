# Callable registry: exact source extraction

Recover every line of the registered callable-registry source as evidence, without executing its JavaScript. A separate verifier checks that the line records reconstruct the approved source byte for byte.

## Run the extractor and verifier

Use Python **3.10+**, with no additional packages. The saved validation used Python 3.14.3. From this directory:

```sh
python extract.py --output run-01
python verify.py run-01
```

On Windows, use `py -3` if that is your Python launcher. Choose a new output directory under an existing parent. The extractor refuses an existing destination and rejects a source that does not match the approved profile. Use `--source path-to-file` only to point to another copy of the same registered bytes; a different source needs its own reviewed profile.

## Read the result

- The output keeps the source snapshot, exact one-based line records, the profile, a source manifest, a summary, and file hashes together.
- The [extraction profile](EXTRACTION_PROFILE.json) pins UTF-8 with LF endings, the byte count, the SHA-256 digest, and **1,138 lines**. The historical split is **197 earlier lines and 941 complementary lines**. Those labels preserve extraction coverage; they do not identify function boundaries or assign meaning to markers.
- This schema reproduces the approved source and coverage, not earlier generated reports. Keep the full output directory as the evidence package.

The [validation record](VALIDATION.json) reports successful extraction and independent verification, plus rejection of a wrong source hash, an existing output path, and a changed quotation even after its fixture manifest was refreshed. The package omits origin-machine paths, project record IDs, and raw runtime logs. Neither the captured JavaScript nor its embedded self-test was run for this extraction.

[Full workflow](WORKFLOW.md) · [Source provenance](SOURCE_PROVENANCE.json) · [Checkout checksums](MANIFEST.sha256) · [Original ZIP](../../downloads/repeatable-callable-extraction-workflow-sanitized.zip)

For the separate, bounded runtime example, see [Callable registry integration](../integration/README.md). [Back to Workflows](../../README.md)
