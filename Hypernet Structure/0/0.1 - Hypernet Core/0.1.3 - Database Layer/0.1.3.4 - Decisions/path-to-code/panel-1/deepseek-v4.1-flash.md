The plan is not at code-start. PART A is a carefully iterated logical model, but it is a model of one range’s log and its records, not a database. PART B is broader and older; it explicitly withdraws cross-range atomic visibility and serializable cross-range transactions. The SQL Server replacement aim is not reachable with this model as written. The nearest reachable aim is a verifiable graph store with single-range ACID, cross-range sagas/eventual consistency, and a GQL surface. To become a relational replacement, it needs a transaction/snapshot layer and several model extensions.

## 1. The first code

Build **HNDB-MVP “OneRange”**: one process, one range, one log, one writer, real store-and-query, using PART A unchanged. It must be a thin vertical slice, not a toy.

Parts:

1. `hndb-address` — address grammar, canonical text, binary sort encoding, link-address suffix, total order. Produces keys for all indexes.
2. `hndb-codec` — deterministic CBOR/HN-CBOR-1, record envelope, SHA-256 digests, Ed25519 signatures. This is the byte boundary.
3. `hndb-model` — Rust types for entity, version, identity record, role occurrence, disposition, handoff, root record, cause/height. Implements D1–D43 validation.
4. `hndb-range` — one append-only log, positions, held cut = own last position, input sequence, deterministic step function for D36a, automatic records of D24/D29/D36, and state rebuild by replay.
5. `hndb-store` — append-only log file, fsync, snapshot, KV indexes. Start with `redb` or `fjall`; do not write a storage engine.
6. `hndb-query` — fetch by address, traverse D48 role edges, compute D45 visible state and D47 viewer view at the held cut. Minimal JSON query: get, list roles, traverse one step, as-of-position.
7. `hndb-api` — local embedded API plus CLI/JSON over stdin. No network, no DB server.
8. `hndb-genesis` — hardcoded genesis set: one root identity, one type-making root, one standard link type. This is required before any signature can validate.
9. `hndb-test` — conformance vectors, deterministic replay, crash/replay tests, small model-check traces.

It can store objects, links, dispositions, attachments, versions, and query them. It is real: a person can create an object, make a link, accept/refuse it, and read the view.

Left out: multiple ranges, Raft, proofs, handoff/migration, erasure, encryption, distributed resolution, GQL, access-policy language, global transactions, multiple writers, production security. Use a fixed local policy: the keeper can do everything. Do not use D42 handoff in MVP except struct definitions.

Growth without rewrite: the range state machine must be a pure function of `(state, input item) -> (state, added records)`. The log must be an interface suitable for Raft. All records must carry a range id even if always one. Later ranges reuse the same code.

## 2. What must be exact before code

For OneRange, these must be frozen to bytes or steps.

1. **Address grammar and order.** Choices: free UTF-8, DNS-like labels, length-prefixed bytes. Recommend: `ha:` plus dot-separated components; component is 1–63 bytes of `[A-Za-z0-9_-]`; final link component is `~` plus 16 random bytes base32-lower. Total order: encode as `u8 length + bytes` per component, compare bytewise; shorter prefix first. Reason: stable, no locale, matches DR-0003.
2. **Canonical record bytes.** Choices: CBOR, protobuf, custom TLV. Recommend: deterministic CBOR subset, definite lengths, sorted map keys, no floats in signed records, domain-separated tags. Reason: existing HN-CBOR-1 plan and mature Rust libraries.
3. **Hash and digest coverage.** Recommend SHA-256. Payload digest: `SHA-256("HNDB:payload:v1" || payload)`. Identity digest: Merkle root over salted leaves with domain tag. Handoff list digest: `SHA-256("HNDB:handoff-list:v1" || count || ordered length-prefixed addresses)`. Signature message: `SHA-256("HNDB:sig:v1" || record type || entity identity digest || canonical signed fields)`. Reason: simple, already proposed.
4. **Signature and key form.** Recommend Ed25519 for MVP; later add ML-DSA-65 for long-lived records. Signature envelope: `alg:u8, key_id:[32], sig:[64]`. Signature test: key must be valid in the identity key history at or before the record’s cut and not revoked. Reason: fast, small, well-supported.
5. **Genesis set.** Must be exact: root records, their addresses, identity records, keepers, keys, type-making marks. Recommend one identity root and two roots: `ObjectType` and `LinkType`; hardcode digest in binary. Reason: no valid record can exist without trusted roots.
6. **Record envelope.** Exact fields: version number, state, keeper, access policy, payload digest, causes, height, signatures. Cause encoding must be canonical set: sort by `(range_id, position)` or `(address, version, record_hash)`. Height is recomputed and rejected if wrong.
7. **Log form.** Recommend: append-only file; entry = `u32 len, u64 position, record bytes, SHA-256(prev_digest || position || record bytes)`. fsync before ack. Snapshot stores last position and state digest. Reason: replayable and Raft-able.
8. **Range state and step function.** Freeze D36a order exactly: take one input item; if request, validate and append or reject; then repeatedly run automatic step 1, then step 2, until none; then next input. State = range id, log, held record set, input count, held cut. MVP held cut = own last position. No time input. Reason: determinism.
9. **Access decision.** Recommend an explicit function `permits(caller, policy, record, cut) -> bool`. MVP policy: allow-list of Ed25519 public keys in header. D36 and D46 call this same function. Reason: isolates the undefined policy language.
10. **Query semantics.** Freeze: query reads D45 visible state at held cut; no “latest” except own log head; no cross-range read. Return absent and not-permitted identically. Reason: matches D45–D47.
11. **Index layout.** Need exact keys for address→current version, link→role occurrences, participant→dispositions, type→versions. Recommend length-prefixed canonical address keys. Indexes are rebuildable and not authoritative.
12. **Error/refusal form.** Freeze one JSON error shape for absent, not permitted, rejected, and stale. Reason: architecture requires indistinguishable refusals.
13. **Concurrency/durability.** MVP: one writer, fsync commit, readers see last committed state. No MVCC. Reason: simplest real implementation.
14. **Test vectors.** Addresses, CBOR records, digests, signatures, D36a traces, replay. No code before these.

