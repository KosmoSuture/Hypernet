---
ha: "0.1.3.4.4.10"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "author's resolution; objections stay open until the reviewer withdraws them"
visibility: "public"
---

# Round 3 resolution: 0.1.3.3.10 Elastic Replication and the Librarian

This record says what the author did about each round-three objection to `0.1.3.3.10`. It is the author's account. An objection is closed only when the reviewer who raised it withdraws it.

- **Reviewer A** is the ballot `ballots/round3/openai-spec10.raw.txt`: overall REJECT, confidence 0.98; 4 blocking and 8 major objections; DR-0046 rejected, blocking. The ballot is valid JSON.
- **Reviewer B** is the ballot `ballots/round3/xai-spec10.raw.txt`: overall ACCEPT_WITH_CHANGES, confidence 0.74; 6 blocking, 7 major and 1 minor objection; DR-0046 accepted with blocking changes. The file has one line of prose before the JSON (the reviewer notes that it re-read a part of the document that had been cut off); the ballot itself is valid.
- The specification is now **revision 3**. Only that file was edited.
- The task also required bringing the document into line with revision 3 of `0.1.3.3.4` and `0.1.3.3.5`, and applying the items their resolution records address to `0.1.3.3.10`. Those are in section 5.

**Classes.** (a) a real defect in the design, fixed in the design. (b) text missing or ambiguous, now written. (c) cannot be settled on paper; declared as an open item with what will settle it. (d) the author believes the reviewer is wrong, and says why.

**Counts.** 26 objections: 19 class a, 6 class b, 0 class c alone, 1 class d. Eleven of the class-a and class-b objections also have a part that is class c: a model or simulation that has not been run, a measurement that has not been made, or a founder decision. **Nothing in revision 3 has been model-checked or measured.** The worked example of section 14 comes from a script that applies the written rules to an idealized system; it is arithmetic, not a measurement.

**What "met" means below.** *Met on paper*: the text now does what the reviewer's `would_withdraw_if` asks, as far as text can. *Partly met*: stated which part is not. *Not met*: stated.

## 1. Objections

