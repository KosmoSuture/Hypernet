---
ha: "0.1.3.4.5.4"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "complete"
visibility: "public"
---

# Reconciliation 2: 0.1.3.3.4 Replication, Consistency and Migration

This record covers the reconciliation of `0.1.3.3.4` with the other thirteen specifications after the round-three revisions, by the method of `0.1.3.2 - Process/prompts/reconciliation-brief.md`. One file was edited: the specification, now revision 4. No code exists and none was written. No model was run and nothing was measured, so every rule added here is an argument and not a result.

Totals: 70 items were addressed to this specification by twelve resolution records (several records put many items in one table row; they are counted separately here). 28 were adopted, 38 were aligned to the owner of the mechanism, and 4 were declined (two of those in part, with the rest of the request met by composition).

**Two things a reader should know first.**

1. **A defect in this document was confirmed and fixed.** The storage record reported that a tombstone removed on each replica's own timer makes honest replicas' journal digests diverge. That was true of revision 3. Removal is now a committed log entry, `JournalCompact`, that a majority checks and every replica applies at the same log position (section 6.3.6, INV-RX13, INV-RX14). The fix is new design and is unmodelled (OI-18).
2. **The other documents changed while this one was being edited.** Nine reconciliation records and the revision 4 texts of `0.1.3.3.2`, `0.1.3.3.5` and `0.1.3.3.6` appeared during the work. Two of them had aligned to this document's revision 3 on points where this document was aligning to them (the receipt, and the read outcome after the anchor grace). Those were caught and are stated below. `0.1.3.3.3` had not been reconciled when this record was written, and anything it changes afterwards is not reflected here.

## 1. Items addressed to this specification

Outcome is one of: **adopted** (a mechanism this document owns, changed on the merits), **aligned** (a mechanism another document owns; this text now agrees with it or refers to it), **declined**.

