---
ha: "0.1.3.4.5.3"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "complete"
visibility: "public"
---

# Reconciliation 2: 0.1.3.3.3 Storage Engine

This record covers the reconciliation of `0.1.3.3.3` with the other thirteen specifications after the round-three revisions, by the method of `0.1.3.2 - Process/prompts/reconciliation-brief.md`. One file was edited: the specification, now revision 4. No code exists and none was written. Nothing here was measured or modelled; every rule added is an argument.

Totals: 63 items were addressed to this specification. 45 came from the "Changes needed elsewhere" sections of the round-three resolution records, where several records put many items in one table row; they are counted separately. 18 more came from the revision 4 texts and reconciliation records of the other specifications, which appeared while this work was in progress. Of the 63: 30 were adopted, 23 were aligned to the owner of the mechanism, 6 were declined, and 4 needed no change (2 were already met in revision 3, and 2 were withdrawn by the document that asked).

**Three things a reader should know first.**

1. **The other documents changed while this one was being edited, and several had aligned to revision 3 of this document.** All thirteen other specifications were reconciled at the same time. This document was the last to be written. A first draft of this revision followed the round-three texts of `0.1.3.3.2` and `0.1.3.3.4`: it keyed the recency index by an acceptance mark, took the digest element from `0.1.3.3.4`, and stored floors and orphan marks. By then `0.1.3.3.2` revision 4 had moved the recency index back to `order` "as `0.1.3.3.3` section 2.6 specifies", and `0.1.3.3.4` revision 4 had withdrawn floors and orphan marks and named this document's section 2.5.2 as the definition of the digest. The draft was redone against the revision 4 texts. What was applied is the final position of each owner as read between 02:10 and 02:22 on 2026-11-22. The records of `0.1.3.3.1`, `0.1.3.3.2`, `0.1.3.3.4`, `0.1.3.3.5`, `0.1.3.3.6`, `0.1.3.3.8` and `0.1.3.3.12` each say that this document "had not been reconciled"; several of their "Still disagrees" rows about it are now closed and are listed in section 3.3.
2. **The specification grew.** It went from 156,146 to 206,444 bytes. By a line comparison, 67.7 kB of lines were removed or rewritten and 117.8 kB of lines are new or rewritten. Most of the net growth is storage that other specifications asked this one to provide: the public index, the state tree, tree nodes, the table of records stored for other owners, hold exclusion, the timer duties. The aim that each definition appears once is met for what was removed; the growth is new definitions that had no home.
3. **One new mechanism is a proposal that nobody has reviewed.** `0.1.3.3.4` revision 4 puts a `state_root` in every checkpoint "in the tree form of `0.1.3.3.3`" and requires that one record be provable without showing any other key. Revision 3 had no such tree. Section 4.3 now proposes one (a small tree over the reserved records and a sparse Merkle tree over everything else). It is marked as proposed and unmeasured in the text and in the decision text, and is open item O-20.

Sections of the other specifications that were read: `0.1.3.3.1` 2.3, 2.4, 3.3, 3.3.1, 3.4, 3.6, 4, 6, 7, 8.3 to 8.5, 14.2; `0.1.3.3.2` 4.2, 4.3, 4.5, 7.2, 7.4, 8.2, 9, 10, 11, 11.4, 14, 22.2, 22.3 and its revision 4 note; `0.1.3.3.4` 2.1, 2.3.2, 2.4, 3.2, 3.3, 3.4, 3.5.2 (the proof form), 6.3 (revision 3 in full; revision 4 at 6.3.1, 6.3.3 and 6.3.6), 8.2, 10.1, 10.3, 16.1; `0.1.3.3.5` 4.2 by search; `0.1.3.3.6` 9.2, 11 (counters), 12.2a, 12.3, 12.3a, DR-0020; `0.1.3.3.7` 9.3, 16.7; `0.1.3.3.8` 3.1, 5.1 and 8.4 by search; `0.1.3.3.9` by search; `0.1.3.3.12` 1.2, 3 (OL-45), 7, 10. `0.1.3.3.10`, `0.1.3.3.11` and `0.1.3.3.13` were searched for references to this document only. A restatement of another owner's mechanism outside those sections may remain.

## 1. Items addressed to this specification

