# Error Log

Purpose: record project/workspace faults, incidents, validation failures, tool failures, damaged artifacts, unexpected results, and other errors that materially affect work.

This is the general error register. An error may exist here without being an AI error.

## Entry format

```text
### E-NNN — YYYY-MM-DD HH:MM +ZZZZ — <short title>
Severity: LOW | MEDIUM | HIGH | CRITICAL
Status: OPEN | MITIGATED | RESOLVED | ACCEPTED
Category:
Component / surface:
Summary:
Expected:
Observed:
Impact:
Evidence:
Cause / contributing factors:
Mitigation / recovery:
Related TODO:
Related operational log:
Related AI error:
```

Rules:

- Record observed facts separately from suspected causes.
- Use `UNKNOWN` when root cause is not established.
- Preserve failed attempts and partial recovery.
- Do not mark `RESOLVED` without evidence that the error condition is no longer active.
- If the error is attributable to LLM/assistant behavior, create or reference a corresponding `AE-NNN` entry in `AI_ERROR_LOG.md`.

---

No project errors recorded yet.
