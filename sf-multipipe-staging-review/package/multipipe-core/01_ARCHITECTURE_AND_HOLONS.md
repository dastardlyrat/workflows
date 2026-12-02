# Architecture: every component may be a holonic engine

The component type is a **role/capability**, not a permanently fixed class. Any holon may expose ENGINE, FACTORY, SERVICE, ADAPTER, and WRAPPER interfaces. Keep internal state private, give it explicit dependencies, and compose only through versioned interfaces.

## Layers

| Layer | Candidate generic component | Responsibility | Forbidden inference |
|---|---|---|---|
| 0 | Capability/policy holon | Explicit credentials, scopes, OS support, authorized destinations | A path or key means authorization to execute |
| 1 | Wire codec engine | Envelope validation, size, UUID, hash, binary-opaque data | Hash means truthful or authentic source |
| 2 | Transport adapter holon | File-spool, IPC, stdio, later SSH/SMB/TLS | Write means remote delivery |
| 3 | Multipipe router factory/service | Named routes, selection, attempt and uncertainty statuses | Error means safe-to-retry |
| 4 | Provenance/evidence engine | Source evidence, attributed identity, content trust, anti-information | HMAC peer is a human/agent identity |
| 5 | State/event engine | Independent delivery, trust, epistemic, permission and execution axes | Advancing one axis advances others |
| 6 | Monitor + meta-monitor engines | Liveness, missing markers, drift, monitor correctness, bias inventory | Healthy indicators imply true conclusions |
| 7 | Expert-system rules engine | Policy gates, contradiction checks, control-loop return stage | Rule firing equals scientific evidence |
| 8 | Research engine | Probe, theory, refine, test, counter-probe, dry-run | Local passes imply joint consistency |
| 9 | Protocol bridge and controller | Candidate translation into legacy spool/legacy peer messaging/LEGACY_TRANSPORT_PROFILE/Peer_B after review | Schema similarity implies compatibility |

## Prototype implementation

- `multipipe/wire.py`: `Packet`, bounded canonical JSON encoding, strict decode and SHA256.
- `multipipe/spool.py`: separate manual file-spool lane.
- `multipipe/ipc.py`: single-message authenticated local Listener/Client.
- `multipipe/stdio.py`: four-byte length-prefix framed streams.
- `multipipe/router.py`: explicit named routes, uncertainty-preserving submission, state-vector types.
- `multipipe/factory.py`: typed constructor registry and a holon specification.
- `multipipe/ledger.py`: optional single-writer hash-chained diagnostic journal.
- `multipipe/cli.py`: operator-safe observation and explicit staging.

## Research-oriented motion taxonomy

Track movement of a claim or an operational change as separate, labeled hypotheses:

- **Lateral motion:** change pipe, method, scale or adjacent frame without claiming progress toward truth.
- **Anti-motion:** evidence showing movement is misleading, counterproductive, blocked or reversible.
- **Fuzzy motion:** ambiguous progress; do not collapse into a binary pass.
- **Context motion:** changed environment, assumptions, vocabulary, authority, goals or test conditions.
- **Motion bias / impetus:** pressure to proceed, optimize throughput, or complete a stage despite weak support.

Each motion should carry a source, confidence, expected countereffect, and return-to-stage decision. When the monitor itself supplies these labels, audit the monitor's assumptions in an independent meta-monitor pass.

## Composition-failure guard

Individually correct substeps can have an invalid composite result. Treat the entire route—origin → transport → bridge → gate → controller—as an independent proposition that must be tested. Example: (A) payload digest valid, (B) HMAC peer connected, (C) controller intake parsed, but the asserted claim is false or intended for a different context. All local steps can pass while the global interpretation fails. **Never sum local passing booleans into global correctness.**
