### 1. THE FIRST CODE

To start coding within a week without rewriting later, build a **single-node, single-range, deterministic state-machine kernel (`hndb-core`)** behind an embedded Rust API and CLI. By Part A (D36a), a range is a pure state machine: `next_state = step(state, input_item)`. Building this transition function *is* building the distributed node’s core, because Raft or personal-mode replication later sits strictly *outside* `step`, feeding it ordered `InputItem`s and persisting its log.

**Parts to build:**
1. **`codec` & `crypto`:** Canonical serialization, SHA-256 digests, salted Merkle trees for identity records (D7, D8), and Ed25519 signature verification (D30).
2. **`genesis`:** Static loader for the root records (D18): root object types, type-making types (D18a), a basic identity type, and the `replaces` link type (D32).
3. **`store`:** Embedded ordered key-value wrapper (`redb`, per DR-0013) holding the append-only range log (`u64 -> Record`), payload blobs (separable for D40 erasure), held external records (empty in 1-range mode, structurally present for D36a), and secondary indexes: entity head/versions, disposition sequences `(participant, link) -> seq`, hard-limit counters (D37), anchor link-address sets (D21), and REQ-DM1 index `(participant, link_type, link) -> disposition`.
4. **`engine` (The D36a Stepper):** Takes `InputItem` (requests and keeper inputs; cross-range proof items are stubbed to return `Unsupported` until multi-range exists), validates D1–D44 (ranks, D14a type checks, D24 transitions, D36 dispositions, D43 causes/heights), appends to the log, and runs the D36a steps 1–3 automatic record loop to quiescence.
5. **`view` & `query`:** Computes the Viewer View (D47) and History View (D47a) for a `(caller, cut_position)` pair in rank order, exposing Rust iterators: `get_entity`, `get_links_by_participant`, and basic pattern matching.

**Left out (zero rewrite cost later):**
Networking (QUIC/HTTP/relays), Consensus/Replication (Raft, leases), Control Plane (DNS/delegation, placement, witnesses, Librarians), Client-side encryption/capsules (Part A operates on clear records at the home range, Section 1 limit 3), Detached inbound ranges, Erasure coding, and ISO GQL parsing. Note: Part B’s "capsules", "outbound primary + inbound stub", and "stub journals" are **superseded** by Part A’s unified log of versions and dispositions; leave them out permanently.

---

### 2. WHAT MUST BE EXACT BEFORE CODE

The data model leaves seven byte- or step-level specifications to other documents. Fix these minimal choices now:

1. **Address Grammar & Total Order (D2, D3, D20; Spec 0.1.3.3.1)**
   * *Choices:* Text strings vs. length-prefixed binary segments vs. null-terminated escaped bytes.
   * *Recommendation:* **Null-terminated UTF-8 segments (`0x00` separator, `0x00` forbidden inside segments) with a 1-byte kind tag per segment (`0x01` = object component, `0x02` = link `~` + 16-byte random value, 128 bits).** Lexicographical byte comparison of this encoding directly implements D2’s component-wise prefix-first total order in `redb` keys without custom comparators. Fix `MAX_RANK = 64` (`u8`, D13).

2. **Canonical Byte Form of Records, Causes, and Handoff Lists (D30, D42, D43; Spec 0.1.3.3.1)**
   * *Choices:* Deterministic CBOR (RFC 8949 / HN-CBOR-1), Protobuf, custom binary, ASN.1 DER.
   * *Recommendation:* **Deterministic CBOR (dCBOR, integer map keys, no floats, canonical key sorting).** Already chosen in DR-0004. Represent D43 cause sets as sorted arrays of `(range_id_bytes, log_pos_u64, record_digest)` sorted lexicographically by encoded bytes. Represent D42 link-address lists as CBOR arrays sorted by D2 binary address order.

3. **Hash Function, Domain Separation, and Identity Merkle Tree (D8, D42; Spec 0.1.3.3.1)**
   * *Choices:* SHA-256 vs. BLAKE3; 16-byte vs. 32-byte leaf salts; binary vs. flat hash list.
   * *Recommendation:* **BLAKE3 (or SHA-256 per DR-0022; pick SHA-256 to match DR-0022) with 1-byte domain tags** (`0x00` leaf, `0x01` internal node, `0x02` version header, `0x03` payload, `0x04` disposition, `0x05` handoff list). For D8: **32-byte CSPRNG salt per leaf**, canonical leaf order `[addr, type_ref?, link_meta?, keeper, payload_digest, role_0, role_1, ...]`, padded or unbalanced left-complete binary tree. 256-bit salt makes brute-forcing hidden leaves (D8 requirement) computationally infeasible.