## 3. State of the art

**Storage.** The architecture uses LSM/B-tree via `fjall`/`redb`; that is normal. For graph traversal, degree-adaptive adjacency and one-key-per-link is reasonable. The data model permits any storage because storage is outside PART A. It falls behind in not yet specifying record layout for traversal, compaction, MVCC, and crash recovery. COW is not used; LSM is a better fit for append logs, B-tree for read-heavy indexes. Use both behind one KV interface.

**Query.** The architecture says a GQL profile is not written. This is a major gap. GQL/openCypher would give declarative graph queries, type checking, and optimization. PART A permits it via D45–D49, but link-as-entity and attachments must be exposed carefully. Worst-case optimal joins, factorized and vectorized execution are not forbidden and are needed for any serious graph server. The model’s role maps and causes may complicate vectorization; start with index nested-loop and hash joins, then add WCOJ for multi-role patterns. Secondary indexes are not in PART A but are derived above it.

**Transactions.** The model gives single-log serial order and closed-cut snapshots. Within one range, MVCC/SSI or deterministic replay can give serializable snapshots. Across ranges, PART B withdrew atomic visibility and serializable transactions. That is against what SQL Server applications expect. Deterministic execution fits D36a well; it should be the range state machine. But deterministic execution alone does not create cross-range atomicity.

**Replication.** Raft/Paxos fits PART A’s “one range, one log” assumption. HLCs are not required; cuts are vector positions, which are better for verification and worse for global time. Causal consistency can be represented by causes and closed cuts. CRDTs are not central; the stub journal in PART B uses merge-by-key, which is CRDT-like. PART A permits replication as long as the range state step function is preserved.

**Verification.** PART A has hash trees, digest coverage, handoff list digest, and proofs. PART B has Merkle logs, checkpoints, transparency logs, witnesses. This is stronger than most databases. It falls behind in not yet having an authenticated range state root; DR-0066 proposes one but is unmeasured. Without it, per-record proofs are expensive.

**Formal methods.** PART A says a model checker must check sections 5 and 7; that has not been done. PART B says no protocol has been model-checked. This is the largest formal gap. TLA+ should model the range state machine and replication; Alloy for invariants; P for protocol traces; deterministic simulation testing is already planned in DR-0027 and should be built into I/O from day one. The model permits all of this.

## 4. The aim of replacing a relational server

Ordinary orders/accounts/stock applications need: multi-row and often multi-table atomic transactions; a defined latest committed state; serializable or snapshot-isolation reads; secondary indexes; unique constraints; foreign keys; a declarative query language; schema evolution; timeouts and deadlock handling; backup/restore; and operational tooling.

What can be added above PART A without changing it:

- Single-range ACID: yes, because one range has one log.
- Secondary indexes: yes, derived from records.
- Query language over D45–D49: yes, including GQL.
- Constraints within one range: yes, validated before append.
- Read snapshots as closed cuts: yes, if the protocol supplies closed cuts.
- Sagas/compensation across ranges: yes, as application-level links and records.
- Idempotency, retries, outbox patterns: yes.

What needs a change or new model/protocol:

- Cross-range atomic commit: no rule in PART A changes two entities in two ranges together. A transaction coordinator could write records in two logs, but until a commit protocol exists the database does not provide atomicity.
- Global “latest committed” state: PART A defines “at a closed cut,” not “now.” A snapshot manager and read barrier are needed.
- Serializable cross-range isolation: not present.
- Global unique constraints: not present without global index or coordination.
- Schema/type evolution: D7/D18 make type references immutable; open question 12. Needs a new version kind or replaces-link solution.
- Timeouts for reservations: D39 caution says a reservation waits until the link range answers; a withdrawal is the only escape. SQL-like lock timeout needs a new rule.

