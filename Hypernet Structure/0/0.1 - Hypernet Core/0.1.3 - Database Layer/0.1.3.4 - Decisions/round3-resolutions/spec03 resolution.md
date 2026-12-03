---
ha: "0.1.3.4.4.3"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "author's resolution; objections stay open until the reviewer withdraws them"
visibility: "public"
---

# Round 3 resolution: 0.1.3.3.3 Storage Engine

This is the author's answer to the two round-three ballots on `0.1.3.3.3 Storage Engine` (revision 2). The specification is now revision 3. Only that specification was edited.

- **Reviewer A** = `ballots/round3/openai-spec03.raw.txt`: REJECT, 12 objections (8 blocking, 3 major, 1 minor), 9 contradictions, 12 must-settle items.
- **Reviewer B** = `ballots/round3/xai-spec03.raw.txt`: ACCEPT_WITH_CHANGES, 15 objections (8 blocking, 6 major, 1 minor), 9 contradictions, 10 must-settle items. Reviewer B noted that part of the document was cut off in the message it received and that it read the missing part.

Nothing here withdraws an objection. Only the reviewer can do that.

**Classes.** (a) real defect in the design, design changed. (b) text missing or ambiguous, normative text written. (c) cannot be settled on paper; declared open with what settles it. (d) reviewer believed wrong; rebuttal given. Where an item has two classes, the first is the main one.

**"Met?"** is the author's own estimate against the reviewer's stated withdrawal condition: *yes*, *partly* (says what is missing), or *no*.

## 1. Objections

