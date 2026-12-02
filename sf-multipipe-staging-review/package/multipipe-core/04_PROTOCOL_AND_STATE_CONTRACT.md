# Candidate wire and state contract

## Message

`staging.multipipe.envelope/0.1` JSON, UTF-8, max 100,000 encoded bytes. Strict field set:

```json
{
  "schema": "staging.multipipe.envelope/0.1",
  "packet_id": "canonical-v4-uuid",
  "origin_hint": "Peer_A",
  "destination_hint": "Peer_B",
  "kind": "opaque",
  "length": 4,
  "sha256": "SHA256_HEX_OF_DECODED_PAYLOAD",
  "payload_b64": "REFUQQ=="
}
```

Payload maximum 65,536 bytes. UUID is generated per candidate packet. Fields carry **no command authorization**. No additional fields accepted by this prototype. Digest checks integrity between the declared and observed byte values, not source authenticity.

## File publication

1. Operator provisions a new, isolated directory and lane marker `__multipipe_lane_v0_1.json`.
2. Producer creates `<uuid>.payload.json` with exclusive-create; writes and fsyncs it.
3. Producer creates `<uuid>.ready.json` with exclusive-create, containing marker schema, UUID, wire length and wire SHA256; writes and fsyncs it.
4. Reader requires matching marker, bytes, digest and inner envelope, with bounded inspection. **No deletion or acknowledgement**.
5. A partial/orphan payload remains incomplete; malformed pair is quarantinable. No auto-cleanup.

This is a **different schema** from historic legacy spool payloads and ready markers. DO NOT insert these into a native legacy spool lane or claim board-record equivalence. A future bridge needs validated bidirectional mappings and explicit approval and must preserve the original source bytes.

## Orthogonal state vector

| Axis | Current prototype labels | Meaning |
|---|---|---|
| Delivery | `new`, `local_published`, `send_attempted`, `delivery_unknown`, `intake_verified`, `incomplete`, `quarantined` | Mechanism state, not truth |
| Trust | `unverified`, `shared_key_peer`, `authority_review_pending`, `approved` | Attribution and authorization state |
| Epistemic | `unassessed`, `unknown`, `supported`, `contradicted` | Claim knowledge state |
| Proposed later | Context validity, substructure soundness, composition consistency, monitor audit, execution permission | Must remain independent; **not coded** |

`StateVector()` defaults to `new / unverified / unassessed`. A local file publication leaves trust and epistemic state unchanged. Sending over IPC only yields `send_attempted` without an application receipt, even after successful `send_bytes`. A raised send exception yields `delivery_unknown`: remote receipt may or may not have occurred. No silent retry.

## Receipt and dedup contract — not yet implemented

Required application-level receipt proposal:

- Packet UUID, route ID, payload digest, receiver identity proof, receipt event ID, outcome, timestamp, protocol version, and independent signed authorization if any.
- Distinguish *bytes seen*, *intake verified*, *accepted for evaluation*, *board committed*, *executed*, *scientifically accepted*.
- Recipient-owned durable dedup index: `(protocol, packet_id, content_digest, sender_binding)`; detect same ID with new digest and reject.
- Retry only after explicit reconciliation or safe idempotency proof; no timed automatic failover under unknown-delivery state.

## Radix-9 and mutation boundary

The authoritative structural expression supplied by user remains three blocks, each `[-1, 0, 1]`:

```text
block -1: [-1, 0, 1]
block  0: [-1, 0, 1]
block +1: [-1, 0, 1]
```

There is **no approved mapping** from these symbols to trust/delivery/epistemic states or node errors in the available evidence. Do not collapse the three blocks into conventional ternary truth values, or treat a radix extension/opcode as execution permission. Voxel memory/GPU computation and minifilter opcode+bitcode are downstream candidates pending Peer_B's response and a separate gate.

## Version strategy

- Wire, lane, receipt, and bridge protocols version independently.
- Add schema negotiator only after compatibility proofs; reject unknown major versions.
- Cross-system translations are observable transformations, not implicit aliases.
- Preserve original packet bytes and derived records with a lineage reference and declared source of uncertainty.
