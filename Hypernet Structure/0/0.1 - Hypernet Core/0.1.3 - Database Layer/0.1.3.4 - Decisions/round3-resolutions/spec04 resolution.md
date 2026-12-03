---
ha: "0.1.3.4.4.4"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "author's resolution; objections stay open until the reviewer withdraws them"
visibility: "public"
---

# Round 3 resolution: 0.1.3.3.4 Replication, Consistency and Migration

This is the author's answer to the two round-three ballots on `0.1.3.3.4`. It is not a verdict. Every objection stays open until the reviewer who raised it withdraws it.

- **Reviewer A** is `ballots/round3/openai-spec04.raw.txt`: overall REJECT, 11 blocking and 3 major objections.
- **Reviewer B** is `ballots/round3/xai-spec04.raw.txt`: overall ACCEPT_WITH_CHANGES, 8 blocking and 7 major objections.
- The specification is now revision 3. Only that one file was edited. Section numbers below refer to it.

**Classes.** (a) real defect in the design, design changed. (b) text missing or ambiguous, normative text written. (c) cannot be settled on paper, declared as an open item with what settles it. (d) reviewer believed wrong, design kept, rebuttal given.

**One caveat that applies to every row marked "met".** Revision 3 adds protocol text and safety arguments. None of the formal models that section 13.1 requires has been written or run (open item OI-16). "Met" below means the normative text now says what the reviewer asked for. It does not mean the text has been shown correct.

## 1. Objections