Outcome is one of: **adopted** (a mechanism this document owns, changed on the merits), **aligned** (a mechanism another document owns; the text now agrees with it or refers to it), **declined**, or **no change**.

### 1.1 From the round-three resolution records

| # | Source record | Item | Outcome | Section changed | Reason |
|---|---|---|---|---|---|
| 1 | spec01 | There is no `V` segment. Store version entries `[n, Hm_n]` and the history frontier as object records | aligned | 7.1, 7.2, 2.3 (tag `0x08`), 4 (`hist`) | Version history is owned by `0.1.3.3.1`. The chain of headers and the `hattr` tree of revision 3 were a second commitment to the same history and are withdrawn |
| 2 | spec01 | Keep a small body in the manifest's record where that saves a read | adopted | 2.4 | Already the layout (inline bodies); now stated as placement of a form-0 body, since a manifest holds no content |
| 3 | spec01 | No "next child" counter record under `N.0` | aligned | 4.2 | Allocation is `0.1.3.3.1` section 2.4. Block grants have a `meta` key and the table says there is no counter |
| 4 | spec01 | Retired manifests stay in the ordered key space in every tier, including cold | adopted | 7.5, 11, 2.3 (tag `0x7F` withdrawn) | The existence check of rule 2 there must see them. Lifecycle and redirects are manifest fields, so the separate tombstone and redirect record is withdrawn |
| 5 | spec01 | Section 7.1: adopt the compaction rule of `0.1.3.3.1` section 6 | aligned | 7.3 | The owner's rule replaces revision 3's "rollup", which could remove a body from the middle of an anchor group |
| 6 | spec01 | Decide open item O-12 (deltas for encrypted segments) | adopted | 7.1, O-17 | Storage-side answer: no delta body for an encrypted segment in format 1; sharing by tree nodes and chunks. `0.1.3.3.6` has not agreed, and the cost is unmeasured |
| 7 | spec01 | Fix the byte format of tree nodes (O-3) | declined | 8.2, O-18 | A format cannot be chosen honestly with no benchmark. The section says where nodes are stored, gives the proposal to be measured, and names the benchmark |
| 8 | spec01 | Section 13.1: add the new rows of `0.1.3.3.1` section 8.5; 16 MiB for an unrequested capsule on the small-node profile | aligned | 13.1 | The capsule rows are removed and referenced. A copy lagged its owner once already |
| 9 | spec01 | A quarantine store keyed by `(address, Hm)`, outside range state and checkpoints | adopted | 4 (`quar`), 4.1, 4.2, 7.4 | Tree `quar`, in no extent, bounded by the owner's limit, removed at erasure |
| 10 | spec02 | Type address in the stub key | no change | — | Done in revision 3 (`TK`) |
| 11 | spec02 | Withdraw tag `0x34` | aligned | 2.3, 2.5.6 | Refusals are owned by `0.1.3.3.2`. The per-link record's one use was to answer a repeated send from stored state; the sender now holds the signed refusal |
| 12 | spec02 | Tags for the block records (`B`), the object-level record (`X`), replies (`Y`) and sealed stubs (`Z`) | adopted | 2.3 (tags `0x35` to `0x37`), 2.5.5 | Sealed stubs already had the sealed locator |
| 13 | spec02 | Store `stmt_hash`, `accepted`, `src_pos` | aligned | 2.3 (tag `0x31`) | `stmt_hash` and `src_pos` are in the replicated part. `accepted` is in the local part, where `0.1.3.3.2` revision 4 and `0.1.3.3.4` now both put it |
| 14 | spec02 | Record kinds `conflict` and `absent` | adopted | 2.3 (tag `0x32`), 2.5.1 | Stored under the removal tag: both hide the link |
| 15 | spec02 | Key `inrec` by `accepted` | declined | 2.6 | The acceptance mark differs between replicas, so pages would differ and a continuation key would not survive a change of replica. `0.1.3.3.2` revision 4 withdrew the request and follows 2.6 |
| 16 | spec02 | Batch records and trees as journal state | declined, for now | 18 (question 9, O-10) | The record's key and lifetime are not defined in `0.1.3.3.2`, so there is nothing to give a tree to. Listed as a change needed there |
| 17 | spec02 | Checker index pending its O2 | adopted | 10.3, 15 (W7) | The section now says the index may be removed, and W7 is the measurement |
| 18 | spec04 | Storage for revision floors | no change | — | `0.1.3.3.4` revision 4 withdrew floors in favour of the link model's retention and `JournalCompact` |
| 19 | spec04 | Storage for orphan marks | no change | — | Withdrawn by `0.1.3.3.4` revision 4 with the rest of its record |
| 20 | spec04 | Storage for the held queue of 5.6.1 | adopted | 4.2 | `meta`, written `Synced` before `Held` is answered |
| 21 | spec04 | Storage for inherited idempotency tables | adopted | 4.2, 9.4 | `meta`, labelled by predecessor, read-only |
| 22 | spec04 | Storage for each follower's grant record | adopted | 4.2 | `meta`, `Synced` before the grant is sent |
| 23 | spec04 | With `0.1.3.3.2`: one checker peer key and one method (G13) | no change needed here; text updated | 10.3, 18 | `0.1.3.3.2` adopted the zone and range-based reconciliation, which 10.3 already had. Counted as aligned |
| 24 | spec06 | A storage tag for sealed stubs that is never keyed by source | no change | — | Done in revision 3 (sealed locator). Counted with item 10 as already met |
| 25 | spec06 | Storage for envelopes and envelope-set records | adopted | 2.3.1, 7.4 | Kinds under tag `0x40`. Every revision of a set is kept, because the erasure procedure enumerates over all of them |
| 26 | spec06 | Storage for the fixed-size counter records | adopted | 4.2, 13.3 | A place and a sweep. The owner gives no field layout, and the table says so |
| 27 | spec06 | The purge manifest of a class O node | adopted | 7.4, 4.2 | The derivative registry is its stored form |
| 28 | spec07 | The public index as range state, maintained in the commit that changes a public version or the public grant | adopted | 2.7, 4, 4.1, 9.1 | Tree `pubidx`, in the extent, rule PX1 |
| 29 | spec07 | The reserved record holding `public_root` | adopted | 2.7, 4.3 | `meta` record of the range; a reserved record of the state tree |
| 30 | spec07 | A storage tag | adopted | 4 | Trees `pubidx` and `pubnode` in place of a tag: the index is not adjacent to objects |
| 31 | spec07 | The tree-node byte format, with open item O-3 | declined | 2.7 (PX5), O-18 | As item 7 |
| 32 | spec08 | Add the many-peer and adversarial workloads, generator parameters and the seed rule to section 15 | adopted in part, aligned in part | 15 | W7 added. The seed rule and the adversarial suite are owned by `0.1.3.3.8` section 8.4 and are referenced; the storage parameters each generator declares are listed |
| 33 | spec08 | Publish a timer table per profile | adopted | 13.3 | The engine's duties, per profile, as a contribution to the timer table that `0.1.3.3.8` owns |
| 34 | spec08 | Recency-index cost 20 to 28 bytes in 2.6 | declined | 2.6 | Follows from item 15: the index stays on `order`, 12 to 20 bytes. `0.1.3.3.8` row B-REST-17 must change |
| 35 | spec08 | O-9 is shared with OE9 | adopted | 18.1 | O-9 now names OE9 and `0.1.3.3.11` OM1 |
| 36 | spec09 | Section 14: the backend table says "Readiness-based (epoll, kqueue, IOCP)" | aligned | 14 | IOCP is completion-based; the rule is DR-0026 item 2 |
| 37 | spec09 | Name the simulated store `hn-store-mem` | aligned | 5, 14 | |
| 38 | spec09 | Cite the end-to-end crash campaign beside BAS-1 | aligned | 14, 18 (question 5) | |
| 39 | spec09 | INV-SD1 to cite the corpus of `0.1.3.3.9` section 4.3 | aligned | 14 | |
| 40 | spec09 | The decompression-window limit is proposed here and not yet in `0.1.3.3.1` | aligned | 13.1 | `0.1.3.3.1` revision 4 adopted the row and owns it |
| 41 | spec12 | Storage for control records | adopted | 2.3.1 (kind `0x05`), 4.2 | Range-log control records are range state; the operator's control store is node-local and is never in a state root |
| 42 | spec12 | Storage for the ownership table | adopted | 4.2 | `meta`, one row per change of owner |
| 43 | spec12 | Storage for staged transfer envelopes | adopted | 2.3.1 (kind `0x04`) | In no envelope set, returned by no read |
| 44 | spec12 | Storage for dormant stubs | adopted | 4.2, O-19 | The same record at the same key with a replicated state, as `0.1.3.3.2` section 7.3 defines it. "Packed form on cold storage" was declined; `0.1.3.3.12` revision 4 withdrew the phrase |
| 45 | spec12 | Held data excluded from compaction, cold rewrite and reclamation | adopted | 12.2 (INV-SR3), 7.3, 7.4, 4.1 (X5) | Four points where the engine tests a hold. An order hold is honoured without reporting it |
| — | process | Item 8: update citations of "T2: this process" or the weight cap | no item | — | Checked: this specification cites neither |

