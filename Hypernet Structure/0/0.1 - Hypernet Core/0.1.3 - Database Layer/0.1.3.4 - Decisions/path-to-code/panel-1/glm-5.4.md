No live data is needed for this; everything below is judged from the text and from known practice. Where I am unsure of a fact I say so.

## 1. The first code

The model already has the shape of a replicated state machine: a range is a deterministic machine over a totally ordered input (D36a), with state = (identity, log, held records, input cursor). Build exactly that, once, as one range on one computer.

**Parts**

1. **Bytes layer.** Address grammar and total order; one canonical encoding; SHA-256 with domain tags; Ed25519 signatures. All other parts compose bytes only through this layer.
2. **Genesis loader.** Root records: `replaces`, one type-making root type, the link types in use, the identity records of first keepers.
3. **Log + input journal.** Append-only framed records at positions 1..n; the input item is journaled before it is applied. A Merkle tree over positions can be derived later without changing any byte.
4. **The executor** — the product. A pure function `step(state, item) → (state', records)` implementing D24, D29, D33/D36, the D36a steps 1–3 loop to fixpoint, and the D40–D42 record *formats* (not the handoff protocol). It must read neither wall-clock time nor randomness.
5. **Materialized state.** Per-entity version index (entity → versions with positions, i.e., MVCC), disposition sequences in REQ-DM1 order, anchor→link-address list (D21), hard-limit counters (D37), held-records set.
6. **Cut evaluator.** Visible state (D45) and viewer view (D47) at a closed cut — here, one position. Cache "active at head" per link, because the superseded test (D32) is recursive in rank and too costly per hop.
7. **API.** Create object, new version, propose/activate link, withdraw / accept-again, erase, read at cut, read head. Embedded Rust library + CLI.

**Left out:** replication, resolution (address→range is the identity map), the handoff *protocol*, cross-range proofs (single range: everything is local — keep proofs as a trait so bundles drop in later), payload encryption, GQL, anchoring, economics, personal mode.

**Why no rewrite later:** Raft supplies exactly what D36a demands and the model admits it does not provide — one order of input per range. A distributed system is this engine under a consensus-committed input journal, with proof bundles arriving as input items. That is additive **iff** the executor stays pure; enforce that with deterministic simulation from the first commit.

## 2. What must be exact before code

- **Address grammar and order (D2/D3/D20).** Choices: component encoding, treatment of the `~` mark, random suffix length. Recommend: length-prefixed byte components whose binary sort order equals the text order (shorter prefix first matches LSM/B-tree ordering); 128-bit random suffix. Reason: keys must sort correctly without a second collation.
- **Canonical record bytes.** One byte string per record kind; fixed field order, canonical map order, no floats. Recommend a deterministic CBOR subset with a schema tag. Reason: two nodes must hash identically; hand-rolled formats drift.
- **Digest coverage and domain separation.** Fix exactly what each digest covers: identity digest (D8 leaves + 128-bit leaf salts), payload digest, **cause-set digest** — D43 says causes are an unordered set, so you must canonicalize: sort by (range, position), root records by address — the D42 list digest, and the signed bytes of D30. Every digest prefixed by a distinct domain tag.
- **Signature form.** Ed25519 over tag + canonical bytes; key = (identity address, key number, key digest); validity judged only from records at the cut, never wall clock — otherwise D36a determinism breaks.
- **Log and journal framing.** Length + canonical record + position + CRC; fixed fsync batch: input item and its derived records commit together; on replay, re-derive and assert equality.
- **Step-function determinism.** The scan orders and tie-breaks of D36a are already fixed; forbid time. Note: the purity of the access decision and signature test is an *unproven requirement* on an unwritten spec (0.1.3.3.6) — the policy language must make it true by construction.
- **Policy language v0.** Allow/deny lists of identity addresses, default deny, evaluated at a cut; pure by construction. Anything richer waits.
- **Numeric limits.** Max rank (recommend 8: small enough to prove well-foundedness and bound the `replaces` induction; revisit later), role map ≤ 64 occurrences, causes per record ≤ 256, genesis hash as a build constant.

