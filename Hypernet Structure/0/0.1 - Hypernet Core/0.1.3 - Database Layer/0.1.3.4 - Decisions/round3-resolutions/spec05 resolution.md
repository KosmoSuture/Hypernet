---
ha: "0.1.3.4.4.5"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "author's resolution; objections stay open until the reviewer withdraws them"
visibility: "public"
---

# Round 3 resolution: 0.1.3.3.5 Resolution and Control Plane

This record says what the author did about each round-three objection to `0.1.3.3.5`. It is the author's account. An objection is closed only when the reviewer who raised it withdraws it.

- **Reviewer A** is the ballot `ballots/round3/openai-spec05.raw.txt`: overall REJECT, confidence 0.98; 10 blocking and 3 major objections; DR-0016, DR-0017, DR-0044, DR-0046 and DR-0025 all rejected.
- **Reviewer B** is the ballot `ballots/round3/xai-spec05.raw.txt`: overall ACCEPT_WITH_CHANGES, confidence 0.71; 6 blocking, 8 major and 1 minor objection; DR-0016, DR-0017 and DR-0044 accepted with blocking changes.
- The specification is now **revision 3**. Only that file was edited. The text the reviewers saw is in `snapshots/round3`.
- Two defects from `Consistency Pass 1.md` (section 3, gap G2(c), and "Gap closure", gap G14) were treated as defects to fix: the witnessed anchor map did not hold at 10^12 ranges, and a range unanchored for one hour could not be re-homed.

**Classes.** (a) a real defect in the design, fixed in the design. (b) text missing or ambiguous, now written. (c) cannot be settled on paper; declared as an open item with what will settle it. (d) the author believes the reviewer is wrong, and says why.

**Counts.** 28 objections: 18 class a, 8 class b, 1 class c, 1 class d. Five of the class-a objections also have a part that is class c (a model or a measurement that has not been run, or a governance decision). **Nothing in revision 3 has been model-checked or measured.**

**What "met" means below.** *Met on paper*: the text now does what the reviewer's `would_withdraw_if` asks, as far as text can. *Partly met*: stated which part is not. *Not met*: stated.

## 1. Objections