### 1.2 From the revision 4 texts and reconciliation records of the other specifications

These arrived during the work. They were not in the round-three records.

| # | Source | Item | Outcome | Section changed | Reason |
|---|---|---|---|---|---|
| 46 | spec02 reconciliation, section 22.3 of `0.1.3.3.2` | Withdraw the per-link refusal record or show why a bounded one is wanted; align the block numbers | aligned | 2.5.6 | As item 11. Rules F1 to F7, the range counter and the numbers of revision 3 are withdrawn for the owner's (1 hour to 30 days; 16 KiB per target object) |
| 47 | same | Records for a conflict, an `absent` marker, a sealed verdict with its charge principal, and the dormant list | adopted | 2.3, 2.5.5, 4.2 | |
| 48 | same | The sealed signature covers target, type, times and state class, not only identifier, revision and kind | aligned | 2.5.5 | The envelope and its signature are no longer restated here |
| 49 | same | A sealed stub is uncounted until its verdict | aligned | 2.3, 2.5.5 | Status `sealed_unverified`, counted apart; removal by a journal operation |
| 50 | same; spec04 reconciliation | INV-J2 says a tombstone replaces a stub at an equal revision | aligned | 2.5.1 (INV-J2), 19 (T-J4) | The link state machine's owner makes it a conflict |
| 51 | same | The order allowance `S` (5 minutes) and the clock tolerance Δ (10 minutes) should be one parameter | aligned | 2.6 (rule O2) | `S` is now Δ of `0.1.3.3.2` section 6.3 |
| 52 | spec04 reconciliation, section 16.1 of `0.1.3.3.4` | Name the removal operation `JournalCompact` and cite 6.3.6 | aligned | 2.5.1, 9.4, 17 | The defect revision 3 reported is fixed by both owners |
| 53 | same | The idempotency rules test the duplicate before the window; rule D1 tests the window first | aligned | 9.4 | Rules I1 to I4 withdrawn as a restatement. `0.1.3.3.4` adopted the two things they added (marks for the life of a key; fold marks) |
| 54 | same; `0.1.3.3.4` sections 3.2 and 3.5.2, OI-21; `0.1.3.3.7` OA-2 | State how a single record is proven under `state_root` without showing other keys; define the state tree | adopted | 4.3 (INV-ST1), O-20, 17 | New, proposed, unreviewed and unmeasured |
| 55 | same | Storage for the compaction lists and for the redaction stubs of 3.4 | adopted | 4.2, 4 (`log`) | |
| 56 | spec06 reconciliation; `0.1.3.3.6` section 9.2 | Remove the blinded-source row of 2.5.5 | aligned | 2.5.5, 18 (O-5) | Withdrawn by the owner of what a host may learn |
| 57 | `0.1.3.3.1` revision 4, section 6 | Reads as of a time use "the commit time the store records for each version (`0.1.3.3.3` section 7.1)" | adopted | 7.1 (version stamp), 10 (`idx_time`) | Revision 3 kept this time in `hattr`; it is now a 16-byte stamp, deleted in the first erasure batch |
| 58 | spec01 reconciliation | With the limit of 2^48 - 1 on a link sequence, is 8 bytes in a key the right width | adopted (answered) | 2.3 | Kept at 8: a fixed width, and the two zero bytes are removed by prefix compression |
| 59 | spec01 and spec06 reconciliation (`0.1.3.3.1` O-14) | Blocks are shared between versions by hash, but a block's key depends on its origin version | aligned | 7.1 | The reference format is `0.1.3.3.1`'s; the engine stores what it carries. The limit of the sharing claim is now stated |
| 60 | spec05 reconciliation | Failure domains are declared in a commitment cited by hash, not as fields | aligned | 11.2 | Revision 3's `fd = (operator, site, provider)` is withdrawn |
| 61 | spec08, spec11, spec13 reconciliation | The audit period: 7 days here, other values elsewhere | aligned | 11.2 | The number is removed. The owners still disagree (section 3.1) |
| 62 | spec12 reconciliation | The labels E1 to E3 overlap with the steps E1 to E8; one series should be renamed | declined | 7.4 | `0.1.3.3.7` and `0.1.3.3.12` cite the node states by these names. A note on names is added and every mention says "state" or "step" |
| 63 | spec05 reconciliation; `0.1.3.3.5` section 4.2 | The stub-key bound is the stored key of 2.3 | adopted (kept) | 2.3, 2.5.4 | The key form is unchanged so that the reference holds; the text now says it is the bound |

