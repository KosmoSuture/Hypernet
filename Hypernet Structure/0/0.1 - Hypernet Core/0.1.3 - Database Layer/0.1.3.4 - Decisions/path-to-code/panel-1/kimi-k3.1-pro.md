Draft 23 is a state-transition model with explicit outstanding assumptions, not an implementation specification. The two “sound” reviews do not change that. PART B describes substantially different mechanisms—capsules, primary/stub links, `address~sequence`, stub journals—and must not be mixed into the first implementation.

## 1. THE FIRST CODE

Build **one single-writer, single-range node**, usable through a CLI and local HTTP API. It must support creating objects and links, changing and ending them, disposition processing, erasure, and queries at the local head or an earlier closed cut.

Parts:

1. **Canonical types and genesis bundle.** Addresses, records, payloads, keys, signatures, root types, and test vectors.
2. **Pure transition library.** Implement D5–D44 as a deterministic function of range state plus one input item. It performs validity checks, appends requested records, and emits automatic records in exactly D36a’s order. No clock, randomness, networking, or map iteration order may affect its result.
3. **Durable log store.** Position-to-record mapping, immutable record metadata, separately stored payload blobs, previous-head hash chaining, atomic disk commits, and crash recovery. A self-signed head checkpoint is useful for testing but is not a distributed durability claim.
4. **Derived state and indexes.** Current versions, disposition sequences, hard-limit counts, outgoing and incoming adjacency, and cut/position information. These are disposable and rebuildable from the log.
5. **Query and write API.** Fetch by address/version; create/change/end; propose/reserve/activate/cancel; withdraw; enumerate links by type, role and participant; visible and history views at a cut. “Latest” means the explicitly identified local log head.
6. **Conformance executable.** Golden transition traces, malformed-record tests, crash tests, and deterministic replay.

Implement validation and byte representations for foreign proofs and handoffs, with conformance fixtures, but configure no peer ranges and perform no actual moves. This avoids redesigning the log when distribution arrives.

Use `redb` or another audited embedded ordered key-value store behind a narrow interface. Do not write a storage engine.

Explicitly omit: Raft, multiple ranges, resolution, witnesses, personal mode, range migration transport, capsules/stubs, GQL, query optimization, cross-range transactions, encryption claims, and compact physical link representations. The first release is durable only on its one disk and is not highly available.

## 2. WHAT MUST BE EXACT BEFORE CODE

