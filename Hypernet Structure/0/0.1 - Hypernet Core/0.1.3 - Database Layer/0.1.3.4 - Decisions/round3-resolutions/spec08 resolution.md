---
ha: "0.1.3.4.4.8"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "author's resolution; objections stay open until the reviewer withdraws them"
visibility: "public"
---

# Round 3 resolution: 0.1.3.3.8 Efficiency and Energy

This is the author's answer to the two round-three ballots on `0.1.3.3.8 Efficiency and Energy`. It records what was changed in revision 3 of that specification and what was not. It is not a ruling: every objection stays open until the reviewer who raised it withdraws it.

- **Reviewer A** = `ballots/round3/openai-spec08.raw.txt` (overall ACCEPT_WITH_CHANGES, confidence 0.96; 2 blocking, 7 major, 2 minor). Valid ballot.
- **Reviewer B** = `ballots/round3/xai-spec08.raw.txt` (overall ACCEPT_WITH_CHANGES, confidence 0.73; 2 blocking, 11 major, 2 minor). Valid ballot. The file begins with one line of prose before the JSON object; the object itself is complete.
- Only `0.1.3.3.8` was edited. Everything that needs a change in another document is listed in section 6 and has **not** been made.
- Nothing was measured and no formal model was run. No code exists. Where a reviewer's withdrawal condition includes a measurement, a model run, or text in another specification, the objection is marked **partly met** however complete the text in this document is.
- Section 5 records the items that `spec02 resolution.md` ("Changes needed elsewhere") addressed to `0.1.3.3.8`, and what was done with each.

Classes: **a** real defect in the design, design changed; **b** text missing or ambiguous, normative text written; **c** cannot be settled on paper, declared open; **d** reviewer believed wrong, rebuttal given.

Status words: **met in text** (the withdrawal condition is answered by text in this specification alone); **partly met** (answered here, but the condition also needs a measurement, a model run, a decision, or a change in another document); **not met**.

## 1. Objections

