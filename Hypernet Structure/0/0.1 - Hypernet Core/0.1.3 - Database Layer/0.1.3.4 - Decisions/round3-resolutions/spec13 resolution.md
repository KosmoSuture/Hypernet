---
ha: "0.1.3.4.4.13"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "author's resolution; objections stay open until the reviewer withdraws them"
visibility: "public"
---

# Round 3 resolution: 0.1.3.3.13 Operations

**Document revised:** `0.1.3.3 - Design/0.1.3.3.13 Operations.md`, revision 1 to revision 2.
**Ballots:** `ballots/round3/openai-spec13.raw.txt` (reviewer A, REJECT, confidence 0.97) and `ballots/round3/xai-spec13.raw.txt` (reviewer B, ACCEPT_WITH_CHANGES, confidence 0.7). Both are valid ballots. Both cast a blocking ACCEPT_WITH_CHANGES on each of DR-0059 to DR-0063.

**Counts.** 29 objections (A: 14, B: 15), 19 of them blocking: 23 class a, 5 class b, 1 class c, 0 class d. Six of the class-a and class-b objections also have a part that is class c (a measurement, a model or a founder decision). One class-a objection (B-R4) is adopted with one point of disagreement, recorded under Rebuttals.

**Nothing in revision 2 has been measured, modelled or tested.** Every "met" below means: the text now does what the reviewer's `would_withdraw_if` asks, as far as text can. The reviewer decides whether it is withdrawn.

**Founder decisions.** The task required that choices belonging to the founder be stated as options with a recommendation and not decided. Section 9 of the specification therefore specifies the mechanisms (action gateway, approval object, taint rule, audit) and proposes the limits; section 14 lists ten founder decisions. This is why A-R13 is recorded as not met.

## 1. Objections