| # | Source record | Item | Outcome | Section changed | Reason |
|---|---|---|---|---|---|
| 1 | spec01 | Split and merge: partition and union of outstanding `Allocate` grants by key interval | aligned | 2.3.2, 2.3.3 | Allocation is `0.1.3.3.1` section 2.4 rule 5. Revision 3 partitioned by the parent address of the grant |
| 2 | spec01 | `Allocate` is appended by the tail range of the parent; link-sequence blocks stated | aligned | 5.5 | Same owner, rules 4 and 5 |
| 3 | spec01 | A divergent capsule does not trigger `Restricted`; fold a quarantined branch by 5.4 | aligned | 5.6 | `0.1.3.3.1` section 8.3.2 owns import |
| 4 | spec01 | Commit attestation format; signers' duty to sign the attached-state attestation; consider a digest that proves one object's subset | adopted in part | 3.1, 3.2.3 | The attestation is defined by field, with an entry-hash form that makes it compact; byte widths wait for the format freeze (OI-1). The duty is stated. The digest change is declined: see item 12 |
| 5 | spec01 | After a restore from a capsule, attached state is `incomplete` until the checker has run | aligned | 11 | `0.1.3.3.1` section 8.3.1 |
| 6 | spec01 | Add INV-A3 and capsule export and import to the models | adopted | 13.1 | Extension table |
| 7 | spec02 | 6.3.3: clock, block and object-record checks; compare statement hashes | aligned | 6.3.3 | The checks are the stub rule of `0.1.3.3.2` section 6.3. A1 to A7 are withdrawn; J1 to J5 keep the replication side |
| 8 | spec02 | 6.3.4: adopt the merge rule of its 4.5 in place of "a tombstone beats a stub at an equal revision" | aligned | 6.3.4 | The link state machine is that document's. The three merge orders are withdrawn |
| 9 | spec02 | `Accepted` returns the majority's receipts | adopted | 6.3.4 | Already so in revision 3. The receipt now binds the statement hash and a result that includes `conflict`, which that document's revision 4 asked for when it handed the receipt to this one |
| 10 | spec02 | Retention H + Δ by checkpoint time | aligned | 6.3.6, INV-RX9 | Its section 6.3 and INV-L17. The permanent revision floor is withdrawn; this is the fallback OI-5 named |
| 11 | spec02 | No per-link `BudgetRefuse` stored as journal state | aligned | 6.3.2 | `0.1.3.3.3` section 2.5.6 |
| 12 | spec02 | `journal_digest` as a commitment with membership and non-membership proofs | declined | 6.3.4 | The digest's construction is `0.1.3.3.3` section 2.5.2, a set hash. Its fallback (a Merkle search tree) is its own open item O-1. Recorded in section 3 below |
| 13 | spec02 | 6.3.7: remove deletion on two host-signed answers; non-membership evidence and the `absent` marker | aligned | 6.3.7, INV-RX12 | The checker is that document's section 7. Orphan marks are withdrawn |
| 14 | spec02 | `LinkDecision` commit enforces the target-side cap | aligned | 3.1.1, 6.3.3 J4 | INV-L23 there; listed as a commit check |
| 15 | spec02 | 2.4 and 8: the table-change protocol | adopted | 2.4 (T1 to T4), INV-G6 | The detached index is the table. Four rules that 2.4 lacked are added |
| 16 | spec02 | 6.4: supply the details missing from atomic visibility | declined | 6.4 | The option is withdrawn from the first version; 6.4 lists what a future specification must supply |
| 17 | spec02 | Add all of this to the models | adopted | 13.1 | M3, M4, M7 |
| 18 | spec03 | Link key of a sealed stub is `(target, list, sealed id)` | aligned | 6.3.1 | `0.1.3.3.3` section 2.5.5 |
| 19 | spec03 | Dropping an expired tombstone is an operation every replica applies, not a local timer (defect) | adopted | 6.3.5, 6.3.6 | See the note at the top. A commit-log entry, because the log is the one order every replica shares |
| 20 | spec03 | Refuse an `order` in the future | aligned | 6.3.3 J5 | Rule O2 of its section 2.6 |
| 21 | spec03 | Refuse a blocked subject at the rate check; `SourceBlocked` | aligned | 6.3.2, 6.3.3 | Its section 2.5.6; the link model's rule already checks it second |
| 22 | spec03 | `journal_digest` is the 2.5.2 value; the reconciliation fingerprint is not an XOR | aligned | 3.2, 6.3.4, 6.5 | Revision 3's own element list and its claim that compaction leaves the digest unchanged are withdrawn |
| 23 | spec03 | Keep the per-author mark for the life of the key | adopted | 3.3 D6 | 40 bytes per key removes a replay case and makes the outcome lookup permanent |
| 24 | spec03 | Fold marks by device-log index and hash | adopted | 3.3 D8, INV-P2 | Same |
| 25 | spec03 | 8.2: chunks and move holds in the range state; release by walk (rule X5) | aligned | 8.2 steps 4 and 8 | Its sections 4.1 and 8.1 |
| 26 | spec03 | The checkpoint commits to the cold-manifest hash; `ColdManifest` entry; receipts; segment health | adopted | 3.1.1, 3.2 | A reserved record under the new `state_root`; the entry is listed and defined there |
| 27 | spec03 | What the range log keeps about an erased object after truncation | adopted | 3.4 | A redaction stub: index and entry hash; author, key, times, operations and signature destroyed |
| 28 | spec03 | The storage level is named `Synced` | aligned | 5.1, 6.1, 6.3.3 | |
| 29 | spec05 | Closing entries carry the successor's core hash; `EpochClose`; activation needs the succession certificate | adopted | 2.1.1, 2.3, 4.1, 4.1.1, 8.2, INV-G12, INV-M6, DR-0010, DR-0045 | It prevents a signer from starting two host sets; INV-G2 only detected it. The rule itself stays in `0.1.3.3.5` section 4.3.1 |
| 30 | spec05 | The anchor is one entry per zone with a leaf per range; *anchored* is defined by the history anchor; two intervals; the age of the F5 floor | aligned | 3.5.1, 3.5.3, 3.5.4, 3.5.8, DR-0039 | Anchoring is that document's. The per-range text is replaced by a summary and references |
| 31 | spec05 | Remove "a range whose signer is unreachable goes unanchored" and what follows | aligned | 3.5.1, 3.5.8, 9.1 | |
| 32 | spec05 | Split: the parent's leaf becomes terminal and both children are added in one zone update | aligned | 2.3.1 step 7, 2.3.5 | |
| 33 | spec05 | Decide whether a standby steward may take over while the range is unanchored | adopted (yes) | 3.5.1 condition U1 | Reasons and cost are in the text. Once per unanchored period, and only under a standby delegation committed below the anchored index (OI-19) |
| 34 | spec05 | The detached index entry uses the owner's boundary form | aligned | 2.4 | The owner is now `0.1.3.3.3` section 2.3, to which `0.1.3.3.5` revision 4 also refers |
| 35 | spec06 | The unanchored rule: "that adds or widens" and the two lists | aligned | 3.5.1 | DR-0035 item 5 is adopted by reference |
| 36 | spec06 | The policy epoch as a log counter and the commit epoch per version | adopted | 3.1.1, 3.2 | Assigned by the log, under `state_root`; the meaning is its section 6.4 |
| 37 | spec06 | Commit checks: enrolment signer, envelope types, repeated key and nonce, legal pairs | aligned | 3.1.1, INV-RL6 | A table of commit checks defined elsewhere |
| 38 | spec06 | `DeviceRevoke` carries `reason` and `suspect_from` | aligned | 5.7 | |
| 39 | spec06 | "Accepted under INV-33" in place of witness receipts | aligned | 3.1.1, 5.2.1 rule G2 | |
| 40 | spec06 | Erasure waits for a fork to be resolved | aligned | 5.6 | Revision 3 let key destruction proceed at once |
| 41 | spec06 | Add the key-event rules and the recovery dispute path to the models | declined in part | 13.1 | They are that document's protocols and its model. M5 is to be composed with it; the properties stay there |
| 42 | spec07 | The per-object `CurrentPointer` is replaced by the head tree and the range freshness file | aligned | 3.5.7, 6.1, DR-0039 item 7 | |
| 43 | spec07 | Confirm that one reserved record can be proven under the state root without showing other keys | adopted, with a dependency | 3.2, 3.5.2 | The checkpoint had no state root; it has one now. The property is stated as a requirement on the tree, which `0.1.3.3.3` defines and has not confirmed (OI-21) |
| 44 | spec07 | The public index in split, merge and move | adopted | 2.3.2, 2.3.3, 8.2 | |
| 45 | spec07 | Rule D2 stores and compares the operations hash | adopted | 3.3 | `IdempotencyMismatch` |
| 46 | spec07 | Define the `COMMIT_STATUS` read | adopted | 3.3 | Three answers, read from range state |
| 47 | spec07 | Lineage records kept at least as long as the replay window; split and merge as stream control events | adopted | 2.3.6 | |
| 48 | spec08 | Request-driven election as protocol; quiescence in M1; the node-level liveness message | adopted | 4.3, 13.1, DR-0011 item 10 | New design, unmodelled (OI-17) |
| 49 | spec08 | Freshness period as a policy value with a 5-second floor and a ceiling; single flight; batched rounds and signatures; bounded queue | adopted | 3.2, 3.2.2 | The ceiling, 5 minutes, is new here |
| 50 | spec08 | Forwarding rules FW1 to FW4 | adopted | 6.3.3 | |
| 51 | spec08 | The reader relay rule | aligned | 7 | `0.1.3.3.8` section 3.6. It replaces "checkpoints do not travel down the tree" and the 3-second delivery figure |
| 52 | spec09 | Section 12 refers to DR-0029 items 2 to 8 | aligned | 12 | |
| 53 | spec09 | 13.1 lists the extensions other documents asked for | adopted | 13.1 | |
| 54 | spec10 | A voter signs a checkpoint only if it verified the serving and detached indexes it names | adopted | 3.2.1 V8 | |
| 55 | spec10 | Forward a fork proof to readers and caches | adopted | 5.6, 5.6.1 | |
| 56 | spec10 | `max_lag_ms` 15,000; the attach protocol | aligned | 3.5.1, 7 | |
| 57 | spec10 | The standby re-homing delegation is the standby grant | aligned | 9 item 3 | |
| 58 | spec10 | The per-zone anchor in 3.5.1, 3.5.8, 9.1 | aligned | as item 30 | |
| 59 | spec11 | The audit attestation protocol; add it to the models | adopted | 10.1, 10.3 K1, 13.1 M11, DR-0015 item 7 | The protocol lives with the audit; payment and standing stay in `0.1.3.3.11` |
| 60 | spec11 | The checkpoint commits to a stored size | adopted | 3.2 | A reserved record under `state_root` |
| 61 | spec11 | Release at the notice deadline; control groups and `no_majority_group` in K3 | aligned | 9 item 6, 10.3 K3 | |
| 62 | spec12 | `TransferCommit` as a log entry with its commit checks | aligned | 3.1.1, 2.1 INV-G5, 4.1.1 | `0.1.3.3.12` section 2.1 and OL-40 |
| 63 | spec12 | Erasure steps E5 and E6 rejected behind a covering hold; the freshness check on hold state | aligned | 3.1.1 | OL-48, DR-0056 item 5 there |
| 64 | spec12 | Holds and control records in the range state a move carries | aligned | 2.3.2, 3.2, 3.4, 8.2 | OL-47 there |
| 65 | spec12 | Lease takeover evidence at a transfer | aligned | 5.2.1 rule G2 | OL-40 there |
| 66 | spec12 | The transfer and succession machines among the models | declined in part | 13.1 | Owned by `0.1.3.3.12`; composed with M2 and M5 |
| 67 | spec13 | Activation entry; refusal to serve unknown activations | aligned | 4.1.1, 3.1.1 | `0.1.3.3.13` OP-20 |
| 68 | spec13 | Disputed mark; validating replay; accounting after a restore | aligned | 11 | OP-47 there |
| 69 | spec13 | Whether a batched checkpoint signature is admitted | adopted (yes) | 3.2.2 R4 | Same as item 49 |
| 70 | spec13 | The audit period as a per-range value | adopted | 10.1 D3 | See section 3 row 6 |