4. **Genesis Set & Root Keys (D18, D18a; Spec 0.1.3.3.1 & 0.1.3.3.6)**
   * *Choices:* Hardcoded bytes in binary vs. external genesis file verified by hash.
   * *Recommendation:* **External `genesis.cbor` embedded via `include_bytes!` for tests, matched by root digest.** Must contain 5 root objects (`ha:0.type.object`, `ha:0.type.link`, `ha:0.type.identity`, `ha:0.type.replaces` [non-root, typed by `0.type.link` or root], and `ha:0.id.root_keeper`). Embed `root_keeper`'s initial Ed25519 public key directly in `ha:0.id.root_keeper`'s v1 payload so D18 condition 4 holds without an earlier record.

5. **Signature Scheme & Key Resolution from Held Records (D30, D36a; Spec 0.1.3.3.6)**
   * *Choices:* Ed25519 only vs. hybrid Ed25519 + ML-DSA-65 (XQ-1).
   * *Recommendation:* **Algorithm-tagged signatures (`(alg_id: u8, sig_bytes)`), implementing `0x01 = Ed25519` first.** Defer ML-DSA-65 until XQ-1 is settled; the tag prevents format breakage. Define identity payload schema now: an entity of type `0.type.identity` has payload `{ active_keys: [pub_key] }`. Key validity test (D36a): resolve the signer’s *named version* (D6a) in the range’s held records (or genesis); return `"yes"` iff `named_version.state != "ended"` and `sig` verifies against a key in `active_keys` over `domain_tag || dCBOR(covered_items)`.

6. **Access Policy Language & Pure Decision Function (D36, D36a, D46; Spec 0.1.3.3.6)**
   * *Choices:* Full graph-traversal RBAC/ReBAC ("mandalas") vs. declarative ACL in header.
   * *Recommendation:* **Versioned policy enum in the header; v1 implements pure declarative predicates only:** `ReadPolicy = Public | KeeperOnly | AllowList(Vec<Address>)`, `AttachPolicy = Open | KeeperOnly | ByLinkType(Map<Address, AllowList>)`. Graph-traversal policies risk non-determinism or hidden state dependencies; starting with local header evaluation trivially satisfies D36a’s and D46’s strict purity and cut-isolation requirements, while policy versioning lets ReBAC be added in v2.

7. **Log Entry Envelope & Range State Step (D36a, D44; Spec 0.1.3.3.3 & 0.1.3.3.4)**
   * *Choices:* Implicit position vs. explicit `(range_id, pos, prev_log_digest, record)` hash chain.
   * *Recommendation:* **Explicit hash-chained log envelope:** `LogEntry { range_id, pos: u64, prev_digest: [u8;32], record: Record }`. Commit one `InputItem` + all resulting D36a automatic steps in **one `redb` write transaction** so crash recovery never observes a half-stepped D36a loop.

---

### 3. THE STATE OF THE ART

* **Storage:**
  * *LSM-trees (`fjall`) & CoW B-trees (`redb`):* Standard, strong choice. `redb` gives zero-copy reads and ACID crash safety on phones; `fjall` handles write-heavy server logs. Permitted as written.
  * *Graph Traversal Layout (CSR / Packed Adjacency):* State-of-the-art graph engines (DuckPGQ, Kùzu, Neo4j) use Compressed Sparse Row (CSR) or dense adjacency lists for cache-local hops. Here, links are full versioned entities with independent access policies (D47) and separate disposition records (REQ-DM1). Every 1-hop traversal (`A -> Link -> B`) requires reading `A`'s disposition index, fetching `Link`'s current version, checking `Link`'s policy and *all* covering participants' visibility (D47 item 2), and checking hard-limit dispositions (D39). **Falls behind:** pointer-chasing key-value lookups will be 10–100× slower than native CSR unless you add an in-memory **materialized adjacency cache** invalidated on log append. The model permits such a cache as a derived view.