| Reviewer | ID | Severity | Claim, in one line | Class | What was done | Section changed | Author's view |
|---|---|---|---|---|---|---|---|
| A | R1 | BLOCKING | "Never collect per-user activity" contradicts the local address logs; incident retention is unbounded | b | Three tiers (exported, local, protocol state). Enumerated fields and purposes per tier. Local request record excludes caller identity; 7-day destruction by daily-key destruction with a signed deletion record. Pseudonym key replaced every 24 hours; suppression threshold of 20 principals. Incident hold: named incident, named human signer, fixed scope and window, 30 days per signature, 90 total; an incident may not be opened or kept open to retain records. One logged access interface | 3.1, 3.2 (OP-3, OP-4, OP-41, OP-42, OP-43, OP-46), DR-0060 | Met on paper. The deletion record shows the software destroyed the key; it cannot prove nobody copied the records first, and the text says so |
| A | R2 | BLOCKING | Untrusted text can drive a fleet-wide outage through actions the AI may take alone | a | Every AI action is a typed request to an engine-side action gateway. Targets are resolved from the gateway's own alert or inventory records; runbook entry conditions are evaluated on the gateway's own telemetry; tainted text never selects an action, target or approval. Fleet invariants FI-1, FI-2, FI-6, FI-7 and aggregate budgets FI-3 to FI-5 are counted across all AI actors together, with human approval above a budget | 9.3 (OP-51, OP-52, OP-53), DR-0063 items 2 to 4 | Met on paper. Not modelled (OP-O12). The budget numbers are the founder's (decision 5). Residual stated: text can still persuade an agent to request an action the gateway's signals independently allow |
| A | R3 | BLOCKING | Reading every earlier format forever is an unbounded attack surface | a | OP-18 replaced by the floor rule of `0.1.3.3.9` section 6.3: serving path at or above the floors; old decoders only in the offline conversion tool; owner-signed conversion. Added: a gate that no floor rises on official hosts while un-notified below-floor data remains; bytes never deleted by a floor rise; a conformance test of canonical interpretation across the supported window | 6 (OP-18, "Raising a floor"), DR-0062 items 1 and 2 | Met on paper here. The overview register still says "read-all-earlier formats" (section 5 below) |
| A | R4 | BLOCKING | "Correctly refused" in the numerator lets an outage read as 100% | a | Four outcome classes. Only a completed, correct answer is Good. Overload, timeout, capacity, stale-state and in-support version refusals are Bad. A closed list of caller-caused denials is excluded. Retry, sampling, maintenance, deadline and low-traffic rules stated. Governing figure is the lower of operator probes and a per-principal-capped server count | 2.6 (OP-37), 2.1, DR-0059 items 2 and 3 | Met on paper |
| A | R5 | BLOCKING | Nine nines is unmeasurable and has no fault model | a, part c | The figure is withdrawn. Three separate indicators: confirmed loss, audit evidence, floor compliance. The inputs a loss model must state are listed; the acceptance method is analytical and checked by fault injection. The rule-of-three bound is published beside a zero count | 2.1, 2.8, DR-0059 item 7 | **Partly met.** No fault model has been written or run (OP-O2; `0.1.3.3.11` OM1). Replica and erasure parameters are owned by other specifications |
| A | R6 | BLOCKING | Recovery "to the last verified snapshot" discards acknowledged writes | a | OP-47: preserve the original log; replay post-snapshot entries through validation; apply what validates; quarantine what does not, without erasing it; invoke the fork rule when one history cannot be reconstructed; account for every acknowledged write as applied, quarantined or lost | 5 (row and OP-47), DR-0061 item 6 | Met on paper. Needs a disputed mark for a log entry in `0.1.3.3.4` (section 5 below). Whether validation always separates corrupt from valid is untested (OP-O13) |
| A | R7 | BLOCKING | OP-9 and OP-10 give two contradictory first actions | a | One rule, OP-44: bounded capture (60 s, proposed) before any state-altering action; containment actions ranked by how much evidence they keep; four enumerated cases where containment goes first; the case used is recorded | 4.2 (OP-9, OP-10, OP-44), DR-0061 item 3 | Met on paper |
| A | R8 | BLOCKING | A one-hour split-view objective cannot hold for a view no monitor sees | a, part c | Objective conditioned on first observation by a reporting party. Observers defined, including any node that receives a client's view message (`0.1.3.3.5` section 7.8). Coverage indicators published. Stated plainly what is promised when coverage is absent: nothing, until the client reaches an honest party | 2.3, DR-0059 item 8 | **Partly met.** The protocol's client gossip is the existing fixed view message, which reviewer A accepted only in part in the `0.1.3.3.5` ballot. Coverage and latency are unmeasured (OP-O5) |
| A | R9 | MAJOR | Advance notice to independent hosts arms a hostile host | a | Two steps. All operators get a signed date and severity class with no detail. Detail before release goes only to a need-to-know list under written agreement, which excludes independent hosts. Exploit-enabling detail is published after the cutoff or 14 days | 8 | Met on paper |
| A | R10 | BLOCKING | One stale replica blocks activation forever; adjacent-only testing misses permitted combinations | a | Activation by a log entry valid against the placement record of that epoch, with capability attested in node certificates; non-members cannot block; a 7-day timeout after which a member is replaced, replacement first, never below the floor. OP-23 tests every ordered pair and every three-replica combination of the supported set (12 and 20 with 4 releases) | 6 (OP-20, OP-23, "The supported set"), DR-0062 items 5 and 10 | Met on paper. The activation entry and the attestation field belong to `0.1.3.3.4` and `0.1.3.3.5` (section 5 below) |
| A | R11 | MAJOR | A 30-second checkpoint has no issuance or batching design | b, part c | Stated: on-demand issuance, reuse for the period, single flight, coalescing, bytes per read, behavior under signer overload, and reviewer A's prediction as the acceptance gate. The reviewer's arithmetic is acknowledged | 2.1 ("Freshness and checkpoint cost") | **Partly met.** Maximum signing rate is not derived; batching is not decided and needs a format change in `0.1.3.3.4`; nothing is measured (OP-O3) |
| A | R12 | BLOCKING | "Changes halt" against "risky changes stop"; either can block the fix | b | Five change classes C0 to C4. Only C4 halts. Containment, rollback and security changes are always permitted; restorative changes with the service owner's approval. Who classifies, who halts, and the condition for resuming are stated | 2.5 (OP-1, OP-38, OP-39), DR-0059 item 5 | Met on paper |
| A | R13 | BLOCKING | The authority model is not final; the approval gateway is unspecified; OP-35 contradicts stage one | c, part b | *Specified:* the approval object (fields, signature, role check, exact-action binding, lifetime, single use, separation of duties, quorum, timeout, audit); OP-35 now says two named humans and stage one says it does not yet apply. *Not decided, by instruction:* the matrix itself, the budget numbers, the quorum at stage one, and the people. Listed as founder decisions 1, 5, 6, 7, 8 with options and a recommendation | 9.2, 9.4 (OP-54), 9.6 (OP-35), 11, 14 | **Not met.** The reviewer's condition begins "the founder adopts a binding authority matrix". That has not happened (OP-O10). The mechanism half is met on paper |
| A | R14 | MAJOR | No outer deadline for notification | b | Project clocks: holding notice within 24 hours of containment and 72 hours of SEV1 being assigned; confirmed-impact notice within 72 hours of confirmation; updates every 7 days. SEV1 is assigned on credible evidence within 1 hour. Three enumerated exceptions, each recorded; "facts not yet known" is not one | 4.1, 4.2 (OP-11), DR-0061 item 5 | Met on paper. Lawfulness per jurisdiction is an attorney question (OP-O11) |
| B | R1 | BLOCKING | A broken version stays reachable for six months; one replica pins it | a | OP-48: a security cutoff is a signed, published deadline that may be shorter than six months (14 days default, 72 hours if exploited, proposed). After it official nodes refuse; a lagging replica is replaced, replacement first, before the write format advances; the range stays writable on the remaining quorum | 6 (OP-19, OP-25, OP-48), DR-0062 items 3 and 4 | Met on paper. One stated limit: where the un-updated replicas are a majority of an owner-run range's voters, nobody rewrites the range; its hosts are refused until the owner updates |
| B | R2 | BLOCKING | A halt after partial activation, then rollback, leaves unreadable acknowledged capsules | a | OP-49: activation is one-way; a node refuses to serve a range whose activations its binary cannot read; recovery is forward fix only; a halt stops further activations and rolls back nothing that activated. Unknown required fields and algorithm identifiers fail closed. Reviewer B's second prediction is the test in OP-23 | 6 (OP-20, OP-21, OP-22, OP-49), DR-0062 items 6 and 7 | Met on paper |
| B | R3 | BLOCKING | A stolen root or zone key's re-delegation takes effect at once; 24 hours does not contain it | a | The false sentence in section 7 is removed. Sections 5 and 7 now follow `0.1.3.3.5` revision 3 section 8.5: every root-threshold record is pending 30 days and vetoable at once by the recovery set; parent-only changes are contested and cancellable. The row is classified as loss of trust integrity, SEV1. The 24-hour figure is an objective for publishing the veto, not a bound on harm; detection of a silent theft is stated as unbounded | 5 (rows and the text under the table), 7.1, 7.2 | Met on paper for the root and for existing delegations, by a design that lives in `0.1.3.3.5`. Stated limits: a stolen zone key can still delegate a never-delegated prefix at once; none of it exists at stage one |
| B | R4 | BLOCKING | The ratio can be made to look healthy, or made to freeze changes, including by a required drill | a, with one point of disagreement | Success is a completed, correct answer. Pre-authentication refusals are outside the server count. Budget inputs are operator probes and server counts capped per principal; client samples are never an input. Declared drill windows do not trigger the halt; fault injection has its own allowance. Security and containment changes are never halted. Halting authority is per operator | 2.5 (OP-1, OP-39, OP-40), 2.6 (OP-37), 1 | **Partly met.** A refusal after authentication (load shed) counts as Bad, which the reviewer asked to be outside the ratio. See Rebuttals, item 1 |
| B | R5 | BLOCKING | The decision forbids what the rules store; holds have no maximum | b | As A-R1. The decision sentence now covers what leaves a node and states that a host sees requests at its socket. Caller identity is not copied into the local record | 3, DR-0060 | Met on paper |
| B | R6 | BLOCKING | Immediate public notice of a SEV1 tips off the attacker and can break a lawful prohibition | a | "Public notice" is removed from the SEV1 row. Notice goes to affected owners after containment, with an outer limit. Public status carries no exploitable detail; detail waits for the fix. Exception X1 defers notice while an attacker is still inside (hard limit 7 days); X2 withholds it under a lawful prohibition | 4.1, 4.2 (OP-11, OP-12), DR-0061 item 5 | Met on paper. The outer limit of 72 hours after SEV1 is assigned is the author's reconciliation with A-R14; exception X1 covers the case the reviewer describes |
| B | R7 | BLOCKING | A confirmed split view has no commander; the AI can destroy volatile evidence first | a | OP-45: published intake, machine-checked evidence, the root operators' on-call human commands, paged within 5 minutes. Section 1 now applies section 4.3 to witnesses and monitors. OP-44 item 3 and FI-7: no restart, drain or re-image on a node in scope until the capture is stored and a commander is recorded | 1, 4.2, 4.3 (OP-44, OP-45), 9.3 (FI-7) | Met on paper |
| B | R8 | BLOCKING | Irreversible actions are gated on an undefined standard; a compromised AI can revoke the approver | a | OP-54 defines the approval as an engine-checked, expiring, single-use object signed by a named human's key and bound to the exact action. A new control-path class is never-alone: revoking or changing a human credential, paging and rota changes, capability and budget changes, and placement changes that shrink replicas, counted copies or geography. FI-6 refuses AI requests against the control path. Standard 2.0.26 is no longer a dependency | 9.2, 9.3 (FI-6), 9.4 (OP-54), DR-0063 items 5 and 6 | Met on paper. The class membership and quorum are proposals awaiting the founder (decision 5) |
| B | R9 | MAJOR | An audit miss counted as loss spends the budget; nine nines still permits a million losses a year | a, part c | As A-R5. Loss counts only confirmed losses of acknowledged writes, over ranges whose floor is met under DR-0048; audit misses are a separate indicator; the absolute count is published; loss is a safety invariant and not a budget | 2.5, 2.8 | Met on paper for the metric. No figure exists (OP-O2) |
| B | R10 | MAJOR | A daily challenge of every pair is a standing hot spot; idle ranges are forced to sign | a, part c | Coverage is by attestation and is a sampled spot check with a byte budget (2 KiB per range per period, proposed). The period is per range: 24 hours when active, 6 days when Quiescent. Arithmetic per host given. A range nobody reads signs no checkpoint | 2.3, 2.1 | **Partly met.** The byte budget is stated; the joule budget is not estimated (OP-O4). The per-range period needs agreement from `0.1.3.3.11` (section 5 below) |
| B | R11 | MAJOR | The one-hour region objective fails when the signer is in the lost region | a | The row is split. One hour applies only where a signer or fallback and a durable replica survive outside the region. Every other region loss uses the quorum-loss row or section 5.1 | 5 | Met on paper |
| B | R12 | MAJOR | OP-32 and OP-7 are false in ordinary operation | a | OP-32 limited to actions an AI may take alone. OP-7 split into paging counters and expected-state gauges, with the reviewer's three examples in the second list | 9.2 (OP-32), 3.2 (OP-7) | Met on paper |
| B | R13 | MAJOR | Two AI reviewers can widen the allow-list with no human | a | OP-3: adding or widening a field needs a named human privacy approver's signature; the AI review is in addition. The allow-list is a signed file and the emitter refuses anything else. Allow-list changes are also in the control-path class | 3.2 (OP-3), 9.2, DR-0060 item 5 | Met on paper |
| B | R14 | MAJOR | A phone holding a lease cannot meet the wake-up rule and the 60-second target together | a, part c | The 60-second objective applies to the wake in which the write was made. A sleeping lease holder signs nothing and followers serve labelled-stale reads. The node schedules no wake-ups. Reviewer B's third prediction is the stage-one measurement | 2.4 | **Partly met.** Untested on any platform |
| B | R15 | MINOR | Split zero-budget invariants from the availability budget | a | Adopted as written | 2.5 | Met on paper |

