# Reproducible Package Build

`tools/build_package.py` constructs the canonical distribution ZIP only after the package tree verifies in-process.

```bash
python tools/build_package.py /desired/output.zip
```

Build properties:

- files are taken from `PACKAGE_MANIFEST.json` plus the manifest itself;
- members are sorted;
- the archive root is `llm_workspace_bootstrap_v0_5_0/`;
- ZIP timestamps are fixed at the ZIP epoch;
- regular-file mode metadata is normalized;
- DEFLATE level 9 is used;
- the output cannot be written inside the package source tree;
- a neighboring `.sha256` is emitted with atomic replacement.

Given identical package bytes and the same Python/zlib behavior, repeated builds are byte-for-byte reproducible. Cross-runtime DEFLATE implementations are not claimed to produce identical compressed byte streams; the uncompressed package file hashes remain authoritative.