* **Query:**
  * *ISO GQL, Worst-Case Optimal Joins (WCOJ), Factorized & Vectorized Execution:* Modern engines (Kùzu, Umbra) compile GQL to vectorized pipelines using WCOJ (e.g., Generic Join) for cyclic patterns (triangles) and factorized intermediates to avoid Cartesian blowup on N-ary hyperedges. **Agrees in ambition (DR-0005), absent in design:** Part A’s links are N-ary hyperedges (role maps, D10), where WCOJ and factorized execution shine, **but** D47 (Viewer View) mandates per-caller, rank-inductive security filtering and role redaction *before* query semantics apply. Standard cost-based optimizers break if security predicates aren't pushed into physical scans. Permitted, but requires custom view-aware physical operators.
* **Transactions:**
  * *MVCC & Serializable Snapshot Isolation (SSI):* **Agrees inside one range; goes against across ranges.** Closed cuts (D44) give clean, immutable MVCC snapshots ("as of"). Inside one range, D36a is **deterministic execution** (Calvin/VoltDB style)—single-threaded ordered log execution with zero lock contention. Across ranges, the model deliberately rejects distributed atomic commits (2PC/Spanner) in favor of asynchronous causal workflows (propose $\to$ reserve $\to$ activate).
* **Replication:**
  * *Raft / Leases:* Standard inside one range.
  * *Causal Consistency & Vector Clocks vs. D36a Proofs:* **Crucial flaw / falls severely behind.** A "cut" (D44) is literally a vector clock across ranges. Standard causal+ systems pass compact vector clocks or succinct Merkle proofs. **D36a item 1 requires the proof of a cross-range record to contain *every record at or before its smallest closed cut*—including all earlier unrelated records in every causally touched range log.** In a connected graph, transitive causal history grows via epidemic percolation to encompass thousands of ranges and millions of records (the classic log-snowball problem). Shipping full prefix logs across ranges will collapse network and storage budgets (as Open Question 8 dimly suspects). **Changing D36a item 1 to require only Merkle inclusion proofs + causal ancestor headers requires changing Part A.**
  * *CRDTs:* Superseded here by explicit deterministic state-machine rules (D24, D36), which is cleaner for authorization and hard limits (CRDTs cannot enforce hard upper bounds like INV-DM4 without coordination).
* **Verification:**
  * *Authenticated Data Structures, Sparse Merkle Trees, Transparency Logs:* Strong alignment (Certificate Transparency / Sigstore / CONIKS lineage). Salted Merkle identity trees (D8) and witnessed checkpoints match best practice.
* **Formal Methods:**
  * *TLA+, Alloy, P, Deterministic Simulation Testing (DST):* **Right tools named (DR-0027), zero execution on Draft 23.** Alloy is ideal for static cut/view/rank invariants (D32, D39, D47); TLA+ or **P** for asynchronous cross-range D24/D36/D42 state machines; FoundationDB-style DST in Rust (`turmoil` / custom runtime) connects the spec to code. Permitted and essential.

---

### 4. THE AIM OF REPLACING A RELATIONAL SERVER

**Plain judgment:** **Replacing an OLTP relational server (like SQL Server) across multiple ranges is NOT reachable with this data model as written.** However, **replacing SQL Server for single-tenant / single-enterprise workloads (where one enterprise fits in one cluster-mode range) IS reachable**, and **multi-party federated workflows (B2B orders, supply chain, attestations)** are reachable across ranges.

Why general cross-range OLTP fails, and what can/cannot be added:
1. **Atomic Multi-Entity Updates (Accounts, Double-Entry Ledger, Stock):**
   * *Within one range:* **Needs a small data-model addition (or request batching).** D36a says a request adds *one* record. An atomic debit of Account A and credit of Account B in the *same* range cannot happen in one step unless you add a `BatchRequest(Vec<Record>)` that validates and commits all-or-nothing in D36a. (Easy change to D36a).
   * *Across two ranges:* **Impossible without changing the model, and architectural suicide if added.** You can model a transfer as a Link between Account A and Account B using hard limits (`limit = 1` per reservation token / UTXO-style) rather than mutable balance integers—because D37 hard limits *only* count active/reserved links, they cannot guard an arbitrary `balance >= amount` predicate! General cross-range ACID requires 2PC + distributed lock/OCC coordination, violating autonomous personal/offline ranges. Above the model, you can only build **Sagas / compensating workflows** (eventual consistency, reservations).
2. **Unbounded Waits on Reservations (D39 Caution, Open Question 2):**
   * If Range A proposes a link and grabs a hard-limit `reserved` slot on Stock Item B (Range B), and Range A crashes permanently, Item B’s stock is locked until B’s keeper manually signs a `withdraw` input (D36). Ordinary stock/order apps require **automatic TTL/lease expiry**, which D36a **explicitly forbids** ("uses no other input: not the time"). Above the model, an external cron daemon acting for B’s keeper can watch timeouts and submit signed `withdraw` inputs—awkward, requires online keeper keys, but needs no model change. Native lease expiry requires adding deterministic Logical/Quorum Time entries to the range log (a model change).
