# Repeatable callable source extraction

Extract the registered callable-registry source as exact text and verify the saved records without executing its JavaScript. The source snapshot matches the registered SHA-256 `cd7b296ea18077fd55416be3b0008bac398043c02038ec1d76ac17172459bc8e`.

## Run the workflow

Use Python 3.10 or newer. The supplied checks used Python 3.14.3. No extra packages are required. In a terminal inside this folder, run:

```text
python extract.py --output run-01
python verify.py run-01
```

On Windows, use `py -3` instead of `python` if that is your installed Python command. Choose a new output folder for each run. The parent folder must exist. The tool refuses an existing output path and does not overwrite it.

The extractor writes a source snapshot, exact line records, the profile, a source manifest, a short report and a hash manifest. The separate verifier checks file integrity, each one-based line quotation, coverage, historical partition labels and exact byte reconstruction. A PASS is limited to those checks.

## Explicit source profile

EXTRACTION_PROFILE.json fixes the source hash, byte count and 1,138-line UTF-8 LF representation. It retains the eight historical ranges containing 197 earlier lines and the complementary 941 lines in tranches of 236 / 235 / 235 / 235. These are historical coverage labels, not function boundaries or a meaning assigned to source markers.

The new tool preserves all source lines in one record set; its schema is different from the historical extraction JSON. It reproduces source coverage and identity rather than byte-for-byte reproducing earlier generated reports.

For another copy of the same source, use `--source path-to-file`. A changed hash, encoding or profile is a new source scope requiring review and approval. Do not edit the profile merely to bypass a mismatch. A CLI option or generated status is not human production clearance.

See WORKFLOW.md for the steps, SOURCE_PROVENANCE.json for the reconstruction basis, and VALIDATION.json for the positive and rejection checks. The package does not run the module's embedded self-test.

## Privacy

This copy omits origin-machine locations, project record identifiers and raw runtime logs. Routine extractor output records use package-local source references. The source bytes and approved identity checks are retained.