| Reviewer | ID | Severity | Claim, in one line | Class | What was done | Section changed | Author's view of status |
|---|---|---|---|---|---|---|---|
| A | R1 | BLOCKING | One placement signer does not stop two host sets writing in one epoch; an equivocating signer can cause a split brain | a, with a part c | New succession rule. The voters of epoch N commit one closing entry that names the successor by a hash of its replica set, bounds and signer. A record is valid only as that successor; a host activates only on the record plus the succession certificate and keeps the first valid record per epoch. INV-CP6 and INV-CP14 restated, INV-CP19 added. Genesis, personal mode and the three ways a signer changes are covered. The model the reviewer asked for is not run: open item OI-1 | 2 (INV-CP6, CP14, CP19), 4.3.1, 4.5, 4.6 rule 3, DR-0016 item 3, 18.1 | Partly met. The fencing mechanism is written. "With a model covering signer equivocation" is not met until OI-1 passes. Needs a field in the closing entries of `0.1.3.3.4` |
| A | R2 | BLOCKING | Anyone who learns a range salt can take an empty anchor-map key | a | The map key is the hash of the key that signs the entry's creation, so only the holder of that private key can create the entry. Entries are per zone. The binding from zone to entry is signed by the authority and committed in its key history. Knowing a blinding value gives nothing | 2 (INV-CP21), 4.7.1 (rule A1, "Creation and release"), DR-0016 item 5(b) | Met on paper. The reviewer asked for "an independently verifiable authority or delegation proof rather than a self-nominated key"; a self-certifying key is verifiable by the operator and every witness without revealing the zone. The key-history event it relies on does not exist yet in `0.1.3.3.6` (OI-5) |
| A | R3 | BLOCKING | The root recovery protocol cannot remove a stolen root threshold, because that threshold can veto the replacement | a, with a part c | Rewritten. A recovery veto is immediate and final. A recovery replacement takes effect after 72 hours unless the root threshold challenges it; a challenge cancels nothing and freezes both sides' root records until one side withdraws or a root set carried in a signed release is confirmed by each node's operator. Malicious use of the recovery set is handled the same way from the other side. Root delays unified at 30 days | 8.5, DR-0017 item 7, DR-0044 item 6 | Met on paper as to an unambiguous precedence rule, a delayed challenge and handling of a malicious recovery set. The last step is a human process through the release channel, and who holds the keys is a governance decision (OI-8) |
| A | R4 | BLOCKING | A missing consistency proof is not proof of a log fork | a | Fault evidence is now only: equal tree size with different roots; or different sizes with inclusion proofs of two different leaves at one index. A missing proof is classified unverifiable: keep the older checkpoint, report, try another mirror. The witness cross-check raises an alarm that accuses nobody | 7.8 items 4 to 6, 13, DR-0017 item 4 | Met on paper |
| A | R5 | BLOCKING | The contested-change clock cannot be applied consistently by distributed clients | a | Every checkpoint carries `time`, `prev` and `uptime`; uptime rises by the time since the previous witnessed checkpoint or by 600 seconds, whichever is less, and witnesses check it. A contested record is effective when the client's newest checkpoint extends the first one containing the record and the uptime between them is at least the record's stated delay. The absolute `effective_after` field is replaced by `contest_delay` | 3.2, 7.2, 8.2, 2 (INV-CP23), DR-0044 items 2 and 5, DR-0017 item 9 | Met on paper |
| A | R6 | BLOCKING | Rotation activates "immediately" in one place and "not during an outage" in another; `void_after` is an unbounded per-range list | a | One rule at all times: the revoking effect is immediate at any verifier that holds the event; the authorizing effect waits for witnessed inclusion, and before it the new keys are accepted only for acts that narrow. `void_after` is replaced by one 8-byte cut time; a record signed by a superseded key is honoured only with witnessed evidence that it existed at or before the cut, which defeats backdating | 3.2, 3.6 step 3, 7.9, DR-0044 item 4, DR-0017 item 5 | Met on paper. The key event is owned by `0.1.3.3.6`, which still has `void_after` (OI-5) |
| A | R7 | BLOCKING | Mandatory anchor-map verification is not shown viable at 10^12 ranges | a, with a part c | Redesigned. One witnessed entry per zone holds the root of a Merkle map with a leaf per range; one signature covers any number of ranges. Witnesses check every update, with no sampling, and the number of updates is capped by rule at 800 per shard per checkpoint (204,800 per second), estimated at 13 cores and 433 Mbit/s against a budget of 32 cores and 1 Gbit/s. Range heads go separately to an append-only history anchor that costs witnesses nothing beyond co-signing. Arithmetic in 17 steps. The per-range design is kept as Appendix A | 4.7, 4.7.1 to 4.7.4, 7.7, 11.4, 2 (INV-CP20), DR-0016 item 5, Appendix A | Partly met. The reviewer's second alternative is met: the normative load is reduced to a capped figure that full checking is argued to meet. "A measured design and acceptance gate" is not met: nothing is measured. The gate is defined (OI-2) and not run |
| A | R8 | BLOCKING | Anchoring and emergency re-homing depend on an online signer; the failover is only a proposal | a | The *anchored* status of writes now comes from history anchors that hosts submit, so it needs no signer. The placement anchor changes only when a signer acts anyway. The reset path is normative: three writer roles per entry (anchor writer, a steward named in advance, the authority). Re-homing while unanchored adopts the repair replacement of `0.1.3.3.4` revision 3 and is a succession committed by the surviving voters | 4.7.1, 4.7.2, 7.9, 7.10, 2 (INV-CP22, CP24) | Partly met. Not met: takeover by a standby steward while unanchored conflicts with condition U1 of `0.1.3.3.4` (OI-15); a range that has lost half or more of its anchored voters during a log outage stays read-only, stated as accepted |
| A | R9 | BLOCKING | The 16-bit `journal_set` cannot name journal members when a range has more than 16 core replicas | a | Full replicas are capped: every `voter` and `follower` is in the inline list of at most 16, so the bit map names the whole journal set and the majority is a majority of the set bits. Only `cold`, `witness` and `learner` replicas may sit behind `replica_digest`. The encoding is no longer marked proposed | 2 (INV-CP16), 4.2, DR-0016 item 4 | Met on paper (the reviewer's first alternative) |
| A | R10 | MAJOR | A checkpoint triple for every used shard in every `HELLO` is unbounded, fingerprints the client and is parsed before authentication | a | One fixed 144-byte view message of exactly three slots, sent only after peer authentication: the root log and the two log shards of the zone the connection addresses. It never lists other shards. Privacy analysis and work bound stated | 7.8 item 2, 2 (INV-CP25), DR-0017 item 3 | Partly met. Fixed cap, authentication, byte and work limits and a privacy analysis are there. The reviewer preferred compact randomized gossip; the author chose to send only what the request already discloses, and left other shards to monitors and witnesses |
| A | R11 | MAJOR | The response ladder cannot carry cold-start evidence; a stage-3 checkpoint alone is about 15 kB | b | Checkpoints are never carried in a `RESOLVE` response: they are named by a 48-byte reference and fetched as static files. A response that would exceed 8,192 bytes continues by authenticated reference, within 3 exchanges with one server. The refusal to an ungranted caller is always one smallest response. A table gives what each case carries | 4.8 rules 2, 6, 7 and table, DR-0016 item 7 | Met on paper. The wire encoding belongs to `0.1.3.3.7` |
| A | R12 | MAJOR | Padding and proof stapling have no byte or energy budget at 10^9 resolutions per second | c | Bytes are derived and tabulated with padding (11.2), and counts per operation for five cases are given (11.5). CPU and energy are not estimated: they need measurement | 11.2, 11.5, 18.1 (OI-6) | **Not met.** The reviewer asked for measured budgets with release-blocking limits. There are derived byte figures and no measurement |
| A | R13 | BLOCKING | The DR-0046 and DR-0025 paragraphs are not complete binding decisions; "rule 3 above" is ambiguous | b | This document no longer asks for a vote on either. Each paragraph is now an exact incorporation: the owning document, section, revision and item numbers, and a table binding each DR-0046 item to an item or section here. "Rule 3 above" is replaced by "DR-0016 item 3". Each item of DR-0016, DR-0017 and DR-0044 was rewritten to be complete | 17 | Met on paper as to exact, versioned incorporation. The complete text of DR-0025 is in `0.1.3.3.7` section 20 and is not repeated here; the reviewer's vote on DR-0025 asked for it to be included or exactly incorporated, and the second was done |
| B | R1 | BLOCKING | A salt holder can occupy an anchor-map key before the signer | a | As A-R2. In addition the binding is released only after the entry exists under a witnessed checkpoint | 4.7.1 | Met on paper. The reviewer's condition ("a first update signed by any other key is rejected") holds by construction |
| B | R2 | BLOCKING | A parent can cut a child off at once by republishing the same principal with its own hints | a | Every parent-only change to an existing delegation is contested and cancellable: principal, hints, flags, lifetime, a shorter validity window, redirect, retirement. A renewal that changes nothing is exempt. A delegation that expires without a successor is treated as a contested retirement. A child co-signature field is added to the record | 2 (INV-CP10), 3.2, 8.2, DR-0044 items 1, 2 and 7 | Met on paper |
| B | R3 | BLOCKING | A thief holding the root threshold can veto every recovery replacement | a, and d as to the exact rule asked for | As A-R3. The reviewer's exact condition is not adopted; see Rebuttals, item 1 | 8.5, DR-0017 item 7, DR-0044 item 6 | Partly met. The thief can no longer veto and the two texts agree. The replacement does not take effect "72 hours after it is logged" if the thief challenges; it then needs a release |
| B | R4 | BLOCKING | A pending contested serial can raise the high-water mark and make the current delegation fail | b | A pending record is not cached as the delegation and does not raise the high-water mark; level V1 compares against the highest effective serial; a cancelled serial is spent | 6.4, 8.2, DR-0044 item 3 | Met on paper |
| B | R5 | BLOCKING | Stage 0 has no witnesses, so no checkpoint satisfies V2 and genesis cannot finish | b | At stage 0 a checkpoint is valid with the log operator's signature alone and is labelled unwitnessed; V2 means inclusion in a checkpoint valid for the stage | 6.4, 7.2, 7.7, 9, 16, DR-0017 item 2 | Met on paper |
| B | R6 | BLOCKING | The per-update witness check misses the 10-second cadence at 10^12 ranges | a, with a part c | As A-R7. Work per checkpoint at the cap is estimated at 133 core-seconds, 4.2 seconds on 32 cores | 4.7.3, 7.7 | Partly met. A procedure, a core and bandwidth budget and a declared demand (1% of ranges change epoch per day, under the cap by a factor of 1.77) are stated. All are estimates (OI-2, OI-3) |
| B | R7 | MAJOR | A first-contact client is given two different proofs | b | One proof with four parts and one size formula: `411 + 32 × (d_map + d_zone)` bytes, 1,243 to 1,691 in the examples. The batch path is the audit proof of a history anchor and is not a first-contact proof | 4.7.1, 11.4, DR-0016 item 5(d) | Met on paper |
| B | R8 | MAJOR | The rendezvous hint has two sizes and no layout | b | One 33-byte encoding in both records: a type byte and the `node_id` of a registered relay or operator edge. Delegation record size recomputed (381 and 186 bytes) | 3.2, 4.2, 5.4, DR-0016 item 9 | Met on paper |
| B | R9 | MAJOR | A superseded key can still cancel under the wording of section 3.6 | b | All three places now say a key that is current: valid, not superseded and not voided when the cancel is included | 3.6 step 2, 8.2, DR-0044 item 3 | Met on paper |
| B | R10 | MAJOR | After one unanchored hour a range with a dying host cannot be moved | a | A repair replacement is exempt from the one-hour refusal, on the four conditions of `0.1.3.3.4` section 3.5.1. Open question 15 is closed, with what is not permitted stated as accepted | 7.9, 7.10, DR-0017 item 5, 18 question 15 | Met on paper (both of the reviewer's alternatives: the exemption exists, and the remaining outage is stated as accepted) |
| B | R11 | MAJOR | The capacity plan sizes unpadded answers while the rule pads every response | b | Section 11.2 recomputed with padding. Padding applies at and below the account cut; root and category answers are padded to a multiple of 64 bytes. The anchor-check load is a separate capped line | 4.8 rule 2, 11.2 | Met on paper |
| B | R12 | MAJOR | A personal range whose signer is a sleeping phone stops being anchorable and then movable | a | As A-R8: hosts anchor history without the signer, so the range does not go unanchored when the phone sleeps | 4.7.2, 7.9, 2 (INV-CP22) | Met on paper for anchoring. A change of epoch still needs a signer: the steward under a standby delegation, or the owner |
| B | R13 | MAJOR | The delay clock is an absolute timestamp with no pause algorithm | a | As A-R5. The span formula is in section 8.2 and DR-0044 item 2 | 7.2, 8.2 | Met on paper |
| B | R14 | MAJOR | The 16-bit journal map cannot name the default journal set beyond 16 full replicas | a | As A-R9 | 4.2 | Met on paper |
| B | R15 | MINOR | Serve delegation as static tiles first | d | Not adopted. The figures the reviewer's condition asks for are now in section 11.2. See Rebuttals, item 2 | 11.2 | Not adopted; the reviewer's condition ("the plan shows the query path, with padding, inside a budget the panel accepts") is for the panel |

## 2. Votes and their required changes

| Reviewer | Decision | Vote | Required change | Where it was addressed | Outstanding |
|---|---|---|---|---|---|
| A | DR-0016 | REJECT | Preventive placement fencing; authenticated first-entry creation and signer transition; a complete scalable anchor protocol; an authenticated full journal set | 4.3.1; 4.7.1; 4.7 to 4.7.3; 4.2 | Model (OI-1) and measurement (OI-2) |
| A | DR-0017 | REJECT | Correct the fork-evidence rule; recovery-set precedence; bounded handshakes; a measured witness-validation protocol | 7.8; 8.5; 7.8 item 2; 4.7.3 | Measurement (OI-2); governance (OI-8) |
| A | DR-0044 | REJECT | Delays on witnessed checkpoints; reconcile root and witness-set delays; non-circular recovery precedence; one rotation rule | 7.2, 8.2; 8.5 (30 days for root records, 72 hours for recovery, 30 days for the witness set); 3.6 | None on paper |
| A | DR-0046 | REJECT | One complete, precisely cross-referenced decision after the DR-0016 blockers are resolved | 17 (incorporation table) | The decision itself is in `0.1.3.3.10`; item 12 there needs a wording change |
| A | DR-0025 | REJECT | Include or exactly incorporate the complete pointer protocol | 17 (incorporation by section, revision and item) | The protocol is in `0.1.3.3.7`; its item 3 needs a wording change |
| B | DR-0016 | ACCEPT_WITH_CHANGES | Entry created only by the signer and the salt unpublished until then; one client proof; a witness budget that holds the cadence at the range target | 4.7.1; 4.7.1 proof table; 4.7.3 | Measurement (OI-2, OI-3) |
| B | DR-0017 | ACCEPT_WITH_CHANGES | Stage 0 valid without witnesses; a vetoed root threshold cannot veto the recovery replacement; close question 15 in item 5 | DR-0017 item 2; 8.5; DR-0017 item 5 | The veto rule is different from the one asked for (Rebuttals, item 1) |
| B | DR-0044 | ACCEPT_WITH_CHANGES | Parent-only edits contested and outside the high-water mark; item 6 on recovery; item 5 as witnessed log time | DR-0044 items 2, 3, 5, 6 | As above for item 6 |

## 3. Contradictions the reviewers listed

| Reviewer | Contradiction | Done |
|---|---|---|
| A | INV-CP6 against INV-CP14 (prevention against detection) | Fixed: 4.3.1, both invariants restated |
| A | "Salt gives read and verify only" against the first-entry rule | Fixed: 4.7.1 rule A1 |
| A | Rotation immediate (3.6) against not effective during an outage (7.9) | Fixed: one rule in 3.6 step 3, repeated in 7.9 |
| A | Root-set delay 30 days (8.5) against 7 days and 72 hours (DR-0044 item 6) | Fixed: 30 days for any root-threshold record, 72 hours for a recovery replacement, in both places |
| A | Recovery set repairs a stolen threshold, which can veto the repair | Fixed: 8.5 |
| A | Absence of a consistency proof called self-contained evidence | Fixed: 7.8 item 5 |
| A | Overview: every full host is a journal member; the 16-bit map cannot name them | Fixed here by the cap of 16; the overview's wording should change (section 5 below) |
| A | 8,192-byte cap against a 15 kB checkpoint | Fixed: 4.8 rules 6 and 7 |
| A | "No server holds a whole map" against whole maps at small scale | Fixed: DR-0016 item 6 now says no protocol step requires it |
| A | "Rule 3 above" points to DR-0044 item 3 | Fixed: section 17 |
| B | DR-0016 item 5 against rule 6 of 4.7.1 | Fixed: 4.7.1 |
| B | DR-0044 item 6 against 8.5 on the veto | Fixed: both now state the same rule |
| B | DR-0017 item 2 and V2 against stage 0 | Fixed |
| B | Two proofs in 4.7, 4.7.1 and 11.4 | Fixed: one |
| B | 256 signatures per second (7.7) against 512 and 8 to 8,300 cores (11.4) | Fixed: 512 in both, and the map-check budget stated in both |
| B | "Log grows with aggregators" against updates growing with active ranges | Fixed: true of the history anchor; the map is capped |
| B | "Any key in its key history" against "any valid key" | Fixed |
| B | Hint of 34 bytes against 33 | Fixed: 33 |
| B | INV-CP10 against immediate same-principal edits | Fixed |
| B | Overview 5.1 retries one moved notice; INV-CP9 allows two | Kept at two, which `0.1.3.3.4` section 8.2 step 7 also says. The overview's note should change (section 5 below) |
| B | Overview 3.2 journal default against the 16-bit map | As A's seventh |
| B | INV-CP12 against 4.8 rule 3 and overview 3.5 | Fixed: INV-CP12 now says it concerns callers without a grant |
| B | Open question 13 still describes `child_key`, `key_history` and `rotate` | Fixed: the old text is marked as a record of how the question stood |

## 4. "Must settle before code" items

| Reviewer | Item | Where it now stands |
|---|---|---|
| A, B | Map construction, first-entry authorization, reset and signer transition, sharding, witness validation, retention, active share (questions 1 and 20) | Proposed in 4.7.1 and question 1: compressed sparse Merkle tree; self-certifying key; three writer roles; 2,560 shards; full checking under a cap; 7-day batch retention. Measurement outstanding: OI-2, OI-3, OI-4 |
| A, B | Contest delays, anchor interval, freshness bound; objective time (questions 2 and 14) | Objective time defined (7.2, 8.2). Values are named parameters (1.1), as reviewer B suggested; their confirmation is OI-10 |
| A | Witness quorum, suite, root and recovery governance (questions 3, 10, 16) | Precedence defined (8.5). Open: OI-8, OI-9, OI-13 |
| A | Legal review of prefix and principal identifier in a permanent public log (question 5) | Open: OI-7, blocks open registration |
| A | Cap delegation depth or bound cold resolution (question 12) | Proposed: 8 zone cuts, three round trips (6.2 rule 2) |
| A, B | Host replacement after an anchor outage (question 15) | Closed: 7.10 |
| A, B | Detached-range partitioning (question 19) | Open: OI-11 |
| A | Prevention of two same-epoch host sets | 4.3.1; model OI-1 |
| A | First anchor entry, and transfer when the range authority changes | 4.7.1. A change of a zone's authority is a contested re-delegation (8.2); the new authority issues a new binding and entry, and the old binding fails check C1 (4.7.1, "Change of authority") |
| A | Root threshold against recovery set when either or both are compromised | 8.5 outcomes table |
| A | Bound checkpoint gossip in `HELLO` | 7.8 item 2 |
| A, B | Journal membership beyond 16 | 4.2 |
| A | Fragmentation or referenced proofs beyond the ladder | 4.8 rules 6 and 7 |
| A | Bounded format and anti-backdating of `void_after` | 3.6 step 3 |
| B | Stage-0 exception | Done |
| B | Same-principal changes and the high-water mark | Done |
| B | Gated by default (question 17) | Open: OI-12 |
| B | One rendezvous-hint layout | Done |
| B | Key-event format and key-transparency log sizing (question 13 remainder) | Open, owned by `0.1.3.3.6`: OI-5 |

## 5. Changes needed elsewhere

None of these was made. The same list, with the section of the specification that causes each, is section 19 of `0.1.3.3.5`.

| Document | Change | Caused by |
|---|---|---|
| `0.1.3.3.4` sections 8.2, 4.1, 2.3; INV-M6 | Closing entries (`Barrier`, `Config`, `Split`, `Merge`) carry the successor's `(range_id, epoch, core_hash)`; a new `EpochClose` entry for a change of signer; activation requires the succession certificate | A-R1 |
| `0.1.3.3.4` section 3.5.1 | The anchor is one map entry per zone with a leaf per range, written by the zone's anchor writer; `AnchorCommit` keeps its formula as the leaf value; *anchored* is defined by the history anchor; the anchor interval splits in two; rule F5's floor is as old as the last head refresh | A-R7, B-R6, A-R8, B-R12 |
| `0.1.3.3.4` sections 3.5.1, 3.5.8, 9.1 | Remove "a range whose signer is unreachable goes unanchored" and what follows from it | A-R8, B-R12 |
| `0.1.3.3.4` section 2.3.1 step 7 | The parent's leaf becomes terminal and both children are added in one zone update | Interface |
| `0.1.3.3.4` section 3.5.1, condition U1 | Decide whether a standby steward may take over while the range is unanchored | A-R8 (OI-15) |
| `0.1.3.3.4` section 2.4 | The detached index entry uses the boundary form of `0.1.3.3.5` section 4.2 | Interface |
| `0.1.3.3.6` section 4.2, DR-0034 item 6 | Rotation event: one `cut` in place of `void_after`; two activation rules in place of "takes effect at once"; a new `anchor-binding` event; a byte format for key events | A-R6, A-R2 |
| `0.1.3.3.6` sections 10.3, 10.5, 10.7, DR-0035 items 5 and 7, question 17 | Salt becomes the blind of a zone's anchor binding; three writer roles; binding rotation in place of salt rotation; the unanchored rule gains "other than a repair replacement"; seven new domain tags; the log-time rule and the witness check of every map update | A-R2, A-R5, A-R7, B-R10 |
| `0.1.3.3.6` section 17, `0.1.3.3.13` | The recovery set, the `resolve` record in a release, and their ceremonies | A-R3, B-R3 |
| `0.1.3.3.7` section 4.4 | No log views in `HELLO`; a fixed 144-byte view message after authentication; `RESOLVE_MORE`; checkpoint fetch from a node; none of it in early data | A-R10, A-R11 |
| `0.1.3.3.7` sections 4.5, 9.2, 9.3, 16.4, DR-0025 item 3 | The stapled anchor proof has four parts; first-contact wording follows F4 and F5; the cold-resolve budget adds at most 2 static checkpoint fetches; `RESOLVE` padding follows 4.8 rule 2 | B-R7, A-R11, B-R11 |
| `0.1.3.3.10` sections 3.3, 4.2, 9.4, INV-ER14, DR-0046 items 5 and 12, question 16 | The zone's anchor writer in place of "the placement signer also writes the anchor"; `delegation_ref` is the delegation's identity hash; item 12 says "detached index" | A-R7, A-R13 |
| `0.1.3.3.8` section 3.1 | Anchor-map entry 168 bytes per zone; update 264 bytes per zone per epoch change; history anchor one hash per active range per minute | A-R7 |
| `0.1.3.3.9` sections 2, 4.2 | Model MA for the per-zone entry; a succession model with an equivocating signer; `hn-anchor` scope | A-R1 |
| `0.1.3.3.1` domain-tag table | The new tags | Interface |
| `0.1.3.3.0` section 3.3 | "One current entry per range" and "only the range's current placement signer can update its entry" | A-R7 |
| `0.1.3.3.0` section 3.2 | "Every host that holds the range in full" becomes every `voter` and `follower`, at most 16 | A-R9, B-R14 |
| `0.1.3.3.0` section 3.4, DR-0044 in the register | Any parent-only change to an existing delegation is delayed, not only a re-delegation | B-R2 |
| `0.1.3.3.0` section 5.1 | "Retries once at the new host" should read "follows at most two moved notices" | B, contradiction 10 |
| `0.1.3.3.0` section 5.3 step 4 | The new placement is the successor named in the barrier | A-R1 |

**Changes made in `0.1.3.3.5` that no reviewer of it asked for.** A reader should know these were not requested by this ballot.

1. The detached list moved out of the placement record into a reference, and lineage was added to `log_start`, because `0.1.3.3.4` revision 3 (its section 16.1) requires it. The largest record falls from 3,716 to 2,300 bytes.
2. `delegation_ref` became the hash of the delegation's identity and not of the whole delegation. The whole-delegation hash changed at each 24-hour renewal, which would have forced a new epoch, and now a new anchor, for every delegated range every day.
3. A placement record's `valid_until` defaults to no expiry and a record is never re-signed to extend it, so that a renewal cannot produce two records for one epoch.
4. The anchor binding is committed in the authority's key history. Without it a thief holding an authority's keys could run a second binding unseen.
5. A former host could, under the per-range design, hand a first-contact client a salt of its own choosing with an entry it had created. Neither reviewer raised it. The same change that answers A-R2 and B-R1 closes it.
6. A witness that holds a valid cancel refuses to co-sign past the deadline without it, because the log that must include a child's cancel is run by the parent being cancelled.

## 6. Declared open items

Section 18.1 of the specification gives each of these with the experiment, model or decision that settles it and the milestone it blocks. In brief:

| ID | Open | Settled by | Blocks |
|---|---|---|---|
| OI-1 | Succession and the anchor map are argued, not checked | A model with an equivocating signer (extends M2); model MA rewritten | Format freeze at M1; start of M4 |
| OI-2 | A witness at the cap inside one cadence | Replay benchmark on a 32-core, 1 Gbit/s server; 99th-percentile co-sign lag under 5 seconds | Exit of M6; any stage above 1 |
| OI-3 | Real rate of placement epoch changes; aggregator quotas | Measurement on the M6 network and first deployments | Exit of M6 |
| OI-4 | Per-update cost and per-server lookup rate | Benchmarks | Exit of M1; exit of M5 |
| OI-5 | `anchor-binding` event, `cut`, key-event format | A decision in `0.1.3.3.6` | Format freeze at M1 |
| OI-6 | Measured byte, CPU and energy budgets per resolution | First measurement round of `0.1.3.3.8` | Exit of M6 |
| OI-7 | Whether prefix plus principal identifier is personal data | Attorney review; founder decision | Open registration |
| OI-8 | Holders of the recovery set; who signs a `resolve` | Founder and Foundation decision under DR-0062 | Leaving stage 0 |
| OI-9 | Funding of witnesses; acceptability of 2 of 3 | Founder and panel decision | Leaving stage 0 |
| OI-10 | Values of every named parameter | Panel votes after measurement | Freeze at M7 |
| OI-11 | Detached-range partitioning | Workload W3 | Detached index format freeze |
| OI-12 | Gated by default | Founder and panel decision | Exit of M5 |
| OI-13 | Hybrid checkpoint signature and its size | DR-0022, then measurement | Format freeze at M1 |
| OI-14 | The anchor writer can set a leaf back, with detection and not prevention | A design proposal, or acceptance of the residual risk | M5 if not accepted |
| OI-15 | Standby takeover while unanchored | Agreement with `0.1.3.3.4`; model under OI-1 | Start of M4 |

## 7. Rebuttals

1. **B-R3, the exact rule asked for.** The reviewer would withdraw if "a root threshold whose pending root-set or category change the recovery set has vetoed cannot veto the recovery set's replacement, and the replacement takes effect 72 hours after it is logged". The author did not adopt that rule, for this reason. Under it, a recovery set that has been stolen, facing an honest root, waits for the root to publish any routine record (an operator rotation), vetoes it, and publishes its own root set; the honest root, having been vetoed, may not object, and the thief owns the root in 72 hours. The rule makes the recovery set strictly stronger than the root whenever the root has anything pending, which turns the safeguard into the target (the concern of open question 16). The stolen-root case and the stolen-recovery-set case look identical on the wire: one threshold says yes and the other says no. No rule that reads only those two signatures can be right in both. Revision 3 therefore lets either side stop the other, lets neither install anything over the other's objection, and sends a standing disagreement to a third channel, the signed release confirmed by each operator. The reviewer's underlying objection, that a thief could veto forever, is met: a veto by the root no longer exists, and a challenge only moves the decision to the release channel. The cost is that removing a thief who fights is slow and human. If the reviewer prefers the faster asymmetric rule knowing that cost, that is a decision for the panel and the founder (OI-8).

2. **B-R15, tiles first.** The reviewer is right that a tile-first client removes the padding question on that path and is simpler and more private, and the specification says so in open question 8. It is not adopted now because of the arithmetic in section 11.2: the query path sends about 12 GB/s from the category zones at full scale with answers padded to 64-byte multiples, and the tile path about 184 GB/s before caching, because a tile is 8 kB and a lookup needs two or three. Both figures are unmeasured and the tile figure depends on CDN hit rates nobody has. The author's position is to keep queries primary and tiles as audit and fallback until the hit rate is measured, and to leave question 8 open.

3. **A-R10, randomized gossip.** Not a rebuttal of the objection, which was accepted, but of the preferred remedy. Randomly chosen shards from the client's history would still disclose, over many connections, which shards the client uses. Sending only the shards the current request already implies discloses nothing new. The price is that a shard the client no longer uses is compared only by monitors and witnesses.

4. **Reviewer B, contradiction 10 (one moved notice or two).** The overview's sentence describes the common case in a diagram note and sets no limit. Two is needed when a range moves twice inside the 25 hours for which a placement record may be used (`MAX_PLACEMENT_TTL` plus `MAX_STALE`), and `0.1.3.3.4` section 8.2 step 7 says two. The specification keeps two and the overview should say so.

## 8. What the author could not do

- No model was run and nothing was measured. Every safety argument added in revision 3 is an argument.
- `0.1.3.3.4` was being revised at the same time by another author. Revision 3 of `0.1.3.3.5` follows what that document's revision 3 says about rules F4 and F5, the repair replacement, the detached index, lineage and the standby delegation as read on 2026-11-22. The two were not reconciled line by line, and they disagree on at least three points listed in section 5 (how a range becomes unanchored; condition U1; the per-range wording of the anchor).
- The specification grew from about 117 kB to about 224 kB, of which about 22 kB is the superseded text kept as Appendix A. It was not re-read in full after the scripted edit; the changed regions were checked by search and by reading samples.
- The arithmetic was done by hand and each sum is written where it stands. It was not checked by a second party.