3. **"Latest State" / Linearizable Reads:**
   * Inside one range, reading the Raft leader’s `held_cut` gives linearizable latest state (addable in Spec 0.1.3.3.4/0.1.3.3.7 above Part A). Across ranges, there is only causal snapshot reads.
4. **Unique Constraints, Secondary Indexes, Aggregations (`SUM`, `GROUP BY`):**
   * Enforceable only within one range (can be added in Spec 0.1.3.3.3/0.1.3.3.7; uniqueness across entities in one range needs a range-scoped constraint type).

**Nearest reachable aim:** Position HNDB as **(a) a single-range transactional graph + relational store** for one organization’s operational data (with `BatchRequest` added), and **(b) a verifiable, zero-trust federated graph** across organizations where cross-boundary actions are explicit asynchronous contracts/sagas, not hidden distributed SQL transactions.

---

### 5. THE MATHEMATICS

**Formalisms & Bounds before code:**
1. **Alloy 6 (SAT/Kodkod)** for structural, cut, induction, and view invariants (stateless / relational over traces). Bounds: `3 Ranges, 5 Entities (2 Objects, 3 Links including 2 "replaces"), MaxRank = 4, 6 Log positions/range`. Checks in seconds.
2. **TLA+ (`Apalache` symbolic + `TLC` explicit)** for the asynchronous multi-range state machine (D24, D36, D36a, D42 handoff). Bounds: `2 Ranges, 1 Anchor/Participant Object (up to 2 handoffs), 2 Links, HardLimit = 1, MaxLogLen = 7`.

**Most likely false, paradoxical, or under-specified invariants/rules in Draft 23:**

1. **CRITICAL DEFECT 1 — `replaces` Type Bootstrap Paradox (Open Question 14 vs. D14a & D32):**
   * D32 says `old` in a `replaces` link must be a link. D17 item 3 says a role’s permitted types are either a *finite list of types* or the mark `"any object"` (which permits no link). If `replaces` is a root/standard type at genesis, its v1 can only list link types existing at genesis—so **no user-created link type can ever be replaced** unless `replaces` itself gets a new version every time anyone in the world creates a link type (impossible across autonomous ranges!). Worse: if `replaces` has a replacement rule on itself, D32 limit 2 shrinks usable ranks. **Fix required before code:** Add `"any link"` to D17 item 3.
2. **CRITICAL DEFECT 2 — INV-DM4 (Hard Limit) under Link Type Version Upgrade + Move:**
   * Compare **D37** (write-time check) and **INV-DM4** (cut invariant).
   * D37 counts links that: *"refer to that link type, refer to a version of it that gives that role name a hard limit..."* and compares *"with the limit in the version of the link type that the new link refers to."*
   * Suppose Link Type $T$ v1 sets hard limit $1$ on role $R$. Link $L_1$ (referencing $T$@v1) becomes active ($count = 1$). Now $T$ v2 sets hard limit $2$, and $L_2$ (referencing $T$@v2) reserves ($count = 1 < 2$, permitted; $L_2$ activates, $count = 2$). That satisfies INV-DM4 ($\le \max(1,2) = 2$). **Now reverse it:** $T$ v1 sets limit $2$ ($L_1, L_2$ active, $count = 2$). $T$ v2 lowers limit to $1$. $L_3$ (referencing $T$@v1!) is proposed! Because D18 allows citing an older version of a type (*"That version is a root record, or a range committed it before the entity"*—D14a does *not* require citing the latest version of $T$!), a writer can forever bypass $T$@v2's lowered limit by referencing $T$@v1. While INV-DM4 technically dodges falsification by wording *"the largest hard limit that those versions give"*, **Verify whether INV-DM4 holds across a D42 Handoff when a disposition sequence was empty vs. non-empty:**
   * *Exact statement to check in TLA+:*
     $$\forall C \in \text{ClosedCuts}, \forall p \in \text{Entities}, \forall T \in \text{LinkTypes}, \forall r \in \text{Roles}:$$
     $$|\{ \ell \in \text{Links} : \text{Active}(\ell, C) \land \text{Type}(\ell) = T \land \text{HasHardLimit}(\text{TypeVer}(\ell), r) \land \langle r, p \rangle \in \text{Roles}(\ell) \}| \le \max_{\ell \in S} \text{HardLimit}(\text{TypeVer}(\ell), r)$$
     Check specifically when $p$ moves via D42 `Handoff` *while* a link $\ell$ is `proposed` on $R_1$, $p$ had **no** disposition record on $R_{\text{old}}$ (empty sequence, so D42 cites no disposition record for $\ell$), $R_{\text{old}}$ is slow, and $R_{\text{new}}$ reserves $\ell'$ while $R_{\text{old}}$ already reserved $\ell$? D42 prevents $R_{\text{old}}$ adding records *after* Handoff, and Handoff cites the last record of every non-empty sequence—check in TLA+ that $R_{\text{new}}$ cannot miss a non-empty sequence that wasn't cited by a malicious/buggy Handoff request! **LOOK AT D42 + D43:** D42 says Handoff *"cites, as causes... the last record of each of its disposition sequences that is not empty"*. Does D36a / D42 explicitly require the range to **reject** a Handoff request from a keeper that *omits* a non-empty disposition sequence from its causes?! D43 says *"The causes of each kind of record are: ... the last record of each disposition sequence that is not empty"*, and D36a says *"adds the record of the request if that record is valid for the state of the range"*. Formalize this exact completeness check in TLA+; if omitted in code, INV-DM4 and D34 ("the sequence has one order, also after a move") **break immediately** (split disposition chains!).
