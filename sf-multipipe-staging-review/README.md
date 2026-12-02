# SF-family / multi-pipe staging review

A preserved review kit for examining two related—but deliberately unmerged—pieces of work:

1. a documentary reconstruction of the **SF-family**, including its operation registry, safety boundaries, contradictions, and unresolved authority requirements; and
2. an isolated **multi-pipe Python prototype** for bounded packets, local spool lanes, framed streams, and guarded local IPC.

This is a sanitized, non-normative review snapshot. It is useful for inspection, testing, and design discussion. It is **not** an admitted SF runtime, a production transport, or permission to execute a payload.

[Start with the review packet](package/00_READ_ME_FIRST.md) · [Read the SF-family reference](package/sf-family-reference/README.md) · [Open the multi-pipe prototype](package/multipipe-core/00_READ_ME_FIRST.md) · [Download the original ZIP](../downloads/SF_MULTIPIPE_STAGING_REVIEW_v0_1_0.zip)

> [!IMPORTANT]
> The package's `HOLD`, `NOT_SENT`, and private-staging fields record its state when the snapshot was prepared. They remain unchanged as source evidence. Publication here changes the transfer state only; it does not grant canon, invocation authority, runtime admission, or production readiness.

## What is in the snapshot

| Area | What it provides | What it does not prove |
| --- | --- | --- |
| [Review packet](package/00_READ_ME_FIRST.md) | Source disposition, architecture map, crosswalk, gates, risks, peer-review request, and next-trial plan | Acceptance, canon, or closure of the recorded walls |
| [SF-family reference](package/sf-family-reference/README.md) | 88 documentary operation records across 11 branches, selected source excerpts, provenance notes, and contradiction records | A runnable allowlist, complete primary-source reconstruction, or invocation authority |
| [Multi-pipe prototype](package/multipipe-core/00_READ_ME_FIRST.md) | Packet encoding, bounded local spool publication, scan/inspect operations, framed streams, local IPC primitives, routing state, and a hash journal | Cross-host delivery, payload execution, durable acknowledgment, or production trust |
| [Integrity evidence](package/CHECKSUMS.sha256) | Current hosted checksums for 66 package members plus the staging verification record | Authorship, truth of documentary claims, or safety outside the tested scope |
| [Original ZIP](../downloads/SF_MULTIPIPE_STAGING_REVIEW_v0_1_0.zip) | The exact supplied archive, preserved for download | Independent attestation of withheld private lineage |

## How the local spool behaves

The command-line path is intentionally narrow:

```text
input file
   |
   +-- dry-run --> length + SHA-256 only
   |
   +-- stage --confirm-stage
          |
          +-- isolated local lane
                 |-- <packet-id>.payload.json
                 +-- <packet-id>.ready.json
                          |
                          |-- scan
                          +-- inspect
```

- `dry-run` reads a file, applies the payload-size limit, and reports its length and digest. It does not create a lane.
- `stage` refuses to write unless `--confirm-stage` is present.
- A staged packet is written to an explicitly named local lane as a payload/ready pair.
- `scan` inventories bounded lane state. It does not delete, acknowledge, consume, or execute packets.
- `inspect` verifies the marker, digest, packet identifier, and wire envelope before reporting metadata.
- The CLI does not provide an automatic drain, remote-send, or payload-execution command.

## Before you begin

The examples below use PowerShell and a current Python 3. The prototype uses only Python's standard library. On systems where Python is exposed as `python3`, substitute that command for `python`.

Clone the repository and enter its root:

```powershell
git clone https://github.com/dastardlyrat/workflows.git
Set-Location ./workflows
```

## How-to 1: review and verify without staging a packet

### 1. Confirm the preserved ZIP

```powershell
$Expected = "d616af94047b1a44bc7b69f36b7e5c5ab9511c3b837de4a6cae7b214b195f641"
$Archive = "./downloads/SF_MULTIPIPE_STAGING_REVIEW_v0_1_0.zip"
$Actual = (Get-FileHash -LiteralPath $Archive -Algorithm SHA256).Hash.ToLower()

if ($Actual -ne $Expected) {
    throw "Archive checksum mismatch: $Actual"
}

"Archive verified: $Actual"
```

### 2. Read the evidence in order

1. [Source disposition and proof ceilings](package/01_SOURCE_DISPOSITION.md)
2. [SF architecture and branches](package/02_SF_ARCHITECTURE_AND_BRANCHES.md)
3. [Multi-pipe/SF candidate crosswalk](package/03_MULTIPIPE_CROSSWALK.md)
4. [Control and recovery gates](package/04_CONTROL_AND_RECOVERY_GATES.md)
5. [Open walls and risks](package/05_OPEN_WALLS_AND_RISKS.md)
6. [Next trial plan](package/07_NEXT_TRIAL_PLAN.md)

### 3. Run the isolated unit suite

Run from the prototype root so the local `multipipe` module is importable:

```powershell
Set-Location ./sf-multipipe-staging-review/package/multipipe-core
python -m unittest discover -s tests -v
```

The tests use temporary fixtures and do not stage a packet into a lane you provide.

### 4. Inspect nominal capabilities

```powershell
python -m multipipe.cli capabilities
```

