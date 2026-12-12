Part A is a coherent logical model, but it is not yet an implementable database specification. Part B must not be used as an implementation guide: its embedded links, sequence addresses, stub journals, encrypted capsules, and old state rules conflict with Part A’s full link entities, random link addresses, dispositions, causes, and cuts.

The right objective for the next week is to freeze a single-range executable profile, not to finish the global system.

## 1. The first code

Build one durable range in one process, with one serialized writer. It should contain:

1. **Canonical model crate**

   Defines addresses, entities, versions, link types, role occurrences, dispositions, causes, cuts, records, and errors. It performs no I/O. Invalid states must be unrepresentable where practical.

2. **Canonical codec and cryptography crate**

   Encodes every record deterministically, computes payload and identity digests, builds D8 trees, signs the exact D30 preimages, and verifies signatures. Ship test vectors before storage code.

3. **Pure range state machine**

   A function conceptually equivalent to:

   `step(range_state, ordered_input_item) -> records_appended | rejection`

   It validates requested records, assigns positions and heights, drains D36a automatic records in the specified order, and produces identical bytes from identical state and input. This is the future replicated-state-machine core.

4. **Durable single-range log**

   An append-only authoritative log with crash recovery. Use a mature embedded transactional B-tree, such as redb, rather than writing a storage engine. Commit the log entry, idempotency result, and updated indexes in one local transaction. The indexes are disposable and rebuildable from the log.

5. **Materialized indexes**

   At minimum:

   - entity address → identity and latest version;
   - entity address/version → record;
   - participant → link type → link;
   - link → role occurrences;
   - participant/link → disposition sequence;
   - record digest or `(range, position)` → record;
   - cause → dependent records;
   - type → entities.

   Store adjacency one key per role occurrence initially. Do not pack graph blocks yet.

6. **Minimal accepted schema**

   A fixed genesis set, identity type, ordinary object type, and one link type with no replacement rule and no hard limit. Support:

   - create object;
   - propose, activate, change, cancel, and end a link;
   - create and change dispositions;
   - change keeper;
   - read history and visible state.

   The implementation may support a strict subset of permitted operations, but every accepted operation must obey Part A exactly. Unsupported features return a stable error; they must not be approximated.

7. **Local API and CLI**

   Provide signed writes and these reads:

   - fetch entity/version by address;
   - fetch history;
   - match links by type, role, and participant;
   - one-hop and bounded multi-hop traversal;
   - read at an explicit cut token or the locally committed head.

   Use a typed query AST internally. Do not invent a temporary textual language that later has to be maintained alongside GQL.

8. **Recovery and conformance harness**

   Rebuild all indexes from genesis plus log; inject crashes at every commit boundary; replay recorded inputs; compare final record bytes and query results.

Leave out networking, Raft, multiple ranges, handoff, foreign-record proofs, replacement, hard limits, encryption, public resolution, cold storage, detached ranges, GQL text syntax, query optimization, and cross-range transactions.

This can grow without a rewrite only if the pure state machine, canonical bytes, log authority, explicit range identifier, cut tokens, and storage abstraction exist from the first commit. Do not make redb’s key layout or “latest local value” part of the public semantics.

## 2. What must be exact before code

These decisions require a normative specification and test vectors.

1. **Address grammar and order**

   Decision: define canonical text, canonical binary form, limits, component types, prefix comparison, link-component marking, and rejection of noncanonical input.

   Choices include Unicode strings, arbitrary byte components, or typed components. Recommend typed byte components, an ASCII escaped text form, unsigned lexicographic comparison of canonical component encodings, at most 64 components and 255 encoded bytes. Use a 128-bit cryptographically random link suffix and reject collisions against D21’s list. This avoids Unicode normalization and locale-dependent ordering.

2. **Canonical record encoding**

   Choices include bespoke binary, Protobuf, or deterministic CBOR. Recommend RFC 8949 deterministic CBOR under a strict profile: definite lengths only, shortest integers, no floats initially, duplicate map keys forbidden, unknown consensus fields rejected, sets sorted by canonical encoded bytes. Length-prefix every top-level record and include a format version and record-kind tag.

   Define exact encodings for absent values, causes, role maps, signers, policies, signatures, handoff lists, and payloads. “A set” is not an encoding rule.

