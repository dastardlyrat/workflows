# Protected acquisition and enumeration

Sanitized derivative of a supplied secondary reconstruction, lines 306–337. This is secondary reconstruction, not independently verified primary authority.

```text
10. Protected acquisition and enumeration family
Source: DATE_WITHHELD.

This branch connects the sf-family to physical media, storage-independent functionality and recovery.
Recovered original terminology
sf-enumeration
sf-function.without.any.drive.access


The latter was retained as a contract family rather than reduced to a single Boolean setting.
Contract variant	Access boundary
NO_STORAGE_IO	No storage I/O
NO_TARGET_STORAGE_IO	No I/O against target storage
BOUNDED_SOURCE_READ	Explicitly bounded source reading
EMERGENCY_COMPOSITE_IO	Separate emergency composite I/O contract

These variants must not be conflated.
Acquisition sequence
The established recovery stance requires the protection boundary to precede target attachment or acquisition.

The rejected approach is to attach a source to an unrestricted host and only subsequently attempt to establish read-only protection.
Candidate operation registry
Candidate	Proposed responsibility
sf-ProtectSource	Establish source protection
sf-AcquireWhole	Acquire whole-object representation
sf-Descend	Controlled descent through the architecture
sf-QualifyBench	Qualify the acquisition environment
sf-DivertWrite	Divert prohibited writes
sf-ResolveRead	Resolve permitted reads
sf-AttestCoverage	Attest protective coverage

These remain candidates. The retrieved conversations do not establish complete implementations, particularly concerning minifilter coverage and authoritative enforcement.
```