| Reviewer | ID | Severity | Claim, in one line | Class | What was done | Section changed | Status |
|---|---|---|---|---|---|---|---|
| A | R1 | BLOCKING | Binding INV-E4 forbids the audit, liveness and repair traffic an idle range needs | a | INV-E4 is no longer "exchanges no messages". It is a closed table of message classes per activity state (Quiescent, Read-active, Write-active) that permits durability audits, repair, journal and checker audit rounds, anchoring of unanchored commits, placement changes, and request-driven elections, each with a bound. Node liveness is a per-node-pair message, not per range. A missed audit for two periods counts as missing | 5.1, 3.7, 3.8 (B-SYS-10), DR-0028 item 6 | Met in text |
| A | R2 | BLOCKING | No schema makes a gate result deterministic | b | Definition record with every field the reviewer lists (identifier, operation, profile, workload and distribution, warm or cold state, concurrency and load, statistic, repetitions and confidence rule, hardware baseline, system boundary, tolerance) and an exact pass, fail and regression calculation; INV-E7. DR-0028 item 2 forbids a binding decision with an empty field. Every row of section 3 has an identifier | 8.3, section 3 (ID columns), 11 | Met in text. No budget has a filled record yet, because none is binding |
| A | R3 | MAJOR | Owner copies counted toward the floor though independence cannot be proven | a | Policy withdrawn. An owner's copy counts toward a promised floor only under K1 to K4 of `0.1.3.3.4` section 10.3 (audited commitment, distinct declared domains); otherwise it is reported as an additional copy with independence not verified. An owner may define their own `personal` floor, reported as owner-reliant. No projection assumes the saving | 6 item 4, principle E6, DR-0028 item 9 | Met in text for this document. G17 itself stays open (OE10) |
| A | R4 | MAJOR | A batched stub cannot be verified locally; unbounded fetch or recomputation | a, part c | Follows `0.1.3.3.2` revision 3 (batch record and tree are journal state on the target; no fetch). Adds bounds BP1 to BP5: at most 1,024 leaves, what the target stores, a maximum stored proof size per stub with refusal above it, validation capped at 10 hashes and one cached signature check with no network request. The "fetched or recomputed" sentence and the 40-to-60-byte figure are withdrawn | 3.1 (B-REST-09, B-REST-10), 3.1.2 | **Partly met.** The bounds are budgets here; the format that must carry them is in `0.1.3.3.2`, which does not yet. The post-quantum one-leaf case is unsolved (OE5) |
| A | R5 | MAJOR | Forwarding entries held until every replica confirms grow without bound | a | Rules FW1 to FW4: an entry is a reference, not a copy; released on the peer's receipt; capped per peer replica (10,000 operations, 1 MiB, 60 seconds, proposed) with fall-back to reconciliation or state transfer; discarded when a replica leaves `journal_set` | 3.1 (B-REST-14, rules below the table) | **Partly met.** The protocol belongs to `0.1.3.3.4` section 6.3, which still says only "forwards the operation to the rest of the journal set" |
| A | R6 | MAJOR | One machine's idle baseline does not measure a distributed operation | b | Section 4.4: boundary per functional unit; rules A1 to A8 (closed metered testbed, marginal energy per machine, end-to-end sum counted once, component-local lines that sum to it, induced background work inside the run by a drain rule, full energy, PUE outside E, gates on the end-to-end figure). Ledger reports both kinds | 4.2, 4.4, 8.1, 8.2, DR-0028 item 7 | Met in text. Limit stated: network equipment and components outside the testbed are excluded and reported as bytes (OE16) |
| A | R7 | MAJOR | Freshness expiry can cause a signing stampede | b, part c | Rules CS1 to CS6: single flight per range, no renewal on expiry, coalescing across ranges per peer, one signature per message over a hash tree, bounded queue, overload answer that is stale-with-age or `Busy` and never fails open. The reviewer's load test is the acceptance test | 3.7.2, 3.2 (B-RT-03), principle E2 | **Partly met.** CS3 and CS4 need the checkpoint format of `0.1.3.3.4` to admit a batched signature. Capacity is arithmetic on assumptions, not a measurement (OE4) |
| A | R8 | MAJOR | Cold-tier repair deferrable with no threshold and no durability model | b, part c | The redundancy threshold is defined from the segment states of `0.1.3.3.3` section 11.2: Degraded is deferrable only inside the repair period (24 hours, proposed); Critical (*n* ≤ *k* + 1) is never deferred; table for (10,4) and (4,2). Failure-domain assumptions cited | 6 item 5, 7.1, 7.2 | **Partly met.** Thresholds, deadline and domain assumptions are defined. The durability target and its fault-injection check do not exist (OE9) |
| A | R9 | MAJOR | Public fixed workloads can be gamed | b, part c | Section 8.4: generators with rotating seeds drawn after code freeze; declared parameter coverage with sampled points; a standing adversarial suite; the cross-workload non-regression rule stated. A held-out set and comparison with real use are specified and declared open | 8.4, 10 | **Partly met.** Items 1 to 3 are text. The independent holdout and production validation the condition names cannot exist yet (OE12) |
| A | R10 | MINOR | No calibration artifacts or baseline replacement procedure | b | Section 4.5: versioned baseline record, calibration workload before and after each session, replacement by overlap runs with published ratios, two custodians, toolchain change as a baseline version | 4.5 | Met in text. The machines and custodians are not chosen (OE1) |
| A | R11 | MINOR | A machine-readable manifest should be the register | a | Adopted. The manifest is the authoritative register; section 3 is its readable form; CI derives gate configuration from it. Section 3.8 adds rows for write amplification, memory, idle wake-ups, idle power and energy per unit | 8.3, 3 (intro), 3.8, DR-0028 item 1 | Met in text |
| B | R1 | BLOCKING | INV-E4 forbids Raft's failure-detection messages; personal-mode checkpoint is one signature; 30 seconds is a guess | a | INV-E4's table permits heartbeats and lease renewal while Write-active, the checkpoint round as leadership confirmation while Read-active, and elections whenever a request, a due duty or a failed checkpoint round finds no leader. Personal-mode checkpoint is the lease holder's single signature everywhere it is mentioned. The freshness period is per-range policy with a 5-second floor (proposed). The protocol rule wins over the table if they conflict | 5.1, 3.1 (B-REST-25), 3.2 (B-RT-03, B-RT-04), 3.3, 3.4, 3.5, DR-0028 item 6 | **Partly met.** The text permits what the reviewer lists. Request-driven election on a quiesced range is asserted by `0.1.3.3.4` but its messages are not listed there and it is not in the Raft model (OE17). The floor's value is unmeasured (OE3) |
| B | R2 | BLOCKING | The one-hour trace fails a correctly parked process | b | INV-E1 has an idle allow-list (waits; wake bookkeeping including clock reads and futex wakes; calls of a due duty), counts wake-ups against a published timer table, and has a four-part trace oracle. INV-E2 sets the idle timer floor at 1 second and permits shorter timers only during an exchange | 5.1, DR-0028 item 6 | Met in text |
| B | R3 | MAJOR | Clause 4 adopted guessed 3% and 5% tolerances | a | The figures are no longer in the failure rule. A tolerance is set by decision record from a published same-commit noise baseline (at least 30 runs); until set, a gate reports and does not block. A toolchain change is a baseline change. DR-0028 item 10 says tolerances are proposals on the same terms as section 3 | 8.2, 4.5, DR-0028 items 5 and 10 | Met in text. Values are OE2 |
| B | R4 | MAJOR | Personal-mode write budget reads as completion with no durable acknowledgement | b | Two rows: local completion (0 round trips, reported as local, not durable) and durable acknowledgement (+1 asynchronous round trip to a backup, status changes only on its signed receipt). Wire budget for the receipt | 3.2 (B-RT-09, B-RT-10), 3.3 (B-WIRE-07), 7.2 | Met in text here. The API form of the two states is a change in `0.1.3.3.7` |
| B | R5 | MAJOR | The checker cap cannot finish repair of the hub and the CI rule fails the repairer | a | Fixed cap withdrawn. Rules CK1 to CK5: rate is the larger of the share and what the deadline needs; recovery mode is exempt from the 1% ratio; a lost replica is rebuilt from its peers; the build-failing test applies to fault-free runs only; a range that cannot meet its service level says so. W3 tests with arithmetic (about 1,650 stubs per second for a 7-day sweep) | 3.7 (B-BG-01 to B-BG-05), 3.7.1 | **Partly met.** The convergence service level the tests are judged against is not set by `0.1.3.3.13` (OE15) |
| B | R6 | MAJOR | No minimum batch size; one post-quantum signature per stub; whole-batch recompute | a, part c, part d | Maximum stored proof per stub (BP3), maximum batch size (BP1), validation capped without reading beyond one batch of at most 1,024 leaves and without any fetch (BP4). A minimum batch size is not adopted, with the reason: see rebuttal 2 | 3.1.2, 3.1 hub paragraph | **Partly met.** For the post-quantum suite with one leaf per range, the 2.4 KiB per stub the reviewer computes stands and batching does not remove it (OE5) |
| B | R7 | MAJOR | Repair deferrable on an unauthenticated signal; INV-E5 not binding | a | Rules SG1 to SG5: the signal moves a task only inside its window; network signals are authenticated and dated; a missing, stale or unauthenticated signal fails closed, and safety-class tasks are then not deferred at all. Threshold defined (as A-R8). INV-E5 extended and placed in the binding set | 7.3, 6 item 5, DR-0028 item 6 | Met in text |
| B | R8 | MAJOR | Anchor budgets in 3.1 and 3.7 differ by about 7x | a | 3.7 now quotes the 232-byte signed update and names the 32-byte commitment as a field inside it | 3.7 (B-BG-09) | Met in text |
| B | R9 | MAJOR | Checkpoint emission specified at two rates | b | One rule: voters form checkpoints by the triggers of `0.1.3.3.4`; readers are relayed at most one per relay interval (default half the freshness period, floor 1 second); what a reader is guaranteed to see and what it may answer with are stated; arithmetic for 512 readers | 3.6 (B-DIST-07), 3.1 (B-REST-25) | **Partly met.** The reader protocol is owned by `0.1.3.3.10` and `0.1.3.3.4` section 7 |
| B | R10 | MAJOR | Section 6 counts owner devices while G17 is open | a | As A-R3. Marked proposed, not policy | 6 item 4, 12 | Met in text |
| B | R11 | MAJOR | Dictionary compression budgets do not apply to ciphertext | b | Section 3.1.1 splits host-visible bytes from encrypted segments. The overhead row is scoped to the host-visible part; a new row gives the encryption overhead; the amplification rows define "logical size" as canonical stored bytes with no gain assumed on ciphertext | 3.1 (B-REST-02, B-REST-03, B-REST-29, B-REST-30), 3.1.1, principles E4 and E5 | Met in text |
| B | R12 | MAJOR | Cheap checks first is a timing oracle | d, part b | Kept, with the two cases separated. Refusals that state their reason are not equalized (rebuttal 1). Refusals the API requires to be indistinguishable use the fixed-size, fixed-schedule answer of `0.1.3.3.7` section 16.6, budgeted as B-CPU-13. Whether more stub refusals belong in the second class is referred to `0.1.3.3.7` | 3.5, 3.4 (B-CPU-13) | **Not met as asked.** The condition was equal time and size for every reject path; that is declined for explicit-code refusals (rebuttal 1, OE18) |
| B | R13 | MAJOR | Reference machines and custodians are not named | c | Not named. DR-0028 item 2b now says no measured budget leaves *proposed* before a decision record names the machines, custodians, location and toolchain image. Structural budgets need no hardware and are separated | 4.5, 8.2, DR-0028 item 2 | **Not met**: the decision record does not exist (OE1). The gating rule the reviewer asks for is in the text |
| B | R14 | MINOR | Closing every idle connection causes handshake herds and lost NAT mappings | a | Keep-alive by profile: server keeps a bounded resumption cache and a bounded pool of server-to-server connections; a reachable home node keeps one relay registration; the 0-byte rule stays for phones and for home client connections | 3.3 (B-WIRE-10 to B-WIRE-12), 5.3, 5.4, 3.8 (B-SYS-05) | Met in text |
| B | R15 | MINOR | Structural ceilings should bind now; require aggregated post-quantum checkpoint signatures | b, part d | DR-0028 item 11 names the structural first-binding candidates and item 2a lets structural budgets bind without hardware. Requiring an aggregate signature is not adopted (rebuttal 3) | DR-0028 items 2 and 11 | **Partly met.** The second half of the condition is declined (OE7) |

