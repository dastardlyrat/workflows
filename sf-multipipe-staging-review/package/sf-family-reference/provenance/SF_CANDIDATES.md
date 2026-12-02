# `sf-` Candidate Action Inventory and Contracts

**Naming status:** historical labels are retained; all new names are candidates only. No numeric/opaque machine bitcodes assigned, and no aliases implied to be canonical.

| Action | Provenance class | Scope | Default result / special constraints |
|---|---|---|---|
| `sf-Program-Access` | User-established project | Capabilities, exact target, parameters, policy invocation | Deny outside explicitly authorized scope |
| `sf-Fail` | Historical action family | Controlled fail/terminal dispositions | Preserve evidence; no implicit retry |
| `sf-Snapshot` | Prior proposal | Capture point-in-time state | Not backup, not integrity certification |
| `sf-Backup` | Prior proposal | Retain copies and provenance | Backup complete != restore verified |
| `sf-Restore` | Prior proposal | Materialize retained content onto destination | Never assume execution authority |
| `sf-Reconstruct` | Prior proposal | Derive missing state from independent witnesses | Ambiguous evidence blocks promotion |
| `sf-Recover` | Prior proposal | Coordinate recovery requests | Coordinator is not a permission oracle |
| `sf-RecoveryDrill` | Prior proposal | Simulate/measure bounded recovery cases | Only test fixtures; no original mutation |
| `sf-QualifyBench` | **New** | Independently test controller/tool chain without original | Block original attachment until critical proofs pass |
| `sf-QualifyInSitu` | **New** | Characterize usable protections on running host | Cannot imply proof of historical non-modification |
| `sf-EstablishSourceBoundary` | **New** | Enforce interface-level source isolation/host-write denial | Hardware-first where possible; independent attestation |
| `sf-EnumerateWithoutTarget` | **New** | Explore trusted recovery resources while source absent | No device handles or indirect source access |
| `sf-BoundedSourceRead` | **New** | Explicitly approved ranges under reader guard | Exact source identity, read budget, record errors |
| `sf-DivertWrite` | **New** | Redirect permitted writes to separate domain | Never report false success; preserve ordering |
| `sf-ResolveRead` | **New** | Resolve operational read to overlay / clean substitute / exception | Forensic source view remains separate |
| `sf-CompleteIO` | **New** | Correctly acknowledge/deny/defer/cancel | No fabricated durability, partial success or status |
| `sf-AttestCoverage` | **New** | Observe and report which I/O paths are genuinely mediated | Unknown/unmeasured path prevents full coverage claim |
| `sf-AcquireDevice` | **New** | Capture accessible address-space regions | Record gaps and acquisition-risk limits |
| `sf-RecordAcquisitionGaps` | **New** | Unreadable/inaccessible/omitted ranges | No silent zero equality with original |
| `sf-SealEvidence` | **New** | Preserve master and independent integrity records | Does not prove original completeness |
| `sf-Transmigrate` | **Candidate name for historical concept** | Promote validated data into clean destination | Never import compromised execution authority |
| `sf-RecoverDiversion` | **New** | Recover overlay maps and transaction witness state | Reject ambiguity, do not replay blindly |

## Preferred primitives: design contracts, not implementations

### Boundary contract

- Source identity is attested independently from a friendly filesystem label.
- Controller physical and logical paths are explicitly scoped.
- Source writes default prohibited at the strongest tested enforcement layer.
- Source reads default prohibited except authorized bounded acquisition.
- Controller, overlay and output destinations are separately identified.
- Failure policy cannot silently fall back to direct original writes.

### Read contract

- Two disjoint views: original evidence, operational composite.
- Operational precedence: committed overlay > verified compatible clean substitute > specifically approved bounded original exception > denial.
- Clean substitute MUST have provenance, version/compatibility, hash, and a revocable eligibility decision.
- A substitute cannot be misrepresented as original data. Uncertain equivalence => do not substitute into forensic view.

### Write contract

- Never write to original.
- No original fallthrough when overlay full, disconnected, corrupted or uncommitted.
- Ordering and data/metadata coherence required for any host-visible success.
- Unknown execution effect is BLOCKED until a resolution process determines whether replay is safe.

### Evidence contract

- Immutable master where possible; separate working derivatives.
- Structural/object classification starts after protected access/acquisition, except independent host/bench enumeration.
- Preserve source, clean-media, overlay, reconstructed/generated provenance classes as different types.
- No artifact, report, LLM or `sf-` command self-grants authority.

## Note on `sf-function.without.any.drive.access`

The user's conceptual phrase is retained as a *contract family*, not assigned a canonical operation or bitcode:

1. `NO_STORAGE_IO`: no access to any persistent host storage by the function/delegates.
2. `NO_TARGET_STORAGE_IO`: access to independently trusted tools and destination allowed; zero target I/O.
3. `BOUNDED_SOURCE_READ`: target access permitted only on independently constrained exact ranges/commands.
4. `EMERGENCY_COMPOSITE_IO`: permitted operations resolved through overlay/clean substitutes, guarded source exceptions, with partial-coverage disclosure.

These distinct contracts must not be conflated. Policy declarations are not independent enforcement proof.