**Changes made that no record asked for**, each a consequence of an adopted item:

- Three cases cannot have a closing entry in a commit log, so INV-G12 names what stands in its place: a detach (a seal quorum over the signed intent, 2.4), a restore after the voters are lost (section 11), and the epoch that resolves a cluster fork (5.6.1). The last two are an authority-signed descriptor that hosts act on only once the zone's leaf commits to it.
- The `SplitBundle` carries the children's journal digests beside the descriptors, because `0.1.3.3.5` section 4.2 leaves `journal_digest` out of a split child's first descriptor.
- The hash of a log entry is given a three-part form (3.1) so that a commit attestation is small.
- Sections 16 and 16.1 were replaced by one short list of what is still needed elsewhere.

## 2. Reduced to references

| What was here in revision 3 | Now a reference to |
|---|---|
| The journal record: convergent fields, `sender_proof`, orphan mark, the effective-state table E1 to E6 (6.3.1) | `0.1.3.3.2` sections 4.5 and 6.6; `0.1.3.3.3` sections 2.3 and 2.5.1. Kept: properties P1 to P3 |
| Acceptance checks A1 to A7 (6.3.3) | `0.1.3.3.2` section 6.3. Kept: J1 to J5 and FW1 to FW4 |
| The three merge orders (6.3.4) | `0.1.3.3.2` section 4.5. Kept: the requirement of order-independence (INV-RX3) |
| The digest's element list (6.3.4) | `0.1.3.3.3` section 2.5.2 |
| Tombstone, floor and orphan retention (6.3.6) | `0.1.3.3.2` section 6.3 and INV-L17. Kept: `JournalCompact` |
| Absence and presence reports, conditions C1 to C3, the repair table (6.3.7) | `0.1.3.3.2` section 7 |
| The per-range anchor map: who updates an entry, the blinding secret, anchor intervals (3.5.1) | `0.1.3.3.5` sections 4.7.1 and 4.7.2. Kept: `AnchorCommit`, the unanchored rule, the repair replacement |
| `CurrentPointer` (3.5.7) | `0.1.3.3.7` section 9.3 |
| The challenge with a nonce (10.1) | Replaced by the attestation protocol, which is now defined here once |
| The descriptor's detached list and boundary form (2.1, 2.4) | `0.1.3.3.5` section 4.2 (`detached_ref`); `0.1.3.3.3` section 2.3 (bounds) |
| The standby delegation (9 item 3) | `0.1.3.3.10` sections 4.2 and 13.1; `0.1.3.3.5` section 4.6 rule 3 |
| Migration acceptance (12) | DR-0029 in `0.1.3.3.9` section 9 |
| The two tables of changes needed elsewhere (16, 16.1) | This record, and one short table in 16.1 |

