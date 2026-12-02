> Historical pre-sanitization test report; not a test of this derivative. See staging verification.

# Test and trial report — DATE_WITHHELD

Command executed from the package directory:

```text
python -m unittest discover -s tests -q
Ran 36 tests in approximately 0.088s
OK (skipped=1)
```

**35 passed, 1 skipped, 0 failures.** Runtime was Linux/Python 3.12. The skipped test is authenticated AF_UNIX socket exchange because this host prohibits socket creation with `PermissionError: [Errno 1] Operation not permitted`. Platform support exists in the API but has not been runtime-validated here.

Coverage: binary round trips, unknown and duplicate schema fields, tampering, payload and frame bounds, bad declared lengths, label/path injection, manual spool publication, duplicate/replay collision, incomplete payload and missing marker, malformed ready digest, symlinks, foreign lane refusal, immediate-entry cap, no implicit directory creation, stdio framing and truncation, AF_INET loopback key handshake, public-host refusal, AF_PIPE host guard, named factory selection, explicit route selection, unknown delivery with no fallback, journal chain verification/tampering, dry-run vs explicit stage.

**Evidence boundaries:** No actual Windows test, no WSL/UNC/SMB/NFS/SSH/WinRM/TLS test, no cross-machine transfer, no real legacy spool/legacy peer messaging integration, no durability test under sudden power loss or hostile concurrent writer, no untrusted-network penetration test, and no end-to-end scientific claim validation. This is a prototype unit test result, **not proof of deployment readiness**.

## Trial 2 refinement plan

1. **Dry-run a first chunk** on isolated Windows and Linux roots; inspect read/write ACLs, paths, clock, ownership, reparse points, mount sharing and cache behavior.
2. Run the same wire test vectors on native Windows AF_PIPE and normal Linux AF_UNIX; compare digests and exceptions across OSes.
3. Add process-safe journal, durable dedup, bounded listeners and authenticated application acknowledgments.
4. Fuzz parser, spool marker and path race; test partial write, concurrent publication, large files, malicious metadata, version mismatch and restart recovery.
5. Assert composite consistency across route, context, controller rule and claimed final result, including contradiction scenarios with individually passing stages.
6. Run the full theory → test → test-informed probe → dry-run assessment loop. Return only to the earliest causal stage that must be corrected, and repeat affected downstream gates.