## 2. Reduced to references

| What this document restated | Now a reference to |
|---|---|
| The address encoding, byte by byte (2.1) | `0.1.3.3.1` section 2.3. Properties P1 to P3 are kept, because the key layout rests on them |
| The fields of a stub, a tombstone and an owner decision in the tag table (2.3) | `0.1.3.3.2` sections 4.1, 4.2, 4.5, 8, 10, 14. The table names only the fields the storage rules depend on |
| The acceptance checks cited by number (A2, A5, A6, A7) and the tombstone retention rule (2.5.1, 2.6, 9.4) | `0.1.3.3.2` section 6.3; `0.1.3.3.4` section 6.3.6 |
| The sealed stub's envelope, its signature and the host's checks (2.5.5) | `0.1.3.3.2` section 10; `0.1.3.3.6` section 9.2 |
| What a host still learns from a sealed stub (2.5.5) | `0.1.3.3.2` section 10; `0.1.3.3.6` section 9 |
| Budget refusals: the record, the cap, the block period, rules F1 to F7 (2.5.6) | `0.1.3.3.2` section 9. Kept: the keys and storage rules B1 to B5 |
| The version entry, the anchor and delta rule, the rule for removing bodies (7.1, 7.3) | `0.1.3.3.1` sections 3.4.4 and 6 |
| The erasure order and what key destruction is (7.4) | `0.1.3.3.6` section 12.2a; `0.1.3.3.12` sections 7 and 10. Kept: the node states and the batches |
| Idempotency rules I1 to I4 and the two cases of a long absence (9.4) | `0.1.3.3.4` section 3.3, rules D1 to D8. Kept: where each record is stored, and INV-W3 |
| The definition of a failure domain; the audit period (11.2) | `0.1.3.3.4` section 10.3; `0.1.3.3.5` section 4.2 |
| Eight capsule limit rows and the chunk row; the batch-verification fallback (13.1) | `0.1.3.3.1` section 8.5; `0.1.3.3.7` section 16.7 |
| The workload seed rule and the adversarial suite (15) | `0.1.3.3.8` section 8.4 |
| The list of changes needed in other documents (20) | This record |