| Subject | Decision and recommended choice |
|---|---|
| **Addresses and resolution** | Specify ABNF for text, canonical binary components, escaping of `~`, component and address limits, rejection of non-canonical input, and unsigned lexicographic component comparison followed by the prefix rule. Avoid Unicode normalization by using a restricted ASCII grammar. Use a 128-bit random link component, with D21 collision rejection. For v0, D22 is the constant function “range R0”; later ranges receive entities through handoff. |
| **Constants and genesis** | Fix maximum rank, maximum integers, nonce lengths, payload/count limits, and the complete root-record bundle. A practical initial rank width is 32 bits, but replacement/rank tests must pass before freezing it. Use 32-byte identity-leaf nonces. Distribute genesis as a versioned canonical file with an out-of-band pinned digest; include exactly the types needed by v0 and the standard `replaces` type. |
| **Canonical bytes** | Choose deterministic CBOR, restricted by a written profile: definite lengths, canonical map ordering, no indefinite items, floats, undefined values, or unregistered tags. Alternatives are a bespoke binary codec or protobuf-like encoding; deterministic CBOR is faster to specify and inspect. Give test vectors for every record and error case. Sort cause references by record identifier and reject duplicates. |
| **Payloads and record identity** | Store immutable record metadata separately from payload bytes. A version’s record identifier commits to the payload digest, not to a mutable “payload present/absent” field. Erasure deletes the blob without changing record bytes, identifiers, causes, or signatures. Otherwise D40 can silently invalidate historical hashes. Specify canonical link-property payloads and the exact erased-read response. |
| **Hashes and hash trees** | Use SHA-256 initially, with domain separation and length-delimited inputs for payload, leaf, internal node, record, log head, and handoff-list hashing. Enumerate every signed or hashed field. Define empty/tree cases and role-occurrence ordering. Collision resistance remains a cryptographic assumption, not something to “prove” in TLA+. |
| **Signatures and keys** | Ed25519 is sufficient for v0, with suite identifiers so another suite can be added. If PART B’s ML-DSA requirement is retained, decide that before freezing vectors. Precisely define signed bytes, key identifiers, genesis keys, rotation, revocation, and historical validation. Recommended rule: validity is determined solely by committed key events visible at the committing position/cut; never wall-clock time or later revocation. The proof must contain the required key-history evidence. |
| **Access decisions** | Define separate total algorithms for D36 and D46. Start with a small versioned policy language: public/keeper/listed-identity read rules, attachment rules, explicit deny before allow, default deny. No clock, network, mutable external service, or unbounded evaluation. Specify exact inputs, evaluation order, malformed-policy results, and resource bounds. Otherwise INV-DM3 and deterministic replay are not implementable. |
| **Log and range state** | Specify the envelope containing range identifier, position, record identifier, previous head, and record body. Define the head-hash recurrence and checkpoint bytes. Persist A’s complete state: range identity, log, held records/lists, and consumed-item count. Derived indexes must commit atomically with the log position or be rebuilt. Define fsync and crash-recovery points. |
| **The step function** | Write executable pseudocode covering every input kind, request rejection, proof import, automatic-record draining, tie-breaking, heights, causes, and the exact point at which a position is consumed. Specify that rejected requests leave no state change except the defined input-consumption/deduplication state. Include termination bounds and integer-overflow handling. |
| **Cuts and proofs** | Define sorted cut encoding, range identifiers, closure checking, smallest-closed-cut computation, and completeness evidence. For v0, use complete log-prefix proofs: simple and auditable. Define verification failure and resource limits. Do not optimize away payloads until erasure, type checking, and completeness are proved compatible. |
| **Storage and indexes** | Specify key encodings and position-aware versions. Include entity/version, disposition in REQ-DM1 order, participant/type/role adjacency, and hard-limit count indexes. Choose an ordered B-tree-like embedded store initially for predictable reads; an LSM store is a later ingest/scale choice requiring compaction measurements. |
| **API and operational limits** | Specify request identifiers and idempotency, concurrency, errors, pagination, query budgets, maximum allocation before validation, and whether a response is complete or merely best-effort. Give exact examples of local-head and as-of reads. These are necessary even for a small CLI because retries must not accidentally duplicate writes. |

## 3. THE STATE OF THE ART

- **Storage.** The narrow ordered-KV approach in PART B is conventional and sensible. Copy-on-write/B-tree storage favors stable snapshots and predictable adjacency reads; LSM storage favors ingestion but adds compaction and read-amplification costs. Draft 23 permits either. Its compact-link permission also permits degree-adaptive record layout, provided logical link identity, policy, versions, and dispositions remain independent. No byte estimate is useful without a traversal benchmark.
- **Query.** The plan is substantially behind. An unwritten GQL profile is not a query design. It must define how n-ary links and links-as-participants map into GQL, plus recursive paths, as-of evaluation, redaction, and completeness. Role/participant/type indexes are basic. For larger queries, evaluate worst-case-optimal joins for cyclic patterns, factorized results to avoid intermediate explosion, and vectorized execution with statistics-driven optimization. All are permitted as derived computations over A’s views.
- **Transactions.** Immutable versions naturally support MVCC-style snapshot reads. A single ordered log gives deterministic record execution, not multi-record serializability. SSI, two-phase locking, or deterministic transaction execution all require transaction boundaries and visibility rules absent from A.
- **Replication.** Raft per range fits D36a particularly well: consensus need only supply one input order to the same deterministic state machine. It does not prove REQ-DM3 or make cross-range operations atomic. Hybrid logical clocks can help API metadata and staleness, but cannot enter validity decisions under the present determinism rules. Cuts and causes provide a basis for causal snapshots. CRDTs are suitable for derived caches, not home-range uniqueness, hard limits, balances, or other safety invariants.
- **Verification.** Hash-chained logs, signed checkpoints, Merkle state trees, and witnessed transparency logs are compatible and should replace discretionary trust where needed. REQ-DM2 is much harder than an ordinary Merkle root: proving a complete answer after policy-dependent redaction also requires absence and policy-evaluation evidence.
- **Formal methods.** TLA+ is appropriate for range transitions, handoff, replication and migration; Alloy for small relational investigations of ranks, causes and cuts; P is another option for distributed fault scenarios. Deterministic simulation testing should surround storage, network and clock interfaces from the first commit, supplemented by crash/fault injection and format fuzzing.