3. **Digest domains**

   Use SHA-256 initially, matching Part B and widely available implementations. Give every use a distinct ASCII domain tag and format version. Separately define:

   - payload digest;
   - identity leaf and node digests;
   - identity root;
   - canonical record digest;
   - log-entry digest;
   - list digest;
   - checkpoint or state-root digest.

   A log-entry digest should cover range ID, position, previous-entry digest, and canonical record bytes. A content digest used before commit must not accidentally depend on its future position.

4. **D8 identity tree**

   Specify leaf names, leaf order, tree shape, odd-node handling, and random-value generation. Recommend one 256-bit random salt per leaf, tagged leaf hashes, tagged internal-node hashes, and a fixed balanced-tree construction. A salt prevents offline guessing; collision resistance alone does not.

5. **Signatures and keys**

   Start with Ed25519 and explicit algorithm/key identifiers. The signature envelope must contain format version, algorithm, signer identity, key ID, and signature bytes. Define the exact D30 preimage, including domain tag and encoded header.

   Also decide whether causes and height are intentionally outside a version signer’s authorization. They currently are. That permits a host to select among valid cause sets without the version signer authorizing that selection. I recommend signing the record digest or adding a signed cause-set digest; that would change D30 and therefore Part A.

6. **Genesis**

   Publish the exact canonical bytes and SHA-256 digest of the whole ordered genesis set. Define installation verification and prohibit silently replacing genesis. Root keeper keys must be usable under the security rules without prior identity records.

7. **Log and local commit**

   Define framing, maximum entry size, checksum, hash chain, position assignment, fsync boundary, torn-write recovery, corruption response, snapshot creation, index rebuilding, and when success is returned. Recommend append-only logical entries stored in the embedded transaction, with CRC for accidental damage and the hash chain for identity. “Durable” in the first version means committed to stable local storage, explicitly not replicated.

8. **Range state and step function**

   Enumerate every state component named by D36a plus idempotency metadata. Specify request parsing, validation order, rejection codes, automatic-record draining, address tie-breaking, arithmetic overflow behavior, and resource limits. The step must be total and terminating for every syntactically bounded input.

9. **Record references, causes, cuts, and proofs**

   Choose a stable reference: `(range_id, position, entry_digest)`. Define cut encoding as a canonically sorted finite map. Define how the smallest closed cut is computed and what “complete” evidence means.

   For the first implementation, only the local range is permitted, so a cut is one position. Reserve a versioned proof envelope now. For distribution, use signed checkpoints plus authenticated log consistency and inclusion proofs. Part A nevertheless requires all records in the smallest cut to be transferred; a succinct proof cannot replace those records without changing D36a.

10. **Access-policy decision**

    Do not use general WASM or an unrestricted scripting language. Recommend a finite, versioned ABAC bytecode or stratified Datalog subset with bounded collections, no I/O, no clock, no recursion initially, explicit gas and memory limits, and deny on malformed or exhausted evaluation. Specify the complete input projection; “all records held” is too broad and makes performance and security analysis unbounded.

11. **Historical key validity**

    Define key creation, rotation, revocation, compromise, and whether revocation is prospective or retrospective. Verification at a cut must be reproducible later from records in that cut. Key validity cannot depend on wall-clock state that is absent from the model.

12. **Storage keys and atomic batches**

    Specify bytewise key layouts, index uniqueness, value framing, maximum sizes, and which updates form one storage transaction. Indexes must not become a second authority.

13. **Query and read semantics**

    Define null/absence, duplicate versus set results, role-order semantics, redaction, pagination, stable ordering, history versus visible-state selection, cut tokens, resource budgets, and errors. A caller must never receive an unlabelled “current” answer.

14. **Operational limits**

    Set maximum payload, role occurrences, signers, causes, policy size, request size, automatic records per input, traversal depth, result count, and evaluation work. Without these, valid records are denial-of-service inputs.

Handoff, Raft certificates, foreign proofs, resolution, and wire protocols need not be frozen before the first local code, but their versioned interfaces and reserved record namespaces must be documented.

## 3. The state of the art

**Storage.** The per-range log plus derived indexes is sound event-sourcing practice. A copy-on-write B-tree is suitable for the first local engine and read-heavy embedded use. An LSM tree is attractive later for high write rates but introduces compaction, write amplification, and tombstone management. Graph traversal needs adjacency indexes arranged by participant, type, role, and link; reconstructing traversal from the causal log would be unacceptable. Part A permits all these physical choices.

The rule that a foreign proof carries every record in its smallest closed cut is contrary to scalable storage practice. It causes transitive history transfer, disclosure, and potentially enormous read and write amplification. Authenticated indexes normally prove membership, non-membership, range completeness, and log consistency without copying an entire prefix. Replacing the full-cut requirement needs a model change.

