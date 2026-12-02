# SF-family documentary reference

This directory is a navigable, non-normative reconstruction of the **SF-family**: a proposed family of safety contracts spanning how an operation is constructed, qualified, admitted, performed or demonstrated, observed, contained, preserved, recovered, and—only with separate authority—promoted.

It is a documentary reference, not a runtime. The registry records names and reported meanings; it does not make those names executable or authorized.

> [!NOTE]
> **Publication edit.** This README was expanded after the immutable `SF_MULTIPIPE_STAGING_REVIEW_v0_1_0.zip` snapshot was published. The original bytes remain in the [preserved ZIP](../../../downloads/SF_MULTIPIPE_STAGING_REVIEW_v0_1_0.zip). This page is a generated navigation and interpretation layer, not recovered SF canon. See the [publication change ledger](../../PUBLICATION_CHANGES.md).

## Status at a glance

| Question | Recorded answer | Evidence boundary |
| --- | --- | --- |
| How many documentary identifiers are present? | 88: 78 inherited records plus 10 unadmitted additions | Counted in [`REGISTRY.json`](operation-registry/REGISTRY.json); presence does not authorize invocation |
| How many registry branches are represented? | 11 | Organizational grouping, not an execution pipeline |
| How many overlap observations are recorded? | 12 | Comparisons remain open and create no canonical amendment |
| How many review issues remain? | 13: 12 `OPEN`, 1 `HARD_WALL` | Review obligations, not proven implementation defects |
| How many canonical admissions are recorded? | 0 | No alias, migration, or runtime admission follows from this reference |
| Is an independent trust provider implemented? | No, as reported | The provider boundary remains a deny-only hard wall |
| What is the historical failure disposition? | 40 failed assertions remain reported as open | Underlying historical tests are withheld and were not independently rerun here |
| Is production use admitted? | No; the snapshot records `LOCKED` | Public hosting changes access to the documents, not runtime authority |

Machine-readable counts and proof ceilings are in [`VALIDATION.json`](VALIDATION.json).

## What the SF-family means here

The reconstruction treats SF as a cross-cutting architecture rather than a wrapper placed after transport:

```text
construct
   -> qualify source, bench, identity, and storage contract
      -> admit with independent authority and evidence
         -> operate or produce a clearly typed demonstration
            -> observe results, gaps, and possible effects
               -> contain failure, error, exception, warning, or unknown effect
                  -> recover into isolation
                     -> promote only through a separate authorization decision
```

The fuller lifecycle and its boundaries are described in [SF architecture and branches](../02_SF_ARCHITECTURE_AND_BRANCHES.md) and [control and recovery gates](../04_CONTROL_AND_RECOVERY_GATES.md).

### What this reference is

- A source-bound secondary reconstruction with explicit proof ceilings.
- A registry of documentary identifiers, reported statuses, meanings, and source references.
- A record of contradictions, unresolved contracts, overlap observations, and provider requirements.
- A review aid for comparing candidate implementations without silently turning resemblance into equivalence.

### What this reference is not

- An executable allowlist or dispatch table.
- A complete set of primary historical sources.
- A canonical naming authority.
- An implementation of source protection, recovery, attestation, or independent trust.
- Evidence that the multi-pipe prototype or another transport is SF-compliant.
- Permission to execute, retry, recover, copy, migrate, or promote anything.

## Recommended reading path

1. **Begin with the constitutional boundary.** Read the [constitution excerpt](constitution/001-source-excerpt.md) to understand default denial, authority separation, evidence limits, and recovery isolation.
2. **Inspect the registry as documentary data.** Use the [registry guide](operation-registry/README.md) and [machine-readable registry](operation-registry/REGISTRY.json).
3. **Read the selected branch evidence.** Compare the registry summary with the retained excerpts; do not treat the excerpts as a complete primary-source archive.
4. **Review every open conflict.** The [reconciliation ledger](contradiction-ledger/REVIEW.md) is the shortest path to the 13 unresolved obligations.
5. **Keep recent controls non-equivalent.** Use the [seven-mechanism crosswalk](migration-crosswalk/RECENT_CONTROL_RECONCILIATION.md) before relating lowercase control names to historical operations.
6. **Inspect the provider hard wall.** Read the [TF-SF-006 design](provenance/TF-SF-006/DESIGN.md) and [provider contract](provenance/TF-SF-006/PROVIDER_CONTRACT.md).
7. **End with what remains unresolved.** Check [requirements](unresolved-contracts/REQUIREMENTS.md), [TODO](TODO.md), and the [error log](ERROR_LOG.md).

## Reference map

| Area | Human-readable entry | Machine-readable or supporting evidence |
| --- | --- | --- |
| Constitution | [Constitution excerpt](constitution/001-source-excerpt.md) | [Validation summary](VALIDATION.json) |
| Operation registry | [Registry guide](operation-registry/README.md) | [88 records](operation-registry/REGISTRY.json) |
| Child 002 overlap review | [Source candidates](provenance/SF_CANDIDATES.md) | [12 overlap observations](operation-registry/SF-DOC-002-OVERLAP.json) |
| Contradictions | [Reconciliation review](contradiction-ledger/REVIEW.md) | [13 issues](contradiction-ledger/ISSUES.json) · [child review](contradiction-ledger/SF-DOC-002-REVIEW.json) |
| Recent control proposals | [Non-equivalence crosswalk](migration-crosswalk/RECENT_CONTROL_RECONCILIATION.md) | [TF-SF-006 validation record](provenance/TF-SF-006/VALIDATION.json) |
| Provider boundary | [Provider design](provenance/TF-SF-006/DESIGN.md) · [contract](provenance/TF-SF-006/PROVIDER_CONTRACT.md) | [Provider roadmap](provenance/TF-SF-006/ROADMAP.md) |
| Open work | [Agenda](AGENDA.md) · [Roadmap](ROADMAP.md) · [TODO](TODO.md) | [Requirements](unresolved-contracts/REQUIREMENTS.md) · [error log](ERROR_LOG.md) |
| Scope notes | [Notes](NOTES.md) | Historical line references inside the selected excerpts |

