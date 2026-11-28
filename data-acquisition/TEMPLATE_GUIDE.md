# Use the acquisition templates

The JSON files are blank scaffolds. Copy and fill them for an agreed source-specific schema; they do not parse sources or enforce authorization. Keep the originals unchanged. Null and empty values are unfilled, not observed findings.

| Template | Content required for its role |
|---|---|
| [JOB_SETUP.json](templates/JOB_SETUP.json) | Purpose, governing requirements, source/endpoints, access and handling boundaries, destinations and completion criteria. |
| [SOURCE_RECORD.json](templates/SOURCE_RECORD.json) | Source identity and locator, attributed provider, access basis, reported and observed properties, acquired artifacts, locations, dates and limits. |
| [ACQUISITION_RECORD.json](templates/ACQUISITION_RECORD.json) | Batch/source IDs, approved method and selection, exact locator scope, capture parameters, timestamps/timezones, artifacts, counts, status and errors. |
| [TRANSFORMATION_RECORD.json](templates/TRANSFORMATION_RECORD.json) | Input/output artifact IDs and hashes, operation, rules/tool versions, lossiness, changed/omitted information, interpretation and validation. |
| [BATCH_PLAN.json](templates/BATCH_PLAN.json) | Outcome, governing requirements, source and record scope, rules, limits, exact outputs, checks and explicit attributable approval. Starts CLOSED. |
| [WALL_AND_PIVOT_RECORD.json](templates/WALL_AND_PIVOT_RECORD.json) | Observed obstacle, attempted scope, SOFT or HARD classification with reason, authorized pivot, result, remaining gap or stop reason. |
| [VALIDATION_RECORD.json](templates/VALIDATION_RECORD.json) | Identity/hash checks, source-to-capture comparison, selected/omitted coverage, derivatives, variants, adverse results, manifests, preservation and limits. |

## Artifact details

For each element of raw_artifacts, record an artifact ID, retained location, byte count, hash algorithm and value when acquired, observed format and any capture limitation. Keep an inaccessible reference as a reference, not an acquired artifact. Use separately agreed fields if a non-byte source requires another identity method.

Locator scope must say what an index or offset refers to: for example a file line, a document paragraph namespace, a record key, a query/capture response or a specified page. Preserve the native key or path. Do not pretend a row number is stable if the source can reorder it.

## Status distinctions

Suggested acquisition states are NOT_ATTEMPTED, ACQUIRED, PARTIAL, INACCESSIBLE, FAILED and UNRESOLVED. Define the selected vocabulary in the approved batch. A status is a recorded result, not an access right or a claim about the entire source universe.

Source assertions, direct capture observations and generated interpretations remain distinct. Relationship claims such as same source, same version or derived from require attributable evidence; byte-identical is narrower than those claims.

Validation may record PASS, PARTIAL, FAIL or NOT_CHECKED with explicit criteria and limits. Review/acceptance is separate. A filled record or a passing manifest does not open the production gate.

## Sensitive metadata

Record access-basis and credential-store references rather than passwords, tokens or secret headers. Apply the agreed handling policy to query parameters, locations, provider identities and error messages as well as to the payload. Redacted derivatives must retain a clear relationship to their inputs under the authorized retention policy.
