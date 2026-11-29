# External authority boundary — overview

Status: staged offline research interface. This overview describes the source package's boundary specification; it is not an independent attestation.

## Separation of responsibilities

Magic Box owns deterministic contract validation, logical journal digest, local dispatch claims and reservations, candidate generation and output validation. It does not own an independent monotonic trust root, authenticated approvals, recovery authority, durable result storage policy or semantic admission.

The Python source exposes Boundary(witness=..., reconciliation=..., retention=...) and AdapterJournal(path, boundary=..., witness_id=..., budget=...). The journal uses format 4; reopening omits budget. No implicit migration or witness substitution. Adapters are explicit trusted host callables exchanging JSON-compatible objects, not isolated plugins. No network transport, discovery or fallback is supplied.

## Wire protocol

Protocol: magicbox.boundary.v0.1.

A request contains protocol, port, operation and data. A response contains the same protocol, port and operation, status (ok or hold), and data. A hold has empty data. The maximum serialized boundary message is 8192 bytes, not a process resource limit.

## Witness

All operations receive witness_id and journal_id. IDs and digests are 64 lowercase hex characters.

| Operation | Additional request fields | Successful state |
| --- | --- | --- |
| read | none | Current state |
| enroll | root | Generation 0, root, empty pending |
| reserve | old_root, new_root, generation | Original root and generation; pending new_root |
| finalize | old_root, new_root, generation | Next generation, new_root, empty pending |

State replies contain witness_id, journal_id, generation, root and pending. Pending is empty or a distinct digest. Mutations require matching acknowledgment and state readback. Failures hold rather than retry or clear pending.

An external implementation must provide authenticated identity, freshness, exclusive durable enrollment, linearizable compare-and-set and independently protected monotonic state. Local readback cannot establish those properties. Joint rollback is an explicit negative control.

## Reconciliation review

Receives journal_id, witness_id, generation, journal_root, committed_root and pending_root. Reply contains recommendation (deny or review_required) and a 64-hex reference. The local decision always remains hold, with no authority. No reset, repair, replay, reconciliation commit or release action exists.

## Retention review

Receives journal_id, transaction_key, response_hash, byte_count and data_class (synthetic, source_derived or unknown). Byte count is bounded to 1 MiB. No candidate bytes or source text are transmitted by this review interface. Same advisory-only reply and hold behavior. No store, fetch, deletion or delivery action exists. Metadata and hashes are not inherently anonymous.

## Deployment limits

The inference adapter is separate. Adapters can execute arbitrary trusted Python; they are not sandboxed. Identity pins and scope hashes are not authenticated approval. Credits are simulated. No live execution, independent trust deployment, automatic repair, durable result delivery or independent semantic admission has been established.

The full boundary specification is retained in the prepared public source package, which is not yet present in this repository.
