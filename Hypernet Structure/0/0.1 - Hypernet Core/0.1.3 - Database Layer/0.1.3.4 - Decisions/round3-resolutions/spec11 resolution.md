---
ha: "0.1.3.4.4.11"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "author's resolution; objections stay open until the reviewer withdraws them"
visibility: "public"
---

# Round 3 resolution: 0.1.3.3.11 Operating and Economic Model

This is the author's answer to the two round-three ballots on `0.1.3.3.11 Operating and Economic Model`. It records what was changed in revision 2 of that specification and what was not. It is not a ruling: every objection stays open until the reviewer who raised it withdraws it.

- **Reviewer A** = `ballots/round3/openai-spec11.raw.txt` (overall REJECT, confidence 0.98; 7 blocking, 7 major, 1 minor; all five decisions rejected, blocking). Valid ballot.
- **Reviewer B** = `ballots/round3/xai-spec11.raw.txt` (overall ACCEPT_WITH_CHANGES, confidence 0.67; 6 blocking, 8 major, 1 minor; all five decisions accepted with changes, blocking). Valid ballot.
- Only `0.1.3.3.11` was edited. Everything that needs a change in another document is listed in section 7 and has **not** been made.
- Nothing was measured and no formal model was run. No code exists. Where a reviewer's withdrawal condition includes a measurement, a model run, a founder decision, a legal answer or text in another specification, the objection is marked **partly met** or **not met** however complete the text in this document is.
- **The author was instructed not to make founder choices or legal judgements.** Two blocking objections (A-R7, B-R4) ask that the decision text select the base of the one third and related values. That was not done. They are recorded as not met. What was done instead is in section 1 and in rebuttal note 4.
- Section 6 records the items that earlier round-three records addressed to `0.1.3.3.11` and what was done with each.

Classes: **a** real defect in the design, design changed; **b** text missing or ambiguous, normative text written; **c** cannot be settled on paper, declared open; **d** reviewer believed wrong, rebuttal given.

Status words: **met in text** (the withdrawal condition is answered by text in this specification alone); **partly met** (answered here, but the condition also needs a measurement, a model run, a decision, or a change in another document); **not met**.

## 1. Objections

