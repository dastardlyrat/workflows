# Callable registry integration workflow

Use this ES module to register local callable factories, create callable instances with owned state, clone those instances, and reconstruct a locally produced descriptor with the same registered type. The module is unchanged from the registered source bytes.

## Start here

1. Extract the complete folder from the ZIP.
2. Open a terminal in that folder and run `node --version`. The packaged checks used **v24.14.0**; other runtimes have not been checked here.
3. Run `node example.mjs`. It imports the module beside it and checks the worked example. No package installation is required for this example.
4. Read [WORKFLOW.md](WORKFLOW.md) before adapting the factory or accepting descriptors from elsewhere.

The example expects result 15 with counts 1, 2 and 2 for the first original call, clone call and next original call. Rebuilding the original descriptor then produces result 15 with count 3 while the original stays at count 2.

## Files

- `callable-registry.mjs`: the original module bytes reconstructed from verified line records.
- `example.mjs`: a generated integration example using the source's math.add.v1 pattern.
- `WORKFLOW.md`: the integration sequence, data boundaries and unresolved limits.
- `SOURCE_PROVENANCE.json`: source hash and reconstruction method; origin-machine references are omitted.
- `VALIDATION.json`: the two bounded execution results. Current status: **PASS**.
- `STATIC_EXTRACTION_REPORT.md`: sanitized historical static analysis with source-line references. Its unexecuted-test wording applies to that earlier mining run; current executions are in VALIDATION.json.
- `MANIFEST.sha256`: hashes of the packaged files.

Start with ordinary data properties and locally registered factories. Descriptor schema validation, accessor-policy enforcement, metadata forwarding and some graph-identity behavior require application decisions or further controlled work; see WORKFLOW.md.

## Privacy

Personal filesystem paths, project-specific record identifiers, external evidence references and raw runtime logs have been removed. The module and integration example are unchanged. The static report retains line references into the packaged module.