3. **CRITICAL DEFECT 3 — Determinism & Termination of D36a Automatic Loop + Mutual Induction of D32/D39:**
   * Prove in Alloy/Lean4:
     * **Well-foundedness of `Active(l, C)` and `Superseded(l, C)` (D32, D39):** Induction on `MAX_RANK - rank(l)`. Prove that for every closed cut $C$ and link $\ell$, `Active(l, C)` is a total boolean function, and the D32 equivalence ($\exists B \subseteq C: \text{Closed}(B) \land \text{Active}(R, B) \iff M(R) \subseteq C \land \text{Active}(R, M(R))$) holds **even when $R$ itself has a replacement $R'$ at $M(R)$!** (Check item 3 of D32’s reason: if $R$ is superseded at $B$ by $R'$, must $R$ be superseded at $M(R)$? **NO!** $M(R) \subseteq B$, so $R'$ might become active *between* $M(R)$ and $B$! Wait: re-read D32’s bidirectional proof carefully! Forward: if $R$ is active at $M$, choose $B = M \subseteq C$—then $R$ is active at $B$, so old link is superseded at $C$, *even if $R$ is later superseded at $C$!* Backward: if $\exists B \subseteq C$ where $R$ is active at $B$, then $R$ is *not* superseded at $B$; since $M \subseteq B$, $R$ cannot be superseded at $M$ [contrapositive of monotonicity of `Superseded`]. **Verify this exact lemma in Alloy!** It is subtle and critical.)
     * **Confluence/Determinism & Bound of D36a:** $\forall S, I: \text{step}(S, I)$ terminates in $\le |\text{ActiveLinks}(S)| + 3 \cdot |\text{DispSeqs}(S)|$ iterations and produces a unique log sequence.
4. **REQ-DM3 Falsifiability:** Prove by counterexample (already noted in REQ-DM3) that unconstrained cross-range citations violate finite cuts unless Spec 0.1.3.3.4 bounds range creation/citation depth or replaces full-cut proofs.

---

### 6. THE THREE LARGEST RISKS

1. **Architectural Schizophrenia & Specification Paralysis (Paper vs. Reality):**
   * *The Risk:* You have 14 sprawling documents, 67 Decision Records, 23 drafts of Part A, AI-governance voting ceremonies, and Part B (capsules, primary/stub split, stub journals) **fundamentally contradicts** Part A (unified range log, links as full entities, disposition sequences). Trying to reconcile all 14 documents before writing line 1 of Rust will burn months, not one week.
   * *Next Week Action:* **Freeze and shelve Specs `0.1.3.3.8` through `0.1.3.3.13` and `0.1.3.2.0` voting.** Declare Part A authoritative over Part B. Only update the minimal slices of `.1, .2, .3, .6, .7` needed for single-range `hndb-core`.