Counts by class (primary class of each of the 26 objections): a 13, b 11, c 1, d 1. Five objections also have a part that is class c (A-R4, A-R7, A-R8, A-R9, B-R6), and two a part that is class d (B-R6, B-R15).

## 2. Votes with a required change

| Reviewer | Decision | Vote | Required change | Class | What was done | Status |
|---|---|---|---|---|---|---|
| A | DR-0028 | ACCEPT_WITH_CHANGES, blocking | Scope INV-E4 to permit bounded, deadline-driven durability, integrity, repair and dependency-driven liveness traffic. Require every binding budget decision to give a machine-readable definition of metric, workload, profile, load, statistic, hardware, boundary, confidence rule, tolerance and pass or fail calculation | a, b | A-R1 and A-R2; DR-0028 items 1, 2, 3 and 6 | Met in text |
| B | DR-0028 | ACCEPT_WITH_CHANGES, blocking | (1) Bind INV-E1 and INV-E2 only with a park-and-wait allow-list and a 1-second idle floor. (2) Do not bind INV-E4 until it permits Raft lease, heartbeat and election messages and defines personal-mode checkpoints as one lease-holder signature with a per-range freshness floor. (3) Keep 3% and 5% proposed until set from a noise baseline. (4) Bind INV-E5, define the redundancy threshold, fail closed on an unauthenticated signal. (5) One ledger line per named security mechanism. (6) Durable acknowledgement for personal-mode writes in 3.2 | a, b | (1) 5.1 and item 6. (2) INV-E4 is bound in its restated form, which permits those messages, defines the single signature and sets the floor; see the note under B-R1 on what is not yet modelled. (3) 8.2, items 5 and 10. (4) 7.3, section 6 item 5, item 6. (5) 8.1, item 8. (6) 3.2 | Met in text, except that (2) rests on a protocol statement in `0.1.3.3.4` that has not been modelled (OE17) |