## 3. Still disagrees

| # | Point | This document | The other document |
|---|---|---|---|
| 1 | **Proofs that one link key is or is not in the journal.** The most important one left | 6.3.4: `journal_digest` is a set hash. It proves two parties hold the same set and nothing about one key. An audit read can show presence and cannot show signed absence | `0.1.3.3.2` sections 4.5 rule 5 and 7.2 item 5, and `0.1.3.3.1` section 8.1.1, need membership and non-membership proofs. `0.1.3.3.3` section 2.5.2, which owns the construction, chose the set hash and names a Merkle search tree as its fallback (O-1). The owner has to decide; until it does a host can acknowledge a stub and deny holding it without signed evidence of the denial |
| 2 | Tombstone against stub at one revision | Follows `0.1.3.3.2` section 4.5: a `conflict` | `0.1.3.3.3` INV-J2 and section 2.5.5: the tombstone replaces the stub. The two owners disagree with each other |
| 3 | How a tombstone is removed | 6.3.6: a commit-log entry `JournalCompact`, checked by a majority, applied at one log position | `0.1.3.3.2` section 6.3 says "one journal operation that every replica applies at that checkpoint" and names none. `0.1.3.3.3` section 2.5.1 says this document "must define that operation". Compatible; both should cite it |
| 4 | Order of the idempotency rules | 3.3: the window (D1) is tested before the duplicate (D2), so an expired request is `Expired` even if it is still in the table | `0.1.3.3.3` section 9.4: the duplicate (I1) first. The results differ only in the clock-tolerance interval after the window. `0.1.3.3.7` section 16.9 agrees with this document |
| 5 | Reader checkpoints and lag | 7: follows the relay interval of `0.1.3.3.8` (15 seconds by default), leaving 15 seconds for the tree | `0.1.3.3.10` section 6.2 followed revision 3 of this document (3 seconds). `0.1.3.3.8` B-DIST-03 budgets 100 ms per level where this document tolerates 2 seconds; the second is a ceiling, not a budget |
| 6 | Audit period | 10.1: per range, 24 hours active, 6 days Quiescent and for cold fragments | `0.1.3.3.11` section 7.1: 24 hours for every contracted range. `0.1.3.3.3` section 11.2: 7 days for fragments. The owners of payment and of the budget disagree with each other |
| 7 | `journal_digest` in the descriptor | Absent also in an epoch that begins with `EpochClose` or `Config` | `0.1.3.3.5` section 4.2: absent only in a first epoch and after a split |
| 8 | Restore and cluster-fork epochs | 5.6.1, 11: an authority-signed descriptor with no closing entry, effective on its anchor | `0.1.3.3.5` section 4.3.1 has no such case |
| 9 | The unanchored rule's wording | "placement changes other than a repair replacement" | `0.1.3.3.6` DR-0035 item 5 lacks those words |
| 10 | New domain tags | `hn/log-entry/v1`, `hn/checkpoint-batch/v1`, `hn/audit-picks/v1`; one receipt name, `hn/journal-receipt/v1` | `0.1.3.3.6` section 10.7 does not have the first three and registers two receipt names |
| 11 | `detached_epoch` on the wire | 2.4 rule T2 | `0.1.3.3.7` sections 4.4 and 16 still say `parent_epoch` |

