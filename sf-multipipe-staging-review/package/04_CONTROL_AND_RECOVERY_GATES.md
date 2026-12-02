# Construction, admission, execution, effects and recovery gates

## Gate sequence (proposed model; no runtime linkage)

1. **Construct:** declare intended operation, exact `sf-` name, representation version, source, context, bound target and expected effects. Unknown identifier or invalid construct fails closed.
2. **Qualify:** establish operating bench, source protection, storage-I/O contract, independent provider scope and verified identity **before** touching an untrusted original source.
3. **Admit:** require independently supported authority, integrity and policy evidence. Registry presence, saved state, signed-looking data and HMAC handshake are insufficient.
4. **Operate or demonstrate:** distinguish interpretation, nonexecuting dummy/competency demonstration and actual isolated execution, without conflating results.
5. **Observe:** record exactly what was attempted/observed, possible partial effects, evidence provenance, contexts and unresolved gaps.
6. **Contain:** classify error, failure, exception, warning, and `EFFECT_UNKNOWN` separately. Halt/deny when any mandatory confidence is missing.
7. **Recover:** check eligible exact bytes/lineage in isolation. A restore lands at `RECOVERED_NOT_ADMITTED` until separately validated, attested and authorized.
8. **Promote only with explicit authority:** peer reply or artifact creation is never promotion. Production remains locked until independent provider and outstanding failures are addressed.

## Critical SF invariants applied to transport

| Situation | Required disposition |
|---|---|
| `send_bytes` raises after unknown remote receipt | `DELIVERY_UNKNOWN`; **do not retry automatically**. Assess possible execution effect separately as `EFFECT_UNKNOWN` if downstream execution could have occurred. |
| File spool ready marker hashes correctly | Packet `INTAKE_VERIFIED` as bytes only; source identity, truth, authorization and controller consumption remain separate. |
| Multipipe publishes a new test packet to its isolated lane | `LOCAL_PUBLISHED_NOT_ADMITTED`; no SF or legacy spool board admission. |
| Source-protected acquisition with ambiguous write diversion | Stop; do not claim original untouched or falsely acknowledge durable write. |
| Reconstructed object matches an old digest | Candidate evidence only. Preserve lineage; no live identity or authority inheritance. |
| sf-Functionality competency request | Block target execution; produce a clearly typed demonstration only if separately authorized under applicable contract. |
| Independent provider absent | Deny-only hard wall; neither Peer_B nor Peer_A can self-certify provider trust. |

## Compounded contradiction test

Local successes can produce a globally invalid result: transport digest valid, HMAC peer accepts, a candidate `sf-copy` preserves bytes, yet the object identity is unverified, the context is wrong, or the reconstructed instruction is unauthorized. Every layer appears green; the composed outcome must still **deny**. Test the conjunction, not an aggregate count of passes.

## No public/production promotion

The original SF source states production `LOCKED` and public transfer `HOLD`. This packet is a private review handoff. The identified trust-provider hard wall cannot be bypassed by a local mock, a boolean checklist, a restored fixture, a new packet, or renamed adapter.