| Reviewer | Id | Severity | Claim | Class | What was done | Section changed | Met? |
|---|---|---|---|---|---|---|---|
| A | R1 | BLOCKING | A current quorum can re-certify an old index with a new validity window and have it reported as Current | a | A checkpoint signature now attests the signer's highest known committed position as of `issued_at`. Checkpoints are formed only by a leader that has confirmed its term after choosing `issued_at`, at its commit index; voters sign under conditions V1 to V6. No key may sign a later checkpoint for a lower position (INV-RL10), and two such are transferable proof. New client rule F5 rejects a position below the latest anchored index, and the anchor is re-checked once per anchor bound. The fault assumptions are stated in a two-row table: the 35-second bound holds for protocol-following voters; against a dishonest majority only the anchored floor and position tokens hold | 3.2, 3.2.1, 3.5.3, 3.5.4, DR-0039 items 1, 3, 4 | Met on paper. The residual is stated, not removed: a dishonest majority can still serve state as old as the latest anchor |
| A | R2 | BLOCKING | F4 lets a compromised placement signer bypass the epoch-change anchor | a | The forward chain is deleted. F4 requires the latest witnessed anchor to commit to exactly the checkpoint's epoch and placement hash. An anchor for any other epoch fails | 3.5.1, 3.5.3, 8.6, DR-0039 item 3 | Met |
| A | R3 | BLOCKING | `accepted_at` is replica-local, so journal state and digest cannot converge | a | The record is split into a convergent part and local annotations. `accepted_at` is a local annotation, outside the digest. The merge rule is now three total orders, with a deterministic rule at equal revision. The digest is defined field by field | 6.3.1, 6.3.4, INV-RX3 | Met |
| A | R4 | BLOCKING | A tombstone dropped after 30 days lets an old queued put resurrect a deleted link | a | A tombstone is compacted to a permanent revision floor and never dropped while the target object exists (INV-RX9). Acceptance check A6 counts a floor as stored. Compaction does not change the digest | 6.3.3, 6.3.6 | Met. The storage cost is unmeasured (OI-5) |
| A | R5 | BLOCKING | No transition deactivates an active stub on refusal or withdrawal | a | Effective state is a function of the record, rows E1 to E6. Row E2: a governing refusal or withdrawal makes the record `inactive`, returned by no query, not counted, fields not served. INV-RX7 reworded to say this | 6.3.1, 6.1, INV-RX6, INV-RX7 | Met |
| A | R6 | BLOCKING | Lease takeover allows two equal-numbered holders; widening operations take effect before a fork is detected | a | A lease is valid only with a certificate of grants from a majority of the followers. A follower grants at most one lease per number (rule G1), so at most one certificate per number exists (INV-P10). Access-widening operations take effect only under a quorum-receipted checkpoint (INV-P12), which at most one branch can obtain | 5.1, 5.2, 5.2.1, 5.2.2, 5.6, DR-0011 items 3 and 6 | Partly. Met for ranges with at least one follower. Not met for a range with no follower, which needs a key-history event not yet defined (OI-11). One sub-point is rebutted (section 5) |
| A | R7 | BLOCKING | Future-dated requests outlive their dedup state and can be applied again | a | Rule D1 bounds `issued_at` on both sides against log time. Trimming rules D5 and D6 keep replay state for every request D1 could still accept (INV-RL12). Replicas refuse entries whose log time is ahead of their clock (INV-RL11) | 3.1, 3.3 | Met |
| A | R8 | BLOCKING | The RAMP-style protocol does not give atomic visibility under partial commit | a | The option is withdrawn from the first version. Section 6.4 is kept as a non-normative record with the list of what must be specified and modelled (M10) before it is proposed again. DR-0012 item 4 rewritten | 6.1, 6.4, DR-0012 item 4 | Met by removing the claim |
| A | R9 | BLOCKING | The audit cannot establish that counted cold replicas are independent copies | c, with b | Passing the audit alone no longer makes a copy count: conditions K1 to K4 add a signed failure-domain commitment and distinct declared domains. The text states that the floor is an audit standing, not a proof of independent copies. Bulk-read drills raise the cost of proxying | 10.3, INV-D1, DR-0015 items 2 and 3 | **Not met in full.** The reviewer asked for a tested mechanism that detects proxy-only replicas within the durability service level. None is specified and none has been tested (OI-7) |
| A | R10 | BLOCKING | Split and merge lack a crash-safe publication and journal-transfer protocol | b | Full protocol written: fence entry, seal quorum, deterministic partition table, confirmation, one signed bundle that publishes all successors, activation, anchoring, redirect; a state table; a failure table for every step; rules for position tokens, client positions and requests in flight; inherited idempotency tables | 2.3.1 to 2.3.6, 3.3 rule D7, INV-G9 to INV-G11, DR-0010 item 3 | Met on paper. Model M8 must check exactly this |
| A | R11 | BLOCKING | "Every journal member stops at the instant the barrier commits" is unrealizable | a | A barrier is complete only when its entry is committed and a seal quorum exists (INV-M9). Replicas seal as each learns of the barrier; a replica signs no receipt after its seal (INV-RX11). The intersection argument that every acknowledged operation is in the union is written out as four steps | 6.3.5, 8.1, 8.2 step 3, 8.6, DR-0045 item 1 | Met on paper |
| A | R12 | MAJOR | No accepted byte, signature, CPU or energy budget for checkpoints and anchors at scale | c | Declared as OI-1 with the capacity model and load test that settle it. One estimate is given and marked unverified. Batched anchor updates are proposed and need a change in `0.1.3.3.5` | 13.1, 17.1 | **Not met.** No model, no measurement |
| A | R13 | MAJOR | Recovery can be unbounded or circular | c, with b | A recovery table states each path, its dependency and its bound. Two circular cases are removed: a failed host can be replaced while unanchored (3.5.1), and a move whose targets died can be cancelled by the signer (8.5). A range may be fenced only if a fallback signer exists | 3.5.1, 8.2 step 1, 8.5, 9.1 | **Not met in full.** Three rows have no bound and say so; nothing is tested; the 72-hour single-device fork delay is a pending decision (OI-8) |
| A | R14 | MAJOR | Omit unsafe unfence and the cross-range option from the first version | a | Both withdrawn from the first version. A fallback signer is required before a barrier | 6.4, 8.2 step 1, 8.5, DR-0012 item 4, DR-0045 item 5 | Met, with one difference: the requirement is a fallback signer (the authority when a delegation is in force, or a standby re-homing delegate otherwise), not a re-homing delegate in every case |
| B | R1 | BLOCKING | A stolen placement signer can present an unanchored epoch as Current by chaining from an older anchor | a | Same change as A-R2 | 3.5.3 | Met |
| B | R2 | BLOCKING | Two stale negative answers tombstone a live stub that cannot be restored at the same revision | a | An absence report is usable only if its checkpoint is Current under F1 to F5 and its position is at or after the stub's `sender_proof` (conditions C1 to C3). Two usable reports produce an orphan mark, not a tombstone; the revision is unchanged. A put with a presence report later than the mark restores the stub at the same revision (A6, INV-RX12) | 6.3.1, 6.3.3, 6.3.7 | Met |
| B | R3 | BLOCKING | The source trusts one replica's word that a stub is accepted | a | `Accepted` is the set of signed receipts from a majority of the journal set. The source verifies them before recording acceptance, before it stops repairing a removal, and before `LinkActive` (INV-RX10) | 6.3.4, 6.3.9, 6.1, DR-0042 item 3 | Met. Cost unmeasured (OI-6) |
| B | R4 | BLOCKING | A takeover that reaches only a stale follower starts below a replicated write | a | A takeover needs grants from a majority of followers for one position `T`, and `T` is at or above every receipt of every granting follower (rule G3, INV-P6). INV-P6 and DR-0011 item 5 no longer claim more than that. The takeover-safe threshold is defined, and a write below it keeps its content but may be reordered (INV-P11) | 5.1, 5.2.1, DR-0011 items 4 and 5 | Met. Note the claim was narrowed as well as the mechanism strengthened |
| B | R5 | BLOCKING | INV-F3 forbids using a branch-only revocation while Restricted | b | INV-F3 rewritten: three valid inputs for a decision to grant, the third being the restricted permission set; and negative information is always applied whatever the freshness outcome | 3.5.7 (INV-F3), 5.6, DR-0039 item 5 | Met |
| B | R6 | BLOCKING | Dropping a tombstone lets a delayed put recreate a deleted link | a | Same change as A-R4. M3's property is restated to include compaction | 6.3.6, 13.1 | Met |
| B | R7 | BLOCKING | The cross-range protocol sticks when a move barrier lands between prepare and commit | a | Same change as A-R8: removed from the frozen text | 6.4, DR-0012 item 4 | Met |
| B | R8 | BLOCKING | Cluster-mode forks are sent to a contract whose write path is a device log | b | New section 5.6.1: detection, a behavior table for a Restricted cluster replica (mergeable requests held uncommitted in a held queue, non-mergeable refused, revocations enforced at once), the resolving key (the range authority's principal key), resolution steps and a failure table. Unsafe unfence, the main cause, is also withdrawn | 5.6.1, 8.5, DR-0011 item 7 | Met on paper. The section is new and unreviewed, and `0.1.3.3.6` does not yet define the cluster resolving key |
| B | R9 | MAJOR | A former replica's acknowledgement can be treated as success | b | INV-F4: a client reports a write successful only after verifying a checkpoint that covers it under F1 to F3, and F4 and F5 where required; otherwise it retries with the same key | 3.5.7 (INV-F4), 4.2, 8.6, DR-0039 item 6 | Met |
| B | R10 | MAJOR | The text both allows and forbids the authority to sign the descriptor that replaces a signer | b | One rule: the authority signs exactly the descriptor of an epoch that installs, replaces or removes a placement signer, and no other placement record while a delegation is in force | 2.1, INV-G5, DR-0010 item 2 | Met. A standby-delegation clause was added that the reviewer did not ask for; `0.1.3.3.5` must confirm it |
| B | R11 | MAJOR | Re-signing the parent descriptor for a detached split is a second descriptor for one epoch | a | The list of detached ranges is now a separately signed detached index with its own counter, following the serving-set pattern. No parent epoch change and no entry by the parent's orderer. This also removed a contradiction with INV-G7 that the reviewer did not raise | 2.1, 2.4, 3.2 (`detached_head`), INV-G2, INV-G6, INV-G7 | Met here. `0.1.3.3.5` section 4.2 still has the list inside the descriptor |
| B | R12 | MAJOR | Leaf readers cannot serve Current once tree lag exceeds the validity period | b, with c | Checkpoints are distributed outside the log tree. A reader attaches a checkpoint only if it has applied through its index (INV-S1). A lag budget is stated (2 seconds per hop, depth 6). A reader that is behind answers `Behind` or Stale | 7, 3.5.1 parameters, DR-0039 item 8 | Met on paper. The budget is a proposal; the reviewer's prediction is adopted as a test (OI-4) |
| B | R13 | MAJOR | One hour without an anchor freezes replacement of a failed host | a | A repair replacement is permitted while unanchored under conditions U1 to U4. The new epoch is not Current to clients that need F4 until anchored, as the reviewer specified | 3.5.1, 9.1 | Met. Consequence stated: verified service on that epoch waits for the witnessed log (OI-3) |
| B | R14 | MAJOR | A host can pass the audit by fetching, so audited replicas can be one disk | b | The decision text now states that a passed challenge is a spot check a host can satisfy by fetching, and that the floor is an audit standing | 10.3, INV-D1, DR-0015 item 3 | Met as this reviewer worded it. Reviewer A asked for more on the same point (A-R9) |
| B | R15 | MAJOR | A shared author identity makes the second device's folded entries stale | a | The idempotency key is `(author_key, client_seq)`; each device or delegate key has its own sequence per range. Folded device entries are exempt from the time window and protected by a per-device mark that is never trimmed | 3.1, 3.3 rule D8, DR-0011 item 9 | Met |

**Counts by class (29 objections):** a = 19, b = 7, c = 3, d = 0 (one sub-point of A-R6 is rebutted; see section 5).

## 2. Votes with a required change

| Reviewer | Decision | Vote | Required change | Answered by | Status |
|---|---|---|---|---|---|
| A | DR-0010 | ACCEPT_WITH_CHANGES, blocking | Crash-safe split and merge state machine | A-R10 | Text written; model M8 not run |
| A | DR-0011 | REJECT, blocking | Quorum-certified fencing; no widening before certification; replay protection | A-R6, A-R7 | Done for ranges with a follower; zero-follower case open (OI-11) |
| A | DR-0012 | REJECT, blocking | Remove 6.4 or specify it | A-R8 | Removed from the first version |
| A | DR-0015 | REJECT, blocking | Define the evidence and failure-domain conditions for counting, and test against colluding proxies | A-R9 | Conditions defined. **Test not done; detection mechanism not provided** |
| A | DR-0039 | REJECT, blocking | Bind checkpoints to a confirmed head; reject below the anchor; exact-epoch anchor | A-R1, A-R2 | Done |
| A | DR-0042 | REJECT, blocking | Canonical journal state; refusal and withdrawal transitions; permanent revision floor | A-R3, A-R4, A-R5 | Done |
| A | DR-0045 | ACCEPT_WITH_CHANGES, blocking | Barrier completion through a seal quorum, modelled with the corrected journal | A-R11 | Text done; model M2 not run |
| B | DR-0010 | ACCEPT_WITH_CHANGES | Authority signs exactly the signer-changing epoch; detached list as a new epoch or a separate object | B-R10, B-R11 | Done (separate object chosen) |
| B | DR-0011 | ACCEPT_WITH_CHANGES, blocking | Majority-signed `T`; Restricted permission rule; per-device high-water | B-R4, B-R5, B-R15 | Done |
| B | DR-0012 | ACCEPT_WITH_CHANGES, blocking | Remove 6.4 from the frozen decision | B-R7 | Done |
| B | DR-0015 | ACCEPT_WITH_CHANGES | State that a challenge is a spot check and the floor an audit standing | B-R14 | Done |
| B | DR-0039 | ACCEPT_WITH_CHANGES, blocking | Exact-hash F4; INV-F3 admits the fork rule; tree-lag bound | B-R1, B-R5, B-R12 | Done; lag bound unmeasured |
| B | DR-0042 | ACCEPT_WITH_CHANGES, blocking | Majority receipts verified by the source; tombstone only on a Current covering answer; permanent revision high-water | B-R3, B-R2, B-R6 | Done |
| B | DR-0045 | ACCEPT_WITH_CHANGES, blocking | Cluster Restricted path; client write-success rule | B-R8, B-R9 | Done; 5.6.1 is new and unreviewed |

## 3. Contradictions listed in the ballots

| Reviewer | # | Contradiction | Class | What was done | Section |
|---|---|---|---|---|---|
| A | 1 | 3.5.1 requires an epoch-change anchor; F4 permitted a chained earlier anchor | a | Chain removed | 3.5.3 |
| A | 2 | `accepted_at` replica-specific against INV-RX3 and INV-M7 | a | Local annotation, outside the digest | 6.3.1 |
| A | 3 | INV-RX7 against a merge rule with no removal transition | a | Row E2; INV-RX7 reworded to effective state | 6.3.1, 6.3.4 |
| A | 4 | "Stop at the instant the barrier commits" | a | Seal quorum | 6.3.5, 8.2 |
| A | 5 | DR-0012 item 2 against detached inbound ranges | b | Item 2 now states the exception | DR-0012 item 2 |
| A | 6 | "A fork can never widen access" against restriction only after proof | a | INV-P12 covers the time before detection | 5.2, 5.6 |
| A | 7 | The 35-second bound against a majority that may withhold or fork | b | Two-row assumption table; both bounds in DR-0039 item 4 | 3.2.1, 3.5.4 |
| B | 1 | F4 forward chain against the overview and 8.6 | a | As A-1 | 3.5.3 |
| B | 2 | INV-F3 against the fork revocation rule | b | INV-F3 rewritten | 3.5.7 |
| B | 3 | "Authority signs neither" against INV-G5 | b | One rule | 2.1, INV-G5 |
| B | 4 | INV-G2 against re-signing the parent descriptor | a | Detached index | 2.4 |
| B | 5 | M3's no-resurrection property against tombstone expiry | a | Permanent floor | 6.3.6 |
| B | 6 | DR-0011.5 and INV-P6 against "highest among those that answered" | a | Lease certificate; INV-P6 restated | 5.2.1 |
| B | 7 | Section 17 marked open question 1 answered by 2.4; it is not | b, then c | Status line corrected. The size target is stated to yield to a single object. The question itself stays open (OI-9) | 2.3, 17, 17.1 |
| B | 8 | 8.2 step 3 cited INV-RL9 for an exception INV-RL9 forbade | b | The final checkpoint is defined as the last one signed and as the act of sealing | 3.2, INV-RL9 |
| B | 9 | Section 16 and gap G9 described an overview that had already been amended | b | Both rows marked closed against overview revision 4 | 16, 17 |

## 4. Must settle before code

| Reviewer | Item | Class | Disposition |
|---|---|---|---|
| A | Open question 9: serializable multi-range transactions; 6.4 | c | 6.4 withdrawn. Neither is in the first version. OI-12 |
| A | Open questions 13 to 15: checkpoint aggregation, anchor topology and capacity, time source | c | OI-1 and OI-2. An interim rule for the time source is adopted in F3 |
| A | Open question 16: personal-mode journal replica count | c | The receipt count is now visible to the source. The decision is OI-10 |
| A | Open questions 17 and 18: unsafe unfence; resurrection after tombstone collection | a | Unsafe unfence withdrawn (8.5). Permanent floor (6.3.6) |
| A | Open questions 20 and 21: re-homing during witness outage; post-fork rotation | a, c | Question 20 answered by the repair replacement. Question 21 is OI-8 |
| A | Open question 10 and gap G17: cold parameters, failure domains, owner devices | c | OI-7. Interim rule in 10.3 so that INV-D1 can be implemented |
| A | Gap G4: detached-range partitioning | c | OI-14 |
| A | Gap G9: adopt or reject the highest-revision journal model | b | Closed against overview revision 4; voted as DR-0042 |
| A | Gap G13: checker peer key and reconciliation method | c | OI-15. Needs `0.1.3.3.2` and `0.1.3.3.3`; blocks the definition of `state_root` |
| A | Undeclared: checkpoint signers' head attestation and fault assumptions | a | 3.2.1 |
| A | Undeclared: `accepted_at` determinism | a | 6.3.1 |
| A | Undeclared: split and merge publication, fencing, journal transfer, tokens | b | 2.3 |
| A | Undeclared: future-time bound and replay rule that survives trimming | a | 3.3 |
| A | Undeclared: how a withdrawal transforms an active record | a | 6.3.1 row E2 |
| A | Undeclared: partial-commit recovery, reader behavior and collection for 6.4 | a | Listed in 6.4 as what a future specification must define |
| B | Open question 1: one object above the size target | c | Target yields; OI-9 |
| B | Open question 13: threshold or aggregate signatures | c | OI-1 |
| B | Open question 18 with the revision high-water | a | 6.3.6 |
| B | Open question 20 | a | 3.5.1 repair replacement |
| B | Open question 21 | c | OI-8 |
| B | Gap G13 | c | OI-15 |
| B | Gap G17 | c | OI-7, with an interim rule |
| B | Undeclared: idempotency author for multi-device personal mode | a | 3.1, 3.3 |
| B | Undeclared: revision and position in a checker-written tombstone; re-mirroring a committed `LinkDecision` on the successor | b | The checker writes an orphan mark with `answer_pos` and `rev_checked`, not a tombstone (6.3.7). Journal decisions are derived from the applied log, so the successor has them (INV-RX8, 8.2 step 4) |
| B | Gap G9 closed in the same vote | b | Done |

## 5. Changes needed elsewhere

None of these was made; this task edited one file. The full table is section 16.1 of the specification. In short:

- **Overview `0.1.3.3.0`.** Section 3.3: remove "optional atomic visibility"; fix the fork sentence, which lists revocations as refused and then as honored at once; restate the takeover and durability claim. Section 3.2: checker "drops" becomes "marks orphaned on Current, covering reports"; acknowledgements are verified receipts. Section 5.3 step 7: remove resume-on-timeout-alone; add cancel by the signer. Section 3.7: a reader replica is current only with a checkpoint it has applied through. Register: DR-0007's "atomic visibility is opt-in".
- **`0.1.3.3.5`.** Section 4.2: move the detached list out of the signed descriptor into the detached index; add lineage with up to two predecessors; recompute sizes. INV-CP3, INV-CP13, section 4.6: the authority signs the signer-changing epoch; confirm how a standby delegation comes into force. Section 4.7.1: the stapled proof carries the anchored tuple; terminal anchor entries after split and merge; batched anchor updates. Rule F4 without the chain, rule F5 and the anchor grace wherever the client rule is restated.
- **`0.1.3.3.2`.** Journal record split into convergent part and local annotations; `PutStub` returns majority receipts that the source verifies before `LinkActive`; INV-L18's two absence reports must be Current and cover `sender_proof`, and produce an orphan mark; presence report restores at the same revision; permanent revision floor; row E2. With `0.1.3.3.3`: choose one checker peer key and one reconciliation method (G13).
- **`0.1.3.3.3`.** Storage for floors, orphan marks, the held queue, inherited idempotency tables and follower grant records.
- **`0.1.3.3.6`.** The cluster `ForkResolve` key and the case where it is implicated; a lease-assignment event for a personal range with no follower; the idempotency key is the device or delegate key; a grant from a personal range takes effect only under a quorum-receipted checkpoint; authorization inputs as INV-F3.
- **`0.1.3.3.7`.** Wire forms for `Held`, `Behind`, `UnknownToken`, `NotYetValid`, `Expired`, `Stale`, the receipt set, the write-confirmation checkpoint, `retry_of`, the `forked` marking.
- **`0.1.3.3.10`.** Reader lag budget, checkpoint distribution, `Behind`; Librarian actions sign the detached index and the split and merge bundles; F4 and F5.
- **`0.1.3.3.11`, DR-0048, DR-0050.** The failure-domain commitment as a hosting-agreement term; the floor is an audit standing.
- **`0.1.3.3.8`.** Budgets for receipts, confirmation checkpoints, anchor re-checks and floor storage.

## 6. Declared open items

Full table with what settles each and what it blocks: section 17.1 of the specification.

| # | Item | Settled by |
|---|---|---|
| OI-1 | Checkpoint and anchor cost at scale; threshold or aggregate signatures | Capacity model, then load test with the selected suite |
| OI-2 | Time source for F3 | Client clock survey and skew tests |
| OI-3 | Service across an unanchored epoch; real cutover windows | Staging fault-injection across three regions; then a vote on a candidate continuity rule |
| OI-4 | Reader lag budget | Simulation with 1,000 readers, outcomes by depth |
| OI-5 | Growth of revision floors | Workload W3 with churn |
| OI-6 | Cost of receipts and write-confirmation checkpoints | Benchmark |
| OI-7 | Independent copies; failure-domain commitment; cold parameters; owner devices | Adversarial proxy test; founder and legal decision under DR-0050 |
| OI-8 | Recovery bounds untested, three unbounded; 72-hour single-device fork | Drills per row of 9.1; T3 decision under DR-0034 |
| OI-9 | An object larger than a range | Panel decision |
| OI-10 | Personal-mode journal with one follower | Panel decision |
| OI-11 | Lease takeover with no follower | Specification in `0.1.3.3.6` |
| OI-12 | Atomic visibility and multi-range transactions | Deferred: demand evidence, specification, model M10 |
| OI-13 | Unfence on a timeout alone | Deferred: model and a deployment that needs it |
| OI-14 | Detached-range partitioning (G4) | Workload W3 |
| OI-15 | Checker peer key and reconciliation method (G13) | Decision in `0.1.3.3.2` and `0.1.3.3.3` |
| OI-16 | Models M1 to M9 do not exist | Each model passing with the properties in 13.1 |

## 7. Rebuttals

No objection is rejected outright. Three points of partial disagreement are recorded so the reviewers can answer them.

**A-R6, the "externally visible checkpoint" condition.** The reviewer would withdraw if widening operations could not take effect until a fencing certificate "and an externally visible checkpoint are verified". Revision 3 requires the certificate and a quorum-receipted checkpoint, and requires an anchor only when the range has no follower. Evidence for stopping there: (1) rule G1 with majority intersection gives at most one certified lease per number, and rule G5 gives at most one receipted entry per index, so two branches cannot both be quorum-receipted unless a follower is at fault, and that fault leaves two signatures as proof; (2) the anchor-map entry of a personal range is written by its placement signer, which for a self-hosting owner is the owner's own key, so an anchor adds little independence in the case the objection is about; (3) requiring an anchor would make every grant wait for the witnessed log, which the unanchored rule deliberately avoids for the first hour. This is a judgement, and the reviewer may hold that follower collusion with a cloned key is in scope. If so, the change is one sentence in INV-P12 and costs the latency of one anchor.

**A-R14, "requires a re-homing delegate".** Revision 3 requires a fallback signer before a range may be fenced. When a placement delegation is in force, the authority is that fallback and no further delegate is required, because INV-G5 lets the authority replace the signer alone. A separate re-homing delegate is required only when the authority is its own signer. The intent of the objection, that no range can be fenced with a single party able to finish the move, is kept.

**A-R9, a tested detection mechanism.** This is not a claim that the reviewer is wrong. It is a statement that the withdrawal condition cannot be met by this specification: challenge-response of any speed can be answered by a host that fetches, and schemes that bind a copy to a replica by slow sealing are expensive enough that revision 2 already declined to propose them. Revision 3 therefore removes the claim that the audit establishes independence and makes the commitment and its penalty the basis of counting. Whether that is enough is the reviewer's call and, for the penalty, a founder and legal decision.

## 8. Not met

Stated once more, plainly:

- **A-R9**: no mechanism detects a proxy-only replica; no test has been run.
- **A-R12**: no capacity model and no load test exist.
- **A-R13**: three recovery cases have no time bound; no path has been tested; the single-device fork delay awaits a decision.
- **A-R6**: the zero-follower takeover is not specified; the anchoring sub-point is argued, not conceded.
- **Everything else** is met in text only. No model in section 13.1 has been run, and sections 2.3, 5.2.1, 5.6.1, 6.3 and 8.5 contain new protocol text that no reviewer has seen.
