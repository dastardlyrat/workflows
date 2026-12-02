# Logging and forensic family

Sanitized derivative of a supplied secondary reconstruction, lines 62–87. This is secondary reconstruction, not independently verified primary authority.

```text
4. Logging and forensic family
Identifier	Responsibility
sf-Log	Individual evidence record
sf-Logger	Validation, redaction and emission of evidence records
sf-Logging	Governed evidence lifecycle
sf-Forensics-ValidateAndAttest	Composed forensic validation and attestation operation

The separation between a record, its producer and its governing process is intentional.
sf-Logging
    |
    +-- sf-Logger
    |       |
    |       +-- sf-Log
    |
    +-- evidence lifecycle


A particularly important recovered rule is that the existence of a log does not prove the truth of the logged event.

The following remain independently evidenced operations:
- Evidence collection
- Validation
- Attestation
- Authorization
- Promotion into an admitted state
Successful validation does not automatically confer operational authority.
```