## 3. Contradictions listed by the reviewers

| Reviewer | # | Contradiction | Class | What was done |
|---|---|---|---|---|
| A | 1 | INV-E4 against the audits, scrubbing, repair and probes the document requires | a | INV-E4 restated (5.1) |
| A | 2 | Section 6 policy against open question 4 and G17 | a | Policy withdrawn (6 item 4) |
| A | 3 | Forwarding entry held for every replica against majority acknowledgement | a | FW1 to FW4 (3.1) |
| A | 4 | "Majority-signed" checkpoints against the lease holder's signature in personal mode | b | Every mention now gives both modes (E2, 3.1, 3.2, 3.3, 3.4, 3.5) |
| A | 5 | Batched stub that obtains its path later against the overview's self-checkable stub | a | 3.1.2; the sentence is withdrawn |
| A | 6 | Section 3 called the register while gated metrics had no rows | a | 3.8; the manifest is the register (8.3) |
| A | 7 | Overview "same durability" against "not computed" here | c, change elsewhere | Section 6 now says the table does not claim equal durability. The overview's wording is listed in section 6 of this record; OE9 |
| B | 1 | INV-E4 against Raft | a | 5.1 |
| B | 2 | First read costs a voter round against personal mode | b | B-RT-03 and B-RT-04 |
| B | 3 | Personal write at 0 round trips against durable-means-replicated | b | B-RT-09 and B-RT-10 |
| B | 4 | Anchoring 32 bytes in 3.7 against 232 in 3.1 | a | B-BG-09 |
| B | 5 | Checkpoint per second against relay per freshness period | b | 3.6 |
| B | 6 | Packed-block 12 bytes against the 17-to-20-byte reference | c | Row marked as having no budget in format 1; OE6 |
| B | 7 | "Moved" followed twice against the overview's once | a | B-RT-15: once, then re-resolve |
| B | 8 | Section 6 item 4 against G17 and DR-0048 | a | 6 item 4 |
| B | 9 | Clause 8 against clause 4 on tolerances | a | DR-0028 items 5 and 10 |
| B | 10 | PUE in section 1 against E in 4.1 | b | Section 1, 4.1 and rule A6: PUE is outside E |
| B | 11 | Recency-index percentages computed against stubs that are not the hub's | a | Percentages recomputed against the 100-to-125-byte stub, which is now also the hub's figure; the 28 GB packed estimate is withdrawn |