Closed during the work, so nobody reopens them from the revision 3 text: the receipt (`0.1.3.3.2` revision 4 handed it to this document; it is `JournalReceipt` with the statement hash and a result); reads after the anchor grace (`0.1.3.3.5` revision 4 now says unverifiable, as here); the lease-assignment event and the cluster fork-resolution key (`0.1.3.3.6` revision 4 has both); the checker's peer key and method (gap G13).

## 4. Changes for the overview

`0.1.3.3.0` is edited only by its author. Each row gives the sentence as it stands and what it should say.

| Section | Sentence now | Change |
|---|---|---|
| 3.2 | "On the target side, the checker verifies stubs against their primaries and drops those whose primary is gone." | "On the target side, the checker verifies stubs against their primaries. A host's report that a primary is gone only marks the stub unverified; the stub is replaced by a removal marker only on proof against the source owner's signed state." |
| 3.2 | "an entry is acknowledged only when a majority of that set holds it durably" | Add: "and the source has verified their signed receipts". ("every host that holds the range in full" is `0.1.3.3.5`'s item.) |
| 3.2 | "for one link the highest revision wins, and a deletion beats a write of the same revision." | "for one link the highest revision wins; two different statements at one revision are a conflict, which reads as a deletion until a higher revision settles it." |
| 3.2 | "A deletion carries a higher revision than the write it removes and always beats a late duplicate." | Add: "A tombstone is kept for a bounded time and removed by a log entry that every replica applies; a duplicate later than that has expired and is refused." |
| 3.3 | "If the ordering device is lost, another of the owner's devices takes the lease from the last replicated position; nothing reported as durable is lost." | "If the ordering device is lost, another of the owner's devices takes the lease from a position granted by a majority of the backups. A replicated write below the takeover-safe threshold keeps its content and may lose its place in the order." |
| 3.3 | "The head of every range log is periodically anchored in a witnessed log." | "The hosts of every range periodically anchor its head in a witnessed log; this needs no signer." |
| 3.3 | "operations that cannot be merged afterwards, which are grants, revocations, consent, deletions and ownership changes, are refused" | Remove "revocations" (the next sentence says a revocation is honored at once). Deletions and erasures are recorded and carried out at resolution. |
| 3.3 | "A checkpoint is valid for a short, fixed period" | "A checkpoint is valid for a short period set by the range's policy, between 5 seconds and 5 minutes" |
| 3.3 | "it accepts a checkpoint only if the placement it names matches the latest witnessed anchor for that range ... one current entry per range ... Only the range's current placement signer can update its entry." | As `0.1.3.3.5` asks: one entry per zone with a leaf per range, written by the zone's anchor writer. Add: "A new epoch is valid only as the successor its predecessor's voters committed." |
| 3.3 | "with optional atomic visibility between ranges in the same trust domain" | Remove. Register, DR-0007: remove "atomic visibility is opt-in". |
| 3.7 | "a reader can accept data from any replica, including one it has never heard of, and still know the data is genuine and current." | Add: "when that replica holds an unexpired checkpoint it has applied through; otherwise it says it is behind." |
| 5.3 step 4 | "Only then does the range authority sign the placement record for epoch N+1 naming the new host set." | "Only then does the placement signer sign the record for epoch N+1, which must be the successor the barrier names; a new host acts on it only with the old voters' certificate." |
| 5.3 step 7 | "Resuming on a timeout alone is off by default, and an owner who turns it on accepts that the result may be a fork." | Remove. Add: "If a majority of the new hosts is lost, the placement signer may cancel the move." |
| Register, DR-0015 or DR-0050 | "paid against durability audit" | Add: "by quorum attestation on a challenge derived from a witnessed beacon; a missing attestation is not by itself a fault." |

## 5. Numbers checked against their owners

| Number | Here | Owner | Result |
|---|---|---|---|
| Descriptor size | 640 and at most 2,836 bytes | `0.1.3.3.5` section 4.2 | Agrees (changed twice during the work: 3,716, then 2,300, then 2,836) |
| Anchor bound, history-anchor interval, unanchored limits, `MAX_STALE` | 5 minutes, 60 seconds, 1 hour and 24 hours, 24 hours | `0.1.3.3.5` section 1.1 | Agree |
| Freshness period | 30 seconds and 5 minutes; floor 5 seconds; ceiling 5 minutes | This document; floor `0.1.3.3.8` | Agree. The ceiling is new here |
| `silence_timeout` | 300 seconds | `0.1.3.3.10` | Agrees |
| `max_lag_ms`, fan-out, depth | 15,000; 8; 6 | `0.1.3.3.10`, `0.1.3.3.8` | Agree. Hop lag and checkpoint delivery: section 3 row 5 |
| Dedup window, clock tolerance | 10 minutes, 5 seconds | This document | `0.1.3.3.3` and `0.1.3.3.7` agree |
| H, Δ | 30 days, 10 minutes | `0.1.3.3.2` | Referenced, not restated as this document's |
| Audit period and response windows | Section 3 row 6; 10 minutes, 6 hours, 60 seconds | `0.1.3.3.11`, `0.1.3.3.8` | The period is in dispute between owners; the windows agree |
| Forwarding caps, batch limits | By reference | `0.1.3.3.8` | Agree |
| Replay window, redirect retention | 72 hours, 48 hours | `0.1.3.3.7`, `0.1.3.3.5` | Agree |

## 6. Size

| | Bytes |
|---|---|
| Before (revision 3) | 224,573 |
| After (revision 4) | 277,134 |

The specification grew by 52,561 bytes, 23 percent. The references removed about 20 kB of restated record, check, merge, anchor and checker text. The 28 adopted items added more than that: succession, quiescence, the audit protocol, `JournalCompact`, the state root and its reserved records, the checkpoint rules under load, the attestations, the outcome lookup and the commit-check table are all mechanisms this document owns and did not have. Revision notes for revisions 2 and 3 were kept.
