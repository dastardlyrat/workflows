# Callable Registry

The same registered JavaScript source supports two different research questions: **did we recover the exact source, and what did this one local example do?** Each route has its own evidence. Neither is a production qualification.

| If you want to… | Start here | What you leave with |
| --- | --- | --- |
| Recover and verify the source without running its JavaScript | [Exact source extraction](extraction/README.md) | A source snapshot, line records, and a verifier result checked against the registered profile. |
| See whether the original, clone, and rebuilt callable keep separate state in the fixture | [Local integration example](integration/README.md) | A small run against the unchanged module, with the returned value and count at each step. |

[See the two flows in the Workflows Atlas](../atlas/callables.md).

## Read the saved output

**Extraction.** The [saved verification report](extraction/VALIDATION.json) records:

```text
status                      PASS
source_lines_verified       1138
independent_verifier_checks 2510
source_javascript_executed  false
```

The verifier confirmed the reconstruction against the registered source. The package also records refusal cases for a wrong hash, an existing output directory, and an altered quotation. A matching digest establishes agreement with the registered bytes; it doesn't establish who wrote them or whether they should run.

**Integration.** The [saved integration report](integration/VALIDATION.json) records the following output for its local arithmetic example:

| Call | Returned value | That instance's count |
| --- | ---: | ---: |
| Original, first call | 15 | 1 |
| Clone, first call after copying the original at count 1 | 15 | 2 |
| Original, second call | 15 | 2 |
| Rebuilt from the original's descriptor | 15 | 3 |

The equality in the middle two rows is the useful part: calling the clone did not advance the original. The [worked example](integration/example.mjs) also checks that calling the rebuilt instance leaves the original at 2. These are saved fixture results, not a new run or a guarantee about all object graphs.

## Where the evidence stops

Check source identity with the extraction report. Check this specific behavior with the integration report. Keep descriptor validation and the application's decision to trust a factory separate from either result. The integration report leaves descriptor schema-version checks, accessor behavior, metadata forwarding, and some shared-reference behavior unresolved.

[Back to Workflows](../README.md)