This reports platform eligibility and implementation status. It does not probe a live endpoint or establish connectivity.

### 5. Dry-run a local file

```powershell
python -m multipipe.cli dry-run --file ./00_READ_ME_FIRST.md
```

Expected state:

```json
{
  "state": "assessed_only_no_publication"
}
```

The actual output also contains the file length and SHA-256 digest.

## How-to 2: stage and inspect one isolated local packet

Stay in `sf-multipipe-staging-review/package/multipipe-core`. This trial creates a uniquely named directory under the operating system's temporary folder and writes only inside that directory.

### 1. Create a disposable input and lane root

```powershell
$TrialRoot = Join-Path ([System.IO.Path]::GetTempPath()) ("sf-multipipe-review-" + [guid]::NewGuid().ToString("N"))
$InputFile = Join-Path $TrialRoot "sample.txt"

New-Item -ItemType Directory -Path $TrialRoot | Out-Null
[System.IO.File]::WriteAllText($InputFile, "isolated review sample")

"Trial root: $TrialRoot"
```

### 2. Assess the input without publishing

```powershell
python -m multipipe.cli dry-run --file $InputFile
```

### 3. Explicitly stage it to a local lane

```powershell
$Stage = python -m multipipe.cli stage `
    --file $InputFile `
    --root $TrialRoot `
    --lane to_peer_b `
    --origin Peer_A `
    --destination Peer_B `
    --kind text `
    --confirm-stage | ConvertFrom-Json

$Stage
```

Expected state: `local_published_not_admitted`. The origin and destination values are hints in a test envelope, not authenticated identities.

### 4. Scan the lane

```powershell
python -m multipipe.cli scan --root $TrialRoot --lane to_peer_b
```

A complete, matching payload/ready pair is reported as `verified_not_admitted`.

### 5. Inspect the staged packet

```powershell
python -m multipipe.cli inspect `
    --root $TrialRoot `
    --lane to_peer_b `
    --id $Stage.packet_id
```

Inspection verifies the local envelope and digest, then reports metadata. It does not deserialize the payload into an executable action.

### 6. Examine the files that were created

```powershell
Get-ChildItem -LiteralPath (Join-Path $TrialRoot "to_peer_b") |
    Select-Object Name, Length
```

The example intentionally leaves the uniquely named trial directory in your temporary folder so you can inspect it. Remove that exact directory with your normal temporary-file cleanup after review.

## State labels

| State | Meaning |
| --- | --- |
| `assessed_only_no_publication` | The input was read and hashed; no spool packet was created |
| `local_published_not_admitted` | A packet was written to an isolated local lane; no SF or production admission followed |
| `verified_not_admitted` | The stored envelope and ready marker passed local integrity checks; authority remains absent |
| `incomplete` | Only one member of the payload/ready pair is present |
| `quarantinable` | The pair exists but fails parsing, identity, or integrity checks |

These labels are deliberately narrower than “sent,” “received,” “executed,” or “authorized.”

## Validation and known limits

Publication checks:

- at initial publication, all 67 archive members matched the hosted package files byte-for-byte;
- after the documented SF-family README repair, 65 of those 67 files remain byte-identical while the README and hosted checksum ledger intentionally differ;
- all 66 current hosted member checksums pass; the original checksum ledger remains in the preserved ZIP;
- every retained JSON document parsed;
- the Windows unit run completed 36 tests: 35 passed and the AF_UNIX test was skipped by its platform guard;
- the preserved ZIP is 99,218 bytes and has SHA-256 `d616af94047b1a44bc7b69f36b7e5c5ab9511c3b837de4a6cae7b214b195f641`.

The package's [staging verification](package/STAGING_VERIFICATION.json) records a separate environment in which all 36 tests passed. Neither result establishes native Windows named-pipe behavior, cross-machine transfer, WSL/SMB/SSH/SFTP/WinRM/TLS behavior, durability under power loss, hostile-concurrency safety, SF compliance, or production readiness.

The independent trust provider remains unimplemented, 13 documentary review issues remain open, and 40 historical failed assertions remain reported as unresolved. See [Open walls and risks](package/05_OPEN_WALLS_AND_RISKS.md) before proposing integration.

Post-publication editorial changes are recorded in [`PUBLICATION_CHANGES.md`](PUBLICATION_CHANGES.md).

## Source inventory

| Identifier | Location | Type | Version/status | Authority | Accessibility | Integrity | Relevance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `source-zip` | [Download](../downloads/SF_MULTIPIPE_STAGING_REVIEW_v0_1_0.zip) | ZIP archive | 0.1.0; sanitized pre-publication review snapshot | User-supplied source artifact | Full | SHA-256 above | Preserved publication payload |
| `source-members` | [Package](package/00_READ_ME_FIRST.md) | Markdown, JSON, and Python | 0.1.0 source with documented publication overlay | Original archive plus two declared hosted-file changes | Full | [66 current hosted member checksums](package/CHECKSUMS.sha256); original ledger remains in the ZIP | Browsable review and isolated tests |
| `hosting-readme` | This page | Markdown | Publication guide | Generated synthesis; not package canon | Full | Git history | Orientation and reproducible local walkthroughs |

Public access is not a license or an authority grant. Review the package's source disposition and the repository's usage notices before reuse.