## 3. The state of the art

- **Storage.** Log + materialized state is the standard WAL/LSM shape; redb/fjall behind an ordered-KV interface is sound (DR-0013). *Falls behind:* "active" is cut-relative and needs D39's checks including recursive superseded; there are no secondary indexes. Both fixable above the model: head materialization maintained by the same step function; derived indexes are permitted (D45 views are programs).
- **Query.** GQL profile unwritten (DR-0064) — acceptable for fetch/one-hop v1. Links-as-entities is reification; GQL/openCypher, worst-case optimal joins and vectorized execution can all sit above the model; nothing in PART A obstructs them. Real gap vs SQL Server: no server-side content indexes over encrypted payloads (DR-0019 pushes queries client-side).
- **Transactions.** Per-range serial execution is automatic (one log); the reserved→accepted disposition protocol is effectively two-phase attachment, usable like TCC. *Against the art:* no cross-range atomicity or serializability (withdrawn, DR-0012), no bounded waits, no current read. Deterministic step is Calvin-style deterministic execution — a genuine alignment; keep it.
- **Replication.** Raft per range fits directly (log position = raft index; automatic records appended as entries; replicas re-derive and cross-check). Cuts give causal-snapshot reads — a cut is a vector position — aligned with causal consistency. HLCs are unnecessary for correctness (the model has no time at all) and useful only as freshness labels on checkpoints; payload time is already "data" (D45). CRDTs unneeded. All permitted as written — **but** the model *assumes* one log per range and REQ-DM3 (finite cuts) and proves neither; that is the largest unproven delegation.
- **Verification.** Merkle/transparency logs are compatible with immutable positioned records; the D36a proofs (full record bundles plus completeness evidence) are verifiable but O(cut) heavy — Merkle structures shrink the *evidence*, not the record bundles. Formal methods: TLA+ for D36a and cut semantics, Alloy for the D24/D36 tables, deterministic simulation per DR-0027 — all correct choices; **none has been run on draft 23**, and the text itself lists which rules no existing model contains.

## 4. Replacing a relational server

For orders/accounts/stock you need:

1. **Atomic multi-record change in one range.** The model commits one record per item. An atomic batch is a small but real change to D36a. Without it, apps must keep each aggregate in one entity (payload-level atomicity) — which the model fully supports.
2. **A "current" read.** Additive: head read = the cut of current heads. I believe the all-heads cut is always closed (see §5), so this is definable; freshness needs a checkpoint/stabilization protocol — above the model.
3. **Bounded waits.** Reservations and moves wait with no time limit; only the keeper's withdrawal escapes, so an offline keeper blocks a hard-limit count forever. A timer item in the input list (forcing a release record) is a model amendment. This is the one change I would make now.
4. **Cross-entity invariants** (debit/credit): as one-entity aggregate updates (works), or as a two-participant hard-limited link using reserved→accepted as 2PC (works, given 3). Not as general ACID.
5. **Query language, indexes, constraints:** above the model; the hard limit is the only constraint primitive.

**Verdict, plainly:** as written, replacing a relational server for ordinary OLTP is **not reachable** — atomicity is unsettled, waits are unbounded, latest-state is undefined, and the query surface does not exist. Items 2 and 5 are additive; items 1 and 3 need small model amendments compatible with the existing rules. Nearest reachable aim without amendment: a verifiable, multi-party, append-only entity-graph store with per-range serializability, cut snapshots and signed-attachment agreements — strong for provenance, attestations and registries; weak for classical transactional applications.

## 5. The mathematics

Prove or model-check before code:

- **INV-DM1:** arithmetic induction; almost certainly true.
- **Step determinism.** Statement: for all states *s* and items *i*, |{s′ : step(s, i)}| = 1. Currently the most under-specified load-bearing claim, because it rests on the unwritten purity of the access and signature decisions.
- **Termination of the automatic loop** between items (the ≤3-records-per-sequence argument): bounded model check; plausible but subtle.
- **Head-cut closedness.** Theorem: for all *t*, H(*t*) = (head_R(*t*))_R is closed. Proof sketch: by D43 a record is appended only when its causes are already committed, and heads are monotone. This underpins "current" reads — write it down.
- **D29/D32 monotonicity** (active at M ⇒ active at B ⊆ C): the most intricate claim in the document; the tiny prior models explicitly exclude it. Model-check with 2 ranks of `replaces`, 2–3 ranges, small cuts.
- **INV-DM4 across a handoff; INV-DM5 under a fork.** PART B's fork rule breaks the "one log per range" assumption that PART A states it does not prove (limit 1); if forks are real, some cut definitions need re-examination.
- **REQ-DM3** itself: unproven, delegated; treat as the top replication obligation.

**Formalism and bounds:** TLA+ for the step machine, cuts and the two theorems; Alloy for the tables; deterministic simulation of the Rust engine cross-checked against TLA+ traces. Bounds: ranks ≤ 3, 2 ranges, ≤ 3 identities, ≤ 4 objects and 4 links (one `replaces`), ≤ 8 positions per log, 2 handoffs, exhaustive cuts.

**Most likely false or under-specified:** determinism of the two decisions (wall-clock hazards in key validity); "one log per range" versus the fork rule; the proof-completeness predicate of D36a item 1 (undecidable as stated until 0.1.3.3.4 defines the evidence); the withdrawal binding via predecessor digest (check interleavings/replay).

## 6. The three largest risks

1. **Design without end.** Twenty-three drafts, dozens of AI reviews, zero model checks, zero measurements, thirteen specifications plus economics and governance before any code. *Action:* freeze scope this week; the week's product is the byte-format spec plus a running single-range skeleton — code starts by day 4–5 regardless, with open questions recorded, not solved.
2. **Per-operation cost.** Causes, heights, full-cut proofs and cut-relative "active" may be 10–100× too heavy (the document's own open question 8). *Action:* measure on the spike — record size, records touched per activation, proof-bundle size — and decide the slim-proof variant before any distributed work.
3. **The consistency model hardens into unusability.** No timeouts, no current read, no atomic batch may force log-format-breaking changes later. *Action:* decide amendments (1) and (3) of §4 now, while formats are cheap to change; validate on paper against a concrete order/stock flow.

## 7. Order of work for the week

1. **Byte-level format spec** (addresses, canonical encoding, digests + domain tags, signatures, log/journal framing, genesis). *Done:* two independent encoders agree byte-for-byte on published test vectors.
2. **Range step-machine spec + TLA+ model.** *Done:* D36a model passes INV-DM1..6 at the stated bounds; traces reproducible.
3. **Scope and amendments decision record** (head reads, timer items, atomic batch, explicit non-goals). *Done:* founder signs; each is adopted into draft 24 or rejected with a reason.
4. **Storage layout spec** (version index, dispositions per REQ-DM1, D21 list, D37 counters). *Done:* key-schema table plus measured op costs on the spike.
5. **Security v0** (identity records, key registry, policy v0, signature rules as pure functions). *Done:* decisions pure by construction, with test vectors.
6. **Replication outline** (Raft over the input journal; proofs as bundles + completeness evidence; REQ-DM3 proof plan). *Done:* shows no change to engine bytes; residual risk carried explicitly.
7. **PART A/B reconciliation memo** (stub model, capsules, journals vs. entity versions — list every PART B mechanism superseded). *Done:* no open contradiction touching storage or log APIs.
8. **Application scenario paper** (orders/stock on the amended model). *Done:* a worked flow naming which guarantee covers each step, or a documented gap.

~1,950 words.