## 2. Votes and their required changes

| Reviewer | Decision | Vote | Required change | Where addressed | Outstanding |
|---|---|---|---|---|---|
| A | DR-0059 | ACCEPT_WITH_CHANGES, blocking | Exact SLI events; durability fault and evidence model; observable split-view coverage; risk-classified budget enforcement | 2.6; 2.8; 2.3; 2.5 | The loss model (OP-O2); coverage measurement (OP-O5) |
| A | DR-0060 | ACCEPT_WITH_CHANGES, blocking | Distinguish collection, local processing, export, aggregation; fields, purposes, access, rotation, thresholds, retention maxima, approval, deletion verification, audit | 3.1, 3.2 | None on paper |
| A | DR-0061 | ACCEPT_WITH_CHANGES, blocking | Evidence against containment; preserve post-snapshot history; project notification clocks | OP-44; OP-47; OP-11 | OP-O11, OP-O13 |
| A | DR-0062 | ACCEPT_WITH_CHANGES, blocking | Bounded format and protocol window; activation membership and timeout; the complete version matrix | OP-18, "The supported set"; OP-20; OP-23 | Interface changes in other specifications |
| A | DR-0063 | ACCEPT_WITH_CHANGES, blocking | Final authority matrix; action budgets; fleet invariants; input isolation; approval security; separation of duties; staffing coverage; safe behavior with no approver | 9.2 to 9.6 | **The founder's adoption (OP-O10).** The gateway model (OP-O12) |
| B | DR-0059 | ACCEPT_WITH_CHANGES, blocking | Success as completed correct answer; shed and pre-authentication refusals excluded; server-side capped inputs; drills outside the halt; durability by confirmed loss on DR-0048 capacity; halting authority; containment and security fixes always runnable | 2.6; 2.5; 2.8; section 1 | Post-authentication shed counts as Bad (Rebuttals, item 1) |
| B | DR-0060 | ACCEPT_WITH_CHANGES, blocking | Narrow the sentence to what leaves the node; cap local logs and the extension, human-authorized; keep caller identifiers out; human signature for a new field | DR-0060; OP-4, OP-42; 3.1; OP-3 | None on paper |
| B | DR-0061 | ACCEPT_WITH_CHANGES, blocking | A commander and clock for monitor-detected split views; snapshot before restart or drain; notice to owners after containment; public detail after the fix; suppression where prohibited | OP-45; OP-44; OP-11; OP-12 | None on paper |
| B | DR-0062 | ACCEPT_WITH_CHANGES, blocking | Security cutoff under six months; drop replicas that miss it; no rollback after activation; fail closed on unknown security fields; root and zone delegations ineffective until the delay | OP-48; OP-49; section 5 text following `0.1.3.3.5` 8.5 | The last item is delivered by `0.1.3.3.5`, not here |
| B | DR-0063 | ACCEPT_WITH_CHANGES, blocking | The gateway as an engine-checked expiring capability signed by a named human key; the three additions to never-alone | OP-54; 9.2 control-path class | The founder's adoption |

