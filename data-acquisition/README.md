# Generic data acquisition workflow

Use this workflow when the handoff needs to show **what was collected, where it came from, what changed, and what could not be recovered**. It works with files, exports, API responses, and records once the source, access, and capture rules have been defined. The package supplies instructions and blank records; it does not connect to sources or enforce permissions.

## Run a bounded batch

1. **Define the job.** Copy [Job Setup](templates/JOB_SETUP.json) and record the objective, approved sources, exclusions, destinations, and acceptance criteria.
2. **Identify the source.** Use [Source Record](templates/SOURCE_RECORD.json) to distinguish what the source claims from what you observed. Inspect only what is needed to define the capture.
3. **Get clearance.** Fill a [Batch Plan](templates/BATCH_PLAN.json) with the selection, method, limits, expected outputs, and validation. A new production scope starts `CLOSED`; approval is separate from a template field or tool result.
4. **Preserve the capture.** Record raw bytes when available, along with selection, timestamp and timezone, tool version, byte count, and SHA-256 in an [Acquisition Record](templates/ACQUISITION_RECORD.json). For an export or query, document the capture boundary rather than calling the result the whole source.
5. **Transform copies and report gaps.** Keep raw captures unchanged. Record derivatives in a [Transformation Record](templates/TRANSFORMATION_RECORD.json), and partial results, blockers, or approved changes of approach in a [Wall and Pivot Record](templates/WALL_AND_PIVOT_RECORD.json).
6. **Verify the handoff.** Use a [Validation Record](templates/VALIDATION_RECORD.json) to report the checks performed, what passed, any gaps, and the acceptance decision if one was made.

Keep the original templates blank. Their null and empty fields are unfilled placeholders, not evidence of absence, zero, permission, or completion. Keep credentials out of routine records, and resolve any conflict between raw preservation and handling rules before collection.

## Reference and evidence

- [Full procedure](WORKFLOW.md) · [Data handling rules](DATA_HANDLING_RULES.md) · [Template guide](TEMPLATE_GUIDE.md)
- [Package scope](PACKAGE_INFO.json) · [Recorded validation](VALIDATION.json) · [Checkout checksums](MANIFEST.sha256) · [Original ZIP](../downloads/generic-data-acquisition-workflow-2026-11-28.zip)

The recorded 573 checks cover the templates, blank defaults, links, privacy scans, preservation, and package integrity. No acquisition or source code execution was performed in that validation.

[Back to Workflows](../README.md)