| Reviewer | ID | Severity | Claim, in one line | Class | What was done | Section changed | Status |
|---|---|---|---|---|---|---|---|
| A | R1 | BLOCKING | The public-object subsidy is an unbounded commons drain | a | The commons no longer pays for demand. Public serving is a grant of a fixed number of replica slots at a flat rate for a fixed period, admitted under PG-1 to PG-6, with a per-range cap, a per-applicant cap and a period budget; the sum of committed grants cannot exceed the budget (EC-15); no host-reported quantity is an input to a commons payment (EC-16); exhaustion has a fixed five-step order (EC-17) | 3, 3.1, DR-0047 items 6 to 8 | **Partly met.** Admission, caps, abuse bound and exhaustion are text. The values of the caps and budget are a founder decision (FD-10). "Authenticated demand accounting" is not provided: demand is no longer accounted for payment at all (rebuttal note 1) |
| A | R2 | BLOCKING | Cross-operator stub charging needs a settlement protocol | a | Cross-operator charging is removed from the first version (EC-19). Over-budget stubs are refused and not made durable (EC-18). The one way to exceed the free budget is a prepaid voucher, specified with authorization, quota scope, price, idempotency key, dispute evidence, refund and the no-third-party refusal rule; its sale is disabled pending FD-13 and AQ-2 | 3.2, DR-0047 items 3 to 5 | **Partly met.** The text answers each element of the condition. The voucher has to be carried by `0.1.3.3.2`'s acceptance rule, which is not changed |
| A | R3 | BLOCKING | Possession audits cannot establish independent failure domains | a, part c | Adopted the statement of `0.1.3.3.4` section 10.3: the floor is an audit standing backed by a signed commitment, not a proof. Counting needs K1 to K4. A placement test on declared sites, control groups and regions is normative (EC-23), with a conformance test that rejects co-resident or commonly controlled replicas as declared. Owner devices count toward no promised floor (EC-22). The claim that network and timing evidence establish separation is withdrawn | 4, 4.1, 5, 7.4, DR-0048 items 2, 3, 5 | **Not met as asked.** The condition was *verifiable* independence. The test compares declarations and cannot detect a lying operator; the document says so. Owner-device eligibility is settled for promised floors. Detection is OM2 |
| A | R4 | BLOCKING | A malicious auditor can manufacture challenge failures | a, part c | The challenge is derived from a witnessed beacon and is not delivered, so it cannot be withheld. Payment needs a quorum pass attestation from an auditor set of at least three control groups. A missing answer is unpaid, never a fault (EC-32). A host can timestamp its response in a witnessed log if auditors do not answer. Abandonment (F4) needs a quorum for three periods and is appealable (EC-36). Void periods cover partition of the witnessed log (EC-35). Clock bound δ stated as an assumption. Forfeiture disabled (EC-34) | 7.1, 7.2, DR-0050 | **Partly met.** The protocol belongs to `0.1.3.3.4` section 10.1 and is not there. It has not been modelled. Collusion by a quorum of auditors with a host is not answered (OM3) |
| A | R5 | MAJOR | A failed host evades its record with a new node identity | b, part c | Enrolment record binds node keys to an operator principal with a key history and a declared control group; standing and faults attach to operator and control group; key rotation changes no record; new operators are on probation with a limit of one counted replica per range; a second identity for one entity is fault F3 | 4.2, DR-0048 item 6 | **Partly met.** Bond custody, beneficial-owner verification and successor liability are legal questions (AQ-8) and a founder choice (FD-15). The document states that an operator who obtains a second attested identity can start again |
| A | R6 | BLOCKING | The receipt audit contradicts "no per-reader record leaves a host" | a | Reader receipts are withdrawn. No per-reader, per-object or per-request metering record exists anywhere. The served figure is the host's unverified report, paid only up to an owner-set cap, or not billed under flat pricing | 6.2, 6.3, principle 4, DR-0049 items 2 to 5 | **Met by removal.** The contradiction is gone. The condition as written (an unlinkable aggregate-proof protocol with a conformance test) is not met; none is designed (OM12, rebuttal note 2) |
| A | R7 | BLOCKING | DR-0051 claims choices the document leaves undecided | c | DR-0051 no longer claims them. Item 3 lists what it does not choose. Each is a field of a signed economic parameters record; with any field unset no price is published and no revenue taken (EC-37); the transfer formula is exact once they are set. Stage gates have criteria checkable from records. Options, a recommendation and dependencies for each choice are in section 14 | 9, 10, 11, 13, 14 | **Not met.** The condition was that the binding text select the base, pass-through treatment, independent-host obligation, commons share, funded period and transition criteria. The author was instructed not to select them. The contradiction the reviewer identified is removed; the selection is not made |
| A | R8 | BLOCKING | EC-4 contradicts the migration barrier | a | EC-4 is qualified. Six cases state when an owner can leave a refusing host and what is lost. "Lock-in is not possible by design" is withdrawn. A placement rule (`no_majority_group`) defines the ranges for which the no-lock-in statement may be made; others are labelled operator-reliant; one copy is labelled locked (EC-27) | 4, 4.4, DR-0048 item 9 | Met in text (the condition offered qualification as sufficient). The cases rest on protocols of `0.1.3.3.4` that are not yet model-checked (OM11) |
| A | R9 | MAJOR | The stale-data penalty catches the permitted stale and unverifiable read states | a | The row is replaced by fault F2: content that fails verification, or two statements by one host key that cannot both be honest under the checkpoint rules. Serving data labelled stale or unverifiable is never a fault (EC-33) | 7.2, DR-0050 item 4 | Met in text |
| A | R10 | MAJOR | Receipts cost more than the small reads they meter | a | No signature, commitment or sampling on the read path. Metering is two counter increments per response and one signed record per range per period, estimated at 200 to 260 bytes | 6.2 | **Partly met.** Met by removal for the stated mechanism. The byte and CPU budget for what remains is an estimate with no budget row yet (OM6) |
| A | R11 | MAJOR | The arithmetic omits traffic and compute terms | b, part c | Section 8.5 adds log replication, repair, audit challenges, drills, meter and attestation records, retransmission, link and stub metadata, migration, checkpoint distribution and CDN fill, each as a formula with an illustrative coefficient and a sensitivity range, and a peak-to-mean treatment. EC-41 forbids using section 8 for a budget or price before measurement | 8, 8.5 | **Partly met.** No coefficient is measured (OM5). Checkpoint distribution and CDN fill are named and not estimated |
| A | R12 | MAJOR | Durability targets cannot be implemented or tested from copy counts | a, part c | The percentages are withdrawn (EC-28). Each tier has required counted copies and declared domains, a repair objective, a loss event definition, a threat model, a named calculation method and five observable compliance tests | 5, DR-0048 item 10 | **Partly met.** The calculation has not been run, so no figure exists (OM1). `0.1.3.3.13` still states the Standard figure |
| A | R13 | MAJOR | Meter erasure and dispute retention are not reconciled | b, part c | Two record classes: the owner's meter copy (owner's data, erased with it) and the settlement record (range-period totals and amounts, held by the two parties, surviving erasure until the later of legal retention, dispute close and hold release; in the residual schedule). Access roles and the closed field list are stated. Audit evidence is kept for the same time (EC-8, EC-31) | 6.3, DR-0049 item 6 | **Partly met.** Controllers, the lawful basis and the length of retention are legal questions (AQ-7) and are not stated |
| A | R14 | MAJOR | Published revenue objects are not independently checkable | b, part c | EC-14 now says publication is tamper-evidence, not completeness. A ledger schema with refunds, pass-through basis and related-party amounts is given. EC-38 requires an independent attestation reconciled to bank, processor and marketplace records, and the transfer is described as self-reported until one is published | 10 | **Partly met.** The attestor and frequency are a founder decision (FD-11) |
| A | R15 | MINOR | A simpler quota, voucher and fixed-grant model | a | Adopted in substance: hard range caps for egress, vouchers for stubs, fixed-budget grants for public hosting, no reader receipts. One difference: quotas are caps, not prepaid balances, because prepaid value raises AQ-2 | 3.1, 3.2, 6.2 | Met in text |
| B | R1 | BLOCKING | A host is paid for bytes no reader received; the commons pays the fraud; CDN reads cannot sign receipts | a | Receipts withdrawn; the commons pays flat for slots under a hard period budget (EC-15, EC-16); "a CDN invoice is not verified bytes served" is normative text; the owner's exposure to an inflated figure is the egress cap (EC-30) | 3.1, 6.2, 7.4 | Met in text. (The condition's middle clause, "bills only aggregated receipts", is met by there being no receipts) |
| B | R2 | BLOCKING | The miss penalty cannot be implemented; forfeiture is inoperative | a | Payment requires a quorum pass attestation the host holds (EC-32). Lack of one is unpaid work, not a penalty. F4 has a numeric threshold (three consecutive non-void periods, proposed) and a quorum proof. Forfeiture and forced re-homing at the host's cost are disabled until a bond instrument exists (EC-34) | 7.1, 7.2, 7.3, DR-0050 | **Partly met.** The text matches the condition. The attestation protocol is a change in `0.1.3.3.4` (OM3) |
| B | R3 | BLOCKING | The floor can be reported met by copies in one failure domain | a | DR-0048 item 2: a copy counts only under K1 to K4 including the placement test EC-23. Item 5: owner devices do not count toward a promised floor until a failure-domain test for them is specified | 4.1, DR-0048 | Met in text, with the limit stated: the test is over declarations |
| B | R4 | BLOCKING | DR-0051 does not contain the base or the commons share it claims to fix | c | As A-R7. Principle 6 and EC-12 now agree (the third is on the project company's lines only). The parameters record requires a single named setter for the commons share. Reviewer B's 33.3 against 6.7 example is in section 10 with its consequence | 1, 10, 13, 14 (FD-3, FD-9) | **Not met.** The condition was that the sentence pick gross or net, define pass-through, and state the share or its single setter. None is picked, by instruction. The text now cannot be implemented two ways, because it cannot be implemented at all until the record is filled |
| B | R5 | BLOCKING | No quota, no prepaid settlement, no rule that unpaid stubs stay out of the journal | a | EC-18 names the free quota as the byte budgets of `0.1.3.3.2` section 9 and says an over-budget stub is refused, not journaled and not acknowledged as durable unless it carries a valid voucher | 3.2, DR-0047 item 4 | Met in text |
| B | R6 | BLOCKING | A host can be pinned for ever or leave mid-copy | a | Capacity cap `rehome_egress × notice_period × u` (EC-25) with a worked example; the placement signer must finish by the notice deadline; a host that served through its notice is released without fault; the last-replica retention duty is kept and paid (EC-26) | 4.3, DR-0048 items 7 and 8 | Met in text. The values are proposals. One arithmetic correction is in rebuttal note 3 |
| B | R7 | MAJOR | Sampling receipts exports per-reader records | a | As A-R6. The meter record's field list is normative and closed: range, operator, role, period, sizes, byte totals, agreement hash, informational joules, chain hash, signature | 6.3 | Met in text |
| B | R8 | MAJOR | Deadlines too short to fetch fail honest cold hosts | a, part d | Separate response windows for hot and cold, set longer than local read. The claim that a window defeats fetch-on-challenge is withdrawn; bulk-read drills, with separate hot and cold floors and a quorum, are the measure against proxying. "Repeatedly" is three periods | 7.1, 7.4 | **Partly met.** The condition also asked for a deadline *shorter than cross-host fetch*; that is declined (rebuttal note 5). Values are OM4 |
| B | R9 | MAJOR | Publishing host-failure evidence publishes placement | a | The public record is aggregate counts per operator with evidence hashes; no range or owner identifier; evidence stays in the owner's audit log and with the parties (EC-11) | 7.2, DR-0050 item 6 | Met in text |
| B | R10 | MAJOR | Energy is priced twice | a | Joules are removed from the billing units. Power stays inside `s`. Joules are reported from ledger coefficients with a version and hardware baseline (EC-29) | 6.1, 8 (symbols), DR-0049 item 1 | Met in text |
| B | R11 | MAJOR | "No lock-in" is false for one copy or for erasure-coded data with no second replica | a | As A-R8. Case 6 states the single-copy lock-in; cases 3 and 5 state the fragment condition | 4.4, 8.1 | Met in text |
| B | R12 | MAJOR | A free tier with no personhood proof is an open bill | a, part c | The free tier is left out of the adopted model (EC-39, DR-0047 item 9). It can be added only by a founder decision that sets a per-account cap, a tier ceiling and an account-creation cost as normative values | 5, 9, 14 (FD-1) | Met in text (the condition's first alternative) |
| B | R13 | MAJOR | Erasing meter records destroys payment and dispute evidence | b | As A-R13 | 6.3 | **Partly met.** Which totals survive and under whose keys are stated. "For how long" is stated as a rule (the later of three events) whose first term is a legal period this document does not supply (AQ-7) |
| B | R14 | MAJOR | Three payers for resolution; one reading bills lookup volume | b | One rule: each zone is paid for by its authority at a flat cost that never varies with lookups; no lookup count is collected for billing; a table names the authority for each kind of zone (EC-21) | 3, 3.3, DR-0047 item 7 | Met in text |
| B | R15 | MINOR | Bill audited byte-months, cap the commons grant, keep joules in the ledger | a | Adopted. One difference: a capped, unverified served-byte line remains as an option beside flat pricing | 3.1, 3.2, 6 | Met in text |

Counts by primary class, 30 objections: **a 22, b 6, c 2, d 0.** Eight objections also have a part that is class c (A-R3, A-R4, A-R5, A-R11, A-R12, A-R13, A-R14, B-R12) and one a part that is class d (B-R8).

## 2. Votes with a required change

| Reviewer | Decision | Vote | Required change | What was done | Status |
|---|---|---|---|---|---|
| A | DR-0047 | REJECT, blocking | Commons admission and hard budgets, exhaustion behavior, disappeared-owner policy, idempotent preauthorized stub settlement and dispute protocol | Section 3.1, 3.2; DR-0047 items 4, 5, 8. Disappeared owner: the grant is not renewed without a live applicant | Partly met (budget values, FD-10) |
| A | DR-0048 | REJECT, blocking | Define eligible commitments, settle owner devices, independent operators and domains per tier, a test that rejects co-resident or commonly controlled replicas | Sections 4.1, 4.2, 5; DR-0048 items 2 to 6 | **Not met as asked**: the test is over declarations (A-R3) |
| A | DR-0049 | REJECT, blocking | Canonical meter events and period rules, an unlinkable aggregate proof, audit access and retention, versioned and calibrated joule estimator | 6.1 defines both units, the fixed month, what is and is not counted and partial periods; 6.3 gives access and retention; joules carry a coefficient version and baseline and are not billed | Partly met. No aggregate proof: the thing to be proved is no longer paid on (OM12) |
| A | DR-0050 | REJECT, blocking | Challenge, evidence, auditor selection, quorum, partition, appeal, bond custody, bond sizing, host identity continuity, before penalties are enabled | 7.1, 7.2, 4.2. Bond sizing as a formula; bond custody not specified because no instrument exists; penalties disabled | Partly met (OM3, AQ-1, FD-2) |
| A | DR-0051 | REJECT, blocking | Make base, pass-through, independent-host obligation, commons share, funded period and stage gates binding after review | Not selected. Parameters record, formula, gates with criteria, section 14 | **Not met** |
| B | DR-0047 | ACCEPT_WITH_CHANGES, blocking | Refuse stubs over the proposal budget unless prepaid; state the public-serving case as a capped exception; name who sets the commons minimum | Items 4 and 8 do the first two. The setter of the minimum is a required field of the parameters record and is not named (FD-9) | Partly met |
| B | DR-0048 | ACCEPT_WITH_CHANGES, blocking | Count a copy only after a specified independence test; owner devices do not count until it exists; maximum bytes per host and a re-home deadline | Items 2, 5, 7, 8 | Met in text |
| B | DR-0049 | ACCEPT_WITH_CHANGES, blocking | Receipt fields with no reader or object id; exclude unverified CDN bytes and cap the commons grant; drop joules or remove power from the storage price | No receipts; meter fields closed; EC-16; joules dropped from the bill | Met in text |
| B | DR-0050 | ACCEPT_WITH_CHANGES, blocking | Quorum pass attestation as the condition of payment; numeric miss and deadline rules; suspend forfeiture until the bond instrument is adopted | Items 1, 2, 5, 7 | Partly met (protocol in `0.1.3.3.4`) |
| B | DR-0051 | ACCEPT_WITH_CHANGES, blocking | Pick gross or net and define pass-through; state the commons share or its single setter; lock the 12-month runway or remove it from the mandatory list | Not picked. The 12 months is removed from the mandatory list: section 11 item 5 now refers to `funded_period_months`, and 12 is a recommendation (FD-8) | **Not met** for the first two; met for the third |

## 3. Contradictions listed by the reviewers

| Reviewer | # | Contradiction | What was done |
|---|---|---|---|
| A | 1 | DR-0049 against EC-6's sampled receipts | Receipts withdrawn (6.2) |
| A | 2 | Principle 4 against EC-7's flat serving | Principle 4 restated: verified where possible, otherwise only under a hard cap |
| A | 3 | EC-4 against the migration barrier | EC-4 qualified (4.4) |
| A | 4 | The stale penalty against permitted stale reads | F2 and EC-33 (7.2) |
| A | 5 | DR-0047 against the Foundation-funded Baseline tier | Baseline is not offered (EC-39); a free tier would be a stated exception by founder decision |
| A | 6 | Section 11's 12 months against section 14 | Section 11 item 5 refers to the parameters record; FD-8 |
| A | 7 | DR-0051 against section 10 | DR-0051 item 3 says what it does not choose |
| B | 1 | Owners pay for replicas against commons serving | Stated as the one exception (DR-0047 item 8) |
| B | 2 | "Linkers pay" against "charged or refused", no quota | EC-18 to EC-20 |
| B | 3 | EC-10 against the miss penalty | EC-32: a miss is unpaid, not a fault |
| B | 4 | Owner devices proposed and open in one cell | The cell now says: only toward an owner's own floor (EC-22). G17 text annotated |
| B | 5 | Principle 6, EC-12, section 10 and DR-0051 on the base | Principle 6 and EC-12 agree on scope. The base is undecided and no longer claimed |
| B | 6 | 12 months against founder item 7 | As A-6 |
| B | 7 | DR-0049 against EC-6 | As A-1 |
| B | 8 | Principle 4, the collusion bound and commons serving, with CDN reads | 3.1 and 6.2; cheat table rewritten (7.4) |
| B | 9 | `s` includes power against a joule meter | EC-29 |
| B | 10 | EC-4 against one copy and erasure-coded equivalents | 4.4 cases 3, 5, 6 |
| B | 11 | "Caches only" against open question 4 | 3.1, last paragraph: the grant runs out and is not renewed. Funding an archive is FD-10 |
| B | 12 | Zone funding in one row | EC-21 (3.3) |
| B | 13 | Public pass and fail evidence against unpublished placement | EC-11 |
| B | 14 | Volunteer "paid by credits" against "earns nothing" against question 7 | Earns nothing, in the table, in EC-40 and in 7.4. Whether that ever changes is FD-12 |
| B | 15 | Durability percentages against unsolved independence | Percentages withdrawn (EC-28) |

## 4. "Must settle before code" items

| Reviewer | Item | Outcome |
|---|---|---|
| A | [Declared] Owner-run devices toward the floor | Settled for promised floors: they do not count (EC-22). G17 itself **not settled** (OM2) |
| A | [Declared] Independent operators and domains without a registrar | Declarations, placement test, attestors chosen by owners (4.1, 4.2). Verification **not settled** (OM2, OM13) |
| A | [Declared] Noise on published aggregates | Closed: nothing per private range is published (EC-9) |
| A | [Declared] A public object after its owner disappears | Rule written (3.1). Archive funding **not settled** (FD-10) |
| A | [Declared] Who sets the commons share and how it is collected | **Not settled** (FD-9). A single setter is required by the parameters record |
| A | [Declared] Librarians sharing in savings | Closed for the adopted model: no (EC-40). FD-12 could change it |
| A | [Declared] Volunteer credits | Closed for the adopted model: none (EC-40). FD-12 |
| A | [Declared] Unit of the Librarian's spending limit | Proposal written (section 12 question 8). **Not settled** (OM9) |
| A | [Declared] Baseline size, bond form, one-third base, project hosting, token, vendor credits, funded period | **Not settled.** FD-1 to FD-8, each with options and a recommendation |
| A | [Undeclared] Exact definitions of byte-months and bytes served | Written (6.1). Depends on the checkpoint committing a stored size (`0.1.3.3.4`) |
| A | [Undeclared] Cross-operator stub pricing and settlement | Removed; voucher specified (3.2) |
| A | [Undeclared] Receipt privacy, auditor trust, delivery, partition, appeal, retention | Receipts removed. Audit: written (7.1, 7.2); **not modelled** (OM3) |
| A | [Undeclared] Commons admission limits and exhaustion | Written (3.1). Values FD-10 |
| A | [Undeclared] Durability-tier failure models, domains, repair deadlines, calculation | Domains, deadlines, loss event and method written (5). **Calculation not run** (OM1) |
| A | [Undeclared] Host identity continuity, rotation, re-entry, beneficial owner | Written (4.2). Legal parts **not settled** (AQ-8) |
| A | [Undeclared] Meter retention against erasure, key destruction, unpaid bills, holds | Written (6.3). Period and lawful basis **not settled** (AQ-7) |
| A | [Undeclared] Calibration, versioning and disputes for joule accounting | Joules are not billed, so there is nothing to dispute; reports carry version and baseline (6.1) |
| A | [Undeclared] Independent reconciliation of revenue | Written (EC-38). Attestor **not settled** (FD-11) |
| B | Q1 / G17 and the failure-domain test | As A |
| B | Q2 independence without a registrar | As A |
| B | Q4 the ownerless public object | As A |
| B | Q5 and the one-third base | **Not settled** (FD-3, FD-9) |
| B | Q8 the spending unit | **Not settled** (OM9) |
| B | Q3, Q6, Q7 | Closed for the adopted model (EC-9, EC-40) |
| B | Undeclared: free stub quota and prepaid-or-refuse | Written (EC-18) |
| B | Undeclared: receipt field list | No receipts; meter field list written (6.3) |
| B | Undeclared: challenge quorum, "repeatedly", hot and cold deadlines | Written as proposals (7.1). Values OM4 |
| B | Undeclared: maximum bytes per host, re-home deadline | Written (EC-25, EC-26) |
| B | Undeclared: which meter totals survive erasure, for how long | Written; the legal period is AQ-7 |
| B | Undeclared: free-tier size and Sybil cap | No free tier (EC-39); FD-1 |
| B | Undeclared: the zone-operator assessment base | Written: flat per zone, may vary with record count, never with lookups (EC-21) |

## 5. Reviewers' predictions

Each is kept as a test or a measurement.

| Reviewer | Prediction | Where it is kept |
|---|---|---|
| A | Sybil identities on one disk satisfy the nominal floor | The Sybil-enrolment compliance test of section 5 covers the declared case. The undeclared case is expected to succeed against this design and is stated as not solved (7.4, OM2) |
| A | Receipt metering costs at least 20% CPU or 10% wire bytes on 1 KiB reads | Receipts are gone. The threshold is kept as the acceptance test for the remaining meter (OM6) |
| A | The top 1% of public ranges take over half of commons egress or exhaust the budget | Bounded by EC-15 and the per-range cap; measured in the first 90 days of grants (OM14) |
| B | Sockpuppet receipts collect commons funds | No receipts and no per-byte commons payment. Re-stated as a red-team test of a granted host (OM15) |
| B | A short deadline fails honest cold hosts | Acceptance measure for the response windows (OM4) |
| B | Counting owner devices loses a "durable" write in a single-site fault | Owner devices are not counted (EC-22). The single-domain fault-injection test of section 5 is this test and must not certify them |

## 6. Items applied from other round-three records

The task asked that the "Changes needed elsewhere" sections of the records already in `round3-resolutions/` be read and the items addressed to `0.1.3.3.11` applied. Records read: spec01, spec02, spec03, spec04, spec05, spec06, spec08, spec09. Three address this document; spec01, spec03, spec05, spec06 and spec09 address nothing to it.

| Source | Item addressed to `0.1.3.3.11` | Applied as | Section |
|---|---|---|---|
| spec02 (section 5) | "Charging linkers beyond the free budgets, and for the reserved reply room of a non-vetoable link" | The free budgets are named as the free quota and over-budget stubs are refused (EC-18). There is no charge across operators (EC-19); a voucher is specified and disabled. The reply room is the linker's own stored bytes and is billed in the linker's range (EC-20). **Not fully applied:** `0.1.3.3.2` section 8.2 says the cost of a non-vetoable type's stubs at the target "falls on the linker". With no cross-operator charge that cannot be implemented; declared open (OM10) and returned to `0.1.3.3.2` | 3.2 |
| spec04 (section 5) | "The failure-domain commitment as a hosting-agreement term; the floor is an audit standing" | The plain statement of `0.1.3.3.4` section 10.3 is adopted as binding here. K1 to K4 are restated with where each is enforced; K2 is a hosting-agreement term and its breach is fault F3; the legal nature of the commitment is AQ-6 | 4.1, 7.2, DR-0048 item 2 |
| spec08 (section 6) | "G17 with section 6 item 4" (the withdrawn policy of counting an owner's own devices toward durability) | The table cell that proposed "yes, if audited" is replaced. EC-22 follows items 4a to 4d of `0.1.3.3.8` section 6: no promised floor; reported as additional copy, independence not verified; an owner-reliant personal floor is allowed; no projection assumes the saving (8.3). The quoted G17 text is kept and annotated | 4, 4.1, 8.3, 12 |
| spec08 (section 6) | "The joule estimates of DR-0049 to use ledger coefficients and name their hardware baseline" | Joule figures are computed from the efficiency ledger's coefficients and each carries `coeff_version` and `baseline_id`. Joules are also removed from billing (B-R10) | 6.1, 6.3 |
| spec08 (sections 5 and 1), named in the task message | Revised per-stub and per-link byte costs of `0.1.3.3.8` revision 3 | Stub 100 to 125 bytes: the 1 MiB open budget holds about 8,400 to 10,500 stubs (3.2); a hub of 10^9 stubs is 100 to 125 GB per journal replica, and about 2.4 PB in the post-quantum one-leaf case that `0.1.3.3.8` leaves open (8.3). Cross-range link 230 to 360 durable bytes: 45.5 to 71.3 MB as an upper bound for today's 198,000 links (8.1); a metadata row in the omitted-terms table (8.5). All are that document's estimates and are labelled so | 3.2, 8.1, 8.3, 8.5 |

## 7. Changes needed elsewhere

None of these was made. The same list is section 17 of the specification.

| Document | Change | Needed for |
|---|---|---|
| `0.1.3.3.0` Architecture Overview, register | Replace the one-line statements of DR-0047 to DR-0051 with summaries of the revision 2 text. DR-0047: refusal beyond the free budgets, not payment. DR-0049: no joule metering; two record classes in place of "meter data is the owner's personal data". DR-0050: payment on attestation; forfeiture disabled. DR-0051: the base is not decided | A-R7, B-R4, B-R5, B-R10, A-R13 |
| `0.1.3.3.0`, section 8 item 6 | "A host that lies produces signed evidence against itself" holds for a wrong response, not for a silent or proxying host | A-R4, B-R2 |
| `0.1.3.3.2` Link Model, sections 8.2, 9, 22 | Stubs beyond the free amounts are admitted by a voucher, free until sale is enabled; voucher redemption in the acceptance rule and journal record; the non-vetoable type's budget cannot be charged to the linker (add OM10 to O6) | A-R2, B-R5 |
| `0.1.3.3.4` Replication, section 10.1 | Beacon-derived picks, auditor set and quorum, `AuditPass`, `AuditAbsent`, response windows by storage class, void periods, the witnessed-response path, appeal; add to the protocols to be modelled | A-R4, B-R2, B-R8 |
| `0.1.3.3.4`, section 3.2 | The range checkpoint commits to a stored size | A's DR-0049 change |
| `0.1.3.3.4`, sections 9 and 10.3 | Release at the notice deadline beside INV-H1; control groups and `no_majority_group` in K3 | B-R6, A-R3, A-R8 |
| `0.1.3.3.5` Control Plane | A witnessed entry for timestamping an audit response; the beacon as a defined checkpoint value, with a stage 0 statement; enrolment records in an operator's key history; operator, control group, site and region per counted replica in the placement record | A-R4, A-R5, A-R3 |
| `0.1.3.3.6` Security | Eight domain tags (listed in section 17 of the specification); section 9: metering creates no per-reader state | Interface |
| `0.1.3.3.7` APIs | Wire forms of the meter record, the voucher on `PutStub`, the audit response and receipts; operator-reliant and owner-reliant labels | Interface |
| `0.1.3.3.8` Efficiency | Budget row for the meter record and attestations; audit and drill volume in the background budgets | A-R10, OM6 |
| `0.1.3.3.9` Roadmap | Conformance tests (placement, Sybil enrolment, single-domain fault injection, over-budget stub refusal, the grant budget invariant); a model for the audit protocol; the OM items against milestones | A-R3, B-R3, A-R1 |
| `0.1.3.3.10` Librarian, section 4.1 | `budget.unit` (OM9); an explicit egress cap; control groups and `no_majority_group` in `durability_floor`; grant slots and their allowance in the serving set | EC-30, EC-23, EC-17 |
| `0.1.3.3.10`, section 11.3 | Still says an owner's own audited copies count toward the floor; align with `0.1.3.3.8` and EC-22. Joules are reporting only | G17, B-R10 |
| `0.1.3.3.10`, section 10.1 | Hub estimate: 100 to 125 bytes per stub; the 28 GB packed-block figure is withdrawn in `0.1.3.3.8` | Consistency |
| `0.1.3.3.12` Lifecycle and Legal | The settlement record in the residual schedule; a grant ends without a live applicant; its question 10 points to AQ-1 and AQ-2 | A-R13, B-R13, A-R1 |
| `0.1.3.3.13` Operations, sections 2.1, 2.3, 10 | The 99.9999999% durability objective has no model behind it; challenge coverage by attestation per period; runbooks for a void period and an F4 appeal | A-R12, B contradiction 15 |

## 8. Founder decisions and attorney questions

These are sections 14 and 15 of the specification, where each has its options, a recommendation with reasons, and what depends on it. They are listed here so that this record shows what the author did not decide.

**Founder decisions (15).** FD-1 free hosted tier. FD-2 form of the bond. FD-3 base of the one third. FD-4 whether independent hosts owe anything. FD-5 whether the company runs paid hosting. FD-6 the Token Exchange. FD-7 vendor credits. FD-8 funded period before opening. FD-9 the commons share, the commons minimum and who sets them. FD-10 public-serving grant budget, caps, priority and an archive for ownerless public objects. FD-11 who attests the ledger and how often. FD-12 volunteer earnings and Librarian compensation. FD-13 sale of stub vouchers. FD-14 stage 3 thresholds and contract defaults. FD-15 identity attestation of operators. Revision 1 listed seven; FD-9 to FD-15 are choices the text had been making silently or leaving without an owner.

**Attorney questions (15; AQ-3 and AQ-4 also need an accountant).** AQ-1 holding hosts' deposits. AQ-2 prepaid credits and vouchers. AQ-3 the status and consequences of the one-third statement. AQ-4 agent or principal for resold capacity. AQ-5 what agreements and public text may say about durability. AQ-6 the legal nature and enforceability of the failure-domain commitment and forfeiture. AQ-7 the settlement record as personal data, roles, retention and lawful basis. AQ-8 identity checks on hosts, common control, successor liability, publishing fault records. AQ-9 duties attached to commons-funded public hosting. AQ-10 the company hosting on a Foundation-funded commons. AQ-11 vendor credits. AQ-12 volunteers and individual hosts. AQ-13 tokens. AQ-14 insolvency. AQ-15 the appeal forum.

No price, legal conclusion or measured figure was introduced. Every number in the specification is a proposal, an illustration with its inputs shown, or another specification's estimate cited as such. The recommendations in section 14 are advice and are labelled as advice; where one turns on a legal or accounting answer it is stated as conditional.

## 9. Declared open items

Section 16 of the specification, with the objections each keeps open.

| ID | Open item | What settles it | Blocks | Keeps open |
|---|---|---|---|---|
| OM1 | Annual loss probability of each tier | Loss model with published inputs, run and checked by fault injection | Any durability figure; cold tier (M6) | A-R12 |
| OM2 | Detecting a proxy-only or co-located replica; G17 | The adversarial proxy experiment (OI-7 of `0.1.3.3.4`); a failure-domain test for owner devices; panel vote | Counting owner devices toward a promised floor; any claim of verified independence | A-R3 |
| OM3 | The audit attestation protocol | Specification in `0.1.3.3.4`; a model with a withholding auditor, a partition and a biased beacon; a stage 0 rule | Paying on attestation; stage 2 | A-R4, B-R2 |
| OM4 | Response windows and drill floors | Measured local read latency and throughput by storage class | Setting the windows (M6) | B-R8 |
| OM5 | Coefficients of section 8 | Measurement; the efficiency ledger; a sensitivity run | Any budget, price, cap or funded period derived from section 8 | A-R11 |
| OM6 | Budget of the meter record and attestations | A budget row in `0.1.3.3.8`; reviewer A's 20% and 10% thresholds as the test | Binding the meter format | A-R10 |
| OM7 | The founder decisions | The founder | Stage 2 for most; the first grant for FD-10 | A-R7, B-R4, parts of A-R1, A-R5, A-R14 |
| OM8 | The attorney questions | Written answers | As section 15 of the specification states | Parts of A-R5, A-R13, B-R13 |
| OM9 | Unit of the Librarian's spending limit | Panel decision with `0.1.3.3.10` | Enforcing the egress cap in the engine | — |
| OM10 | Paying for stubs of a non-vetoable link type | A design, or a decision that the type's free budget is all there is | Registering any such type | spec02 item, partly applied |
| OM11 | EC-27's cases | Models M1 and M2 and the restore path, run with a refusing host | Stating the no-lock-in claim publicly | A-R8 (residual) |
| OM12 | Verified serving without identifying readers | Research; none proposed | Nothing | A-R6 (the literal condition) |
| OM13 | Independence without a registrar | Experience with attestors | Nothing in the formats | — |
| OM14 | Concentration of commons-funded serving | Measurement in the first 90 days of grants | Raising any cap | — |
| OM15 | Commons drain by a granted host | Red-team exercise | The first grant | — |

## 10. Rebuttals

No objection is rejected outright. Five points are answered in part, so that the reviewers can reply to them.

**1. Reviewer A, R1: "authenticated demand accounting".** Not provided, because the revised design does not account for demand in order to pay. Authenticating demand means identifying readers or trusting hosts' counts, and the first breaks principle 5 while the second is what reviewer B's R1 attacks. A grant is committed before the period begins and costs the same whether one reader comes or a million fake ones do. Fake demand can still spend a range's allowance early and send it back to its owner's own replicas; that harms the range, by a bounded amount, and costs the commons nothing more. If the reviewer holds that the harm to the range needs its own defence, that is a rate-limiting question for `0.1.3.3.7` and `0.1.3.3.10` and is not answered here.

**2. Reviewer A, R6: an unlinkable aggregate-proof protocol.** Not designed. The contradiction the objection identified is removed by deleting receipts. The condition as written asks for something stronger, a protocol with a conformance test showing an auditor cannot recover a reader-to-range event. This document knows of no such protocol it can specify with confidence, and the simpler model both reviewers proposed (A-R15, B-R15) does not need one. It is recorded as OM12. The served-byte figure is in consequence unverified, and the document says so wherever it appears.

**3. Reviewer B, R6: the figure "at 10 Gbps sustained, 30 days moves roughly 324 TB".** The objection is accepted and the design changed. The figure is off by a factor of ten: 10 Gbit/s is 1.25 GB/s, and 1.25 × 2,592,000 s = 3,240,000 GB, about 3.24 PB. 324 TB is the result for 1 Gbit/s. The reviewer's conclusion holds at either figure, since a host committed to 10 PB cannot be emptied in 30 days at 10 Gbit/s. The worked example in section 4.3 uses the corrected arithmetic.

**4. Reviewers A, R7 and B, R4: select the base.** This is not a claim that the reviewers are wrong. They are right that a decision which says it fixes the base and does not is defective, and DR-0051 no longer says so. They also ask that it be fixed. That is a choice about what a public promise of "1/3 of all revenue" means and whether a company can lawfully and properly account for resold capacity as an agent. The author was instructed that such choices belong to the founder and an attorney, and agrees. What the revision offers in place of a selection: the choice is now impossible to skip (EC-37 blocks prices and revenue until every field is set), the arithmetic is exact for either answer, and section 14 gives a recommendation with reasons. Both objections are recorded as not met.

**5. Reviewer B, R8: a deadline "longer than local cold-read latency and shorter than cross-host fetch".** The first half is adopted. The second is declined, with the reason. An audit response is a few blocks of a few kibibytes. Fetching them from another host in the same facility takes milliseconds; reading them from a spun-down disk or an archive tier takes seconds to hours. For cold storage there is no deadline that an honest host meets and a proxying host misses, and for hot storage the gap is too small to rely on across the public internet. `0.1.3.3.4` section 10.2 already says a deadline makes fetching "harder, not impossible", and revision 3 of that document removed the claim that the audit establishes independence. This revision therefore sets windows for the convenience of honest hosts and puts the cost on proxying through bulk-read drills, where the quantity read is large enough that fetching it is slow and expensive. If the reviewer knows a deadline rule that separates the two cases for a small response, the author would adopt it.

One clarification, not a rebuttal. Reviewer A, R3 and R12 and reviewer B, R3 and contradiction 15 all rest on the same fact: this design cannot prove that copies are independent. The revision does not argue with that. It withdraws every statement that depended on such a proof, including the durability percentages, the "not possible by design" sentence and the claim about timing evidence, and replaces them with statements about declarations, commitments and tests that are true as written.

## 11. Not met, in one place

- **A-R7, B-R4, and both reviewers' DR-0051 votes:** the base of the one third, the definition of pass-through, the independent-host obligation, the commons share and its setter, and the stage thresholds are not selected. By instruction, and recorded as founder decisions FD-3, FD-4, FD-9, FD-14 with attorney and accountant questions AQ-3 and AQ-4.
- **A-R3 and reviewer A's DR-0048 vote:** independence is tested over declarations, not verified (OM2).
- **A-R6, literal condition:** no unlinkable aggregate proof; receipts were removed instead (OM12).
- **A-R1, one clause:** no authenticated demand accounting (rebuttal note 1). Cap and budget values are a founder decision.
- **B-R8, one clause:** no deadline shorter than a cross-host fetch (rebuttal note 5).
- **A-R4, B-R2, reviewer A's DR-0050 vote:** the attestation protocol is written here but belongs to `0.1.3.3.4`, where it is not, and is unmodelled (OM3). Bond custody is not specified because no bond instrument exists.
- **A-R5, A-R13, B-R13, A-R14:** the parts that are legal or founder matters (beneficial ownership and successor liability; retention period and lawful basis; the attestor) are stated as questions, not answered.
- **A-R11, A-R12, A-R10:** nothing is measured and no loss model is run (OM5, OM1, OM6).
- **The spec02 item on non-vetoable link types:** the reply room is charged; the target-side budget cannot be charged to the linker in this design (OM10).
- **B-DR-0047, one clause:** who sets the commons minimum is not named (FD-9).