Not reduced, on purpose: the chunk sizes in section 8 are one sentence that already names `0.1.3.3.1` as their owner; the journal digest (2.5.2) is this document's, and `0.1.3.3.4` now cites it; the cold-tier gate and segment states (11.2) are this document's, and `0.1.3.3.8` cites them.

## 3. Still disagrees

### 3.1 Two owners disagree with each other

| # | Subject | One position | The other | What this document does |
|---|---|---|---|---|
| 1 | **Whether `journal_digest` must prove that one link key is or is not in the journal.** The most important one left | `0.1.3.3.2` sections 4.5 rule 5 and 7.2 item 5 need membership and non-membership proofs for the checker's audit read | `0.1.3.3.4` section 6.3.4 cites 2.5.2 here, a set hash, which proves equality of two sets and nothing about one key. `0.1.3.3.4` declined the request and names this document as the owner | Keeps the set hash, states plainly what it cannot prove, names the replacement (a Merkle search tree at about log2(n) hashes and node writes per stub operation) and makes the choice open item O-21. Until it is decided a host can acknowledge a stub and later deny holding it without signed evidence of the denial |
| 2 | Audit period of a cold fragment | `0.1.3.3.8` and `0.1.3.3.13`: per range, 24 hours active, 6 days Quiescent and for cold fragments | `0.1.3.3.11` section 7.1: 24 hours for every contracted range | States no number (11.2). Revision 3's 7 days is withdrawn |
| 3 | Two statements at one revision | `0.1.3.3.2` section 4.5: a conflict | Overview 3.2: "a deletion beats a write of the same revision" | Follows `0.1.3.3.2` (INV-J2) |
| 4 | What an inbound count covers | `0.1.3.3.2` section 11.1: stubs whose effective state is `active`, citing `0.1.3.3.4` section 6.3.1 | `0.1.3.3.4` revision 4 withdrew that table | Counts per journal status, with dormant and unverified sealed stubs apart |
| 5 | Longest stub-key bound | `0.1.3.3.5` section 4.2: the stored key of 2.3 here, 83 bytes | `0.1.3.3.4` section 2.4: four parts, at most 80 bytes | The form is that of 2.3 |
| 6 | Components of a failure domain | `0.1.3.3.4` K3 and `0.1.3.3.5`: operator, control group, site and provider, in a commitment | `0.1.3.3.11`: operators under common control count as one, and no control group may hold a majority; no owner carries those two | Requires only that commitments can be compared under the range's `fd_rule` |

