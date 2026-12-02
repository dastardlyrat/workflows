# Staging sanitization report

Disposition: sanitized derivative, review-only; not an authorized public release.

## Included
- Technical handoff, crosswalk, authority/transition gates, open-wall register and review request.
- Documentary SF registry (88 identifiers, 11 branches), overlap register (12), contradiction ledger (13), selected technical excerpts and provider design. The 40 reported historical failed assertions remain open.
- Isolated multipipe Python prototype and tests, access matrix, design notes and ledgers.

## Removed or generalized
- Machine/person identifiers, account names, private project/channel names, private filesystem roots, historical calendar dates, original archive digests and identifying wire namespaces.
- All embedded ZIP files, including historic source archives and their nested live/historical spool messages, receipts, logs, room history, binary content and parent archives. The full historical excavation transcript and raw provider policy/validation artifacts are withheld. No uninspectable binary is included.
- Historical source linkage is limited to descriptive references and selected technical excerpts; no original byte-attestation is asserted for a sanitized file. The exact private lineage remains separate. No reverse identity map is embedded.
- Peer labels and filesystem examples are synthetic; public vendor documentation links and local test fixture keys remain. The stage wire namespace and examples have been renamed consistently; this deliberately breaks compatibility with the original wire namespace.

## Verification and residual risk
- All staged JSON parsed; registry identifiers, authority statuses, branch count, open issues and overlap count verified. The isolated multipipe test suite was rerun after namespace/label changes; 36 pass, no skips or failures in this environment. This does not establish Windows-native, cross-host, live-spool or SF-runtime behavior.
- Scanned all retained text and paths for known identifiers, original digests, private path patterns, email-like strings, non-allowlisted URLs and common credential signatures. No matches to the targeted patterns were found prior to generating new staging checksums. This is a bounded scan, not a universal secret/PII detection guarantee.
- Distinctive SF identifiers, terminology, code and architecture remain potentially identifiable by comparison with other material. No claim of irreversible anonymization. Review before any external disclosure. No publication or deployment occurred. Production LOCKED; public transfer HOLD; independent-provider hard wall unchanged.