**Query.** Choosing an ISO GQL profile is directionally correct, but no query specification exists. A credible engine needs a typed algebra, cost-based planning, statistics, composite indexes, worst-case optimal joins for cyclic patterns, factorized results to avoid intermediate explosion, and vectorized execution for scans and property predicates. Part A permits these because views are logical, but authorization-dependent visibility complicates statistics and completeness proofs.

**Transactions.** The deterministic range step is a good replicated-state-machine foundation. The plan lacks MVCC, isolation levels, conflict detection, snapshot retention, write predicates, deadlock handling, and transaction recovery. Use MVCC with serializable snapshot isolation or strict serializability inside a range; optimistic validation is the simplest starting point. Deterministic ordering can later resemble Calvin-style execution, but it does not by itself provide multi-range atomicity. Part A permits local MVCC as an implementation detail.

**Replication.** Raft is appropriate for crash-fault-tolerant range logs; Multi-Paxos is an alternative, not an additional feature. Hybrid logical clocks can aid diagnostics, snapshot selection, and external consistency when bounded clock assumptions exist, but cannot replace the cause relation. Causal consistency fits the cause DAG. CRDTs are suitable for caches and nonauthoritative derived counters, not for hard limits, unique home ownership, or irreversible state transitions. The model permits Raft and causal metadata; authoritative CRDT merging would conflict with its single ordered input.

**Verification.** Hash-linked logs, Merkle search trees, consistency proofs, and transparency logs all fit. Use authenticated B-trees or Merkle B-trees for complete adjacency results and a Merkle log for checkpoint consistency. Part A permits them and REQ-DM2 effectively requires them. Its current full-cut proof is data carriage, not an efficient authenticated-data-structure design.

**Formal methods.** TLA+ is the best primary language for ranges, handoff, cuts, failures, and consensus composition. Alloy is useful for bounded structural counterexamples involving ranks, causes, and replacements. P is useful for executable asynchronous protocol models. Deterministic simulation should exercise the Rust implementation against model traces. None changes the data model.

## 4. Replacing a relational server

As written, this model cannot replace SQL Server for general orders, accounts, inventory, or ledgers.

An application needs:

- an endorsed head or snapshot-selection rule;
- MVCC and stated isolation levels;
- atomic conditional writes;
- uniqueness, foreign-key, check, and cardinality constraints;
- multi-entity transactions;
- bounded request outcomes and idempotent retry;
- reservation expiry or explicit cancellation;
- schema evolution and online index construction;
- backup, restore, point-in-time recovery, and change streams;
- a mature declarative query language and optimizer.

MVCC, single-range serializability, constraints whose affected data is colocated in one range, head checkpoints, retry tokens, query processing, and operational facilities can be added above Part A.

A global “latest” state should not be promised; it is undefined in an asynchronous multi-range system. The API can instead return a certified per-range head, a session-consistent causal cut, or a named transaction snapshot.

Atomic visibility of arbitrary versions committed in different ranges cannot be added transparently while D45 declares each active version visible independently. Two-phase commit with a replicated coordinator can coordinate logs, but either readers must filter tentative versions using transaction status, changing the meaning of visible state, or application data must be hidden inside transaction objects until projected. Native cross-range ACID therefore needs a model change: transaction identity, prepared state, commit/abort records, recovery rules, and a rule that versions become visible as a group.

Likewise, automatic time-based reservation expiry needs a model change because D36a forbids time as an input and D36 has no expiry transition. A bounded API timeout can be added above the model, but it gives an “unknown outcome,” not bounded completion.

The nearest reachable aim without changing Part A is a verifiable, temporal graph/event database with serializable transactions inside one range and causal, non-atomic relationships across ranges. It could replace a relational database for deliberately partitioned applications, not for arbitrary relational workloads.

## 5. The mathematics

Before distributed code, check:

1. **Determinism and termination**

   For every finite valid range state \(S\) and bounded input item \(i\), `step(S,i)` produces exactly one finite record sequence and successor state.

   Model in TLA+; also property-test the Rust implementation against generated traces.

2. **Disposition provenance**

   Every disposition implies a unique earlier committed link identity whose role map contains the participant. Check INV-DM2 under duplicated, reordered, delayed, and replayed foreign inputs.

3. **Policy safety**

   Every reserved or accepted record has one reproducible successful policy decision at the cited participant version. Include reservation-to-acceptance reuse.

