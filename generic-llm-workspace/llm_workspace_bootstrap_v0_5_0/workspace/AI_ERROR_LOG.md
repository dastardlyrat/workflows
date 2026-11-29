# AI Error Log

Purpose: record errors attributable specifically to an LLM/assistant's interpretation, reasoning, instruction handling, source/provenance handling, tool use, validation, artifact production, completion reporting, or response behavior.

This is not a catch-all system error log. Independent user-authored code defects, host failures, missing files, external service incidents, and hypothetical failure modes belong in `ERROR_LOG.md` unless an LLM/assistant action or claim is itself part of the error.

## Recommended categories

- `INTERPRETATION`
- `AMBIGUITY_HANDLING`
- `INSTRUCTION_AUTHORITY`
- `SCOPE_DRIFT`
- `SOURCE_PROVENANCE`
- `FABRICATION`
- `REASONING`
- `TOOL_SELECTION`
- `TOOL_EXECUTION`
- `EXECUTION_REPORTING`
- `FALSE_COMPLETION`
- `VALIDATION`
- `OUTPUT_ARTIFACT`
- `STATE_CONTINUITY`
- `OTHER`

## Entry format

```text
### AE-NNN — YYYY-MM-DD HH:MM +ZZZZ — <short title>
Status: OPEN | MITIGATED | RESOLVED | ACCEPTED
Category:
Actor / model / session:
Trigger / input:
Expected behavior:
Observed behavior:
Evidence:
Impact:
Correction:
Preventive rule / lesson:
Related error:
Related TODO:
Related operational log:
Related intent:
```

Rules:

- Describe the observable failure before inferring why it happened.
- Do not manufacture chain-of-thought as evidence.
- Cite the actual response, artifact, command result, file, or validation evidence when available.
- Distinguish an LLM error from an external failure the LLM merely reported.
- Record false success/completion claims even when the underlying operation also failed.
- Preserve correction and prevention lessons without silently rewriting the original error history.

---

No AI errors recorded yet.