### 3.2 Another document still disagrees with this one

| # | Document | Its text | This document |
|---|---|---|---|
| 7 | `0.1.3.3.4` DR-0015 item 4 | A cold segment leaves hot storage once fragments are durable on at least *k* + 1 hosts | All *k* + *m* receipts in distinct domains, a committed manifest, a decode check, a recorded release (11.2; INV-K1, INV-K2). With *k* + 1 hosts, one further failure during repair leaves exactly *k* |
| 8 | `0.1.3.3.4` section 3.4 | "Version headers in `hist`" | Version entries, superseded manifests, bodies and stamps (7.1) |
| 9 | `0.1.3.3.4` section 14, row C-45 | A redirect is "a record in the object (`0.1.3.3.3` tag `0x7F`)" | The tag is withdrawn; a redirect is the manifest field `redirect_to` |
| 10 | `0.1.3.3.8` row B-REST-17 | Recency index keyed by the acceptance mark, 20 to 28 bytes | `order`, 12 to 20 bytes |
| 11 | `0.1.3.3.8` row B-REST-21 | A permanent version header of at most 160 bytes, plus 96 of attribution | A permanent 37-byte entry; an erasable 16-byte stamp and superseded manifest |
| 12 | `0.1.3.3.8` rows B-REST-07, B-REST-12 | Type key 3 to 6 bytes; a tombstone "dropped by the retention rule" | 6 to 9 bytes before prefix compression; removed by `JournalCompact` |
| 13 | `0.1.3.3.6` section 10.7 | Lists the domains `hn/ver-attr/v1` and `hn/ver-salt/v1` | Withdrawn. New: `hn/state-root/v1`, `hn/state-reserved/v1`, `hn/state-key/v1`, `hn/state-leaf/v1` |
| 14 | `0.1.3.3.6` (not yet stated) | Has not agreed to the answer to `0.1.3.3.1` O-12 | No delta body for an encrypted segment in format 1 (7.1, O-17) |

### 3.3 Rows in other records that this revision closes

So that nobody re-opens them. Each was true of revision 3.

| Record | Row | Now |
|---|---|---|
| spec01 reconciliation, "Still disagrees" 3 and 4, and 7 in part | Chain headers against version entries; removal of a single body; no quarantine store | 7.1, 7.3, 4.2 |
| spec02 reconciliation, rows 2, 7, 8, 9, 11, 14 | INV-J2; per-link refusal; missing records; sealed details; `S` against Δ; dormant storage | 2.5.1, 2.5.6, 2.3, 2.5.5, 2.6, 4.2 |
| spec04 reconciliation, rows 2, 3, 4 and item 43 | Tombstone against stub; naming the removal operation; order of the idempotency rules; the state tree | 2.5.1, 9.4, 4.3 |
| spec06 reconciliation, row 7 | The blinded-source row | Removed |
| spec07 reconciliation, row 1 (the part about this document) | No public index and no `public_root` | 2.7 |
| spec08 reconciliation, rows 10 and 12 | Version history bytes; dormant stubs | 7.1; 4.2 (a dormant stub costs the bytes of a live one) |
| spec12 reconciliation, items 11 and D4, D20 | Storage for control records, the ownership table, staged envelopes, the dormant list; held data | 2.3.1, 4.2, 12.2 |

