# SF-family / multi-pipe staging review

This directory publishes the supplied `SF_MULTIPIPE_STAGING_REVIEW_v0_1_0` snapshot for inspection. The [preserved package](package/00_READ_ME_FIRST.md) is byte-for-byte identical to the extracted ZIP members, and the [original ZIP](../downloads/SF_MULTIPIPE_STAGING_REVIEW_v0_1_0.zip) is available separately.

The package's `HOLD`, `NOT_SENT`, and private-staging fields record its state when the snapshot was prepared. They remain unchanged as source evidence. Publication in this repository changes only the transfer state: it does not make any SF-family item canonical, grant invocation authority, admit a runtime, resolve the independent-provider hard wall, or establish production readiness.

## Source inventory

| Identifier | Location | Type | Version/status | Authority | Accessibility | Integrity | Relevance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `source-zip` | [Download](../downloads/SF_MULTIPIPE_STAGING_REVIEW_v0_1_0.zip) | ZIP archive | 0.1.0; sanitized pre-publication review snapshot | User-supplied source artifact | Full | SHA-256 below | Preserved publication payload |
| `source-members` | [Package](package/00_READ_ME_FIRST.md) | Markdown, JSON, and Python | 0.1.0; non-normative and production-locked | Exact extracted source members | Full | [66 listed member checksums](package/CHECKSUMS.sha256); 77/77 hosted files matched the extraction | Browsable review and isolated tests |
| `hosting-note` | This page | Markdown | Publication-time wrapper | Generated synthesis; not package canon | Full | Git history | Separates the supplied package state from the publication request |

Start with:

- [Source disposition and proof ceilings](package/01_SOURCE_DISPOSITION.md)
- [SF architecture and branches](package/02_SF_ARCHITECTURE_AND_BRANCHES.md)
- [Multi-pipe crosswalk](package/03_MULTIPIPE_CROSSWALK.md)
- [Open walls and risks](package/05_OPEN_WALLS_AND_RISKS.md)
- [Sanitization report](package/STAGING_SANITIZATION.md)
- [Package checksums](package/CHECKSUMS.sha256)

## Verification

The supplied member checksum list verifies 66 files. On Windows, the isolated multi-pipe suite ran 36 tests: 35 passed and the Unix-domain-socket test was skipped by its platform guard.

Run the suite from the package root so the local module is importable:

```powershell
Set-Location ./sf-multipipe-staging-review/package/multipipe-core
python -m unittest discover -s tests -v
```

SHA-256 of the preserved ZIP:

```text
d616af94047b1a44bc7b69f36b7e5c5ab9511c3b837de4a6cae7b214b195f641
```
