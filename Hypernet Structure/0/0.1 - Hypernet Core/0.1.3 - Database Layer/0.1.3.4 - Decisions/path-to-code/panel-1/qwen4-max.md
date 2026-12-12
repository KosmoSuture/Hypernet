# Judgment

Draft 23 is a careful *logical* model of a signed, causally-ordered, per-range record store. It is not a database design, and several of its rules are hostile to the performance and transactional properties you need. PART B describes a *different* system (capsules, stubs, an order-independent stub journal, `target_veto: none`, `address~sequence`); almost none of it survives PART A. Treat PART B as historical, not as a second source of truth. Below, "must change" means change to PART A's text.

---

## 1. The first code

**Scope: one node, one range, embedded library + CLI + local HTTP.** With one range, every log prefix is a closed cut (all causes are local or root records), so D44, REQ-DM3, D36a item 1 proofs, D6a case 3 and D42 handoff all degenerate. This is the largest simplification available that changes no rule.

Parts:

1. **Canonical codec** (`hn-bytes`): address parse/print/compare, record encode/decode, digests, cause-set canonicalisation, genesis loader. Pure, no I/O.
2. **Genesis file**: root types (identity, link-type, type-making marks, `replaces`), bootstrap keeper keys, pinned by one hash in the binary/config.
3. **Log** (`hn-log`): append-only framed file, hash-chained (build it as a Merkle Mountain Range now, so multi-range proofs later need no format change), fsync policy, crash recovery by truncating a torn tail, position = index from 1.
4. **State machine** (`hn-core`): `step(state, item) -> (state, emitted_records)` implementing D24, D29, D33–D39, D36a exactly, including automatic-record selection order and the maximal cause sets of D36a step 1. No clock, no randomness, no hash-map iteration, no threads. This is the artifact a Raft group later drives; keep it that way and distribution is not a rewrite.
5. **Derived indexes** (`hn-index`): rebuildable from the log, never authoritative. Keys: `(address, version)`; `(type, address)`; `(participant, link-type, link)` (REQ-DM1); `(link, participant)` dispositions; `(anchor, link)`; payload property indexes optional. Use one ordered KV backend (redb for embedded; fjall if you prefer LSM). Do not write a custom engine.
6. **Policy + keys** (`hn-auth`): total access decision and signature test over held records only.
7. **Query/API** (`hn-query`): read at a position; get entity/version; scan by type; out-edges/in-edges by role name; disposition read; property filter; bounded traversal with a step budget. Not GQL. Expose the viewer view (D47) and history view (D47a) as distinct calls.
8. **Deterministic simulator + replay harness**: seeded generator of items, replay log equality, crash injection.

Left out: replication, ranges > 1, handoff/ready (parse and reject), cross-range proofs, encryption, erasure-lawyer questions, GQL, MCP, resolution, witnesses, Librarian, economics, cold tier. Keep max rank small (8) and support link-on-link, because INV-DM1 and D32 depend on it.

A person can create objects, propose/activate links, set dispositions, and query at a cut on day one. That is real.

---

## 2. What must be exact before code

Each item below is unbound in PART A. Recommendation and reason:

| # | Decision | Choices | Recommend |
|---|---|---|---|
| 1 | Address grammar | free text vs restricted | ≤32 components; each 1–63 bytes of `[a-z0-9_-]`; link last component = `~` + 32 lowercase hex chars (16 random bytes). Fixed alphabet kills Unicode/case ambiguity forever. |
| 2 | Component order | byte-lex vs numeric vs length-first | unsigned byte-lexicographic; if one component is a prefix of the other, shorter first; addresses compared component-wise, shorter address first (D2). Matches KV key order, so REQ-DM1 and D36a tie-breaks are `memcmp`. |
| 3 | Canonical record bytes | CBOR/protobuf/custom | hand-written fixed-field TLV, explicit field order, no optional-field ambiguity, u64 positions, u32 version numbers, u16 rank, length prefixes, reject non-canonical on decode. Deterministic CBOR is fine but a library subset is one more thing to audit; either way publish test vectors. |
| 4 | Hash | SHA-256 / BLAKE3 | SHA-256, domain-separated prefixes per use (`"hn/rec"`, `"hn/id-leaf"`, `"hn/id-node"`, `"hn/addrlist"`, `"hn/sig"`). Merkle leaves `H(0x00‖tag‖salt‖value)`, nodes `H(0x01‖l‖r)`, RFC 6962 shape (odd-node promotion rule fixed). 16-byte random salt per leaf satisfies D8's hiding requirement. |
| 5 | Identity digest leaf set | ordering | leaves in the fixed D7/D8 item order, role occurrences sorted by (role name bytes, ordinal); one leaf per item; absent items produce no leaf. |
| 6 | Cause set bytes | list vs sorted set | sort by 32-byte record digest, dedup, count-prefixed. D43 says order is meaningless; this makes it byte-unique. |
| 7 | Handoff address list | — | count prefix + canonical address bytes in D2 order, dedup. (Not exercised in v0, but freeze it.) |
| 8 | Signature | Ed25519 / ML-DSA / both | Ed25519 only for v0, over `domain‖canonical(covered items)`. Dual signatures (XQ-1) are a format decision you can defer only if the signature field is a length-prefixed *list* from day one. Do that. |
| 9 | What a signature covers | D30 as written | version: identity digest ‖ canonical header (number, state, keeper, policy digest, payload digest, cause-set digest, height). Header must commit to causes and height, or a record can be re-parented. PART A does not say the header contains them; **add this binding**. |
| 10 | Log frame | — | `magic‖fmt_ver‖len‖record_bytes‖prev_hash‖entry_hash`; entry hash = MMR leaf. Checkpoint record every N entries: position, MMR root, state root. |
| 11 | Access policy language | full engine vs table | v0: policy = ordered list of `(principal, operation-set, allow/deny)` + default deny; evaluation is a pure function of (named version's policy, caller, operation, held records). Total, no time, no node identity — satisfies D36a/D46 requirements exactly. Relationship-based grants come later behind the same function signature. |
| 12 | Key validity | — | keys live in the identity entity's versions; validity at a record = keys present in held records at that position; genesis keepers' keys pinned in the genesis file (D18 cond. 4). No transparency log in v0. |
| 13 | Step function | prose vs pseudocode | write D36a as ~300 lines of executable pseudocode with explicit enumeration orders and the termination bound; it is the normative artifact, prose becomes commentary. |
| 14 | Limits | unbounded vs fixed | max rank 8; ≤64 role occurrences; ≤64 signers; ≤256 causes; payload ≤1 MiB; record ≤2 MiB. Unbounded fields make the termination argument and the memory budget unprovable. |
| 15 | Genesis set | — | one file, ≤20 root records, hash pinned; installation verifies the hash out of band. |
| 16 | Cut / "as of" API | — | v0 cut = single u64 position; expose `head()` as latest committed position. |

**Two blockers that are not merely bindings:**

- **Open question 14 is real.** D17 cannot express "any link", so the `replaces` type cannot admit link types created later. v0 fix without model change: the genesis `replaces` version lists every genesis link type; new link types require a new `replaces` version. Record this as a known limitation, and add `any link` to D17 in the next draft.
- **D36a permits one record per item.** There is therefore no atomic two-record step even inside one range. See §4.

---

## 3. State of the art

**Storage.** Log-as-truth + rebuildable indexes is correct and matches Raft/state-machine replication; keep it. LSM (fjall/RocksDB-style) gives cheap writes and range scans, at the cost of compaction stalls and space amplification; a copy-on-write B-tree (redb, LMDB lineage) gives stable read snapshots and cheap crash recovery, at the cost of write amplification on random updates. For a single-node v0 with a replayable log, either works; I lean redb for simplicity. Where the plan falls behind: **record layout for traversal**. Reified links mean one logical edge costs a link v1 (proposed), a disposition at each hard-limit participant, link v2 (active), and an `accepted` disposition — 4–6 log records, each with causes, height, and signatures, versus one adjacency entry in TAO/Spanner Graph. The 130-byte estimate is unmeasured and excludes dispositions and index entries. Adjacency must be stored CSR-like, packed per (participant, type) prefix, with the link's role map immutable so it can be cached forever. Do that from the start; PART A permits it (§11).

**Query.** ISO GQL (39075:2024) exists; openCypher is the pragmatic subset. PART A permits any query language over D47/D48; nothing in the model blocks it, but DR-0064 is unwritten and GQL assumes a property graph, while D49's binary projection is lossy. Write a small algebra first (scan, index-lookup, expand-by-role, filter, join, aggregate), compile a GQL subset onto it later. Worst-case-optimal joins (leapfrog triejoin, NPRR) matter for cyclic patterns; factorized representation avoids materialising cartesian blow-up through reified link nodes; vectorised execution gives 5–20× on scans. None of these are blocked by the model — but all of them need the *cut* to be a snapshot, which it is. Indexes: role maps are immutable (excellent); payloads are versioned, so a property index must be keyed by (value, address, version-range) or rebuilt per cut.

**Transactions.** Per-range MVCC with serializable snapshots is exactly what a single ordered log plus closed cuts gives you: strict serializability *within a range, per record*. Deterministic execution (Calvin-style) is what D36a already mandates — this is the plan's best feature and it is genuinely modern. What is missing is any multi-record atomic step, and any cross-range commit. Hard limits (D37) are a distributed reservation protocol with unbounded hold time; that is correct but slow, and it is the only consistency mechanism you have.

**Replication.** Raft per range is the right family and fits the deterministic step function without change; PART A explicitly requires an ordered input (0.1.3.3.4). HLCs are unnecessary: cuts are positions, not timestamps — resist adding clocks. Causal consistency is already formalised: a closed cut is a downward-closed set in the cause DAG, i.e. a consistent cut. CRDTs are *incompatible*: INV-DM4 and D36a's determinism forbid order-independent merge. PART B's stub journal "merged by a rule independent of arrival order" contradicts PART A and must be struck.

**Verification.** Merkle logs + signed checkpoints (Certificate Transparency/Trillian model) fit and should be built in v0 as the MMR. But **D36a item 1 is the worst rule in the document**: importing one foreign record requires importing *every record at or before its smallest closed cut*, i.e. the whole history of every range touched. Cost grows with total system history, per cross-range link. The draft-20 author rejected the smaller rule to keep the held cut closed; that trade is wrong. Replace it with authenticated indexes (sparse Merkle tree over range state + MMR over log) and proofs of the *specific facts* D29/D39 test — membership/non-membership of a disposition, a version's state and header. This needs a model change (D36a item 1, "holds", "held cut"), and it is the change I would make first.

**Formal methods.** TLA+/TLC for D36a and INV-DM2–5; Alloy for structural claims (rank descent, address tree, cut lattice, handoff chain); P later for the replication protocol; deterministic simulation testing (FoundationDB, TigerBeetle practice) from the first commit. PART A's determinism requirement makes DST unusually cheap here — exploit it. Two AI reviews saying "sound" is not evidence; the document says so itself.

---

## 4. Replacing a relational server

An orders/accounts/stock application needs: (a) atomic multi-record commit, (b) atomic visibility across the records it touches, (c) a latest-state read with read-your-writes, (d) general uniqueness and referential constraints, (e) bounded latency, (f) schema evolution, (g) secondary indexes maintained transactionally, (h) a declarative query surface.

Above the model, no change needed: (c) for one range (head position is a closed cut); (g); (h); (d) partially — hard limits give per-(participant, type, role) cardinality, which covers "one primary email per account" but not general uniqueness. Note also that "anchor only" links can be created without the target's agreement, so links are *not* foreign keys; referential integrity must be a type with `each participant` consent plus hard limits.

Needs a model change:

1. **Atomic multi-record commit.** D36a: "A range adds one record at one position." Add a *transaction item*: an ordered list of requests validated against the state after each predecessor, appended at consecutive positions, with automatic closure run only after the whole batch; and restrict "as of" cuts to batch boundaries. Small, surgical, preserves everything else. Without it there is no debit/credit pair, no order+line-items, nothing.
2. **Cross-range atomic visibility.** Causes must precede their effects and heights strictly increase, so you cannot make two commits mutually causal. Any 2PC therefore leaves a window where a closed cut contains one side. Making it invisible requires D45/D39 to interpret prepared+commit records — a real change to the visible-state definition.
3. **Bounded waiting.** D29 has exactly three end causes; a timeout cannot end a link. Reservations can be held forever by an unreachable link home range; the only escape is keeper withdrawal (D36) or cancel (D24). Bounded liveness must be application-driven, or D29 needs a fourth cause.
4. **Schema evolution.** The type reference is immutable (D7/D18, open question 12). Every schema migration currently means a `replaces` link per entity, with rank headroom. That is not workable for an ordinary application.

**Plain judgment: "drop-in replacement for SQL Server" is not reachable with this model.** The nearest reachable aim, and the one I would set: *a verifiable, multi-party graph store with per-range ACID transactions (after change 1), tenant-per-range placement, and asynchronous, consent-bearing cross-range links* — strong for provenance, consent, audit, knowledge graphs, and multi-organisation records; not a global OLTP ledger. If OLTP parity is genuinely the goal, the honest path is a separate transactional storage mode, not this record model stretched.

---

## 5. The mathematics

Prove or check, in this order:

- **T1 (rank descent, INV-DM1).** For every committed link `l` and every role occurrence naming a link `p`: `rank(l) > rank(p) ≥ 1`. Hence participant-of is acyclic with depth ≤ maxrank. Formalism: hand proof (the given argument is correct) + Alloy scope 8 as a sanity check. Also prove D47/D47a's rank-ordered construction is well-founded — it is, by T1.
- **T2 (determinism).** `step: State × Item → State` is a total function; every automatic record's fields have exactly one value. This is *conditional* on the two externality requirements (policy totality, signature test) and on canonical bytes. Check in TLA+ as: no state admits two distinct enabled automatic records with the same selection key. Bounds: 1 range, 3 entities, 2 links, 2 type versions.
- **T3 (closure terminates).** Between two items, automatic records ≤ `3·S + L` (S = disposition sequences, L = active links). Check the stated "≤3 per sequence" claim by exhaustive small-model enumeration; I believe it holds but it is the kind of counting argument that breaks on `refused → accepted` after a withdrawal.
- **T4 (held cut is closed).** Induction over items. This is the load-bearing lemma for every "at the held cut" test. Check in TLA+ with 2 ranges and a *bounded* proof rule; it will not survive the proof-rule change I recommend in §3, which is why that change must restate the lemma as "held facts are authenticated".
- **T5 (cut lattice).** Closed cuts are closed under componentwise min and max; given REQ-DM3 a smallest closed cut exists and is unique. Hand proof (given) + Alloy.
- **T6 (INV-DM4, hard limit).** ∀ closed cut C, participant p, type t, role r: `|{l active at C : type-version gives r a hard limit, p in r}| ≤ max limit`. TLA+, bounds: 1 range, 1 participant, 3 links, 2 type versions with limits 1 and 2, rank ≤ 3, plus handoff to a second range.
- **T7 (INV-DM5, one home range).** Handoff records form a chain; the last one in a closed cut determines the home range. TLA+, 3 ranges, 1 entity, 2 handoffs, plus a `ready` from a range that never receives the handoff.
- **T8 (superseded).** D32's induction on rank is well-defined and the "smallest closed cut M" test is equivalent to the ∃B definition. Check the four-item monotonicity argument in TLC with 2 ranges and a `replaces` chain of length 2.

**Most likely false or under-specified, in my order:**

1. **REQ-DM3 + D36a item 1.** Not a defect of logic but of cost: it is satisfiable and ruinous. Also, nothing bounds the number of ranges a record's smallest closed cut names; the protocol must compute and cap it, or REQ-DM3 fails in the limit.
2. **INV-DM4 across handoff and across type versions.** It relies on all of a participant's dispositions being in one log at the cut and on the count being computed over held records. Model-check it; do not trust the prose.
3. **INV-DM3.** True only relative to an unwritten policy language. Today it is unfalsifiable.
4. **D47 ghost participants.** A link whose *covering* role names an object address with no entity can never enter any viewer view, because that node is not in the visible state. Probably intended; nobody has stated it. Decide.
5. **D39 item 2 with a stalled participant range.** A link reads "active" indefinitely on a cited `reserved` record whose `accepted` never arrives. "No forced attachment" then rests on a possibly years-old policy decision. State this explicitly.
6. **Open question 14** (`replaces` cannot admit future link types) — a genuine expressiveness hole, found by the author and by no reviewer.

---

## 6. The three largest risks

1. **Governance replaces engineering.** 23 drafts, 67 decision records, 14 specifications, nothing built; the review loop has become the product. *This week:* the founder signs a one-page scope decision freezing a v0 kernel and declaring every other document non-normative for v0. No new draft of PART A beyond one amendment list (§7 item 8). Time-box reviews to one pass each.
2. **The cross-range proof rule and reified-link write amplification force a rewrite after code exists.** *This week:* build a throwaway measurement (10⁶ synthetic edges, count records, bytes, index entries, and the size of a smallest closed cut across 3 ranges). If the numbers are as I expect, adopt the authenticated-index proof rule *before* the format freeze, not after.
3. **Byte-level bindings and the A/B contradiction block any code.** Two documents describe two systems; hash, policy, keys, address order are unbound. *This week:* write the kernel binding document with test vectors, and mark PART B superseded section by section. A programmer must never have to choose between A and B.

---

## 7. Order of work for the week

1. **v0 Scope Decision (founder-signed).** Done: list of D-rules in force, list deferred, PART B quarantined, one range, one node, no GQL claim.
2. **Amendment List to PART A.** Done: four diffs written and decided — transaction item + batch-boundary cuts; authenticated-index proof rule replacing D36a item 1; `any link` mark in D17; header commits to causes and height. Each with rationale and blast radius.
3. **0.1.3.3.1-k Kernel Bytes Binding.** Done: address grammar/order, canonical record encoding, digest domains and Merkle rules, cause-set and address-list forms, genesis file — with ≥30 test vectors that a second implementation reproduces.
4. **0.1.3.3.6-k Keys, Signatures, Policy.** Done: signature domains and covered bytes; key validity from held records; policy grammar and total decision function with a complete truth table and vectors.
5. **Step Function Specification (D36a as pseudocode).** Done: executable pseudocode, enumeration orders, rejection reasons, termination bound; agrees with the TLA+ spec line by line.
6. **0.1.3.3.3-k Log, Recovery and Indexes.** Done: frame format, fsync/recovery rules, MMR checkpointing, REQ-DM1 key order, index rebuild-from-log procedure, measured bytes/edge.
7. **0.1.3.3.7-k Read/Write API.** Done: request/response forms, cut semantics, viewer vs history view, error taxonomy, query budget; one worked example per record kind.
8. **Model-Check Report.** Done: TLA+ and Alloy sources in-repo, bounds stated, T1–T8 results, every counterexample either fixed or recorded as an accepted limitation.
9. **Deterministic Simulation and Conformance Plan.** Done: simulator interface, seed/replay contract, crash-injection points, log-equality check, vector suite runs in CI.
10. **Reconciliation Register.** Done: every remaining specification and every XQ marked superseded / deferred / owned-with-date; no document left claiming authority over v0.

Items 1–5 are the critical path; if the week runs out, ship 1–5 and 9 and start code, and let 6–8 finish alongside the first commits. Do not wait for the whole set.