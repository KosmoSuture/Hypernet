---
ha: "0.1.3.4.5.8"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "complete"
visibility: "public"
---

# Reconciliation 2: 0.1.3.3.8 Efficiency and Energy

This record covers one specification, `0.1.3.3 - Design/0.1.3.3.8 Efficiency and Energy.md`, taken from revision 3 to revision 4 under the brief `0.1.3.2 - Process/prompts/reconciliation-brief.md` (`0.1.3.2.2`). Only that file and this record were written. The "Changes needed elsewhere" section of every record in `round3-resolutions/` was read (the process record and specifications 01 to 07 and 09 to 13; the record for 08 is this document's own). Owner texts were read as they stood on 2026-11-22; other specifications were being reconciled at the same time, so a difference listed below may already be closed in the owner's next revision.

`0.1.3.3.8` owns the byte, round-trip, CPU and energy budgets and how they are measured. It owns no record format and no protocol. The rule applied throughout: the owner's section is the authority for what a record contains and what a protocol does; this document is the authority for the budget figure and for whether work may be deferred.

Nothing was measured. Every number in the specification is still a proposal.

## 1. Items addressed to 0.1.3.3.8

"Adopted" means the item concerns a budget, which this document owns, and the text was changed. "Aligned to owner" means the item concerns a mechanism another document owns and this document was made to agree with that document's current text. Thirty-eight items: 27 adopted (one of them in part), 1 declined, 10 aligned to owner.

| # | Source record | Item | Result | Section changed | Reason |
|---|---|---|---|---|---|
| 1 | spec01 | Minimal object is about 320 bytes at rest from version 2, not about 205 | Adopted | 3.1: B-REST-01, B-REST-02 | The budget was ≤ 256 bytes, set from the old estimate. It is now ≤ 352 from version 2 and ≤ 240 at version 1, the targets of `0.1.3.3.1` section 4, with estimates of about 320 and about 210. The ≤ 200-byte overhead "after compression" is withdrawn: 146 of the 240 manifest bytes are hashes. Fixed overhead is ≤ 256 bytes uncompressed |
| 2 | spec02 | Stub 100 to 125 bytes; recency index 20 to 28; certificate bytes per acknowledgement; many-peer checker workload | Aligned to owner, no change | — | Applied in revision 3. Re-checked against `0.1.3.3.2` sections 4.2, 7.4 and 11.2: the figures agree |
| 3 | spec02, O9 | Durable bytes per cross-range link, everything counted | Aligned to owner | 3.1: B-REST-18 | The row existed. It now says that it excludes the floor a deleted link leaves |
| 4 | spec03 | Budget for type keys in place of 4-byte identifiers | Adopted | 3.9: B-REST-32 | No separate figure: the bytes are inside the link and stub rows. The row records that the two owners count the field differently (section 3 below) |
| 5 | spec03 | Budget for `hattr` | Adopted | 3.9: B-REST-31; B-REST-21 | ≤ 96 bytes per version, proposed; hot for the life of the object |
| 6 | spec03 | Budget for the 2 KiB digest state and its CPU | Adopted | 3.9: B-REST-33, B-CPU-15; B-CPU-08 | ≤ 2,080 bytes per range per journal replica; ≤ 20 µs per changed record, proposed and unmeasured |
| 7 | spec03 | Budget for `chunkpin` | Adopted | 3.9: B-REST-34 | ≤ 64 bytes per pinned chunk per open hold, transient |
| 8 | spec03 | The scrub-on-external-power rule in the W6 energy budget | Adopted | 3.9: B-SYS-12; 7.1; 7.3 rule SG3 | Zero scrubber reads and wake-ups on battery. SG3 said safety-class tasks run at once when the signal is invalid; it now says the battery prohibition still holds |
| 9 | spec03 | Remove the packed-block proof budget (G12) | Adopted | 3.1: B-REST-11; 12; 13: OE6 | The row budgeted a structure that is not in storage format 1. It is withdrawn and its identifier retired |
| 10 | spec04 | Budget for receipts per stub | Aligned to owner, no change | — | B-REST-15, B-WIRE-06 and B-CPU-09 already budget them and agree with `0.1.3.3.4` section 6.3.4 |
| 11 | spec04 | Budget for the write-confirmation checkpoint | Adopted | 3.9: B-RT-18; 3.2: B-RT-08; 13: OE21 | One more signing round per batch of confirming writes, so a confirmed cluster-mode write is two rounds in the replica set. The path bytes are derived, because the path's form is not fixed |
| 12 | spec04 | Budget for anchor re-checks once per anchor bound | Aligned to owner | 3.9: B-WIRE-14; 3.3: B-WIRE-04 | One stapled proof of ≤ 2 KiB per range per 5 minutes, no round trip |
| 13 | spec04 | Budget for floor storage | Adopted | 3.1: B-REST-12; 13: OE19 | Revision 3 said tombstones were dropped. They are compacted to a floor of 50 to 100 bytes kept for the life of the target |
| 14 | spec05 | Anchor-map entry 168 bytes per zone, not 136 per range; update 264 bytes per zone per epoch change, not 232 per range per interval; history anchor one hash per active range per minute at the host | Aligned to owner | 3.1: B-REST-26 to B-REST-28; 3.7: B-BG-09; 5.1: INV-E4 anchor row | `0.1.3.3.5` owns anchoring. The record layouts are now referenced and not restated |
| 15 | spec06 | About 1.2 kB per envelope per recipient | Adopted | 3.9: B-REST-35 | ≤ 1,280 bytes for a public-key recipient, ≤ 160 for a group recipient |
| 16 | spec06 | The envelope-set record | Adopted | 3.9: B-REST-36 | About 110 bytes plus 65 per envelope, derived from the field list |
| 17 | spec06 | 12 bytes of nonce per segment | Adopted | 3.1: B-REST-03 | ≤ 28 bytes under HN-1, ≤ 40 under HN-1c, plus a 16-byte `key_id` where a segment names its own. The old row said ≤ 48 with a key reference of up to 8 |
| 18 | spec06 | Key event sizes of 3.5 to 5.5 kB | Adopted | 3.9: B-REST-37 | Registered as the owner's estimate; no tighter budget is proposed |
| 19 | spec06 | The bounded counter records | Declined | 3.9: note in B-REST-37 | `0.1.3.3.6` asks `0.1.3.3.3` and `0.1.3.3.7` for these records and no document gives their size or count. A budget row for a record with no format would be an invented number |
| 20 | spec07 | Budget for a static read (2 + *d* round trips cold) | Adopted | 3.9: B-RT-19 | Quoted from `0.1.3.3.7` section 16.4 |
| 21 | spec07 | Budget for the freshness file | Adopted | 3.9: B-WIRE-15 | ≤ 1.5 KiB classical, at most one upload per freshness period, none when unread |
| 22 | spec07 | The hidden-or-absent grid (B-CPU-13) | Adopted | 3.4: B-CPU-13 | The row now states the grid rule of its section 16.6 and points to OA-3 |
| 23 | spec07 | Early data | Adopted | 3.3: B-WIRE-12 | No new row: the record of used tickets is bounded with the resumption cache, as its rule Z4 already says |
| 24 | spec07 | Calibration of cost units (OA-5) | Adopted | 3.9: B-CPU-14 | No value; the ledger publishes measured CPU and joules per unit, and a row off by more than a factor of 2 is re-weighted |
| 25 | spec07 (its section 5) | Replies to this document's own requests: the two personal-mode write statuses, "moved" followed once, the resumption-cache bound, the relay keep-alive, OE18 | Aligned to owner | 3.2: B-RT-10, B-RT-15; 3.5; 13: OE18 | B-RT-15 said a second "moved" makes the client resolve again; `0.1.3.3.7` section 14.5 returns `WRONG_EPOCH` to the caller. OE18 is answered there and now waits only for `0.1.3.3.6` |
| 26 | spec09 | Adopt the busy-poll policy of DR-0026 item 5 and give the energy ceiling a figure | Adopted | 2: E3; 5.1: INV-E2; 5.4; 3.9: B-SYS-13 | The policy is referenced, not restated. The ceiling is 1.25 times the parked figure, proposed by this document |
| 27 | spec10 | Budget for health comparisons | Adopted | 3.9: B-BG-12 | 4 comparisons, 16 block reads, per second per range with a serving set |
| 28 | spec10 | Budget for re-signing a serving index | Adopted | 3.9: B-BG-13; 5.1: INV-E4, new class | INV-E4 is a closed table and had no class for serving-set maintenance. One is added, with nothing permitted for a Quiescent range |
| 29 | spec10 | Budget for reservation proofs | Adopted in part | 3.9: B-BG-13 | Counted (once per serving entry added). No byte value: `0.1.3.3.10` gives no size |
| 30 | spec11 | Budget row for the meter record and attestations (OM6) | Adopted | 3.9: B-REST-38 | The acceptance test of OM6 is the budget. No byte value: the owner gives none |
| 31 | spec11 | Audit and drill volume in the background budgets | Adopted | 3.7: B-BG-07; 3.9: B-BG-14; 5.1 | Audit volume follows from the per-range audit period (item 36). Drills get a row with no value |
| 32 | spec12 | Budget for a transfer | Adopted | 3.9: B-REST-39 | About 1.2 kB per staged envelope; no size exists for the per-peer-zone record |
| 33 | spec12 | Budget for dormant stubs | Adopted | 3.9: B-REST-40, B-BG-15; 13: OE19 | Same bytes as a live stub; one re-check per 30 days |
| 34 | spec13 | The convergence service level is CS-1 to CS-4 | Aligned to owner | 3.7.1; 3.7: B-BG-04; 13: OE15 | Tests 1 to 3 now have thresholds |
| 35 | spec13 | Efficiency-only moves are class C4 and count in the indicators | Aligned to owner | 5.4; 6 item 2 | Replaces "charged to the range's error budget" |
| 36 | spec13 (addressed to `0.1.3.3.4` and `0.1.3.3.11`, naming row B-SYS-10 here) | The audit period as a per-range value: 24 hours active, 6 days Quiescent | Adopted | 5.1 (new paragraph and INV-E4 row); 3.7: B-BG-07; 3.8: B-SYS-10; 7.1 | `0.1.3.3.4` section 10.1 leaves audit frequency to this document. One period of 24 hours costs a Quiescent range six times as many exchanges; one of 7 days leaves an active range 14 days before a loss counts. See section 3 below |
| 37 | spec11 (its section 6) | Replies to this document's requests on G17 and on joule estimates | Aligned to owner, no change | — | `0.1.3.3.11` follows section 6 item 4 here and uses ledger coefficients |
| 38 | process | Update any citation of "T2: this process" or the weight cap | Aligned, no change | — | The specification contains neither |

## 2. Reduced to references

| What was restated | Replaced by a reference to | Kept here |
|---|---|---|
| The five-part reader relay rule of 3.6 (rates, guaranteed checkpoints, what a reader answers with, merged upstream requests) | `0.1.3.3.4` section 7 and `0.1.3.3.10` section 6.2 | The budget rows, the refresh interval as a rate, and the byte arithmetic. The rule also conflicted with the owner: it sent checkpoints down the log tree, and section 7 there says they do not travel that way |
| Segment-state conditions (Healthy, Degraded, Critical, Lost as conditions on *n*) in section 6 item 5 | `0.1.3.3.3` section 11.2 | Worked values of *n* for two profiles, and whether repair may be deferred in each state |
| Anchor-map entry and update field layouts in B-REST-26 and B-REST-27 | `0.1.3.3.5` sections 4.7.1 to 4.7.3 | Totals per zone and per range |
| The list of checkpoint triggers in B-REST-25 | `0.1.3.3.4` section 3.2 | Sizes |
| The busy-polling exception in INV-E2 and 5.4 | DR-0026 item 5 of `0.1.3.3.9` | The energy-ceiling figure |
| "Charged to the range's error budget" for efficiency-only moves | `0.1.3.3.13` section 2.5 | The limits on such moves |
| The statement that the convergence service level is not set | `0.1.3.3.13` section 2.7 | Which level judges which test |

Not reduced, and why: rules FW1 to FW4 (3.1), BP1 to BP5 (3.1.2) and CS1 to CS6 (3.7.2) are bounds that the owning protocols do not yet contain. Removing them would leave the budgets they justify with no stated basis. They stay, marked as requirements on the owner.

## 3. Still disagrees

Each row gives both positions. None was settled silently.

| # | Subject | This document | The other document |
|---|---|---|---|
| 1 | **Audit period** | Per range, by activity state: 24 hours while read or written, 6 days while Quiescent and for cold fragments (5.1, B-BG-07) | `0.1.3.3.11` section 7.1 and decision FD-14: 24 hours for every contracted range ("audit daily"). `0.1.3.3.3` section 11.2: 7 days for fragments. `0.1.3.3.13` section 2.3 agrees with this document. `0.1.3.3.4` section 10.1 states no value. The owners of payment and of the service level disagree with each other; this document sides with `0.1.3.3.13` on cost grounds and says so |
| 2 | Audit response size | ≤ 4 KiB per exchange, response ≤ 2 KiB | `0.1.3.3.13` section 2.3: 2 KiB per response. `0.1.3.3.11` section 8.5: 40 KiB per response in its traffic illustration, 20 times larger |
| 3 | Inbound recency index | 20 to 28 bytes per stub, keyed by the target's acceptance mark (B-REST-17) | `0.1.3.3.2` section 11.2 agrees. `0.1.3.3.3` section 2.6, which owns the index on disk, still keys it by `order` and estimates 12 to 20 bytes |
| 4 | Type key size inside a stub | Uses 3 to 6 bytes, from `0.1.3.3.2` section 4.2, in the 100-to-125-byte total | `0.1.3.3.3` section 2.3: 6 to 9 bytes for a three- or four-segment type address. The two owners differ by up to 3 bytes per stub |
| 5 | Anchoring | One 168-byte entry and one 264-byte update per zone (`0.1.3.3.5` revision 3) | `0.1.3.3.4` section 3.5.1 still describes one map value per range, written by the placement signer every 60 seconds. `0.1.3.3.5` owns the mechanism and says so in its own section 19 |
| 6 | Checkpoint size | About 165 to 230 bytes of fields, ≤ 400 to 450 bytes classical | `0.1.3.3.4` section 7 calls a checkpoint "a few kilobytes", which is true only under the post-quantum suite; its section 3.2 gives no total |
| 7 | Reader checkpoint rate | At most one per reader per refresh interval; expired-checkpoint requests merged (B-DIST-07) | `0.1.3.3.4` section 7 has no rate bound and no merging. The budget is not guaranteed by the protocol |
| 8 | Forwarding state, batched checkpoint signatures, freshness-period floor, request-driven election | Rules FW1 to FW4, CS3 and CS4, the 5-second floor, OE17 | `0.1.3.3.4` sections 3.2, 3.5, 4 and 6.3 contain none of them yet |
| 9 | Batched link proof bounds | BP1 to BP5 | `0.1.3.3.2` sections 4.2 and 4.4 do not carry them, and section 4.2 still says a batched proof brings a stub "back toward 40 to 60 bytes" without the condition |
| 10 | Version history bytes | ≤ 160 bytes per chain header plus ≤ 96 of attribution, from `0.1.3.3.3` section 7.1 | `0.1.3.3.1` section 4 counts 37 bytes per earlier version plus a frontier of at most 64 hashes. They may describe different structures; neither document says how the two relate |
| 11 | Quiescent range with a serving set | Nothing is sent; the serving index is left to expire (INV-E4) | `0.1.3.3.10` section 8.7: one index per lifetime "for a range that has a serving set", with no exception for a Quiescent range |
| 12 | Dormant stubs | Same bytes as a live stub | `0.1.3.3.12` OL-45 keeps them "in packed form"; `0.1.3.3.3` section 6.1 has no packed form |
| 13 | Hub estimate | 100 to 125 GB; the 28 GB packed-block figure is withdrawn | `0.1.3.3.10` section 10.1 still gives about 100 bytes per stub and 28 GB with packed blocks |
| 14 | Round-trip and overhead targets | The budget register is section 3 here | `0.1.3.3.7` section 16.4 keeps its own table of targets without budget identifiers. The values agree after this revision |
| 15 | Wire compression | No threshold and no wire dictionary (OE20) | `0.1.3.3.7` section 4.3 says both "are set in `0.1.3.3.8`" |
| 16 | Stub refusal codes (OE18) | Open until `0.1.3.3.6` agrees | `0.1.3.3.7` section 16.2.1 has decided they stay distinct |

**The most important is row 1.** Three documents state three audit periods, and payment, the missing-replica rule and the idle cost of every range all depend on which one holds.

## 4. Changes for the overview

`0.1.3.3.0` was not edited. These are the sentences its author should change.

1. Section 3.3. Replace "Cold data is erasure-coded, which stores about 1.4 to 2.1 copies instead of 3 for the same durability." with "Cold data is erasure-coded, which stores about 1.4 to 2.1 bytes per logical byte instead of 3. The schemes survive different numbers of losses, and no durability figure is claimed until the loss model exists (`0.1.3.3.8` section 6, open item OE9)."
2. Register, DR-0028. Replace "Energy and byte budgets per operation are part of each specification and are measured in CI" with "Budgets in bytes, round trips, CPU time and energy are part of each specification. The register is the budget manifest of `0.1.3.3.8` section 8.3. A budget binds only by decision record, after measurement; no release is published without the ledger."
3. Section 8, item 3. Replace "Every release publishes measured joules and bytes per operation. Regressions block the release the way failing tests do." with "Every release publishes measured joules and bytes per operation with the raw measurements. A missed binding budget, or a regression beyond its set tolerance, blocks the release the way a failing test does."
4. Wherever the overview quotes a size or a period, it should cite the budget identifier and not the number. The overview at present quotes none of the sizes changed here.

## 5. Size of the specification

| | Bytes | Lines |
|---|---|---|
| Before (revision 3) | 127,025 | 836 |
| After (revision 4) | 151,706 | 891 |

The document grew by 24,681 bytes. The reductions of section 2 shortened sections 3.6 and 6; the 22 rows of the new section 3.9, the revision note, the audit-period paragraph and three open items added more than that. Seventy of the 836 original lines were changed or removed. The growth is the budget register catching up with round three, not restatement: each new row cites the owner's section for the format.

## 6. What was not done

- No decision text changed. DR-0028 (section 11) is byte for byte the revision 3 text.
- Invariants INV-E1 to INV-E7 keep their numbers. INV-E2 has a narrower busy-polling exception; the INV-E4 table has one new message class and three reworded rows.
- The 1.25 ratio of B-SYS-13, the ≤ 96 bytes of B-REST-31, the ≤ 20 µs of B-CPU-15, the ≤ 1.5 KiB of B-WIRE-15 and the factor of 2 in B-CPU-14 are new figures proposed by this pass. They have the same standing as every other number in the document: none.