4. **Hard limits**

   Prove INV-DM4 at every closed cut, including different type versions, moves, withdrawals, participant ends, and delayed activation.

5. **Home uniqueness and fencing**

   No closed cut admits records for one entity from two effective home ranges after a handoff. This must include faulty, delayed, duplicated, and competing ready/handoff messages.

6. **Causal soundness**

   Cause edges strictly reduce height; each accepted record’s named versions and mandatory causes exist at its smallest closed cut; cut closure is preserved.

7. **Replacement well-foundedness**

   For every link \(L\), `active(L,C)` and `superseded(L,C)` have a unique value, and evaluation terminates by strictly increasing rank along replacement dependencies.

8. **Address uniqueness through moves**

   Two committed first versions never receive the same address, including repeated anchor moves and adversarial handoff-list delivery.

Use TLC or Apalache with 2–4 ranges, 2–3 replicas per range, 3–5 entities, up to 4 links, ranks 0–3, logs of 6–10 records, two handoffs, crashes, message loss, duplication, and reordering. Use Alloy with scopes around 5 entities, 5 links, 4 positions per range, and rank 3. These bounds do not prove the unbounded theorem, but they cover the smallest cycles and races. Then prove the rank and height arguments separately in Lean, Isabelle, or ordinary machine-checked arithmetic.

The most doubtful points are:

- REQ-DM3 is an assumption, not a consequence; finite individual cause pasts do not guarantee a finite closed log-prefix cut.
- INV-DM5 depends on an unspecified replication/fencing protocol.
- INV-DM4’s “largest hard limit” may be weaker than users expect when type versions disagree.
- D30 does not bind version signatures to causes or height.
- Access policies may inspect the unbounded set of held records; totality does not imply termination or feasible evaluation.
- “Complete proof” and REQ-DM2 are not defined cryptographically.
- Cryptographic collision resistance is computational, whereas D1 is stated as an absolute invariant.
- Canonical serialization and resource bounds are missing, so D36a’s claimed byte-level determinism is not yet established.

## 6. The three largest risks

1. **The project continues designing the global network before producing an executable core.**

   This has already produced two incompatible architectures. Next week, freeze the single-range profile, mark Part B’s conflicting link and capsule sections obsolete, and prohibit new distributed features until the core conformance tests run.

2. **Cross-range proofs and closed cuts are unscalable.**

   A proof that transfers an entire smallest cut can dominate all storage and network costs. Build a cost model with adversarial fan-out and 1, 10, 100, and 1,000 ranges. Decide next week whether full-cut carriage remains. If it remains, substantially narrow the product claim.

3. **The relational-server claim drives incompatible requirements too late.**

   Transactions, query semantics, and constraints are not peripheral features. Decide now whether version one promises only single-range serializability. Write three representative applications—order plus stock decrement, account transfer, and uniqueness-constrained signup—and show precisely which operations are atomic.

## 7. Order of work for the next week

1. **Authority and conflict register** — Done when every Part B conflict with Part A is listed and the obsolete text is marked non-normative.

2. **Single-Range Product Contract** — Done when supported operations, consistency, durability, errors, limits, and explicitly unsupported features are fixed.

3. **Canonical Format and Genesis Specification** — Done when every byte, digest, signature preimage, address order, and genesis record has independent test vectors.

4. **Executable Range State-Machine Specification** — Done when validation order, D36a stepping, automatic records, rejection behavior, and termination bounds are pseudocode-complete.

5. **Formal Model and Invariant Report** — Done when the bounded TLA+/Alloy models cover the agreed MVP and every counterexample is resolved or recorded as a blocker.

6. **Storage, Recovery, and Index Specification** — Done when atomic batches, log recovery, index rebuilding, corruption behavior, and adjacency keys are exact.

7. **Security Decision Specification** — Done when policy evaluation and historical signature verification are deterministic, bounded, and supported by vectors.

8. **Query and Transaction Contract** — Done when cut selection, single-range isolation, constraints, pagination, query algebra, and the absence of cross-range ACID are unambiguous.

9. **Future Replication Boundary** — Done when range IDs, commit certificates, proof envelopes, checkpoints, and state-machine inputs can be added without changing local record semantics.

10. **Implementation Acceptance Plan** — Done when crash tests, replay tests, differential codec tests, performance thresholds, and the first three end-to-end demonstrations have pass/fail criteria.

After those documents, code can responsibly start. The distributed architecture, global resolution system, and relational replacement claim cannot responsibly be declared designed after one additional week.