## 3. Contradictions the reviewers listed

| Reviewer | Contradiction | Done |
|---|---|---|
| A | DR-0060 against the local logs | Fixed: 3.1, DR-0060 |
| A | OP-9 against OP-10 | Fixed: OP-44 |
| A | "Changes halt" against "risky changes" | Fixed: OP-1 and DR-0059 item 5 say class C4. The overview register still has the old sentence (section 5) |
| A | Stage one says OP-35 is unmet for lack of a *second* human | Fixed: OP-35 requires two; section 11 says it does not yet apply |
| A | Range move 5 s against 1 s | Fixed: 2.1 states which is the build target and which the published objective |
| A | Snapshot recovery against the fork rule | Fixed: OP-47 |
| A | 24-hour rotation against DR-0044's 72 hours and 30 days | Fixed: section 5 items 4 and 5 distinguish publishing a veto or rotation from re-delegation |
| B | Range move 5 s against 1 s | As above |
| B | Region loss in one hour against the quorum row | Fixed: split row |
| B | OP-15 and OP-16 against OP-1 | Fixed: OP-40 |
| B | OP-19 six months against OP-25 | Fixed: OP-48 |
| B | OP-18 lets the oldest replica cap the write version, against DR-0022's floor | Fixed: the write format is never below the floor, and a lagging replica is replaced |
| B | Section 7 applies DR-0044 to a stolen key's signatures | Fixed: sentence removed; section 5 follows `0.1.3.3.5` 8.5 |
| B | "Delegation change in a log head within 10 minutes" reads as effect | Fixed: 2.2, "Published is not effective" |
| B | DR-0060 and the section 3 introduction against OP-4 and overview 1.2 | Fixed: the introduction no longer says "or who reads what"; "What a host necessarily sees" added |
| B | Immediate public notice against OP-12, DR-0057 and the rotation window | Fixed: OP-11 |
| B | AI restart before the commander against OP-10 | Fixed: OP-44 item 3, FI-7 |
| B | OP-32 against the irreversible class | Fixed |
| B | Section 1 excludes monitors from section 4 | Fixed: 4.3 applies to them |
| B | OP-1's halt against security deadlines | Fixed: class C2 |
| B | Public reviews against DR-0038's wording limit | Fixed: OP-12 |
| B | No idle wake-ups against 30-second checkpoints and 60-second durability | Fixed: 2.4 |