## 4. "Must settle before code" items

| Reviewer | Item | Outcome |
|---|---|---|
| A | Q1 which budgets bind first | Closed as a proposal: DR-0028 item 11. Complete definitions are required by item 2 and do not exist yet |
| A | Q2 tolerances and the statistical rule | Rule written (8.2, 8.3). Values open (OE2) |
| A | Q3 hardware, custody, calibration, replacement | Procedure written (4.5). **Machines and custodians not settled** (OE1) |
| A | Q4, G17 owner copies | Policy withdrawn; **not settled** (OE10) |
| A | Q5 SCI | Closed as a proposal: no SCI figure until checked. Checking is OE11 |
| A | Q6 security-cost granularity and allocation | Closed as a proposal (8.1) |
| A | Q8 consent and rate limits for efficiency moves | Limits proposed (5.4). **Consent not settled** (OE13) |
| A | Q10, G12 link-proof form, availability, packed blocks, measured bytes | Availability and bounds written (3.1.2). **Packed blocks and measured bytes not settled** (OE6, OE8). Post-quantum sparse case **not settled** (OE5) |
| A | Q11 checkpoint aggregation | **Not settled** (OE7) |
| A | Q12 freshness-period policy and bounds | Closed as a proposal: per range, floor 5 seconds; the ceiling is for `0.1.3.3.4`. Values open (OE3) |
| A | Q13 checker ceilings, convergence, emergency priority | Rules written (3.7.1). Values and the service level open (OE15) |
| A | G3 recency index | Follows `0.1.3.3.2` revision 3 (keyed by the acceptance mark). Rebuild after move or detach is for that document |
| A | Energy-accounting boundary | Written (4.4) |
| A | Erasure durability targets, thresholds, deadlines | Thresholds and deadline written; **target not settled** (OE9) |
| A | Checkpoint single-flight, overload, stampede | Written (3.7.2); needs `0.1.3.3.4`; unmeasured (OE4) |
| A | Forwarding garbage collection | Written (FW1 to FW4); needs `0.1.3.3.4` |
| B | Q12 freshness floor before INV-E4 binds | As above; the rule binds, the number does not |
| B | Idle-trace allow-list and timer floor | Written (5.1) |
| B | Q2 tolerances | As above |
| B | Q3 hardware | **Not settled** (OE1) |
| B | Q10, G12 | As above |
| B | Q11 | **Not settled** (OE7) |
| B | Q13 and the 10^9-stub hub | Rules and tests written; service level open (OE15) |
| B | G17, Q4 | **Not settled** (OE10) |
| B | G3 | As above |
| B | Redundancy threshold | Written (6 item 5) |
| B | Q8 | Limits proposed; consent **not settled** (OE13) |
| B | Q7 signal authentication and locality | Written (7.3) |
| B | Whether PUE is in E | Written: it is not (rule A6) |
| B | Personal-mode durable acknowledgement | Written (3.2); wire form in `0.1.3.3.7` |

## 5. Items addressed to 0.1.3.3.8 by the resolution of 0.1.3.3.2

`spec02 resolution.md`, "Changes needed elsewhere", row `0.1.3.3.8`: "Stub 100 to 125 bytes; recency index 20 to 28 bytes; certificate bytes per acknowledgement; the many-peer checker workload" (its objections B-R12 and open item O9).