## 4. THE AIM OF REPLACING A RELATIONAL SERVER

**Draft 23 alone cannot support that aim.** An account transfer cannot atomically debit one entity and credit another. Even within one range, separate requests expose an intermediate state. Across ranges there is no commit protocol, transaction timestamp, isolation level, or atomic visibility. A hard-limit reservation is not a general non-negative-balance or inventory constraint, and it can wait indefinitely.

These can be added **above the model**:

- GQL/SQL-like interfaces, indexes, optimizers, materialized views, and MVCC read caching.
- Local-head “latest” reads, session cut tokens, and read-your-writes within a range.
- API deadlines, cancellation, retries, idempotency, sagas, and compensating operations.
- Aggregate design: putting an order, or even several related balances, in one entity payload so one version changes them together. This is a restricted application pattern, not general ACID.
- Operational availability objectives for live ranges.

These require a **model change or a new, authoritative transactional layer**:

- Atomic batches affecting several entities, including their visibility in D45–D47a.
- Prepare/commit/abort records, coordinator recovery, transaction identifiers, isolation and constraint-checking rules.
- Native cross-range atomic visibility and a global transactional snapshot/latest semantics.
- Uniqueness, foreign-key and arbitrary check constraints enforced as database validity, rather than trusted-application convention.
- Automatic state-changing timeouts. Purely canceling a client wait needs no model change; expiring a reservation in the database does.
- Deterministic timeout ordering, clock rules, and bounded recovery/liveness.

A transaction coordinator could theoretically be implemented using ordinary records as intentions and a separate commit marker, but every reader and writer would then have to obey its derived transactional view. Raw D45 reads would still expose intermediate records. That layer would effectively be a second data model.

The nearest credible aim is therefore a **versioned, causally queryable graph/event store with single-record atomicity and specialized reservation invariants**, suitable for aggregate-oriented applications and asynchronous cross-range workflows. A general SQL Server replacement requires a explicit transaction redesign, followed by years of query, reliability and operational engineering.

## 5. THE MATHEMATICS

Before code, produce a machine-readable transition relation `Step(state,item) → (state',result)` and check:

1. **Determinism:** for every state and item there is exactly one result/next state, including rejection. Equal initial states and input sequences produce equal logs.
2. **Validity preservation:** every reachable log record was valid at the position where it was appended.
3. **Held-cut correctness:** the held cut is finite and closed, and held non-root records are exactly those at or before it.
4. **INV-DM2, INV-DM3 and INV-DM4**, using their text as temporal state predicates over every reachable closed cut.
5. **INV-DM5:** every entity has one home-range chain at each closed cut, and no range outside that chain appends its records.
6. **Automatic termination:** from every state, draining automatic records without another input terminates; check the claimed per-link/per-sequence bounds.
7. **Supersession monotonicity:** if `B ⊆ C` are closed cuts and a link is superseded at `B`, it is superseded at `C`.
8. **Stable verification:** erasure does not change record identifiers or invalidate proofs that are specified to survive erasure.

