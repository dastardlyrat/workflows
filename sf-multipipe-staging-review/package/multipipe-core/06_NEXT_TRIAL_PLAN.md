# Next trial: gate-controlled hardening, not integration by default

## Stage sequence

1. **First-pass environment research:** enumerate Windows/Linux hosts, path mapping, mount options, trust domains, runtime versions, key custodians, backup/recovery and intended traffic volumes.
2. **Probe 1:** inspect Windows named-pipe DACLs, Linux socket directory permissions, filesystem semantics, WSL path translations and whether `<OPERATOR_SPOOL_ROOT>` maps to either uploaded snapshot location. Unknown until observed.
3. **Formulate provisional theory:** specify which primary pipe best fits expected latency, durability, confidentiality and manual control requirements. Return to Probe 1 if evidence insufficient.
4. **Probe 2:** challenge this architecture under race, disconnection, replay, cross-OS path mismatch and false attribution. Return to theory if materially contradicted.
5. **Refine:** harden reusable interfaces, adapters, policy and observability. Return to Probe 2 for unresolved unknowns.
6. **Test 1 and assess:** unit, property, adversarial and environment tests. Inconclusive is not passed.
7. **Probe 3 from results:** inspect surprising behavior; if fundamental, loop back to theory.
8. **Test 2 and test-informed probe:** reproduce under alternate pipe and OS; loop to the earliest necessary stage for faults.
9. **First-chunk dry run:** one benign opaque packet in an explicitly isolated cross-OS test lane, **not** native legacy spool. Observe marker, digest and independent receipt. No board admission.
10. **Assess, authorize, then proceed:** permission boundary remains a separate approval decision. Return to the earliest causal stage on failure and repeat dependent downstream checks.

## Priority backlog

| ID | Priority | Work / acceptance gate | Owner status |
|---|---|---|---|
| P0-01 | Blocker | Identify real Linux and Windows targets, drives, mounts, OS versions and intended owner | Operator input required |
| P0-02 | Blocker | Define endpoint identities, allowed routes and trust/key management | Operator + Peer_B review |
| P0-03 | Blocker | Review exact native legacy spool vs new schema bridge, preserve manual controller gates | Peer_B contract needed |
| P0-04 | Blocker | Configure isolated first-chunk trial; no production spool writes | Operator approval required |
| P1-01 | High | Native Windows AF_PIPE tests and Win32 DACL/reparse hardening | Unstarted |
| P1-02 | High | POSIX AF_UNIX in a host with socket permission; timeout and cancellation | Host blocked here |
| P1-03 | High | Bounded listeners, backpressure, dead-letter state and crash recovery | Unstarted |
| P1-04 | High | App-level authenticated receipt + durable dedup / reconciliation | Unstarted |
| P1-05 | High | Single/multiwriter event ledger protection, external hash anchors | Unstarted |
| P1-06 | High | Hostile concurrent writers, symlink/reparse, SMB and mount semantics | Unstarted |
| P1-07 | High | Full context/substructure/composition counter-tests | Unstarted |
| P1-08 | High | Strict anti-information and prompt-injection controls at LLM consumers | Unstarted |
| P2-01 | Medium | SSH stdio and SFTP adapter, verified host keys and least privilege | Design-only |
| P2-02 | Medium | HTTP/TLS or mTLS adapter with explicit network scope | Design-only |
| P2-03 | Medium | WSL, UNC, Windows shares, Linux mounts mapping harness | Design-only |
| P2-04 | Medium | Native FIFO and optional PowerShell/WinRM constrained adapter | Design-only |
| P2-05 | Medium | Monitor/meta-monitor probes, researcher bias inventory, epistemic gates | Design-only |
| P2-06 | Medium | Radix-9 typed mapping, minifilter opcode/bitcode mutation, GPU/voxel memory separation | User/Peer_B semantics pending |
| P2-07 | Medium | Multi-radix neural and expert-system rules interfaces to state engine | Candidate |
| P3-01 | Later | Failure injection under partition, stale mount, duplicate ACK and concurrent routes | Blocked on P1 |

## Peer_B questions (do not silently answer)

1. Which path is authoritative: user-mentioned `<OPERATOR_SPOOL_ROOT>`, historic `<HISTORICAL_SPOOL_ROOT>`, or a new root, and how is it mounted on Linux?
2. Is the first approved route a shared folder, named pipe, Unix socket, supervised stdio, SSH, or a selection of those?
3. What is the transport identity and acknowledgement contract for a Peer_A ↔ Peer_B exchange?
4. How should legacy legacy spool ready markers and legacy peer messaging transport envelopes be translated without accidental controller admission?
5. Who owns any mutation opcode, radix extension, voxel-memory write and GPU execution authority?