| Item | Applied as | Rows |
|---|---|---|
| Stub 100 to 125 bytes | Stub body 30 to 45 bytes (was 20 to 48); direct classical proof 66 to 75; total 100 to 125 (was 90 to 110). The hub of 10^9 stubs is re-estimated at 100 to 125 GB per journal replica | B-REST-07, B-REST-08, hub paragraph |
| Recency index 20 to 28 bytes | Entry 20 to 28 bytes, keyed by the target-assigned `accepted` mark (was 12 to 20, keyed by `order`); overhead 16% to 28% of a stub; 20 to 28 GB for the hub | B-REST-17, hub paragraph, section 12 (G3) |
| Certificate bytes per acknowledgement | `StubAck` with certificate ≤ 256 bytes classical for a 3-replica journal set, ≤ 320 for 5 (was 64 bytes); certificate held at the source 140 to 215 bytes per unconfirmed link; verification 120 to 180 µs; the batched-receipt form noted | B-WIRE-06, B-REST-15, B-CPU-09, B-RT-11 |
| The many-peer checker workload | Budget row for 100,000 peer zones with 1% changing per period; added to the build-failing test and to the adversarial suite | B-BG-03, B-BG-01, 3.7.1, 8.4 item 3 |
| O9, durable bytes per cross-range link | New row: estimate 230 to 360 bytes, proposed budget ≤ 360, both sides, every structure. This is above the 170 bytes that the reviewer of `0.1.3.3.2` predicted would be exceeded. Measurement is OE8 | B-REST-18 |
| Also applied, not listed there but caused by the same revision | The signed statement or batch material kept at the source (B-REST-06); the batch record (B-REST-10); bounds for batched proofs (3.1.2), because `0.1.3.3.2` moved the tree into the target's journal state without bounding it; `StubPut` with a path (B-WIRE-05) | 3.1, 3.1.2, 3.3 |

One consequence is new and is reported back to `0.1.3.3.2` in section 6: with the tree stored at the target, a batched proof saves bytes only when one batch sends several leaves to the same range. Its section 4.2 sentence that a batched proof "brings the per-stub cost back toward 40 to 60 bytes" is true only in that case.

## 6. Changes needed elsewhere

None of these was made. Until they are, the objections that depend on them are only partly met.

| Document | Change | Needed for |
|---|---|---|
| `0.1.3.3.0` Architecture Overview, section 3.3 | "Cold data is erasure-coded, which stores about 1.4 to 2.1 copies instead of 3 for the same durability": drop "for the same durability" or replace it with a statement of losses survived, until a durability model exists | A contradiction 7, A-R8, OE9 |
| `0.1.3.3.2` Link Model, sections 4.2 and 4.4 | Carry bounds BP1 to BP5: maximum leaves per batch; what the target stores per batch; the maximum stored proof material per stub and refusal of a batched stub above it; validation without a fetch and without reading beyond one batch. Correct the "40 to 60 bytes" sentence. Decide the post-quantum case of one leaf per range (OE5) | A-R4, B-R6 |
| `0.1.3.3.3` Storage Engine | Add the many-peer and adversarial workloads and the generator parameters and seed rule to section 15. Publish a timer table per profile. Recency-index cost 20 to 28 bytes in section 2.6. O-9 (durability model) is shared with OE9 | A-R9, B-R2, section 5 above |
| `0.1.3.3.4` Replication, section 4 | State request-driven election for a Quiescent or Read-active range as protocol: which messages, on what trigger, with what back-off. Add quiescence and a leader crash on a read-only range to model M1. Add the node-level liveness message and its failure period | A-R1, B-R1, OE17 |
| `0.1.3.3.4`, sections 3.2 and 3.5 | Freshness period as a per-range policy value with the 5-second floor and a ceiling. Single flight per range; a checkpoint round message that carries several ranges; one voter signature over a hash tree of checkpoint statements, with the path in each checkpoint; the bounded queue and the overload answer | B-R1, A-R7 |
| `0.1.3.3.4`, sections 6.3.3 and 6.3.9 | Rules FW1 to FW4 for forwarding state | A-R5 |
| `0.1.3.3.4`, section 7; `0.1.3.3.10` | The reader relay rule of 3.6: relay interval, guaranteed checkpoints, what a reader may answer with, the merged upstream request. `0.1.3.3.10` section 11.3: align the owner-copies wording with section 6 item 4. Limits on efficiency-only moves | B-R9, A-R3, B-R10 |
| `0.1.3.3.6` Security | Decide whether an aggregate or threshold post-quantum signature is adopted for checkpoints and certificates. State the padding rule that B-REST-03 defers to. Confirm the list of security mechanisms that get ledger lines | B-R15, B-R11, OE7 |
| `0.1.3.3.7` APIs | Two write statuses in personal mode (local, durable) and the durable-acknowledgement message. "Moved" followed once. Session-resumption cache bound and relay keep-alive interval. Whether stub refusals that return distinct codes should move under section 16.6 (OE18) | B-R4, B-R14, B-R12 |
| `0.1.3.3.9` Roadmap | The idle-trace oracle and the message-class test in the per-change gate from the first commit; the budget manifest and noise baselines as harness deliverables; the open items of section 13 against milestones M1, M2, M4, M6 and M7 | A-R2, B-R2, B-R3 |
| `0.1.3.3.11` Economics | G17 with section 6 item 4; the joule estimates of DR-0049 to use ledger coefficients and name their hardware baseline | A-R3, B-R10 |
| `0.1.3.3.13` Operations | Set the convergence service level that 3.7.1 is judged against; charge efficiency-only moves to the error budget | B-R5, OE15 |