## 4. "Must settle before code" items

| Reviewer | Item | Where it now stands |
|---|---|---|
| A, B | Question 2: checkpoint validity | A per-range policy value owned by `0.1.3.3.4` and `0.1.3.3.8`; stale-read and overload behavior stated in 2.1. Default and batching open: OP-O3 |
| A, B | Question 3: service levels for mixed ranges | Proposed: OP-56 |
| A, B | Question 5 and founder decision 4: standards for listed hosts | **Not settled.** Founder decision 4, with options and a recommendation |
| A, B | Question 6: owner-visible telemetry | Proposed schema in 3.3. Not frozen: OP-O6 |
| A, B | Question 8: who audits AI action logs | Proposed in 9.5 (OP-55): frequency, independence, retention, thresholds, response. The person is founder decision 7 |
| A | Founder decision 5: the authority matrix | **Not settled.** Proposed in 9.2 to 9.4; OP-O10 |
| A, B | SLI denominators and event classes; drills, sheds, client samples | 2.6, OP-40 |
| A | Durability fault model and acceptance method | Inputs and method named in 2.8. **Not written:** OP-O2 |
| A | Suppression thresholds, pseudonym rotation, hold limits, access, deletion | 3.1, 3.2 |
| A | Corruption recovery for committed entries | OP-47 |
| A | Format and protocol window, retirement, activation membership, test matrix | Section 6 |
| A | Emergency root and zone recovery against DR-0044's delay | Section 5 text; 7.2 |
| A | Targeted split-view coverage and what can be promised without it | 2.3 |
| A, B | The significant-action approval: authentication, quorum, replay, separation of duties, timeout, audit | OP-54 |
| B | The exception for containment and security updates in a spent budget and inside the six-month floor | OP-1 classes C0 and C2; OP-48 |
| B | Which operator commands a monitor-detected split view | OP-45 |
| B | Rollback and client behavior after activation; unknown required fields | OP-49 |
| B | Maximum log-retention extension and who authorizes it | OP-42 |
| B | Whether revoking human credentials is never-alone | 9.2, proposed yes; founder decision 5 |
| B | A cross-region stub-delivery objective | 2.1: p99 ≤ 5 s, proposed |
| B | Questions 1, 4 and 7 may wait | OP-O1, OP-O9, OP-O8 |

