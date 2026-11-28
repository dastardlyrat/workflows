# Callable registry: integration example

Register a local factory, create a callable with its own state, clone it, and rebuild it from a descriptor. This guide runs a small example against the unchanged registered ES module. For evidence about the source bytes themselves, see [Callable source extraction](../extraction/README.md).

## Run the example

From this directory, use Node.js. The recorded checks used **v24.14.0**; the example needs no additional packages.

```sh
node --version
node example.mjs
```

[The example](example.mjs) uses a local `math.add.v1` factory. Every call returns 15. Watch the execution counts to see which state changed:

| Step | Returned count | What it checks |
| --- | ---: | --- |
| Call the original | 1 | The factory created working local state. |
| Clone, then call the clone | 2 | The clone started with a copy of the original count. |
| Call the original again | 2 | Calling the clone did not advance the original. |
| Rebuild the original’s descriptor and call it | 3 | The rebuilt callable advanced while the original stayed at 2. |

## Before you adapt it

Start with plain data and factories registered by your application. Treat a descriptor as data, not permission to install or run a factory. Validate its version and shape and allowlist its type before accepting an externally supplied descriptor. Do not rely on automatic metadata forwarding, accessor policy enforcement, or preservation of shared references across fields or repeated built-ins; those cases are outside the example’s proof.

The [validation record](VALIDATION.json) preserves two bounded results: the embedded smoke check and the worked example. The [static report](STATIC_EXTRACTION_REPORT.md) predates those executions. Sanitization preserved the module and example bytes while omitting private paths, external evidence locations, project IDs, and raw logs.

[Integration workflow and API details](WORKFLOW.md) · [Source provenance](SOURCE_PROVENANCE.json) · [Checkout checksums](MANIFEST.sha256) · [Original ZIP](../../downloads/callable-registry-integration-workflow-sanitized.zip)

[Back to Workflows](../../README.md)