## 4. Changes for the overview

Nobody but its author edits `0.1.3.3.0`. These are the sentences that should change for it to agree with this specification. Items 3 and 5 were also asked by other records and are repeated only because this document depends on them.

1. Section 3.2, the adjacency bullet. Now: "Adjacency is stored by degree: a few links are inline in the object record, many links spill into a sorted structure per link type and direction, with a count at the head so "how many" never needs a scan." Proposed: "Adjacency is stored by degree. A few outbound links are inline in the object record, and more spill into one sorted key per link, per link type. Inbound stubs are always one key per link. Every list has an exact count at its head, kept per range when a hub's stubs are detached, so "how many" never needs a scan of links."
2. Section 4, register row DR-0014. Now: "Degree-adaptive adjacency: inline, then spill per type and direction, with stored counts". Proposed: "Degree-adaptive adjacency: outbound links inline, then one key per link per type; inbound stubs always one key per link; packed blocks deferred; stored counts".
3. Section 3.2, the stub-journal bullet. Now: "for one link the highest revision wins, and a deletion beats a write of the same revision." Proposed: "for one link the highest revision wins, and two different statements at one revision are a conflict that hides the link until a higher revision." (Asked by the spec02 record; INV-J2 here now follows it.)
4. Section 3.2, the same bullet. Now: "because every checkpoint carries a digest of the journal's state." Proposed addition: "The digest shows that two hosts hold the same journal. It does not prove that one stub is or is not in it; whether it must is undecided (`0.1.3.3.3` O-21)."
5. Section 3.1, the picture. Now: "Version log<br/>hash-linked history". Proposed: "History<br/>version entries under one root". (Asked by the spec01 record; the store now holds entries and a frontier, not a linked log.)
6. Section 3.3. Now: "Cold data is erasure-coded, which stores about 1.4 to 2.1 copies instead of 3 for the same durability." Proposed: drop "for the same durability", and add: "The last full copy is released only when every fragment's host, each in a different declared failure domain, has signed for its fragment." (The first half was asked by the spec08 record; no durability figure exists, O-9.)
7. Section 4, register row DR-0015. Now: "Cold tier on object storage with erasure coding". Proposed: "Cold tier on object storage with erasure coding; a hot copy is released only on signed receipts for every fragment, in distinct failure domains".
8. The document table, row `0.1.3.3.3`. Now: "Key layout, backends, versions, cold tier". Proposed: "Key layout, backends, version storage, the journal digest, the state tree, cold tier".

## 5. Size

| | Bytes | Lines |
|---|---|---|
| Before (revision 3, 2026-11-22 00:58) | 156,146 | 1,349 |
| After (revision 4) | 206,444 | 1,575 |

The change is +50,298 bytes, or +32%. A line comparison of the two files gives 67,689 bytes of lines removed or rewritten and 117,801 bytes of lines new or rewritten; how much of the first figure is restatement removed, as distinct from text rewritten in place, was not measured. Reduced to references: the capsule limit rows, the sealed-stub envelope, budget refusals, the attribution record and its commitment, the idempotency rules, the address encoding, the failure-domain definition, the old section 20. Added: section 2.7 (public index), 2.3.1 (kinds under `0x40`), 4.2 (state stored for other specifications), 4.3 (state tree), 8.2 (tree nodes), 13.3 (timer duties), the hold rule of 12.2, the revision note, eight tests, five open items and the tables of section 20.

## 6. What was not done

- No other file was edited. The stale statements about this document in other specifications (section 3.3) are theirs to correct.
- The state tree (4.3), the answer to O-12 (7.1) and the hold tests (12.2) were written without review. Each is marked in the text.
- No byte format was fixed that was open before: tree nodes (O-18), the state tree's nodes (O-20) and the counter record are still open.
- The larger specifications were read by section and by search, not end to end. A restatement or a disagreement outside the sections listed at the top may remain.