2. **The Cross-Range "Full Closed Cut Proof" Bomb (D36a item 1):**
   * *The Risk:* Requiring every cross-range link or disposition proof to carry *all records at or before its smallest closed cut* means that once ranges form a connected component, syncing one link drags in the entire historical logs of transitively connected ranges—destroying bandwidth, phone storage (Section 6), and host privacy (Open Question 9).
   * *Next Week Action:* Even though `hndb-core` v0.1 is single-range, **isolate proof verification behind a Rust trait `CausalVerifier`** and check whether D36a actually needs full prefix logs or only `(a)` cited causal chains (INV-DM6) + `(b)` signed range-state Merkle proofs (DR-0066) at `M(R)` for D29 case 3. Decide whether to amend D36a (Draft 24) *before* writing replication.

3. **Unchecked Corner Cases in Draft 23 (`replaces` typing, SQL expectations, Handoff validation):**
   * *The Risk:* AI text reviews missed Open Question 14 (`replaces` cannot type-check future link types) and cannot catch subtle multi-step protocol bugs. Meanwhile, the founder expects SQL Server parity (multi-entity ACID, low-latency joins) from a model that currently does 1-record-per-request and multi-policy pointer chasing.
   * *Next Week Action:* Run Alloy + TLA+ on Draft 23 in days 1–3; patch `D17` (`"any link"`) and `D36a` (`BatchRequest` for intra-range multi-entity atomicity) immediately in a tight Draft 24 if the founder wants SQL-like intra-range transactions.

---

### 7. THE ORDER OF WORK (NEXT 7 DAYS)

1. **Day 1 — Scope & Relational Reality Memo + Draft 24 Micro-Patch (`0.1.3.3.14`):** Fix D17 (`"any link"` for `replaces`), decide intra-range `BatchRequest` and reservation leases with the founder, and explicitly deprecate Part B’s capsule/stub-journal text.
   * *Done when:* Founder signs a 1-page scope sheet accepting single-range ACID + cross-range sagas, and Draft 24 closes Open Questions 5, 14, and 16.
2. **Days 1–3 (Parallel) — Formal Model Check (`models/dm24.als` & `models/dm24.tla`):** Encode D14–D47 in Alloy (rank/cut/superseded/view lemmas) and D24/D36/D36a/D42 in TLA+ (`2 ranges, 2 links, 1 handoff`).
   * *Done when:* Alloy and TLC/Apalache complete with zero counterexamples on INV-DM1 through INV-DM5 and D36a termination.
3. **Day 3 — Byte-Exact Object, Address & Digest Spec (`0.1.3.3.1-core`):** Specify binary address encoding/order, dCBOR schemas for all record kinds, domain-separated SHA-256 digests, D8 32-byte salted Merkle layout, and the exact `genesis.cbor` records.
   * *Done when:* Document contains deterministic hex test vectors for 1 genesis root, 1 object, 1 link identity tree, and 1 disposition record.
4. **Day 4 — Minimal Security & Pure Policy Spec (`0.1.3.3.6-core`):** Specify Ed25519 signature coverage (D30), `0.type.identity` key-lookup from named versions, and the v1 pure declarative `ReadPolicy`/`AttachPolicy` evaluator (D36a, D46).
   * *Done when:* Every input and boolean branch of `check_sig` and `eval_policy` is written as total pseudocode using only held records.
5. **Day 5 — Standard Link Types & `replaces` Spec (`0.1.3.3.2-core`):** Rewrite `0.1.3.3.2` onto Part A (deleting primary/stub journals), fixing the exact genesis schema and address of `replaces` (D32) and standard consent presets.
   * *Done when:* All references to inbound stub journals are removed and `replaces` passes D14a/D32 validation against a user-defined link type.
6. **Day 6 — Single-Range Storage Engine Layout (`0.1.3.3.3-core`):** Define `redb` tables, key encodings (including REQ-DM1 `(participant, type, link)`), payload separation for D40 erasure, hash-chained log entries, and atomic D36a step transactions.
   * *Done when:* Every `redb` table schema and read/write path for `step(state, input)` is specified to the key byte layout.
7. **Day 7 — Embedded Rust API, Crate Layout & Milestone 1 Plan (`0.1.3.3.7-core` & `0.1.3.3.9-core`):** Define the Rust traits (`RangeEngine`, `CausalVerifier`, `ViewerView` iterators, intra-range `BatchRequest`) and workspace crates (`hndb-types`, `hndb-store`, `hndb-engine`).
   * *Done when:* `cargo check` compiles on stubbed trait signatures and a developer can immediately implement `genesis` and `step` on Day 8.