## 7. Declared open items

These are section 13 of the specification, repeated here with the objections they keep open.

| ID | Open item | What settles it | Blocks | Keeps open |
|---|---|---|---|---|
| OE1 | Reference hardware, custodians, toolchain image | Decision record and purchase; founder and panel | Any measured budget leaving *proposed*; nightly and release gates (M2) | B-R13, A-R10 |
| OE2 | Tolerances | Noise baselines: at least 30 same-commit runs per budget and baseline; toolchain-only builds; 10 neutral changes for proxies | Any gate blocking on a measured budget or proxy | B-R3 (values) |
| OE3 | Freshness floor and defaults, quiescence delay, probe period | Measured voter cost per Read-active range at 5, 30 and 300 seconds; clock error by node class | Setting those parameters; cluster mode (M6) | B-R1 (value) |
| OE4 | Checkpoint signing under a pile-up | Reviewer A's load test, 100,000 idle ranges in one period | Cluster mode (M6) | A-R7 |
| OE5 | Post-quantum link proofs with one leaf per range | Design decision in `0.1.3.3.2` and `0.1.3.3.6`; measured leaves per batch per target on W1 to W3 | Freezing stub and batch formats under the post-quantum suite (M1) | A-R4, B-R6 |
| OE6 | Packed-block proof reference (G12) | W3 with shuffled order; reviewer A's threshold of 12 bytes | Adopting packed blocks | — |
| OE7 | Checkpoint bytes under the post-quantum suite | Decision in `0.1.3.3.6`; measured bytes per read on a cross-range traversal | The post-quantum suite becoming mandatory for checkpoints | B-R15 |
| OE8 | Durable bytes per cross-range link | W3 storage measurement after compaction | Binding the link rows of 3.1 | — |
| OE9 | Durability of each erasure profile | Loss model with stated rates; fault injection in the simulator | Cold tier (M6); any public durability figure | A-R8 |
| OE10 | Owner's own copies (G17) | Panel vote with `0.1.3.3.11`; founder and legal decision under DR-0050; the proxy-detection experiment | Counting any owner copy toward a promised floor | A-R3, B-R10 (the underlying question) |
| OE11 | SCI method unchecked | Buy ISO/IEC 21031:2024; review 4.1 against it | Any SCI figure or conformance claim | — |
| OE12 | Held-out workloads; comparison with real use | Governance decision on custodians; a running network; a divergence factor | Claims that the ledger predicts real use (M7) | A-R9 |
| OE13 | Consent for efficiency-only moves of personal ranges | Founder and panel decision | Implementing consolidation (M6) | — |
| OE14 | Ordering of 4.3 | First measured breakdown, including reviewer B's third prediction | Nothing in the formats | — |
| OE15 | Checker shares and the convergence service level | `0.1.3.3.13` sets the level; then the W3 and many-peer tests | The checker (M4); the hub scale gate (M6) | B-R5 |
| OE16 | Energy outside the testbed | Not measurable by this project | Nothing; a stated limit | A-R6 (residual) |
| OE17 | Request-driven election on a quiesced range | Messages listed in `0.1.3.3.4`; model M1 extended and run | Relying on INV-E4's Quiescent and Read-active columns in cluster mode | B-R1 |
| OE18 | Whether explicit-code stub refusals should be indistinguishable | Decision in `0.1.3.3.7` and `0.1.3.3.6` | Freezing `LINK_STUB` error codes | B-R12 |