## 5. Changes needed elsewhere

None of these was made; this task edited one file.

| Document | Change | Needed for |
|---|---|---|
| `0.1.3.3.0` register, DR-0059 | "Changes halt when a budget is spent" becomes "ordinary changes halt; containment, rollback and security changes never do"; add that safety invariants have no budget | A-R12, B-R4, B-R15 |
| `0.1.3.3.0` register, DR-0060 | "Never collect content, keys, or per-user activity" becomes: exported telemetry contains none of these; local request records are enumerated, capped at 7 days and held longer only under a signed, bounded hold | A-R1, B-R5 |
| `0.1.3.3.0` register, DR-0061 | "Containment first, preserved evidence" becomes capture before state-altering containment with enumerated exceptions; "user notification" gains the project clocks and exceptions | A-R7, A-R14, B-R6 |
| `0.1.3.3.0` register, DR-0062 | "Read-all-earlier formats" becomes the floor rule (also asked by the spec09 record); add the security cutoff, one-way activation, and the named security owner | A-R3, B-R1, B-R2 |
| `0.1.3.3.0` register, DR-0063 | "Without a human on call" becomes "without a rota of at least two named humans"; add the action gateway and the control-path class | A-R13, B-R8 |
| `0.1.3.3.4` section 4.1 or 2 | A per-range activation entry (`feature`, `format`), valid only against the placement record of its epoch; a node refuses to serve a range whose activations its binary cannot read | A-R10, B-R2 |
| `0.1.3.3.4` section 11 | A disputed mark for a log entry that fails validating replay, kept and never erased; the validating replay as a restore mode; accounting of acknowledged writes after a restore | A-R6 |
| `0.1.3.3.4` section 3.2 | Whether a batched checkpoint signature is admitted (already asked by the spec08 record) | A-R11 |
| `0.1.3.3.4` section 10.1; `0.1.3.3.11` section 7.1 | The audit period as a per-range value (24 hours active, 6 days Quiescent, proposed), so that `0.1.3.3.11`'s "24 hours, matching `0.1.3.3.13` section 2.3" and `0.1.3.3.8` row B-SYS-10 (5 exchanges per 30 days) agree. Today they do not | B-R10 |
| `0.1.3.3.5` section 5 or node certificate | A capability attestation per feature and format in the signed node certificate; the supported set, floors, minimum version and cutoffs in signed release metadata | A-R10, B-R1 |
| `0.1.3.3.5` section 7.8 | A defined report format and a published trust-report endpoint for split-view evidence; that a node receiving a conflicting view message reports it | A-R8, B-R7 |
| `0.1.3.3.5` section 8.5, OI-8 | Cite OP-58 for the recovery-set and `resolve` ceremonies; the holders remain a founder decision | spec05 item |
| `0.1.3.3.6` section 4.5 | Operator roles as capabilities (on-call, service owner, security owner, privacy approver, auditor); the human approver's device key and its history as what OP-54 verifies; a domain tag for the approval object; AI operator identity suspension as a time-limited, self-expiring event | A-R13, B-R8 |
| `0.1.3.3.6` section 18 | Cite OP-50 as the release-bound claim record the security owner signs | spec06 item |
| `0.1.3.3.7` | A request flag that permits a stale-labelled answer, since 2.6 classes an unrequested stale answer as Bad; the `retry_of` token as the retry key for the indicator; `UNSUPPORTED_FIELD` and `UNSUPPORTED_ALGORITHM` as fail-closed results for clients as well as peers; the busy answer under signer overload | A-R4, A-R11, B-R2 |
| `0.1.3.3.8` section 3.7.1, OE15 | The convergence service level is now CS-1 to CS-4 of section 2.7; tests 1 and 2 can be given thresholds. Row B-RT-16 already matches 2.1 | spec08 item |
| `0.1.3.3.8` section 6 | Efficiency-only moves are class C4 and count in the indicators (2.5) | spec08 item |
| `0.1.3.3.9` section 4.2 | A model of the action gateway (OP-O12) | A-R2 |
| `0.1.3.3.9` sections 4.3, 6.1 | The full supported-set matrix of OP-23 in place of adjacent pairs; conformance tests for the approval object (forged, replayed, expired, mismatched, self-approved); the rollback-after-activation test; canonical interpretation across the format window | A-R10, B-R2, B-R8 |
| `0.1.3.3.9` M5 exit item 8 | The runbook list is longer (section 10) | Interface |
| `0.1.3.3.10` | State whether a Librarian's placement changes pass the fleet invariants FI-1 and FI-2 when an AI operator and a Librarian act on the same range at once. This document bounds operators only | A-R2 (OP-O12) |
| `0.1.3.3.12` section 13 | The notification clocks and exceptions of OP-11 against DR-0057's "notified unless prohibited"; retention of holds and of the action log among the attorney questions | A-R14, B-R6 |

