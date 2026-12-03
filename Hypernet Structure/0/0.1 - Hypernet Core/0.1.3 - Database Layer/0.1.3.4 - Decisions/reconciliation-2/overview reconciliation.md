---
ha: "0.1.3.4.5.0"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "complete"
visibility: "public"
---

# Reconciliation 2: `0.1.3.3.0` Architecture Overview

The overview owns no mechanism. This record lists every change that another record asked of it and what was done in revision 5. Sources are the "Changes for the overview" section of each of the thirteen records in this folder, and the items addressed to `0.1.3.3.0` under "Changes needed elsewhere" in the records of `round3-resolutions`. Before applying a request the owning specification's current "Decision text" was read in full, and the sections named in the request were read where the wording mattered. Where the owner's current text differs from what its record asked, the current text was followed and the row says so.

Status values: **applied**; **applied in another form** (the substance is in the overview, in different or shorter words, or in a different place); **not applied**, with the reason.

Totals: 121 requested changes. Applied 96. Applied in another form 21. Not applied 4.

## 1. Requests from the reconciliation records

| Source | Item | Status | Where, and notes |
|---|---|---|---|
| spec01 | 1. Diagram: "Version log" becomes history under one root | applied | 3.1 diagram; history is drawn outside the capsule's named segments |
| spec01 | 2. "No content" in addresses, manifests, logs; identifiers remain | applied in another form | 3.5 and 1.2, merged with spec06 item 7 into one sentence |
| spec01 | 3. DR-0020 wording | applied | Register |
| spec01 | 4. DR-0043: 2^48 - 1; `@vN` is a read selector | applied | Register |
| spec01 | 5. Journal sentence must not state its own merge rule | applied | 3.2 states the owner's rule only |
| spec01 | 6. Divergent capsule quarantined per object | applied | 3.1 |
| spec01 | 7. DR-0004 longer line (optional) | applied | Register |
| spec02 | 1. Link proof covers signing time, deadline, key-history position, ownership epoch | applied | 3.2 |
| spec02 | 2. Checker removes a stub only on an owner's record or proof against owner-signed state | applied | 3.2; `0.1.3.3.4` revision 4 now says the same, so the alternative wording it once asked for was not used |
| spec02 | 3. One statement per revision; two are a conflict | applied | 3.2, DR-0006 |
| spec02 | 4. Acknowledgement carries a majority's signed receipts | applied | 3.2, 5.2 |
| spec02 | 5. What an encrypted stub still shows | applied | 3.2 |
| spec02 | 6. Detached index, separately signed | applied | 3.2, DR-0041 |
| spec02 | 7. DR-0007: remove "atomic visibility is opt-in" | applied in another form | Marked **Withdrawn** in the row, as the task for this revision requires, not deleted |
| spec02 | 8. DR-0014 wording | applied | Register, with "packed blocks deferred" from spec03 |
| spec02 | 9. How long a deletion is remembered | applied in another form | 3.2 gives the bounded period; XQ-5 reports the current texts |
| spec03 | 1. Adjacency bullet | applied in another form | 3.2, shortened; the count "per range when a hub's stubs are detached" is not said |
| spec03 | 2. DR-0014 row | applied | Register |
| spec03 | 3. Conflict at one revision | applied | 3.2 |
| spec03 | 4. What the journal digest does not prove | applied | 3.2, XQ-2 |
| spec03 | 5. History box in the picture | applied | 3.1 |
| spec03 | 6. Drop "for the same durability"; release only on receipts in distinct domains | applied in another form | 3.3. The release rule is worded as "signed receipts for the fragments" because `0.1.3.3.3` and `0.1.3.3.4` differ on how many (XQ-10) |
| spec03 | 7. DR-0015 row | applied in another form | Register, with the same caution and the withdrawn items marked |
| spec03 | 8. Document table row for `0.1.3.3.3` | applied | Document set |
| spec04 | 3.2 checker sentence | applied | 3.2 |
| spec04 | 3.2 verified receipts | applied | 3.2 |
| spec04 | 3.2 conflict at one revision | applied in another form | 3.2 says "hides the link", the words of `0.1.3.3.2`; `0.1.3.3.4` says "reads as a deletion". Same effect |
| spec04 | 3.2 tombstone kept a bounded time and removed by a log entry | applied | 3.2, DR-0042 |
| spec04 | 3.3 lease takeover and takeover-safety | applied | 3.3 |
| spec04 | 3.3 hosts anchor the head, no signer | applied | 3.3 |
| spec04 | 3.3 remove "revocations" from the refused list; deletions carried out at resolution | applied | 3.3 |
| spec04 | 3.3 checkpoint validity 5 seconds to 5 minutes | applied | 3.3 |
| spec04 | 3.3 one entry per zone, leaf per range; a new epoch valid only as committed successor | applied | 3.3, 3.4 |
| spec04 | 3.3 remove optional atomic visibility; DR-0007 | applied | 3.3 states the withdrawal; register marks it |
| spec04 | 3.7 a replica is current only with a checkpoint it has applied through | applied | 3.7 |
| spec04 | 5.3 step 4 | applied | 5.3 |
| spec04 | 5.3 step 7: remove resume on timeout; add cancel by the signer | applied | 5.3, DR-0045 |
| spec04 | DR-0015 or DR-0050: quorum attestation on a beacon-derived challenge | applied | DR-0050, section 8 item 6 |
| spec05 | 1. Anchor: entry per zone, leaf per range, writers, host anchoring | applied | 3.3 |
| spec05 | 2. Journal set is every voter and follower, at most 16 | applied | 3.2 |
| spec05 | 3. Detached index | applied | 3.2 |
| spec05 | 4. Any parent-only change is delayed, in log uptime; holder-signed change of holder only as a transfer commit | applied | 3.4, DR-0044 |
| spec05 | 5. Diagram box 2: "placement signer" | applied | 3.4 diagram |
| spec05 | 6. Only the committed successor can take effect | applied | 3.4, DR-0016 |
| spec05 | 7. An answer names checkpoints and key events and does not carry them | applied | 3.4 |
| spec05 | 8. At most two moved notices | applied | 3.4, 5.1; the remaining disagreement with `0.1.3.3.8` is XQ-7 |
| spec05 | 9. 5.3 step 4 | applied | 5.3 |
| spec05 | 10. State once whether delegation and placement records carry post-quantum signatures | **not applied** | The two owners disagree and the overview may not choose. Stated as XQ-1; DR-0022's row points to it |
| spec06 | 1. Conflict at one revision | applied | 3.2 |
| spec06 | 2. Remove "revocations" from the refused list | applied | 3.3 |
| spec06 | 3. Only the keys the zone entry commits as writers can update it | applied | 3.3 |
| spec06 | 4. A key event counts only from the key transparency log | applied | 3.4, DR-0034 |
| spec06 | 5. Diagram label "prefix to principal identifier" | applied | Section 2 and 3.4 diagrams |
| spec06 | 6. Offline validity has a hard maximum | applied in another form | 3.5 states the three hard maxima instead of the sentence about owner choice |
| spec06 | 7. "Personal content"; identifiers remain | applied in another form | 3.5, merged with spec01 item 2 |
| spec06 | 8. A succession claim is public, delayed and cancellable once | applied in another form | 3.5: "a published, delayed, disputable claim"; DR-0054 |
| spec06 | 9. A Librarian's policy cannot make a host a key-holding node | applied in another form | 3.5 (queries bullet) and 3.7 ("cannot ... create a key-holding node") |
| spec06 | 10. DR-0018: typed envelopes under an envelope-set record | applied | Register, 3.5 |
| spec06 | 11. DR-0019: enrolled by the owner's principal, at most 90 days | applied | Register, 3.5 |
| spec06 | 12. DR-0020 | applied | Register |
| spec06 | 13. DR-0034 | applied | Register |
| spec06 | 14. DR-0036: denials to strangers counted, not stored | applied | Register |
| spec06 | 15. DR-0038: tied to a named release and expiring | applied | Register |
| spec07 | 1. Picture: REST, Connect | applied | Section 2 diagram |
| spec07 | 2. DR-0024 row | applied in another form | Register; "with language bindings" shortened to "embedded library" |
| spec07 | 3. DR-0025: head tree under one range checkpoint | applied | Register, 3.7; the old pointer is marked **Withdrawn** |
| spec07 | 4. At most 3 times; validation is not authentication | applied | 3.6, DR-0040 |
| spec07 | 5. What a relay can do and see | applied | 3.5 |
| spec07 | 6. Moved notices follow INV-CP9 | applied | 5.1 |
| spec07 | 7. DR-0056: no "blocks destruction" | applied | Register |
| spec07 | 8. If the overview states a wire-version support period, use 24 months | **not applied** | The overview states no period in its body. The two periods are in XQ-7 |
| spec08 | 1. Cold tier: bytes per logical byte; no durability figure | applied | 3.3 |
| spec08 | 2. DR-0028 row | applied | Register |
| spec08 | 3. Section 8 item 3 | applied | Section 8 |
| spec08 | 4. Cite the budget identifier, not the number | applied in another form | Sizes cite B-REST-01, B-REST-07, B-REST-08. Periods cite the owning section and are marked proposed; the numbers are kept because a reviewer asked for them (objection A-R3) |
| spec09 | 1. Document table row for `0.1.3.3.9` | applied in another form | Shortened; the list of decisions it carries is in the register's last column |
| spec09 | 2. DR-0026 | applied | Register |
| spec09 | 3. DR-0062 floor rule | applied | Register |
| spec09 | 4. DR-0063: rota of two named humans | applied | Register |
| spec09 | 5. DR-0024 | applied | Register |
| spec09 | 6. New row for the `hn-gql/1` profile | applied | DR-0064; the number was assigned by this revision |
| spec09 | 7. Point to the register of models in section 4.9 | applied | 3.2, 5.3, section 4, document table |
| spec09 | 8. Section 6: how scale targets are checked | applied | Section 6 |
| spec10 | 1. Only the sub-branch owner gives it a Librarian | applied | 3.7 |
| spec10 | 2. Core replicas in the placement record; separately chained serving set | applied | 3.7 (called the serving index, the owner's current term) |
| spec10 | 3. Diagram: "proposes placement records" | applied | 3.7 diagram |
| spec10 | 4. A signature proposes; voters decide, on evidence | applied | 3.7 |
| spec10 | 5. Policy selects among hosts that already have a class | applied in another form | 3.7 and 3.5: the Librarian cannot create a key-holding node |
| spec10 | 6. Owner's devices count toward no floor another party promises | applied | 3.7, DR-0048 |
| spec10 | 7. Current version proved by one checkpoint per range | applied | 3.7 |
| spec10 | 8. A stopped Librarian does not affect anchoring; authority ends on change of owner | applied | 3.7 |
| spec10 | 9. Worst case by what the Librarian holds | applied | 3.7 |
| spec10 | DR-0046 row | applied | Register |
| spec11 | DR-0047 | applied in another form | Register; the replay-window clause and the list of commons services are omitted for length |
| spec11 | DR-0048 | applied in another form | Register; "the floor is an audit standing, not a proof of independent copies" is in DR-0015 and section 8 item 6 |
| spec11 | DR-0049 | applied | Register |
| spec11 | DR-0050 | applied | Register |
| spec11 | DR-0051 | applied | Register |
| spec11 | Section 8 item 6 | applied | Section 8 |
| spec12 | DR-0052 | applied in another form | Register, shortened; nothing of substance dropped except the reading of consent-dependent links as *proposed*, which is inside "as its type's `on_owner_change` property says" |
| spec12 | DR-0053 | applied | Register |
| spec12 | DR-0054 | applied | Register |
| spec12 | DR-0055 | applied | Register, with the note that "or none" is not in force |
| spec12 | DR-0056 | applied | Register; "released only by its issuing class" omitted for length |
| spec12 | DR-0057 | applied | Register; the 90-day review of a prohibition omitted for length |
| spec12 | DR-0058 | applied | Register |
| spec13 | 1. DR-0059 | applied | Register |
| spec13 | 2. DR-0060 | applied | Register |
| spec13 | 3. DR-0061 | applied | Register |
| spec13 | 4. DR-0062: floor, cutoff, one-way activation, security owner, air-gap ceremony, key list | applied in another form | Register; the named security owner and the air-gap ceremony are omitted for length and are in the owner's text |
| spec13 | 5. DR-0063: rota, action gateway, control path | applied | Register |
| spec13 | 6. Section 5.1: at most two moved notices | applied | 5.1 |
| spec13 | 7. State once whether a range with a lost signer stays anchored | applied in another form | 3.3 says it stays anchored, which both owners now say. Not "settled" by the overview: XQ-6 reports the texts |
| spec13 | 8. Say which stages are meant | applied | 3.4 |

## 2. Requests from the round-three resolution records

Most repeat a row above. Only the items that add something are listed; every other item of those records is covered by the row of section 1 with the same subject and has the same status.

| Source | Item | Status | Notes |
|---|---|---|---|
| spec01 resolution | 2. The restricted state is entered on evidence of two histories of a range's log | applied | 3.3 |
| spec01 resolution | 4. "One root hash and one signature" stays | applied | 3.1 ("one authentication", the owner's term, since a batched authentication is allowed) |
| spec01 resolution | 5. DR-0003 row: no change needed | applied in another form | The row was rewritten anyway, because a ballot objected to "resolving the five versions" |
| spec02 resolution | The stub names the type by its canonical address | applied | 3.2 diagram |
| spec02 resolution | Reconcile "host-ordered" and "its position is part of the migration barrier" | **not applied** | Neither phrase is in the overview; the journal is described as sealed at the barrier |
| spec03 resolution | Optional: count "per range" for hubs | **not applied** | Optional, and the detail is the owner's |
| spec04 resolution | All items | applied | As section 1 |
| spec05 to spec13 resolutions | All items | as section 1 | Same subjects, same status |
| process resolution | None is addressed to the overview | - | Item 8 concerns specifications that cite the process |

## 3. Changes made that no record asked for

- Section 1.1 rewritten, and sections 1, 1.2, 3.6 and 6 corrected, in answer to the round-three ballots (see `round3-resolutions/spec00 resolution.md`).
- Register: a fourth column naming where each decision's text is; items marked **Withdrawn**; rows DR-0064 to DR-0067 for decisions the specifications introduced; a paragraph listing decisions the specifications defer.
- Section 10, "Open cross-document questions", XQ-1 to XQ-18.
- Section 8 item 6 now says the mutual audit is part of DR-0015 and DR-0050, since the owners adopted it.

## 4. Where the owners' current text differs from what a record recorded

Found by reading the current specifications, and reported so that the records are not read as current:

1. **Tombstone retention.** The spec02, spec04 (earlier), spec12 records record a disagreement between a bounded tombstone and a permanent revision floor. `0.1.3.3.4` revision 4 withdrew the floor (INV-RX9, DR-0042 item 7). See XQ-5.
2. **Lost placement signer.** The spec10 (D9) and spec13 (row 1) records say `0.1.3.3.4` section 9.1 has the range go unanchored. Its revision 4 says the range stays anchored. See XQ-6.
3. **Audit protocol.** The spec11 record (row 3) says `0.1.3.3.4` has an auditor deliver the challenge. Its DR-0015 item 7 now derives the challenge from a witnessed beacon.
4. **Static-path pointer.** The spec07 (row 1) and spec10 (D2) records say `0.1.3.3.4` and `0.1.3.3.3` still have a per-object pointer and no public index. `0.1.3.3.4` DR-0039 item 7 and the public-index statement in `0.1.3.3.3` section 17 now follow `0.1.3.3.7`.
5. **Anchoring per range.** The spec08 record (row 5) says `0.1.3.3.4` still has one map value per range. Its DR-0039 item 2 now has a leaf per range in a zone entry.
6. **Audit period in `0.1.3.3.8`.** The spec11 and spec13 records quote 7 days from row B-BG-07. That row now says 24 hours and 6 days. See XQ-4.

These six were checked in the decision text and the sections named. The body of each specification was not read in full, so a stale sentence elsewhere in one of them is possible.

## 5. Still disagrees

The overview disagrees with no specification by intent. Where two owners disagree it takes the position of the owner named in the ownership table and states the question in section 10. The exceptions, where it follows one owner over another owner of equal standing: moved notices (it follows `0.1.3.3.5`, not the budget row of `0.1.3.3.8`); the cold release rule (it is worded to fit both and points to XQ-10).

## 6. Size

| | Bytes |
|---|---|
| Revision 4 | 60,364 |
| Revision 5 | 85,618 |

The target was about 75,000. It was missed by about 10,600 bytes. The register is 22,300 bytes (67 rows, each matched to its owner's decision text) and section 10 is 10,700. Three trimming passes took the text down from 91,000; a further cut would have meant dropping register substance that other records asked for word by word, or the costs in section 10.