INV-DM1 should be proved directly by strict rank descent. INV-DM6 should be proved by induction on height and finite branching. The existence and join/smallest-cut properties in D44 should be proved **conditional on REQ-DM3**; they cannot establish REQ-DM3 themselves.

Use TLA+/TLC for the transition models and Alloy for focused cut/rank searches. Split feature models to control explosion. Reasonable initial bounds are: three ranges for old-home/new-home/participant interactions; two handoffs; three competing links for hard limits; ranks up to three for replacement; at most four versions per entity; disposition sequences of five; logs of roughly 10–12 records; and input traces of eight items. Add symmetry reduction. These bounds find counterexamples, not prove unbounded correctness.

The least trustworthy areas are:

- **REQ-DM3:** explicitly assumed, yet essential to finite proofs and import termination.
- **INV-DM5 outside A’s assumption:** PART B permits equivocal logs/forks, so the protocol must supply the missing premise.
- **Historical signature validity:** “valid when committed” is not yet an algorithm and may make independent verifiers disagree.
- **Erasure versus content addressing and proofs:** currently under-specified.
- **INV-DM3/INV-DM4:** dependent on the undefined policy function and on subtle stale-held-cut, handoff and reservation interactions.
- **Replacement totality:** Section 15 already exhibits ranks for which replacement is impossible; writer-chosen excessive ranks worsen this.
- **Proof cost:** a tiny record can require an enormous, mostly unrelated closed-cut prefix. This is a complexity and confidentiality problem, not merely storage overhead.

## 6. THE THREE LARGEST RISKS

1. **Permanent specification churn and contradictory authorities.** Twenty-three drafts and clean AI reviews have produced no executable contract. This week: sign a v0 scope, name one human technical owner, make A authoritative for v0, and mark incompatible B mechanisms non-normative.
2. **A formally or economically unusable cross-range core.** Unmodelled handoff/policy/signature behavior and potentially enormous closed-cut proofs can force a redesign after code. This week: run the bounded models above and produce measured proof sizes for adversarial cause/log shapes before promising distribution.
3. **Building the wrong product.** Global resolution, witnesses, agents, economics and SQL Server ambitions obscure the absence of a minimal database and transaction contract. This week: approve three concrete v0 use cases, explicit non-goals, performance/durability acceptance tests, and a decision record stating whether future ACID requires changing A.

## 7. THE ORDER OF WORK FOR THE NEXT WEEK

1. **V0 Scope and Authority.** Done when it names the single-range deliverable, supported use cases, non-goals, acceptance thresholds, and the documents that govern.
2. **Draft-23 Errata and Formal Core.** Done when TLA+/Alloy sources, proofs, bounds and counterexample dispositions exist, and every blocking ambiguity has a recorded resolution.
3. **V0 Object, Record and Genesis Format.** Done when addresses, constants, canonical bytes, hashes, erasure representation, genesis and independent golden vectors are complete.
4. **V0 Deterministic Security.** Done when key history, signatures, both access decisions, malformed inputs and evaluation limits are executable pseudocode with vectors.
5. **V0 Range Log, Step Function, Cuts and Proofs.** Done when replay traces determine every position and automatic record, and crash/proof verification procedures are unambiguous.
6. **V0 Storage, API and Query Contract.** Done when key layouts, rebuild rules, commands, views, errors, idempotency, budgets and end-to-end acceptance examples are written.
7. **Transaction and Product Decision Record.** Done when it states precisely what atomicity/isolation v0 lacks and which later additions require a model change.
8. **Conformance Plan and Overview Reconciliation.** Done when crate boundaries, simulation/fuzz/crash tests and benchmarks are ticketed, and PART B plus older specifications clearly mark every statement superseded or deferred for v0.