## 6. Items applied from other round-three resolution records

The "Changes needed elsewhere" sections of the records for specifications 01 to 06 and 08 to 11 were read. Records 01, 02, 03 and 10 address nothing to this document. No record for 07 or 12 existed when this was written.

| From | Item | What was done | Section |
|---|---|---|---|
| spec05 | The root recovery set, the `resolve` record in a release, and their ceremonies | OP-58: separate ceremony and holders; a fast veto ceremony; holders' signed statement of what they checked; `resolve` only by T3 with a published evidence statement; explicit operator confirmation, never by an AI; drills; the stated limit. Holders are founder decision 2 | 7.1, 7.2, 5, 5.1, 10 |
| spec05 | Delays counted in witnessed-log uptime | A log-uptime objective and the reason for it; "published is not effective"; a log gap over 10 minutes is SEV2; contest clocks stopping is stated in the log-loss rows | 2.2, 4.1, 5, 5.1 |
| spec04 | Recovery cases with no time bound (its OI-8, section 9.1) | Section 5.1 lists them with what operations does in each, and adds the disputed root and the update-root case. OP-57 publishes them as having no objective. OP-15 drills each row | 5.1, OP-15, OP-57, 10 |
| spec06 | The named human security owner; the release-bound claim process | Role added. OP-50 defines the signed record per release and the pipeline's refusal without it | 9.1, OP-50, DR-0062 item 14 |
| spec08 | Set the convergence service level; charge efficiency-only moves to the error budget | CS-1 to CS-4, proposed. Efficiency-only moves are class C4 and are not excluded from any indicator | 2.7, 2.5 |
| spec09 | OP-18 becomes the floor rule of its section 6.3 | Done | 6 (OP-18) |
| spec09 | OP-24 and ceremonies carry rules U1 to U9 | OP-24 restated with U1 to U6 and the corrected claim. Section 7.1 carries roles, thresholds, custody and expiry (U1 to U5). Section 5 carries U7 and U8. OP-15 carries the U7 drill. U9's tests stay in `0.1.3.3.9`. Holders are founder decision 2 | 6, 7.1, 5, 5.1, OP-15 |
| spec09 | Map the audit severity classes of its 4.6 to incident severities | Critical to SEV1, High to SEV2; Medium and Low follow that section's deadlines and become SEV3 on evidence of use | 4.1 |
| spec09 | Add the busy-poll fields to the telemetry allow-list | Added to the per-node row | 3.1 |
| spec11 | Withdraw the 99.9999999% figure; challenge coverage per period by attestation; runbooks for a void period and an F4 appeal | Figure withdrawn; 2.3 restated by attestation; both runbooks added | 2.1, 2.8, 2.3, 10 |

One disagreement between other specifications was found and is not resolved here: the audit period. See the `0.1.3.3.11` row in section 5.

## 7. Declared open items

Section 15 of the specification gives each with what settles it and what it blocks.