| Rev. | Id | Sev. | Claim, in one line | Class | What was done | Section changed | Met? |
|---|---|---|---|---|---|---|---|
| A | R1 | BLOCKING | Huge inbound lists are authoritative both as packed `adj` blocks and as `0x31` records | a | One representation: every inbound stub is one record per key at every degree; never inline, never packed. Packed blocks deferred; `adj` reserved and empty. Counts, digest, `xlink`, seal and rebuild are all defined on those records | 2.5.1, 6, 6.1, 4, 17 (DR-0014, DR-0042) | Yes |
| A | R2 | BLOCKING | Clear source address in every stub key violates DR-0009 | a, c | Stub key given a clear form and a sealed form (16-byte id from the link's one-time key; no source, no sequence; hidden types go to one sealed list). Idempotency, lookup, merge, digest, detached partitioning, repair and a leakage test (T-P1) written. Blinded-alias form depends on an alias design that does not exist | 2.3, 2.5.5, 10.3, 19, O-5 | Partly. Storage side is normative here. `0.1.3.3.4` still defines the journal's link key with a source for every stub, `0.1.3.3.2` must define the acceptance rule and quota subject for sealed stubs, `0.1.3.3.6` the alias; the leakage test has not been run |
| A | R3 | BLOCKING | An XOR digest is not a secure commitment | a, c, d | XOR removed. Named construction: lattice-based homomorphic set hash (1,024 words of 16 bits) over an element hash of each record's full key and canonical replicated bytes, published with record counts. Update rule, properties and tests (T-J1 to T-J3) written. Parameters need outside cryptographic confirmation (O-1). Per-record inclusion or update proofs are not provided; see rebuttal D1 | 2.5.2, 17 (DR-0042), 19 | Partly. Collision-resistant set commitment with canonical inputs: yes, subject to O-1. "Update proofs": not provided, rebutted |
| A | R4 | BLOCKING | A detached range is not one interval | a | A range is now an **extent**: explicit half-open intervals per tree plus its records by range id. A detached range is four intervals in `main` plus `meta`, `log`, `stubj`, `xlink`. Copy, seal, split, merge, scrub, release quantify over the extent (rules X1 to X6, INV-SX1 to INV-SX3, INV-J3, INV-J6) | 4.1, 2.5.3, 2.5.4, 17 (DR-0041) | Yes for the descriptor and the invariants. The partitioning rule (G4) is still open (O-4) |
| A | R5 | BLOCKING | INV-K1 and INV-K2 give no durability floor or failure-domain rule | a | *k* ≥ 2, *m* ≥ 2, *m* ≥ *f* + 1; one fragment per declared failure domain; signed receipts from hosts named in the descriptor; manifest in the range log and on *m* + 1 fragment hosts; decode check; segment states with audit and repair thresholds; four-condition deletion gate (INV-K1 to INV-K5) | 11.1, 11.2, 17 (DR-0015) | Partly. Rules are complete on paper. The failure-domain field and the cold-manifest hash in the checkpoint must be added in `0.1.3.3.5` and `0.1.3.3.4`. Durability in numbers is not claimed (O-9) |
| A | R6 | MAJOR | Unsigned header fields may disagree with the manifest and the hot path trusts them | a | Rules H1 to H5: header derived from the verified manifest in the same batch, never accepted from outside the node, checked on read, scrub and recovery; a list of what the header alone may and may not decide (INV-SH1, INV-SH2). Node-local `type_id` in the header replaced by a deterministic `type_tag` | 2.4, 9.5, 17 | Yes |
| A | R7 | BLOCKING | The permanent history header keeps author, time and change type | a, c | Header split: a permanent chain header with counters and hashes only; an erasable attribution record (`hattr`) holding author, time and change type, bound by a salted commitment and deleted in the first erasure batch. Whether what remains (address, version count, hashes) is acceptable is a legal question | 7.1, 7.2, 7.3, 7.4, 7.5, 4, O-6 | Partly. Schema redesigned here. `0.1.3.3.1` section 6 still defines a version entry with `at` and `author` kept for ever and must change; the range log in `0.1.3.3.4` still carries authors and times; the legal review (O-6) has not happened |
| A | R8 | BLOCKING | Atomic removal of plaintext-derived data is impossible for asynchronous indexes and snapshots | a | Erasure is staged (E1, E2, E3) with a durable fence checked on every derived read path, a registry of every plaintext derivative with a purge procedure, invalidation of snapshots in the first batch, and three reported times. INV-SV5 restated to what can be true at E1; INV-SV7, INV-SV8 added | 7.4, 10.2, 12.1, 12.2, 17 (DR-0020) | Yes, on this node. Copies on other nodes are erased when they apply the same log entry |
| A | R9 | MAJOR | The memory bound is unsupported: no connection cap, no global accounting | a, c | One budget divided into eight pools with permits; hard connection cap; streaming decode with a window limit; snapshot age limit; backend configured to the pools with a measured reserve; mmap reported separately; INV-SM1 restated in an accounted and a measured sense; INV-SM3 | 13, 13.1, 13.2 | Partly. The model is complete. The backend `reserve` and the phone table are unmeasured (O-8) |
| A | R10 | BLOCKING | Backend acceptance has no duration, crash distribution, scale or pass mark | b | BAS-1: conformance volume, 10,000 process kills and 1,000 power cuts per backend and platform, 72 hours, timing distribution, six-point oracle recorded off the machine, zero-violation pass mark, platform matrix, reporting. Applies to redb, fjall, LMDB and any later backend; re-run per backend version | 5.2, 17 (DR-0013), 14 | Yes. Whether the counts are adequate is declared open (O-7), and the text says what a pass does and does not show |
| A | R11 | MAJOR | A source can rank its link first for ever in the recency index | a | The index key stays the source-signed `order` (replica-independent paging), but the receiving journal replica refuses an `order` later than its clock plus a skew allowance (rules O1 to O4). A source can lead by at most that allowance. Rebuild owner and behaviour during rebuild defined | 2.6, 19 (T-O1) | Partly. Needs acceptance check O2 added to `0.1.3.3.4` 6.3.3. Whether the index ships at all is still a vote (O-15) |
| A | R12 | MINOR | Packed Huge layout is a second authoritative layout before any measurement | a | Adopted. Packed blocks deferred behind five activation conditions measured on W3; one key per link meanwhile | 6, 6.1 | Yes |
| B | R1 | BLOCKING | Every in-stub key has the source address in clear | a, c | Same change as A-R2 | 2.3, 2.5.5 | Partly, as A-R2. The sealed key has no source and, for hidden types, no type; where the type is visible the key still shows it, as `0.1.3.3.2` section 10 allows per type |
| B | R2 | BLOCKING | One budget-refusal record per invented `link_seq`, never removed | a | Refusal record fields; a per-subject counter on disk (the "source blocked" record) with a cap; a per-range byte bound; rules F1 to F7 including refusal before any write once blocked, deletion at `retry_after`, and a sweep that never scans; INV-J7; W3 abuse run and test T-J5 | 2.5.6, 15, 19 | Yes on storage. The wire form of `SourceBlocked` is a change needed in `0.1.3.3.7` |
| B | R3 | BLOCKING | The digest omits state, order, proof and copied fields | a | The element hash covers the full key and the whole replicated part of every record under `0x31`, `0x32`, `0x33`. Question 10 closed in that text. Heads (`0x30`) and refusals (`0x34`) are not covered; see rebuttal D2 | 2.5.2, 2.3 | Partly. One named construction over the canonical bytes: yes. "Every tag 0x30–0x34": `0x30` and `0x34` excluded with reasons |
| B | R4 | BLOCKING | Node-local link-type ids make keys differ between nodes and alias on a move | a | Keys embed `TK(type)`, the canonical address key of the type. The node-local id and its table are removed from every authoritative key, from `idx_type` and from the header | 2.3, 2.4, 2.6, 4, 9.1 (INV-W2), 17 (DR-0014) | Yes |
| B | R5 | BLOCKING | Copying a range by address prefix duplicates or drops objects after a split | b | The sentence is removed and replaced by an explicit prohibition; the only copy, split and delete procedure is the extent (rule X1); test T-X2 | 2.2, 4.1 | Yes |
| B | R6 | BLOCKING | Erasure deletes ciphertext that INV-SR1 and INV-SC1 forbid deleting | a | The first erasure batch deletes the manifest and marks the object `erasing`; INV-SR1 now defines liveness and names the erasure record (and range release) as the only events that end it; remaining records are removed in bounded batches that decrement `chunkref` with them; cold manifests carry an `erased` list and segments are rewritten | 7.4, 8 (INV-SC1), 12.2 (INV-SR1), 11.1 | Partly. The reviewer asked for all references to be dropped in the same batch as key destruction. That is done for small objects; for large ones the batch would be unbounded, so liveness changes in the first batch and references are dropped in bounded atomic batches after it. Cold segments cannot be rewritten in the local batch at all. The reasons are in 7.4 |
| B | R7 | BLOCKING | A range move can collect a chunk the destination still needs | a | `chunkref` gains `pins`; a `chunkpin` tree; move holds on both sides from before the snapshot is offered until release or abandon; counts installed with referrers on the destination; no collection of a pinned chunk (rules C1 to C8, INV-SC2, INV-SC4, INV-SC5); test T-C1 | 8, 8.1, 4, 4.1 | Yes |
| B | R8 | BLOCKING | The only full copy can be deleted on *k* + 1 unauthenticated acknowledgements | a | Same change as A-R5: signed receipts from all *k* + *m* fragments in pairwise distinct failure domains, named in the committed manifest, before any local deletion | 11.2 | Yes on paper; same dependencies as A-R5 |
| B | R9 | MAJOR | A prefix read of out-links returns the oldest | b | `sort_key` defined: `asc(order)` is the sign-biased big-endian value; descending types store its bitwise complement; descending is the default; test T-K2 | 2.3 | Yes |
| B | R10 | MAJOR | Ciphertext replicas are required to keep plaintext indexes | b | A table of which index is built from what, on which nodes; the engine never computes a plaintext index entry, the capsule layer on a key-holding node supplies them; INV-I2 scoped to the indexes a node builds | 10, 10.1 | Yes, assuming `0.1.3.3.1` confirms which manifest fields a host may read |
| B | R11 | MAJOR | Two journal batches built from one snapshot can put a stub over a tombstone | a | Every batch for a range is built and checked against the range's applied view inside the writer's serial section; a batch from an older view is rebuilt or dropped (INV-W4, INV-J2, INV-S6); test T-J4 | 2.5.1, 3, 9.1 | Yes |
| B | R12 | MAJOR | A device returning after the idempotency window is dropped or applied twice | a | The per-author mark is kept for the life of the author key, so a replayed `client_seq` is refused whatever its age; offline personal-mode devices do not use the window: fold marks per device log make folding exactly-once at any age; a cluster-mode client is told `Expired` and re-issues, having never been acknowledged | 9.4 | Partly. Storage rule and fold marks are here. `0.1.3.3.4` section 3.3 still trims the mark after 30 days and must change; the fold path is modelled there, not here |
| B | R13 | MAJOR | A dictionary stored as an object is a readable sample of private records | a, d | Storage-level dictionaries are node-local `meta` records, never capsule bytes, never sent, one range each, trained only on bytes the host can already read, registered as derivatives and retired on erasure. A dictionary for content compressed before encryption cannot be node-local; see rebuttal D3 | 12.1 | Partly. Node-local and never capsule bytes: yes for the engine's dictionaries. "Trained only within one owner's key domain under a rule the type or owner sets": stated as a constraint on the capsule layer, default no shared dictionary, the rule itself is question 6 (O-11) |
| B | R14 | MAJOR | Version headers stay hot for ever and the scrubber has no battery stop | a, c | Chain headers older than the newest 100 may go to the cold tier; the scrubber is forbidden on battery (rules P1 to P5), incremental, and reports overdue instead of catching up on battery. Attribution records do not go cold, because erasure must delete them at once | 7.5, 9.5, 11 | Partly. Both rules are written. The W6 energy budget is in `0.1.3.3.8` and is not updated; the cost of local attribution on a phone is unmeasured (O-14) |
| B | R15 | MINOR | A Merkle root would give digest, seal and detached-range proof in one structure | c, d | The incremental digest is kept and a collision-resistant function is specified; the CPU bound on W3 is declared (O-2). The Merkle search tree is named as the fallback if O-1 fails | 2.5.2, 18.1 | Partly: the reviewer's own condition is met except that the CPU bound is declared, not yet measured |

## 2. Votes with a required change

| Rev. | Decision | Vote | Required change | Done? |
|---|---|---|---|---|
| A | DR-0013 | ACCEPT_WITH_CHANGES, blocking | Versioned, backend-independent acceptance protocol for redb, fjall, LMDB and later backends | Yes: 5.2 (BAS-1), DR-0013 items 4 and 6 |
| A | DR-0014 | REJECT, blocking | One authoritative representation; promotion, demotion, counting, digesting, sealing, `xlink`, reads, recovery | Yes: one record per key; the only class change left is the small outbound inline transition |
| A | DR-0015 | ACCEPT_WITH_CHANGES, blocking | *k*, *m*, failure domains, tolerated failures, manifest durability and recovery, audits, repair thresholds, deletion gate | Yes on paper: 11.2; two fields needed elsewhere |
| A | DR-0041 | REJECT, blocking | Detached-range descriptor over every authoritative interval; canonical private-stub key; copy, seal, split, merge, delete, coverage invariants | Extent: yes. Private key: storage side only (O-5) |
| A | DR-0042 | REJECT, blocking | One journal representation; collision-resistant authenticated set commitment with update, checkpoint, reconciliation and migration rules | Representation: yes. Commitment: yes subject to O-1; no per-record proofs (D1) |
| B | DR-0013 | ACCEPT | none | — |
| B | DR-0014 | ACCEPT_WITH_CHANGES, blocking | Canonical type-address encoding in keys; default `sort_key` as big-endian complement | Yes: 2.3 |
| B | DR-0015 | ACCEPT_WITH_CHANGES, blocking | Receipts from *k* + *m* distinct failure domains named in the manifest; name the move and erasure batches that pin or rewrite `chunkref` and cold segments | Yes: 11.2, 8.1, 7.4 |
| B | DR-0041 | ACCEPT_WITH_CHANGES, blocking | Four half-open intervals plus matching `adj` blocks, on the stub key for clear and private stubs; head in `meta` that moves with the range | Yes, except there are no `adj` blocks to match because packed blocks are deferred |
| B | DR-0042 | ACCEPT_WITH_CHANGES, blocking | Collision-resistant digest of every `0x30`–`0x34` record; bounded expiring `0x34` with per-source cap; writer-lock recheck; private stub key | Digest: `0x31`–`0x33` only (D2). The other three: yes, the private key on the storage side only |

## 3. Contradictions

| Rev. | Contradiction | Class | What was done |
|---|---|---|---|
| A | 2.5 journal as records vs section 6 packed blocks | a | As A-R1 |
| A | "One interval" vs state across tag intervals, `adj` and `meta` | a | As A-R4 |
| A | Hot path trusts unsigned header | a | As A-R6 |
| A | INV-SV5 vs asynchronous indexes and snapshots | a | As A-R8 |
| A | "No personal data" vs permanent author and time | a | As A-R7 |
| A | Question 3 says a hub stays in one range; 2.5 detaches it | b | Question 3 marked closed and the stale sentence withdrawn (18) |
| A | G9 claims a departure from an overview that already agrees | b | G9 closed for this document: overview revision 4 section 3.2 states the highest-revision merge itself (18). The other specifications still carry G9 |
| A | DR-0009 vs mandatory clear source in stub keys | a, c | As A-R2 |
| A | Moves described as scans and `DeleteRange` with no interval mapping | a | As A-R4: extent tables and rule X5 |
| B | Prefix copy vs record-key interval | b | As B-R5 |
| B | `AK(source)` in stub keys vs DR-0009 and the sealed id of `0.1.3.3.2` | a, c | As B-R1 |
| B | Engine holds no key vs indexes kept in every write | b | As B-R10 |
| B | Erasure deletes what INV-SC1 and INV-SR1 protect | a | As B-R6 |
| B | `Durability::Durable` is local fsync; the overview says durable means replicated | b | The level is renamed `Synced` throughout, with a paragraph stating that it is necessary and never sufficient for the system's "durable" (3, DR-0013 item 2) |
| B | Section 17 freezes key intervals while G4 leaves partitioning open | b, c | DR-0041 item 7 now says the choice of bounds is not part of the text; the extent rule holds for either (O-4) |
| B | G9 vs the overview | b | As above |
| B | INV-W2 vs node-local type id | a | As B-R4 |
| B | Overview "count at the head, no scan" vs sum of detached heads | d | Rebuttal D4; one clarifying bullet added in section 6 |

## 4. "Must settle before code" items

| Rev. | Item | Status after revision 3 |
|---|---|---|
| A, B | Private-stub key and lookup | Storage side settled (2.5.5). Open across documents (O-5) |
| A | Representation of huge inbound stubs and class transitions | Settled (2.5.1, 6, 6.1) |
| A, B | Replace the XOR digest | Settled, subject to O-1 and O-2 (2.5.2) |
| A, B | Detached ranges as multi-tree descriptors; where heads live; partitioning | Extent and heads settled (4.1, 2.5.4). Partitioning open (O-4) |
| A | Cold-manifest durability, code parameters, failure domains, audit, repair, deletion gate | Settled on paper (11.2); two fields needed elsewhere; numbers open (O-9) |
| A, B | Ordered inbound reads: required or not; ordering, paging, abuse bound, rebuild | Ordering, bound, paging and rebuild settled (2.6). Whether it ships: vote (O-15) |
| A, B | Direct or batched link proof; packed-block budget | Not settled. Owned by `0.1.3.3.2` (O-10). The packed-block budget is moot while packed blocks are deferred. **This document still assigns no tree to batch records and their hash trees**; that is a gap revision 3 found and did not close |
| A, B | One `xlink` peer key and one reconciliation method (G13) | This document's position stated (10.3). Not settled until `0.1.3.3.2` agrees |
| A, B | Source-blocked records, per-source caps, storage and wire formats (G16, G8) | Storage settled (2.5.6). Wire form and G8 open (O-12) |
| A | Erasure protocol for asynchronous indexes, snapshots, caches and history metadata | Settled for this node (7.4, 7.1). Legal acceptability open (O-6) |
| A | Objective acceptance criteria for every backend including LMDB | Settled (5.2); adequacy of counts open (O-7) |
| A | Global memory accounting and concurrency limits | Settled as a model (13.2); reserve unmeasured (O-8) |
| B | Question 6: who may enable compress-before-encrypt | Not settled (O-11). Safe default stated (12.1) |
| B | G11 and question 11: one limit table, and a phone given a server's log entry | Settled: the limit profile is a property of the range, enforced by its orderer (13.1). A third profile is still undecided (O-16) |
| B | Undeclared items: canonical type bytes; chunk pins; erasure batch; descending sort key; offline idempotency; indexes on ciphertext nodes | All six written: 2.3, 8.1, 7.4, 2.3, 9.4, 10 |

## 5. Reviewers' predictions

Not objections, but each is now a named measurement.

| Rev. | Prediction | Where it is now tested |
|---|---|---|
| A | Promotion at 65,536 entries spikes latency or memory | Removed with the transition. If packed blocks are proposed, 6.1 condition 3 sets the reviewer's thresholds as a bar |
| A | fjall exceeds 10x write amplification or 100 ms p99.9 on a 24-hour W3/W4 mix | Recorded in question 4 as part of fjall's acceptance on the `server` profile |
| A | Per-detached-range `inrec` merge dominates newest-backlink reads | Unchanged: the cost is R × N and is stated (2.6). Not solved |
| B | Flipping a stub's state leaves the digest unchanged | Test T-J1; the element hash covers the state |
| B | 100,000 over-budget link sequences leave 100,000 records | Test T-J5 and the W3 abuse run; INV-J7 |
| B | A prefix copy after a non-prefix split duplicates or drops objects | Test T-X2; the prefix copy no longer exists |

## 6. Counts

27 numbered objections (A 12, B 15), counted from the table in section 1.

| Main class | Count | Objections |
|---|---|---|
| a | 22 | A-R1 to A-R9, A-R11, A-R12; B-R1 to B-R4, B-R6 to B-R8, B-R11 to B-R14 |
| b | 4 | A-R10; B-R5, B-R9, B-R10 |
| c | 1 | B-R15 |
| d | 0 | none as the main class |

Secondary classes: c on six (A-R2, A-R3, A-R7, A-R9, B-R1, B-R14); d on three (A-R3, B-R13, B-R15). Rebuttals D2 and D5 also decline part of B-R3 and B-R6, and D4 answers one contradiction.

Author's estimate, from the "Met?" column: **yes** 14 (A-R1, A-R4, A-R6, A-R8, A-R10, A-R12, B-R2, B-R4, B-R5, B-R7, B-R8, B-R9, B-R10, B-R11); **partly** 13 (A-R2, A-R3, A-R5, A-R7, A-R9, A-R11, B-R1, B-R3, B-R6, B-R12, B-R13, B-R14, B-R15); **no** 0. Several of the "yes" rows carry a stated dependency on another specification, and "yes" is the author's reading, not the reviewer's.

## 7. Changes needed elsewhere

None of these was made. Each is needed for an objection above to be met in full.

| Document | Change | For |
|---|---|---|
| `0.1.3.3.0` Overview | None required. Section 3.2's "a count at the head" could say "per range" for hubs; optional | D4 |
| `0.1.3.3.1` Object Model | Section 6: split the version entry so that `at`, `author`, `change`, `approval` are erasable and the permanent entry holds only counters and hashes; INV-V2 to say which part is never removed | A-R7 |
| `0.1.3.3.1` | Section 8.5: add the decompression-window limit (1 MiB small, 8 MiB server); state that the limit profile is a property of the range | A-R9, G11 |
| `0.1.3.3.1` | State which manifest fields a host may read (type, owner, flags, source) so that the index table of 10 is exact | B-R10 |
| `0.1.3.3.2` Link Model | Section 4.2: the stub's `type` is the canonical type key in the stored key, not a type-table index of the host range | B-R4 |
| `0.1.3.3.2` | Sections 4.3, 10: adopt the clear and sealed key forms and the sealed list; define the acceptance rule and the quota subject for sealed stubs; define the one-time key signature domain `hn/sealed-stub/v1` | A-R2, B-R1 |
| `0.1.3.3.2` | Sections 11 and 23: two active classes; inbound stubs never inline or packed; packed blocks deferred | A-R1, A-R12 |
| `0.1.3.3.2` | Section 7.2: peer key is the delegated zone; reconciliation is range-based with no XOR fingerprint (G13) | must-settle |
| `0.1.3.3.2` | Section 9: point "source blocked" at 2.5.6; decide G8 | B-R2 |
| `0.1.3.3.2` | Decide the default proof form and where batch records and hash trees are stored | must-settle |
| `0.1.3.3.4` Replication | Section 6.3.1: the link key for a sealed stub is `(target, list, sealed id)` | A-R2, B-R1 |
| `0.1.3.3.4` | Section 6.3.6: dropping an expired tombstone is a journal operation applied by every replica, not a local timer; otherwise honest replicas' digests diverge. **This is a defect the revision found in the existing design, not one a reviewer raised** | A-R3, B-R3 |
| `0.1.3.3.4` | Section 6.3.3: add the check that refuses an `order` in the future for types with an inbound order; refuse a blocked subject at A2; `SourceBlocked` result | A-R11, B-R2 |
| `0.1.3.3.4` | Sections 3.2 and 6.3.4: `journal_digest` is the 2.5.2 value; the fingerprint used in reconciliation is not an XOR | A-R3 |
| `0.1.3.3.4` | Section 3.3: keep the per-author mark for the life of the author key; section 5.2: fold marks by device-log index and hash | B-R12 |
| `0.1.3.3.4` | Section 8.2 step 4: list chunks (present, verified, counted) and move holds in the complete range state; step 8: release by walk (rule X5) | B-R7 |
| `0.1.3.3.4` | Sections 3.2 and 15: the checkpoint commits to the cold-manifest hash; `ColdManifest` log entry; receipts; segment health states | A-R5, B-R8 |
| `0.1.3.3.4` | Section 3.4: what the range log retains about an erased object after truncation (authors, times) | A-R7 |
| `0.1.3.3.4` | Section 6.1 and elsewhere: the storage level is named `Synced` | B contradiction |
| `0.1.3.3.5` Resolution | Section 4.2: a declared failure domain per `cold` replica and an `fd_rule`; a limit profile in `constraints`; detached boundary bytes follow the stored key (form byte and closing `0x00` add up to 3 bytes; the 97-byte maximum becomes 100) | A-R5, B-R8, G11 |
| `0.1.3.3.6` Security | The alias design for blinded stubs; the erasure order that 7.4 applies; confirmation that destroying the wrapped-key records of tag `0x40` is the key destruction it specifies | A-R2, A-R8 |
| `0.1.3.3.7` APIs | Wire forms for `SourceBlocked`, `IndexBuilding`, `Busy` with retry times; the erasure state report (E1, E2, E3) | B-R2, A-R8, A-R9, A-R11 |
| `0.1.3.3.8` Efficiency | Budgets for: type keys in place of 4-byte ids; `hattr`; the 2 KiB digest state and its CPU; `chunkpin`; the scrub-on-external-power rule in the W6 energy budget; remove the packed-block proof budget (G12) | B-R14, B-R15 |
| `0.1.3.3.9` Testing | Models M2, M3, M4 and M7 extended as O-13 states; the tests of section 19; BAS-1 in the release checklist | A-R10, O-13 |
| `0.1.3.3.12` Legal | The residual schedule now has a defined storage-side content and three states; the attorney review of O-6 | A-R7 |
| All that carry G9 | Remove the statement that the highest-revision journal departs from the overview | A and B contradiction |

## 8. Declared open items

These are in section 18.1 of the specification with the same identifiers. None is settled by revision 3.

| Item | Not known | Settled by | Blocks |
|---|---|---|---|
| O-1 | Collision resistance of the set-hash parameters against chosen records. The figure in the text is quoted from memory of the publication and was not re-derived | Outside cryptographer, or the published analysis read in full; fallback is a Merkle search tree | M1 Formats |
| O-2 | CPU cost of the digest per stub | W3 measurement; proposed threshold 5% of stub-apply time | M4 Two nodes |
| O-3 | Whether one key per link is adequate at hub scale | W3: bytes per stub, page-read latency | M6 |
| O-4 | Interval or hash partitioning of detached ranges (G4) | W3 with skewed sources | M6 |
| O-5 | Private-stub key across `0.1.3.3.2`, `0.1.3.3.4`, `0.1.3.3.6`; alias design; real leakage | Revision of those documents; models M3 and M4 with the sealed form; test T-P1 | M1 for the key, M4 for the models |
| O-6 | Whether the residual after erasure is lawful for personal objects | Attorney review and founder signature (overview 3.5) | M0 for the T3 decision; before any public statement on erasure |
| O-7 | Adequacy and cost of BAS-1 counts | First full run | M2 |
| O-8 | Backend memory reserve; phone pool table | Allocator measurements in BAS and on W6 | M2 |
| O-9 | Durability in numbers | Measured host failure and repair rates | M6 |
| O-10 | Default link-proof form; storage of batch records | Decision in `0.1.3.3.2`, on W1 and W2 | M1 |
| O-11 | Who may enable compression before encryption | Panel decision with `0.1.3.3.6` | M1 |
| O-12 | Whether a host-issued refusal may be terminal (G8) | Panel decision | M4 |
| O-13 | Correctness under concurrency of the journal, extents, pins and digest additivity | Model runs: M2, M3, M7 extended | M4; M6 for detached ranges |
| O-14 | Phone disk and energy cost of local attribution, uncooled headers and the scrub rule | W5 and W6 | M2 |
| O-15 | Whether `inrec` ships; the skew allowance | Panel vote; measured clock skew | M4 |
| O-16 | A third limit profile (G11) | Panel decision with `0.1.3.3.1` | M1 |

## 9. Rebuttals

**D1. To reviewer A, on "update proofs" in R3.** The withdrawal condition asks for an authenticated set commitment with update proofs. The revision provides a collision-resistant set commitment and does not provide a proof that one record is in the set. The journal digest has four uses in the design: it is signed into checkpoints, into seals, into catch-up acknowledgements, and compared between replicas. Each compares whole states held by parties who both have the records. None hands a reader one record and asks it to believe the record is in the set. A reader's protection is elsewhere and is stated in the overview (3.2): "Stub contents are hints. A host could invent, drop or alter stubs"; what matters is checked against the primary's signature. A host that leaves a stub out of a page could equally decline to answer. A structure with inclusion proofs (a Merkle search tree) costs about log2(n) hashes and node writes per stub write on the hottest path of a hub, to guard against an omission the design already declares possible. If the panel wants it, it is named as the fallback in 2.5.2 and replaces only the accumulator. The author asks the reviewer to say which use of the digest needs a per-record proof.

**D2. To reviewer B, on committing to tags `0x30` and `0x34` in R3.** The condition asks for the digest to cover every record under `0x30` to `0x34`. It covers `0x31`, `0x32`, `0x33`. A head (`0x30`) is a count of the `0x31` records (INV-SA1); the counts are bound into the published digest directly, and for a detached range the head is not under `0x30` at all. A budget refusal (`0x34`) is signed by one replica, expires by that replica's clock and is deleted by a local sweep; two honest replicas hold different sets of them at any instant. A digest that covered them would differ between honest replicas and could not be compared, which is the property the digest exists for (`0.1.3.3.4` INV-RX3). Losing a refusal lets a source retry sooner and changes nothing else. The same reasoning excludes the local part of a stub value (the `unverified` flag and the acceptance mark), and 2.5.2 says plainly that a host can therefore set that flag undetected.

**D3. To reviewer B, on node-local dictionaries in R13.** The condition is that dictionaries be node-local secrets. That is adopted for every dictionary this engine uses. It cannot hold for a dictionary used to compress content before it is encrypted: the compressed bytes are inside the ciphertext and travel with the capsule, so every key holder on every node must have the dictionary, and a node-local one would make the data unreadable after a move. Such a dictionary is therefore confined to one key domain and encrypted under it, which meets the security aim (no host and no other owner can read it) by a different means. Until question 6 is decided the default is no shared dictionary at all.

**D4. To reviewer B, on the head count for hubs (contradiction 9).** The overview's adjacency bullet says a count at the head means "how many" never needs a scan. Its next bullet says a hub's stubs are in detached ranges, "each with its own placement and ordering", so that "one popular object does not tie all its inbound writes to one machine". A single exact count on the parent would be one key that every inbound write to the hub updates, which is the hot key that bullet exists to avoid, and `0.1.3.3.4` section 2.4 says so. The sum of one head per detached range is still not a scan of stubs. The two overview sentences are consistent when the first is read per range; a clarifying bullet was added in section 6 and an optional wording change is listed for the overview.

**D5. To reviewer B, on dropping all references in the key-destruction batch (R6).** Partly declined, with the reason in 7.4: a batch whose size grows with the number of versions cannot respect the per-entry limits of 13.1 on which the phone's memory bound rests. The contradiction the reviewer found is removed another way: the first batch ends the object's liveness, INV-SR1 names that batch, and every later removal is atomic with its count change.

## 10. What was not met

Stated once more, without the table:

1. **Private stubs (A-R2, B-R1).** The stored key is defined. It is not yet the key of the journal in `0.1.3.3.4`, the alias for blinded stubs does not exist, and nothing has been tested for leakage.
2. **Digest (A-R3, B-R3, B-R15).** The construction is named; its parameters are unverified by anyone independent (O-1) and its cost is unmeasured (O-2). Inclusion proofs and coverage of `0x30`/`0x34` are declined (D1, D2).
3. **Permanent history (A-R7).** Redesigned here only. `0.1.3.3.1` still keeps author and time for ever, the range log is untouched, and the legal question (O-6) is open.
4. **Cold tier (A-R5, B-R8).** Needs two fields in other specifications; no durability figure is claimed.
5. **Memory (A-R9).** The model is written; the backend reserve is a placeholder until measured.
6. **Erasure in one batch (B-R6).** Declined for large objects (D5).
7. **Offline idempotency (B-R12), order bound (A-R11), scrub energy (B-R14), dictionaries (B-R13).** Each has its storage rule here and a dependency elsewhere or an open decision.
8. **Batch-proof storage.** Not raised as an objection; found during the revision; this document assigns no tree to batch records and their hash trees (O-10).
9. **No model was run and nothing was measured.** Every claim of correctness under concurrency in revision 3 is an argument on paper until the models of O-13 run.