### Selected branch excerpts

| Branch | Records | Retained excerpt |
| --- | ---: | --- |
| Acquisition | 23 | [Protected acquisition and storage-I/O contracts](acquisition/306-source-excerpt.md) |
| Codeless stack | 15 | [Codeless stack terms](codeless-stack/255-source-excerpt.md) |
| Encoding | 5 | [Editors, null transcription, and code page](encoding/215-source-excerpt.md) |
| Evidence | 4 | [Logging and validation distinctions](evidence/062-source-excerpt.md) |
| Failure | 4 | [Failure, exception, error, and warning](failure/044-source-excerpt.md) |
| Functionality | 8 | [Interpretation, demonstration, and execution](functionality/115-source-excerpt.md) |
| Historical safe registry | 6 | [Preserved SAFE-* terms](historical-safe-registry/366-source-excerpt.md) |
| Identity | 7 | [Object identity, bounds, and structural profiles](identity/146-source-excerpt.md) |
| Presentation | 3 | [Inert presentation boundaries](presentation/339-source-excerpt.md) |
| Recent control proposals | 7 | [TF-SF-006 mechanism design](provenance/TF-SF-006/DESIGN.md) |
| Recovery | 6 | [Snapshot, backup, restore, reconstruction, and recovery](recovery/089-source-excerpt.md) |

The counts above total 88. They describe the hosted registry's organization, not accepted canon.

## Distinctions that must survive review

| Do not collapse | Why |
| --- | --- |
| Registry presence → invocation permission | Every registry record explicitly carries `NONE_FROM_THIS_REGISTER` authority |
| Packet UUID → `sf-ObjectID` | Transport identity and location-independent object identity are different contracts |
| Matching digest → truth or attestation | A checksum supports byte comparison only; it does not establish authorship, completeness, or authority |
| Interpretation → demonstration → execution | These are separate output classes with different effect and permission boundaries |
| Failure → exception → error → warning | The reconstructed family preserves them as distinct non-success concepts |
| Restore → admission | A restored object remains `RECOVERED_NOT_ADMITTED` until separately validated, attested, and authorized |
| `NO_STORAGE_IO` → `NO_TARGET_STORAGE_IO` | One prohibits persistent-storage I/O by the function; the other permits independently trusted tools and destinations while prohibiting target-storage I/O |
| `sf-fallthrough` → `sf-fallback` | An independently authorized next route is not the same as a predefined restricted substitute |
| `SAFE-IF-WHAT` → `sf-IfWhat` | Their relationship remains unresolved; no automatic alias or migration is admitted |

See the [multi-pipe crosswalk](../03_MULTIPIPE_CROSSWALK.md) for the same discipline applied to the isolated prototype.

## Inspect the registry without modifying it

From this directory in PowerShell:

```powershell
$Registry = Get-Content -LiteralPath ./operation-registry/REGISTRY.json -Raw |
    ConvertFrom-Json

# Confirm the documentary record count.
$Registry.Count

# Review the branch composition.
$Registry |
    Group-Object branch |
    Sort-Object Name |
    Select-Object Name, Count

# Inspect one record and its authority boundary.
$Registry |
    Where-Object identifier -eq "sf-Recover" |
    Select-Object identifier, branch, status_as_reported, meaning,
        invocation_authority, source_availability
```

Inspect the unresolved issue ledger separately:

```powershell
$Issues = Get-Content -LiteralPath ./contradiction-ledger/ISSUES.json -Raw |
    ConvertFrom-Json

$Issues |
    Select-Object id, topic, status, observation, required_review
```

These commands read JSON and print summaries. They do not invoke an SF operation, test a provider, or change registry state.

## Review checklist

Before asserting that another design implements, replaces, or complies with an SF-family concept:

- Identify the exact documentary record and retained source class.
- State whether the claim is source fact, derived count, inference, or generated synthesis.
- Check all 13 contradiction records for a conflicting obligation.
- Keep naming similarity separate from semantic equivalence.
- Keep byte integrity, evidence validation, attestation, authorization, and promotion separate.
- Select one explicit storage-I/O contract; do not slide between the four recovered variants.
- Treat `EFFECT_UNKNOWN` as a replay and promotion blocker.
- Require independent provider evidence instead of caller-controlled trust flags.
- Preserve `RECOVERED_NOT_ADMITTED` after restoration.
- Leave the claim open when primary authority, implementation evidence, or runtime validation is absent.

## Evidence boundaries and open walls

- The original primary historical artifacts and parent archives are withheld.
- Historical line references point to a withheld secondary reconstruction or sanitized derivative material.
- The 78 inherited records and 10 additions retain reported status, not independently verified original-byte provenance.
- The 12 overlap observations create no amendment or admission.
- No canonical aliases were created.
- No candidate runtime tests are recorded in this reference.
- The executable provider policy and raw provider validation artifacts are omitted.
- Joint rollback and a compromised issuer remain unmitigated; C11 is still a hard wall.
- Six referenced source revisions remain to be retrieved and compared.
- Forty historical failed assertions remain reported as open.

For the package-level correction and proof ceiling, return to [Source disposition, authority, and correction](../01_SOURCE_DISPOSITION.md).