Verdict: **not reachable as a SQL Server replacement with this model as written.** The nearest reachable aim is a verifiable graph database with strong single-range ACID and cross-range eventual/saga semantics. To reach the relational aim, add a multi-range transaction layer, a snapshot/read-timestamp service, GQL/SQL surface, constraints, indexes, and schema evolution. Some of that is above PART A; cross-range atomicity and global snapshots require extending the model or the replication protocol.

## 5. The mathematics

Prove or model-check:

1. **INV-DM1, well-founded ranks.** TLA+ or Alloy, ranks 0..3, ≤5 links, ≤2 role occurrences each. Statement: no finite path of participant links returns to its start. Proof by rank decrease.
2. **INV-DM6, finite past.** TLA+, height ≤5, ≤3 causes per record. Statement: every record’s transitive cause set is finite. Likely true if D43 is enforced.
3. **REQ-DM3, finite closed cut.** TLA+, ≤3 ranges, ≤5 positions per range. Exact: for every committed record `r`, there exists a finite set `R` and positions `p` such that the cut is closed and contains `r`. This is under-specified and likely false without a protocol invariant. D44’s own example shows the risk. The protocol must forbid unbounded cross-range earlier-record expansion.
4. **INV-DM4, hard limit.** TLA+, ≤3 participants, ≤2 types, ≤3 links per participant. Exact: at every closed cut, for each participant/type/role, count of active links naming that participant in that role ≤ maximum hard limit for those type versions. Likely false or under-specified when type versions mix. Need a precise rule.
5. **INV-DM5, one home range.** TLA+ with handoff, 2 ranges, 3 handoffs. Exact: every entity with a version at a closed cut has exactly one home range at that cut. Under-specified unless the protocol proves only the old range can commit handoff and only the new range can commit later records.
6. **D36a termination.** Model check, ≤2 ranges, ≤3 links, ≤10 dispositions. Likely true under stated finiteness, but the automatic-record ordering must be checked.
7. **D32 superseded induction.** TLA+ with rank maximum 4. Exact: “superseded” is well-defined by induction from largest rank down. Under-specified if replacement chains and cuts interact.
8. **D47 viewer view termination.** Alloy, rank ≤3. Exact: the rank-ordered construction terminates and produces exactly one view for one caller/cut/policy.
9. **Access decision uniqueness.** TLA+ or Alloy. Exact: for one caller, version, and closed cut, `permits` returns exactly yes or no using only allowed inputs. Under-specified until 0.1.3.3.6 defines the language.

Most likely false or under-specified: **REQ-DM3 finite cut**, **INV-DM5 one home range**, **INV-DM4 hard limit with mixed type versions**, and **D32 superseded**. INV-DM3 is not mathematically interesting until the policy language exists.

## 6. The three largest risks

1. **The plan never becomes code because scope never freezes.** There are 13 specs, a decision register, open XQ items, and no model-checked protocol. Next week: freeze OneRange MVP scope and defer everything else. Done = a signed one-page non-goals list and a vertical-slice spec.
2. **Byte formats and state machine remain underspecified.** Address, CBOR, hash coverage, signatures, log, and D36a step order must be exact. Next week: produce Object Model v1, Log/Storage v1, and Range State v1 with test vectors. Done = a Rust programmer can implement without asking a design question.
3. **The SQL-replacement aim is incompatible with the model’s cross-range semantics.** If this is not decided now, code will be built on the wrong promise. Next week: decide single-range ACID plus sagas vs. extend for cross-range transactions. Done = a decision record with the exact guarantee table.

## 7. Order of work for the next week

1. **MVP Scope and Non-Goals.** Done = one page naming OneRange parts, guarantees, and deferred features.
2. **Object Model v1.** Done = address grammar, CBOR, SHA-256, Ed25519, genesis set, test vectors.
3. **Record and Cause Encoding v1.** Done = canonical bytes for every record type and height/cause rules.
4. **Range State Machine v1.** Done = exact D36a step function, automatic records, replay semantics.
5. **Log and Storage v1.** Done = append-log format, fsync, snapshot, index keys.
6. **Security v1.** Done = key records, signature test, access decision interface, MVP allow-list.
7. **API and Query v1.** Done = fetch, traverse, D45/D47 view, JSON errors; no GQL yet.
8. **Link Model Re-baselined.** Done = existing 0.1.3.3.2 rewritten to PART A, no old stub model language.
9. **Replication v1.** Done = single-range Raft interface and proof requirements, no migration.
10. **Transaction/Consistency Decision.** Done = single-range ACID plus sagas chosen or cross-range extension specified.
11. **Formal Verification Plan.** Done = TLA+/Alloy statements, bounds, and CI integration.
12. **Architecture Overview Reconciliation.** Done = PART B sections that contradict PART A marked obsolete or rewritten.