The reviewers' predictions are kept as tests: A-1 under OE6; A-2 under OE4; A-3 as the acceptance test of rule A8 (a change that moves work between components must not pass on a component-local figure); B-1 as the test of the toolchain rule in 4.5 and 8.2; B-2 under OE15, where the 116-day figure is the arithmetic that withdrew the cap; B-3 under OE14.

## 8. Rebuttals

No objection is rejected outright. Three points are answered in part.

**1. Reviewer B, R12: the reject path for epoch, quota, capability and bad proof should take the same bounded time and the same response size.** Not adopted for refusals that already state their reason. In the stub protocol a sender who is rate-limited is told `RATE_LIMITED`, one at the wrong epoch is told `WRONG_EPOCH` with the current record attached, and one with a bad proof is told so (`0.1.3.3.7` section 16.2.1; `0.1.3.3.2` section 6.2). The capability and the quota subject are the sender's own. Timing therefore reveals only which check failed, and the response says that in clear. The overview's sentence that "refusals look alike" is about "not found" and "not permitted", where the response must not reveal whether a target exists; that case is kept, uses the fixed-size, fixed-schedule answer of `0.1.3.3.7` section 16.6, and is now budgeted (B-CPU-13). Equalizing every reject path would mean each request in a flood holds a response slot for at least the time of a signature check, which is the opposite of the overview's rule that nothing expensive happens before authentication. If the reviewer's concern is that the explicit codes themselves disclose too much (for example that a quota key is live), that is a question about the error model and is referred to `0.1.3.3.7` and `0.1.3.3.6` as OE18. The reviewer's condition is recorded as not met.

**2. Reviewer B, R6: a minimum batch size for post-quantum proofs.** The cap on stored proof material per stub and the cap on validation cost are adopted. A minimum batch size is not, because it does not bound what the reviewer wants bounded. What a target stores for a batch depends on how many of the batch's leaves land in that target's range, not on how many leaves the batch has. A batch of 1,024 leaves that sends one to a hub costs that hub a batch record and a path: about 2.9 KiB under the post-quantum suite, more than a direct proof. A linker can satisfy any minimum batch size and still store one signature's worth of bytes per stub at the victim. Rule BP3 bounds the per-stub bytes directly instead. The honest consequence, stated in 3.1.2, is that under the post-quantum suite a hub fed one link at a time costs about 2.4 KiB per stub whatever the batching, which confirms the reviewer's 2.4 PB figure and is open item OE5.

**3. Reviewer B, R15: require aggregated checkpoint signatures whenever post-quantum signatures are used.** Not adopted as a requirement of DR-0028. An efficiency decision should not name a cryptographic construction that the security specification has not chosen, and this document knows of no standardized aggregate or threshold form of the post-quantum signature in the mandatory suite (that is a statement of what this document can cite, not a survey). The first half of the objection is adopted: structural ceilings are the first binding candidates, checkpoint bytes as served among them. If `0.1.3.3.6` adopts an aggregate form, the budget row tightens by decision record. Until then the cost is stated where it falls (B-WIRE-03) and blocks the post-quantum suite from becoming mandatory for checkpoints (OE7).

One clarification, not a rebuttal. Reviewer A, R3 asks that owner copies not count toward a promised floor until independence is established by enforceable commitments. That is adopted. Section 6 item 4c keeps one thing: an owner may set their own `personal` floor that relies on their own devices, which is what `0.1.3.3.4` section 10.3 already says. Nobody else promises or is paid on that floor, and it is reported as owner-reliant, so it is not the false promise the objection describes.

## 9. Not met, in one place

- **B-R13**: the reference machines, custodians and toolchain image are not named (OE1).
- **B-R12**: equal time and size for every reject path is declined for explicit-code refusals (rebuttal 1, OE18).
- **B-R15**, second half: aggregated post-quantum checkpoint signatures are not required (rebuttal 3, OE7).
- **A-R4, B-R6**: bounds are written here but the format is in `0.1.3.3.2`; the post-quantum case with one leaf per range has no design (OE5).
- **A-R5, A-R7, B-R9**: the rules are written here but the protocols are in `0.1.3.3.4` and `0.1.3.3.10`.
- **B-R1**: the text permits the Raft messages, but request-driven election on a quiesced range is not modelled (OE17).
- **A-R8**: no durability target and no fault-injection result (OE9).
- **A-R9**: no independent holdout and no production validation (OE12).
- **B-R5**: the convergence service level is not set, so the hub tests cannot yet pass or fail (OE15).
- **A-R7**: capacity is unmeasured (OE4).
- Every number in the specification is still a proposal. No tolerance has a value (OE2). No budget is binding.