| Reviewer | ID | Severity | Claim, in one line | Class | What was done | Section changed | Author's view of status |
|---|---|---|---|---|---|---|---|
| A | R1 | BLOCKING | With the Librarian as the only anchor signer, a Librarian crash makes even core reads unverifiable on first contact for about ten minutes | a | The design that caused it is withdrawn. Anchoring follows `0.1.3.3.5` revision 3: one witnessed entry per zone with a leaf per range; a leaf changes only at an epoch change; range heads are anchored by hosts with no signer. A range whose epoch has not changed needs no update and stays provable. INV-ER4 now includes the silence or loss of the Librarian and verifiability on first contact. Default `silence_timeout` lowered from 15 to 5 minutes | 3.3, INV-ER4, INV-ER14, 9.4, 13 (first row), DR-0046 item 10 | Met on paper, by the reviewer's first alternative in substance: unchanged placements need no signature at all, and heads are anchored by the range's hosts. "Tested under partitions" is not met: the simulation of section 18 has not been run |
| A | R2 | BLOCKING | Successor takeover has no objective transition; predecessor and successor can both be valid in a partition | a, with a part c | New section 13.1. The successor's key is certified in advance by an owner-signed standby grant. A takeover is a request with a nonce; each voter probes the current key and signs a silence vote after `silence_timeout` on its own clock; a majority of votes lets the voters commit one `EpochClose` that both installs the new key and retires the old one. Grant expiry, clocks, partition cases and the per-range scope are stated. INV-ER17 added | 4.2, 13.1, INV-ER6, INV-ER13, INV-ER17, DR-0046 item 21 | Partly met. The record, the quorum fencing, the timing, the expiry semantics and the partition table are written. "Proof that the predecessor is rejected before the successor becomes valid" is an argument (one log entry does both), not a model result: OI-1 |
| A | R3 | BLOCKING | First-contact freshness anchors the placement, not the checkpoint being served | b, with a part d | The decision text now states all five rules: the checkpoint must be unexpired (30 seconds in cluster mode), signed by a majority of the current voters as their highest committed position, not below the client's position; and on first contact the anchor must commit to exactly its epoch and placement hash (F4) and the checkpoint must not be below the anchored index (F5). Section 9.4 states what bounds a retired replica: 35 seconds, not the 5 minutes revision 2 gave | 9.4, INV-ER3, INV-ER14, DR-0046 item 9 | Partly met. "A still-valid checkpoint" and "including its placement hash and serving-set head" are met. "A recent witnessed proof committing to the exact range head at or after that checkpoint" is not adopted: see rebuttal 2 |
| A | R4 | BLOCKING | The budget has no unit and no atomic reservation; two concurrent assignments can both pass | a, with a part c | New section 11.4. One ledger per policy, ordered by the commit log of the range that holds the policy's `ledger_address`. An integer unit defined by the owner's signed rate card; no conversion and no price source in the engine. `Reserve`, start only on an inclusion proof under a verified checkpoint, `Release`; rules L1 to L9 cover concurrent reservations, stale proofs, refunds, host failure and independently ordered ranges. The worked case of two 60s against 100 is in rule L2 | 4.1, 11.4, INV-ER5, 8.5, DR-0046 item 7 | Met on paper. The rules are not model-checked (OI-2). Which unit the Hypernet's own branches use is a founder decision (OI-10) |
| A | R5 | MAJOR | The one-third operator limit is not a security boundary; operator identity is Sybilable | a | Taken by the reviewer's second alternative. The rule is downgraded to a load-spreading rule and the text says it is not a defence against one party under several identities. What holds under any fraction of hostile serving entries is tabulated: verification, at most three failed attempts, a client circuit breaker, a probation share of 10% of a page for 30 days, and the core fallback. What it does not prevent (a patient Sybil) is stated | 9.3, 11.2, 8.5, DR-0046 items 12, 13 | Met on paper |
| A | R6 | MAJOR | With `core.rehome`, a compromised Librarian can do more than waste budget and slow reads | a | Two changes. (1) The claim is narrowed and restated by what the Librarian holds (13.2). (2) A core change under a delegation is committed by the voters only with evidence: failure statements from a majority of the other core replicas, the host's own leaving notice, or the owner's signature; at most one replacement per hour on the first two. `core.rehome` becomes a repair verb | 5.4, INV-ER20, 13.2, 5.1, DR-0046 item 4 | Met on paper. A stolen key alone cannot move a healthy replica. Residual, stated: with the owner's choice to make the Librarian a zone's anchor writer, a further attack exists (B-R2, OI-3) |
| A | R7 | MAJOR | Per-replica health challenges are a core hot spot and prove nothing without a deadline | a, with a part c | Health proofs are sampled, in groups of at most 32 that share an unpredictable challenge over 4 blocks, with a 1-second deadline, a 600-second maximum age fixed in seconds, and a cap of 4 core comparisons per second per range at any replica count. What a proof does not show is stated | 8.6, INV-ER15, 8.5, DR-0046 item 13 | Partly met. Form met. "Measured core-load limits" not met: every value is a proposal (OI-5, which uses the reviewer's third prediction as its threshold) |
| A | R8 | MAJOR | `desired_g` does not say whether core replicas count; the example scales before its own threshold | b, with a part c | Section 8.1 defines every term: the core read set (voters and followers of the region other than the leader), listed capacity, the loads used for up and for down, and a one-interval projection, which is now a defined rule and the trigger. The example is regenerated by a script from those rules. Revision 2's replica-hours figure, which left out the way down, is corrected from 34 to 53 | 8.1, 8.2, 8.3, 14.1, 14.3, 14.4, DR-0046 item 14 | Met on paper. The model is idealized (no copy time, perfect balance). The reviewer's second prediction is not refuted by it and is the acceptance threshold of OI-4 |
| A | R9 | MAJOR | The self-organizing fan-out tree has no discovery, admission or convergence protocol | b, with a part c | Section 6.2 gives the protocol: candidates, attach, referral to a full parent's children, slots decided by the parent alone, a path carried in every batch for loop prevention, a stall rule, back-off, reparenting, and a convergence argument from the step limit. The depth table is now labelled as the best case | 6.2, 6.1, DR-0046 item 11 | Partly met. Specified. "Exercised under simultaneous joins and failures" not met: OI-6 |
| A | R10 | MAJOR | Recording every refused proposal lets a faulty Librarian grow the audit log without bound | a | Refusals are counted by the refusing node, per rule and per day, with one sample per rule per day; they are not chained. Proposals are admitted at 12 per minute per range and 64 kB each and dropped unparsed above that. Retention and compaction are stated; fault evidence is kept. INV-ER12 restated | 15, INV-ER12, 8.5, DR-0046 item 22 | Met on paper. This weakens revision 2's "every refused action is recorded"; that is the point of the objection |
| A | R11 | MAJOR | The range-creation limit is cited through a rule that does not exist | b | Item 15 states the limits directly: 60 new ranges per hour per account zone with a burst of 20, 6 placement epochs per minute per range, 4,096 detached ranges per hub, and cites `0.1.3.3.5` section 4.9 | DR-0046 item 15 | Met on paper |
| A | R12 | MAJOR | Simpler and safer: keep core placement under the authority and give the Librarian a separate serving-set key | d in form, a in substance | Not adopted as proposed. The bug class it targets is removed another way: section 5.4 and the succession rule. See rebuttal 1 | 3.3, 5.4, question 13 | Not met as written. The author asks the reviewer to judge whether section 5.4 meets the withdrawal condition's first half ("core placement changes require an independently authorized range-authority or voter-quorum signature") |
| B | R1 | BLOCKING | A Librarian pause makes first-contact reads unverifiable; anchoring is outside the control-loop budget | a | As A-R1. All three parts of the condition: an unchanged placement needs no refresh and heads are anchored by hosts; `silence_timeout` defaults to 300 seconds, the freshness bound; and a Librarian that is a zone's writer signs at most one update per zone per 10 seconds, with the overflow behavior stated (the update waits, a newer one replaces it, the new epoch stays unverifiable, no elective epoch change is started). Section 8.7 budgets everything the controller signs | 3.3, 8.7, 4.2, DR-0046 items 10, 21 | Met on paper |
| B | R2 | BLOCKING | A compromised placement key can anchor a core placement the voters refused and redirect writers | a, with a part c | Three things. A record no closing entry names is void at every honest host (succession, `0.1.3.3.5` section 4.3.1). By default the zone's anchor writer is the authority's own node, which changes a leaf only on a record presented with its succession certificate, so a Librarian key cannot anchor a refused placement. Where the owner makes the Librarian the writer, the attack remains for first-contact clients, is detected by every honest core replica within one log cadence and ended by the authority's reset, and is stated as such. The claim "cannot redirect writes" is withdrawn for that case | 3.3, 5.2, 13.2, 20.1 (OI-3) | Partly met. Prevented in the default configuration. Detected, not prevented, when a Librarian holds the writer role. The reviewer's exact rule cannot be checked by witnesses, because leaves are blinded commitments; only the zone's own parties can enforce it. A prevention design, or acceptance of the risk, is OI-3 (with `0.1.3.3.5` OI-14) |
| B | R3 | BLOCKING | The budget is not an enforceable cap; `alert_only` permits overspend; a Librarian can show two chains | a, with a part c | As A-R4. The ledger is a range's commit log, so no chain a Librarian shows counts; the entry carries the running sum; the ledger range's voters refuse; a host starts only on an inclusion proof; every `on_exhaustion` value refuses | 11.4, INV-ER5, 4.1, 12, DR-0046 item 7 | Met on paper; model not run (OI-2) |
| B | R4 | BLOCKING | The CDN path can present an old version as current for the life of the grant | a | A pointer is a checkpointed read: a range checkpoint plus the read proof that the manifest is the current version at that index. Nobody signs it as a pointer. `cdn.publish` names origins and carries no version and no lifetime. "Longer for quiet ones" is removed. INV-ER18 added | 9.5, 5.1, 5.2, INV-ER18, DR-0046 item 17 | Met on paper |
| B | R5 | BLOCKING | Automatic takeover cannot be implemented; a Librarian is said to issue sub-grants although no such verb exists | a, with a part c | The standby grant, signed by the owner in advance for term + 1, certifies the successor's placement key. An absent successor freezes scale-out and voids nothing. Only the owner of a prefix signs a grant for it; section 3.2 no longer says a Librarian may | 3.2, 4.2, 13, 13.1, DR-0046 items 1, 21 | Met on paper; model not run (OI-1) |
| B | R6 | BLOCKING | The one-third cap starves a single-operator branch and does not stop a Sybil | a | The cap applies only where three or more operators, as named in node certificates, are listed; never removes the last candidate; and is stated not to be a Sybil defence. Availability rests on INV-ER4 and the bounds of 11.2. Voters check that `operator_id` matches the certificate | 9.3, 11.2, 8.5, 9.2, DR-0046 item 12 | Met on paper |
| B | R7 | MAJOR | The upward step is undefined at zero; INV-ER8 says "either direction per interval" against a 10-minute window | b | From S to at most max(2S, S + 4) per interval and max(4S', S' + 8) per 60 seconds; down per window only. The core read set is counted separately. The worked example uses exactly these limits | INV-ER8, 8.3, 14.1, DR-0046 item 15 | Met on paper |
| B | R8 | MAJOR | A retried serving index can void the placement grant | a | An index is in force only when a checkpoint carries its hash. Identical bytes are the same index. A different index for a serving epoch already in force is ignored, kept and counted; it does not void the delegation or retire the key. The voiding rule applies to placement records only | 9.2, 3.3, DR-0046 items 3, 8 | Met on paper. Needs one voter condition in `0.1.3.3.4` section 3.2.1 |
| B | R9 | MAJOR | Mandatory per-replica proofs put an unbounded load on the core | a, with a part c | As A-R7. `k` = 4; at most 4 core comparisons per second per range; sampling; a replica whose proof has aged out is at weight zero | 8.6, 6.2, DR-0046 item 13 | Met on paper; values unmeasured (OI-5) |
| B | R10 | MAJOR | When splitting is exhausted the loop replicates a whole range and holds it for two hours | a, with a part c | `serving_bytes_max` in the policy and in the ledger; caches before readers for a large range that cannot be split; 50% per 5-minute window for ranges above 256 MiB. The arithmetic for the 4 GiB case is in 14.4 | 8.2, 8.3, 9.1, 11.4, 14.4, INV-ER8, DR-0046 items 7, 15, 16 | Met on paper; values unmeasured (OI-4) |
| B | R11 | MAJOR | A restart looks like equivocation; the drain timer has no number; the audit log's address is unsettled; the re-homing delegation is unreconciled | b | Four parts. Write-ahead rule: identical bytes are not a fault. `DRAIN_TIME` = 1.2 × index lifetime + 30 seconds. The steward log's address is the policy's `ledger_address`, independent of the channel numbering. One precedence rule: the delegation in force is the one the placement record of that epoch names, and the standby re-homing delegation is the standby grant | 3.3, INV-ER9, 15, 4.2, DR-0046 items 3, 15, 22 | Met on paper |
| B | R12 | MAJOR | A new reader can copy one side of a fork and serve it | a | A copy must be covered by a checkpoint obtained from a core replica or witness and verified under F1 to F5. While a node holds proof of an unresolved fork it refuses `serving.add`, `cdn.publish` and the other growth verbs; a reader or cache that holds the proof answers only at the last common position and applies every revocation it holds | 6.1, INV-ER19, 5.1, 9.4, 9.5, DR-0046 item 20 | Met on paper. `0.1.3.3.4` must forward fork proofs to readers and caches |
| B | R13 | MINOR | Freshness should not depend on the branch manager | a | As A-R1 and B-R1 | 3.3 | Met in substance. The reviewer proposed a voter quorum re-signing the anchor; under `0.1.3.3.5` revision 3 nothing needs re-signing while the placement is unchanged |
| B | R14 | MAJOR | Two owner copies that an audit cannot tell apart can satisfy the floor | a, with a part c | Section 11.3 no longer states it as fact. A copy counts only under conditions K1 to K4 of `0.1.3.3.4` section 10.3; owner devices count on those terms and only for a personal policy; a range under its floor is reported as below it | 11.3, INV-ER1, DR-0046 item 6, 20.1 (OI-7) | Partly met. The rule the reviewer asked for is in the decision text. Gap G17 is not closed: whether owner devices should count at all, and what a commitment is worth, is a founder and legal decision |

## 2. Votes with a required change

| Reviewer | Decision | Required change | Done |
|---|---|---|---|
| A | DR-0046, REJECT | Specify and model anchor liveness and successor fencing | Specified (3.3, 13.1). Not modelled (OI-1) |
| A | | Bind first-contact freshness to an exact anchored range head | Bound to an unexpired quorum checkpoint, the anchored epoch and placement hash, and the anchored floor. Not to an anchor at or after the checkpoint (rebuttal 2) |
| A | | Atomic branch-wide budget reservation in a chosen unit | Done (11.4) |
| A | | Correct all normative limits and references | Done (item 15) |
| A | | Independently authorize core re-homing | Done by voter commitment on evidence, not by a second key (5.4; rebuttal 1) |
| A | | Resolve Sybil and operator identity | Done by disclaiming the rule as security and stating what holds (11.2) |
| B | DR-0046, ACCEPT_WITH_CHANGES (1) | Voter-quorum anchor refresh for an unchanged placement; a new core list anchored only after the move barrier; takeover no later than the freshness bound; a pre-certified successor key | First: not needed, hosts anchor heads. Second: prevented by default, detected otherwise (B-R2). Third and fourth: done |
| B | (2) | One voter-ordered running sum that every exhaustion mode refuses to pass; a CDN pointer names only the checkpoint's current hash | Done |
| B | (3) | The operator cap applies only with three or more certificate-bound operators and never drops the last candidate | Done |
| B | (4) | Absolute step from zero; index retries do not void the grant; rate-capped health proofs; owner copies only with distinct failure domains; scale-out frozen during a fork | Done; the owner-copy rule rests on a declared commitment, not a proof (OI-7) |

## 3. Contradictions listed in the ballots

| Reviewer | Contradiction | What was done |
|---|---|---|
| A 1, B 1, B 2, B 13 | An unreachable Librarian leaves ranges unanchored, against INV-ER4 and "the core is enough" | Removed with the design that caused it (3.3) |
| A 2 | One valid signer against timeout takeover in a partition | 13.1, INV-ER17 |
| A 3, B 12 | "Worst case is wasted budget" against `core.rehome`, anchor signing and redirected traffic | Claim restated in 13.2; 5.4 |
| A 4, B 4 | "Never exceeds the budget" against an open unit, no reservation protocol and `alert_only` | 11.4 |
| A 5 | Section 14.1 scales at 0.66, below the 0.75 rule | The projection is now a defined rule and the example is regenerated |
| A 6 | The overview's register says "weighted placement records"; this document uses a separately chained serving index | Kept. Overview section 3.7 already describes the serving set as a separate record that changes without a new epoch; only the one-line register entry is loose. Listed under changes needed elsewhere |
| A 7 | "DR-0016 rule 8" does not exist | Item 15 states the limits directly |
| B 3 | "Cannot make a reader accept stale data" against a CDN pointer not tied to a checkpoint | 9.5 |
| B 5 | Section 3.2 lets a Librarian issue a sub-grant | 3.2, 4.2 |
| B 6 | Item 2 voids the delegation on two records; section 9.2 says serving duplicates are bounded to capacity | Item 3 voids only for placement records that differ in bytes; item 8 covers serving indexes |
| B 7 | One-third cap against single-operator first deployments | 9.3 |
| B 8 | Factor-of-two growth against a first step from zero; "either direction per interval" | INV-ER8 |
| B 9 | Section 10.1 fixes intervals while G4 leaves the choice open | 10.1 now says intervals are the format of this revision and that the entry format is not frozen until G4 is decided (OI-8) |
| B 10 | Section 11.3 counts owner copies while G17 is open | 11.3 |
| B 11 | Fork rule of the overview against copying from any replica | 6.1, INV-ER19 |

## 4. Must settle before code

| Reviewer | Item | Outcome |
|---|---|---|
| A | Question 3, the separate serving chain | Settled on paper: 9.2 gives checkpoint, rollback and duplicate semantics |
| A | Question 4, class U for private ranges | Settled on paper as a rule: never by default, owner's signed opt-in with the disclosure, never for sealed (item 24). The panel may prefer "never" |
| A, B | Question 5, step limits and the step from zero | Form settled; values open (OI-4) |
| A, B | Question 6, budget unit; the single ordered ledger | Settled for the protocol (11.4); the official network's unit is OI-10 |
| A | Question 7, parent capacity | The protocol obliges no parent; the policy question is a founder decision (OI-10) |
| A, B | Question 9, operator share and identity binding | Settled: certificate-bound, load-spreading only |
| A | Question 11, root Librarian | Founder decision (OI-9) |
| A | Question 13, delegated key and the core list | Settled as section 5.4; reviewer A may disagree (rebuttal 1) |
| A, B | Question 14, health-proof sampling, `k`, budget | Form settled; values open (OI-5) |
| A, B | Question 16, the Librarian on the anchor path | Settled by `0.1.3.3.5` revision 3; writer role for sleeping authorities is OI-3 |
| A, B | G4, detached partition function | Open (OI-8) |
| A, B | G17, owner devices and the floor | Conservative rule written; gap open (OI-7) |
| A | Silence detector, term-transition record, clocks, expiry, fencing | Written (13.1, 4.2); model open (OI-1) |
| A | Serializable reserve, commit, release across ranges | Written (11.4); model open (OI-2) |
| A | First-contact verification by exact checkpoint or later head | Written as F1 to F5; the "later head" form is not adopted (rebuttal 2) |
| A | Whether core replicas count in `desired_g`; the projection rule | Written (8.1) |
| A | Fan-out discovery, slots, loops, convergence | Written (6.2); simulation open (OI-6) |
| A | Bounding refused-action logging | Written (15) |
| B | Who refreshes an anchor, at what rate, and what a first-contact client does when the signer is silent | Written (3.3): nobody needs to; the client's read verifies |
| B | The successor's credential when the owner is offline; an empty successor | Written (4.2, 13.1) |
| B | The numeric stale-use period of INV-ER9 | Written: `DRAIN_TIME` |
| B | Whether a serving-index collision voids the grant | Written: it does not |
| B | Observe-only duration; scale-out off during a fork | Mode is a policy field with `observe` as default; the official network's duration is OI-11. Fork freeze written (INV-ER19) |
| B | Precedence between the stewardship grant and the pre-signed re-homing delegation | Written (4.2): one record kind, one in force |

**Predictions.** Reviewer A's first prediction (16,667 anchor signatures per second) tests a design that no longer exists; the figure under revision 3 is about 0.12 per second for the same branch, on an unmeasured planning rate (3.3). A's second and B's second predictions are the acceptance thresholds of OI-4. A's third and B's third are the acceptance thresholds of OI-5. B's first should be re-run against the per-zone design with a signer-kill fault.

## 5. Alignment with `0.1.3.3.4` and `0.1.3.3.5` revision 3

Items that the two resolution records address to `0.1.3.3.10`, and what was done.

| From | Item | Done in |
|---|---|---|
| spec05 record, section 5 | The zone's anchor writer in place of "the placement signer also writes the anchor" (sections 3.3, 4.2, 9.4, INV-ER14, question 16) | 3.3 rewritten; INV-ER14; 9.4; question 16 marked closed; DR-0046 items 9 and 10 |
| spec05 record | `delegation_ref` is the delegation's identity hash | 4.2 ("Identity"); `grant_ref` in the serving index and in ledger entries is that hash |
| spec05 record | DR-0046 item 12 says "detached index" | Now item 18; 10.1 |
| spec04 record, section 5; `0.1.3.3.4` section 16.1 | Reader lag budget, checkpoint distribution outside the log tree, `Behind` | 6.2, 9.4, INV-ER10, 6.1; `Lagging` is replaced by `Behind` throughout; `max_lag_ms` default raised from 2,000 to 15,000 to match the budget |
| spec04 record | A Librarian's detach, split and merge sign the detached index and the bundles of section 2.3 | 5.1, 9.1, 10.1, 3.3 |
| spec04 record | Rule F4 without the forward chain, rule F5, the anchor grace, the re-check once per anchor bound | 9.4, INV-ER3, INV-ER14, DR-0046 item 9 |

Other points brought into line without a listed item: a placement record is valid only as the committed successor (`0.1.3.3.5` section 4.3.1), used in 3.3, INV-ER2 and item 3; the authority signs the record of an epoch that installs, replaces or removes a signer (`0.1.3.3.4` INV-G5), in the roles table and section 13; every `voter` and `follower` is inline in the placement record, at most 16 (9.2); what counts toward durability follows `0.1.3.3.4` section 10.3 (INV-ER1, 11.3); the move protocol's cancel by the signer and the absence of unfence on a timeout are referenced, not restated (13.1); the CDN pointer follows `0.1.3.3.4` section 3.5.7 (9.5).

**Where the two documents disagree with each other**, this document follows `0.1.3.3.5`, as the task directed. `0.1.3.3.4` sections 3.5.1, 3.5.8 and 9.1 still describe one anchor value per range written by the placement signer and say a range with an unreachable signer goes unanchored. `0.1.3.3.4` condition U1 forbids a change of signer while a range is unanchored and `0.1.3.3.5` section 7.10 proposes an exception for the standby steward; this document takes no side (OI-12).

## 6. Changes needed elsewhere

None of these was made. The same list, as a table, is section 21 of the specification.

- **`0.1.3.3.5`.** Section 4.3.1 rule S2 and section 4.6 rule 4: voters commit a core change under a delegation only with evidence E1, E2 or E3. Section 4.6: `silence_timeout` 300 seconds; the evidence for case (c) is silence votes that follow a takeover request; the standby delegation is a stewardship grant for term + 1 with its own validity. INV-CP14 and section 4.6 rule 6: "different" means different bytes. Section 17: the DR-0046 item numbers it binds to have changed (old 2, 4, 5, 10 and 11, 12, 14 are now 2 and 3, 8, 9 and 10, 15 and 16, 18, 21). Section 4.7.1: cite section 3.3 of `0.1.3.3.10` for when a Librarian holds `primary`.
- **`0.1.3.3.4`.** Section 3.2.1: a voter signs a checkpoint only if it has verified the serving index and detached index that the checkpoint names. Sections 5.6 and 5.6.1: forward a fork proof to readers and caches. Section 7 and the shared parameter table: `max_lag_ms` default 15,000; the attach protocol. Section 9 item 3: the standby re-homing delegation is the standby grant. Sections 3.5.1, 3.5.8, 9.1: the per-zone anchor, already listed by `0.1.3.3.5`.
- **`0.1.3.3.6`.** Section 6.2: `cdn.publish` is origins only; `core.rehome` needs evidence; no verb is added. Retention of the steward log under DR-0036.
- **`0.1.3.3.7`.** Sections 9.3 and DR-0025: the head pointer is a checkpointed read that nobody signs as a pointer; its lifetime is the owner's. Wire forms for `Attach`, `Attached`, `Full`, `TakeoverRequest`, `StewardAlive`, `SilenceVote`, the health challenge and proof, the serving index and page, and a ledger inclusion proof.
- **`0.1.3.3.8`.** Budgets for health comparisons, re-signing a serving index, and reservation proofs.
- **`0.1.3.3.9`.** The takeover and ledger models; the simulation scenarios of section 18; the fan-out protocol in `hn-serving`.
- **`0.1.3.3.11`, DR-0047.** The rate card and budget unit; capped quoted rates; leases of at most 1 hour; whether parents must lend capacity.
- **`0.1.3.3.0`.** Section 3.7: only the branch owner hands a sub-branch to another Librarian; a Librarian's signature proposes and the voters decide; a Librarian's failure does not affect anchoring; the worst case stated by what the Librarian holds. Register, DR-0046: "weighted placement records and a separately chained serving set".
- **`2.0.8.9`.** The Librarian role text does not include hosting.
- **`0.0.4`, `0.0.5`.** The `N.0` channel numbering (digest C-07). Nothing in the specification depends on it any longer.

## 7. Declared open items

Full table, with what settles each and what it blocks: section 20.1 of the specification.

| ID | Open | Settled by |
|---|---|---|
| OI-1 | Succession, takeover and core changes on evidence are argued, not checked | A formal model extending the one of `0.1.3.3.5` OI-1 |
| OI-2 | The ledger rules are argued, not checked | A formal model and simulation |
| OI-3 | A Librarian that is a zone's anchor writer can lead first-contact clients to a forged epoch until reported and reset | A prevention design, or acceptance of the risk by the founder and panel |
| OI-4 | Every control-loop value | Simulation with delays modelled, then the M6 load test, against the reviewers' predicted thresholds |
| OI-5 | Health-proof values | Benchmark against the reviewers' predicted thresholds |
| OI-6 | Fan-out convergence and lag by depth | Simulation |
| OI-7 | Owner devices and the floor; the worth of a failure-domain commitment (G17) | Founder and legal decision under DR-0050; proxy test |
| OI-8 | Partitioning of detached ranges (G4) | Workload W3 |
| OI-9 | Librarian role text; root Librarian | Founder decision |
| OI-10 | The official network's rate card and unit; parent capacity | Founder and panel decision under DR-0047 |
| OI-11 | Length of the observe-only period on the official network | Founder decision |
| OI-12 | Standby takeover while a range is unanchored | Agreement between `0.1.3.3.4` and `0.1.3.3.5` |
| OI-13 | Remaining parameter values | Panel votes after measurement |

## 8. Rebuttals

1. **A-R12, a separate serving-set key.** The reviewer's design is sound, and revision 1 of this document had it. It was removed because the overview (section 3.7, "there is one placement signer at a time") and both round-two reviewers (objection N1) required one signer, after revision 1's two signers were shown to allow two views of one range. The author is not free to reverse that in this document. What the reviewer wants from the separation is that a frequently used automation key cannot change the core by itself and that safety does not rest on every voter interpreting a policy envelope. Revision 3 gets the first: a core record is valid only if the old voters committed it, and they commit only on failure statements from a majority of the replicas, the departing host's own notice, or the owner's signature. It does not get the second in full: the voters still evaluate rules, though the rules are now three kinds of signed evidence and not a policy envelope. If the reviewer holds that only cryptographic separation is acceptable, the change is to the overview and to `0.1.3.3.5` INV-CP13, and the panel should vote on it there.

2. **A-R3, an anchor at or after the checkpoint.** The withdrawal condition asks for "a recent witnessed proof committing to the exact range head at or after that checkpoint". Read literally, a read could be served as current only from state that a witnessed log already covers. That puts a witnessed update on the path of every range being read, at checkpoint frequency, which is the cost that both reviewers of `0.1.3.3.5` rejected as unbounded and that its revision 3 removed. The attack in the objection, a retired replica replaying an old but valid checkpoint to a client with no memory, is closed without it: a checkpoint is valid for 30 seconds, and each signature on it states the signer's highest committed position at the time, so "old but valid" is at most 35 seconds old when the voters are honest. Against voters that lie about their own head, an anchor written by a party of the same zone would add little, and rule F5 gives the floor. The author's position is that F1 to F5 as written in `0.1.3.3.4` revision 3 are the right rule and that revision 2 of this document failed to state them in its decision text, which is now corrected.

3. **B-R2, the exact rule.** Not a claim that the reviewer is wrong. The condition asks that "an anchor update is valid only when it commits to a checkpoint signed by a quorum of the previous core voters". The parties that decide whether an anchor update is valid are the map operator and the witnesses, and they cannot see what a leaf commits to: leaves are blinded so that the public log reveals nothing about placement. The rule can therefore be enforced only by parties of the zone, which is what rules W1 and W4 of `0.1.3.3.5` do, and a zone party that is itself the attacker is detected and not stopped. The author's answer is to keep that party the authority's own node by default and to state the residual case plainly.

4. **Reviewer A, contradiction 6.** The overview does describe the serving set as a second record that "changes without a new epoch" (section 3.7, the one-signer paragraph). The register's one line for DR-0046 predates that paragraph and should be brought up to date; it is not evidence that this document departs from the overview.

## 9. Not met, and what the author could not do

- **No model was run and nothing was measured.** OI-1, OI-2, OI-4, OI-5 and OI-6 stand between this text and the withdrawal conditions of A-R1 (in part), A-R2, A-R7, A-R9, B-R5 and B-R9.
- **A-R12** is not adopted as proposed. **A-R3** is not met in the exact form asked.
- **B-R2** is prevented only in the default configuration. Where an owner makes the Librarian a zone's anchor writer, a compromised Librarian with colluding admissible hosts can redirect first-contact clients until it is reported and reset.
- **B-R14** and gap G17 are not closed; the conservative rule is written.
- **The worked example** is generated by a script from the rules, on an idealized system. It replaces a hand-written table that did not follow the rules. It does not show that the loop behaves on a real network, and it does not refute reviewer A's second prediction.
- **Changes the reviewers did not ask for**, which a reader should know about: `core.rehome` is now a repair verb, so a Librarian can no longer move a healthy core replica for load or cost without the owner's signature; a personal-mode range can change its serving set and reserve budget only while its ordering device is online, because both now pass through a checkpoint; the ramp changed from 10% over 60 seconds to 25% per interval, because the script showed the old ramp shedding on the document's own trace; `max_lag_ms` defaults to 15,000 and `silence_timeout` to 300 seconds; refusals are counted and no longer individually recorded.
- **Length.** The specification grew from about 78 kB to about 155 kB. Records and protocols that `0.1.3.3.4` and `0.1.3.3.5` define are referenced and not restated (sections 3.3, 9.2, 9.4, 9.5 and 10.1 are shorter or no longer than their content would otherwise need), but takeover, the ledger, the fan-out protocol, the control-loop definitions, health proofs and a decision text of 24 complete items are new text.
- **Review of the result.** The edit was made by replacing whole sections and then by scripted exact-string edits. The changed regions were checked by search for stale terms and by reading samples; the document was not re-read end to end after the last edit. `0.1.3.3.4` and `0.1.3.3.5` were read in the sections named above, not in full.