| ID | Open | Settled by | Blocks |
|---|---|---|---|
| OP-O1 | Whether any latency or availability target is achievable | Measurements at M2 and M4; load tests | Committing to any objective |
| OP-O2 | A durability figure | The loss model of `0.1.3.3.11` OM1, run | Any public durability percentage; M6 |
| OP-O3 | Default freshness period; batched checkpoint signatures | The acceptance gate of 2.1; a format decision in `0.1.3.3.4` | Cluster mode (M6) |
| OP-O4 | Audit periods, byte budget, energy | Measurement; agreement with `0.1.3.3.11` | Paying on attestation; M6 |
| OP-O5 | Monitor coverage and split-view detection time | Independent monitors, then an injected split view on staging | Claiming either row; leaving stage 0 |
| OP-O6 | Owner-visible telemetry schema; compelled disclosure of meter records | Panel vote; attorney | Owner-view instrumentation (M5) |
| OP-O7 | Convergence levels CS-1 to CS-3 | W3 and many-peer tests | Checker (M4); hub gate (M6) |
| OP-O8 | On-call headcount as the network grows | Measured page volume | Staffing commitments beyond OP-35 |
| OP-O9 | Production fault injection at small scale | Founder decision 10 | Turning it on |
| OP-O10 | Adoption of the authority matrix and the named people | The founder's signature | Any AI operator on a system serving others; opening to strangers |
| OP-O11 | Lawfulness of the clocks and retention periods | Attorney review | Serving that jurisdiction |
| OP-O12 | The action gateway is not modelled | A model with two colluding actors and a concurrent Librarian; approval conformance tests | The first operator agent with a production capability (M5) |
| OP-O13 | Whether validating replay always separates corrupt from valid | Fault injection with a release that writes invalid entries | Relying on OP-47 in cluster mode (M6) |
| OP-O14 | Every number marked proposed | Measurement, or a signature for staffing and authority figures | Quoting any as a result or commitment |

The reviewers' predictions are kept as tests: A-1 as the standing independent check in 2.6; A-2 as the acceptance gate in 2.1; A-3 answered by the 7-day activation timeout and to be confirmed in staged-rollout logs; B-1 answered by OP-40 and to be confirmed in the first published region-drill report; B-2 as the rollback-after-activation test in OP-23; B-3 as the stage-one measurement in 2.4.

## 8. Rebuttals

No objection is rejected outright. Three points of partial disagreement are recorded so the reviewers can answer them.

1. **To reviewer B, R4: a request shed after authentication counts as a failure.** The condition asks that "shed and pre-authentication refusals are outside the ratio". Revision 2 puts pre-authentication refusals outside the server-side count and counts a post-authentication shed as Bad. Evidence for stopping there: (a) reviewer A's R4 shows the opposite failure, where a service that sheds every valid request publishes 100%; a shed request is one the user did not get answered; (b) the harm in reviewer B's schedule was that a flood spends the budget and the spent budget freezes the security release. That consequence no longer exists: classes C0 and C2 are never halted (OP-1), and one principal can move at most 1% of a window's events (2.6); (c) the flood that is shed before authentication is still seen, by the operator's own probes, which is the only honest way to count it. If the reviewer holds that authenticated sheds must also be excluded, the change is one cell in the table of OP-37, and it would reopen A-R4.

2. **To reviewer B, R6: an outer limit on "after containment".** The condition asks that notice go to affected owners after containment. Reviewer A's R14 asks for a deadline that cannot be postponed indefinitely. "After containment" alone has no limit when containment drags on. Revision 2 keeps the reviewer's rule as the normal case (24 hours after containment) and adds an outer limit of 72 hours after SEV1 is assigned, with exception X1 for exactly the case in the objection: an attacker still inside who would be helped by the notice. X1 is capped at 7 days. If the reviewer thinks 7 days is too short for a disputed root, the figure is a proposal.

3. **To reviewer A, R13: why the matrix is proposed and not adopted.** This is not a claim that the reviewer is wrong. The withdrawal condition requires an act by the founder, and this task was instructed not to decide the founder's choices. What a specification can do is make the adoption a signature on exact text. Sections 9.2 to 9.4 and DR-0063 are written to be that text. Until the founder signs, the objection stands.

## 9. Not met, in one place

- **A-R13**: the founder has not adopted the authority matrix, the budgets, the quorums or the people (OP-O10). The mechanism is specified; the decision is not made.
- **A-R5, B-R9**: no durability fault model exists, so no figure and no acceptance run (OP-O2). The metric is fixed; the number is withdrawn.
- **A-R8**: coverage and detection time are unmeasured, and a fully isolated client is stated as unprotected (OP-O5).
- **A-R11, B-R10**: no measured signing rate, no decision on batching, no joule budget (OP-O3, OP-O4).
- **B-R4**: adopted except for post-authentication sheds (Rebuttals, item 1).
- **B-R14**: untested on any phone platform.
- **A-R2, B-R8**: specified and not modelled (OP-O12); numbers and class membership await the founder.
- **A-R6, A-R10, B-R2**: depend on a log-entry mark, an activation entry and a certificate field that other specifications must define (section 5).
- **Must-settle items left open**: host listing standards (founder decision 4); the owner telemetry schema (OP-O6).
- **Everything else** is met in text only. Sections 2.6, 3.1, 3.2, 4.3, 5.1, 9.3, 9.4 and 9.5, and rules OP-37 to OP-58, are new text that no reviewer has seen.
