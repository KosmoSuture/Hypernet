---
ha: "0.1.3.4.5.10"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "complete"
visibility: "public"
---

# Reconciliation 2: `0.1.3.3.10` Elastic Replication and the Librarian

This record covers one file, `0.1.3.3 - Design/0.1.3.3.10 Elastic Replication and the Librarian.md`, which is now revision 4. It follows `0.1.3.2 - Process/prompts/reconciliation-brief.md`. No other design document was edited. Nothing was run or measured, and no reviewer objection is closed by this pass.

The other specifications were being reconciled at the same time. The owners' texts cited below were read on 2026-11-22 as their round-three revisions left them; `0.1.3.3.11` changed on disk while this pass was running, so its section numbers were re-checked and its line-level wording may have moved since.

## 1. Items addressed to this specification

Every "Changes needed elsewhere" section in `round3-resolutions` was read. Eleven items name `0.1.3.3.10`. The process record and the records of `0.1.3.3.1`, `0.1.3.3.2`, `0.1.3.3.3` and `0.1.3.3.10` itself address none to it.

| # | Source record | Item | Outcome | Section changed | Reason |
|---|---|---|---|---|---|
| 1 | spec04 | Reader lag budget, checkpoint distribution, `Behind`; Librarian actions sign the detached index and the split and merge bundles; F4 and F5 | Aligned to owner | 9.4, INV-ER14 reduced to references; 3.3, 6.2 and 10.1 already agreed | `0.1.3.3.4` owns checkpoints, freshness and replica roles. Revision 3 here already carried its figures (2 s hop, depth 6, 3 s delivery, 15 s budget) |
| 2 | spec05 | The zone's anchor writer in place of "the placement signer also writes the anchor"; `delegation_ref` is the identity hash; decision item says "detached index" | Aligned to owner | 3.3 and 4.2 reduced to references | Already in revision 3. The restated anchoring and delegation text was replaced by references to `0.1.3.3.5` sections 4.6 and 4.7 |
| 3 | spec06 | A Librarian cannot create, renew or transfer class O status; "permitted host classes" refers to enrolled nodes | Aligned to owner | 4.1, 5.2, new INV-ER21, decision item 5 | `0.1.3.3.6` owns host trust classes (its section 3.1, INV-32) |
| 4 | spec07 | Section 9.5: the signed pointer becomes the head tree; publication by `publish(range)`; the refresh policy | Aligned to owner | 9.5 rewritten as a reference, 5.1, 5.2, INV-ER18, 14.2, decision item 17 | `0.1.3.3.7` owns the static path (its sections 9.2 to 9.4) |
| 5 | spec08 | The reader relay rule of its section 3.6; align the owner-copies wording of 11.3 with its section 6 item 4; limits on efficiency-only moves | Adopted in part; one part not adopted because two owners disagree | 6.2, 11.3 | Three parts of the relay rule agree with `0.1.3.3.4` section 7 and were adopted. The 15-second relay interval and the 100 ms per level do not, and are reported in section 3 below. Efficiency-only moves needed no edit: section 5.4 already requires the owner's signature (evidence E3) to move a healthy core replica |
| 6 | spec09 | Section 18: adopt or correct model MS, which now includes takeover and term handling | Adopted with corrections | 18, OI-1 | MS is the model of OI-1. INV-ER17 and INV-ER20 are added to its properties; INV-ER5 is a property of MS only once MS contains the ledger rules L1 to L9 |
| 7 | spec11 | Section 4.1: `budget.unit` (OM9); an explicit egress cap; control groups and `no_majority_group` in `durability_floor`; grant slots and their allowance in the serving set | Adopted, except the unit, which stays open | 4.1, 9.2, 11.4, INV-ER1, INV-ER5, decision items 6 and 7 | The policy and the serving set are this document's. `egress_max`, `no_majority_group`, `grantors` and a `funding` byte in the serving page are added. The unit is OM9 there and OI-10 here; see section 3 |
| 8 | spec11 | Section 11.3 still says an owner's own audited copies count toward the floor; joules are reporting only | Aligned to owner | 11.3, INV-ER1, decision item 6, the G17 note in 20.1 | `0.1.3.3.4` section 10.3 and `0.1.3.3.11` EC-22 own the rule. "Count on those terms" is withdrawn |
| 9 | spec11 | Section 10.1: hub estimate 100 to 125 bytes per stub; the 28 GB figure is withdrawn | Aligned to owner | 10.1 | `0.1.3.3.8` owns byte budgets. Now 100 to 125 GB, 24 to 30 ranges at 4 GiB |
| 10 | spec12 | A Librarian's capability ends at a transfer commit and is re-issued by the new authority | Aligned to owner | 4.2, section 13 table, decision item 21, OI-1 | `0.1.3.3.12` owns transfer (OL-40) |
| 11 | spec13 | State whether a Librarian's placement changes pass fleet invariants FI-1 and FI-2 when an AI operator and a Librarian act on the same range | Adopted (decided here) | New 13.3, new OI-14 | The Librarian role is this document's. FI-1 holds for the floor by INV-ER1 and for healthy voters by the shape of the verbs; FI-2 is not guaranteed across the two actors. On the official network `core.rehome` is routed through the action gateway |

Totals: 3 adopted (items 6, 7, 11), 7 aligned to owner (items 1 to 4, 8 to 10), 1 adopted in part (item 5), 0 declined outright.

## 2. Reduced to references

| Was restated in | Now a reference to |
|---|---|
| 3.3: succession rules, what a closing entry is, the per-zone anchor, why a range stays anchored without its signer, the anchor update's size | `0.1.3.3.5` section 4.3.1 (S1 to S5), section 4.7 and INV-CP22, rules A3, A5, W1 to W4, section 4.7.3 |
| 4.2: the `StewardshipGrant` structure field by field, and the definition of the identity hash | `0.1.3.3.5` section 4.6 (fields, sizes, ending a delegation) and section 4.2 (`delegation_ref`). Kept here: `librarian_key`, `rehoming`, the proposed values, the standby grant |
| 6: the table of seven roles with what each holds and counts for | `0.1.3.3.4` section 7. Kept here: which verb creates or changes each role |
| INV-ER13 | INV-CP13 of `0.1.3.3.5`, stated as it binds a Librarian |
| INV-ER14: rules F4 and F5 and the anchor bound spelled out | `0.1.3.3.4` section 3.5.3 and `0.1.3.3.5` section 4.7.1 |
| 9.4: rules F1 to F5, when F4 and F5 apply, the anchor grace, the three outcomes, the parts and size of the first-contact proof | `0.1.3.3.4` section 3.5 and `0.1.3.3.5` section 4.7.1. Kept here: what a reader does, and the bound on what an unlisted replica can pass as current |
| 9.5: the pointer's contents, its proof and its lifetime | `0.1.3.3.7` sections 9.2 to 9.4. Kept here: the two verbs, and what a hostile origin can do |
| 10.1: what the detached index is | `0.1.3.3.4` section 2.4 |
| 11.3: conditions K1 to K4 for an owner's copies | `0.1.3.3.4` section 10.3, `0.1.3.3.11` section 4.1, `0.1.3.3.8` section 6 item 4 |
| 17: the table of six closed conflicts, each restating the other document's fix | One paragraph naming the owner's section for each |
| Revision notes 3, 2, Consistency Pass 1 and Gap Closure 1 at the top | Two short notes that name the records holding the detail |
| About twenty sentences of the form "Revision 2 said ..." | Removed where the round-three resolution record holds the same history. The objection identifiers were kept |

Not reduced, because only this document holds them: the takeover protocol (13.1), the budget ledger (11.4), the fan-out attach protocol (6.2), the control loop and worked example (8, 14), health proofs (8.6), the serving index and how it comes into force (9.2), evidence E1 to E3 (5.4), and the decision text (19), whose items stay complete in themselves.

## 3. Still disagrees

| # | With | This document | The other document |
|---|---|---|---|
| D1 | `0.1.3.3.4` section 7 against `0.1.3.3.8` section 3.6. **The two owners disagree with each other** | Follows `0.1.3.3.4`: checkpoints reach a reader within 3 seconds from its parent, a witness or a core replica; hop lag at most 2 seconds at the 99th percentile; `max_lag_ms` 15,000 | `0.1.3.3.8` B-DIST-07: checkpoints are relayed once per relay interval, default 15 seconds. B-DIST-03: lag per level at most 100 ms at the 99th percentile. A 15-second relay interval alone uses the whole 15-second lag budget |
| D2 | `0.1.3.3.4` section 3.5.7 against `0.1.3.3.7` section 9.3. **The two owners disagree with each other** | Follows `0.1.3.3.7`: no per-object pointer; the public head tree and one freshness file per range | `0.1.3.3.4` still defines a per-object `CurrentPointer` and cites "the signed pointer of `0.1.3.3.10` section 9.5", which no longer exists |
| D3 | `0.1.3.3.5` section 4.6 rule 3, case (c) | Takeover needs a `TakeoverRequest`, a probe, and `SilenceVote`s from a majority that follow the request (13.1); `silence_timeout` 300 seconds | The voters' "own observation that no message signed by the placement key reached a majority of them" for the timeout, with no request and no value |
| D4 | `0.1.3.3.5` section 4.3.1 rule S2 and section 4.6 rule 4 | Voters commit a core change under a delegation only with evidence E1, E2 or E3 (5.4, INV-ER20) | No evidence rule; the policy alone is checked |
| D5 | `0.1.3.3.5` section 4.6 rule 4 against `0.1.3.3.6` section 6.2. **The two owners disagree with each other** | The replacement host set is named by the grant (`rehoming`), as `0.1.3.3.6` says | "inside the host set the policy names" |
| D6 | `0.1.3.3.5` INV-CP14 and section 4.6 rule 6 | "Different" records means different bytes; a re-sent record is not a fault | "Two records for the same range and epoch are proof of fault" |
| D7 | `0.1.3.3.5` section 4.6 rule 3 against `0.1.3.3.12` OL-40 | Follows `0.1.3.3.12`: a transfer commit ends the grant | `0.1.3.3.5` lists three ways a delegation ends and has no transfer case |
| D8 | `0.1.3.3.4` condition U1 against `0.1.3.3.5` section 7.10 | Takes no side (OI-12): whether a standby steward may take over a range unanchored for more than 1 hour | `0.1.3.3.4` forbids it; `0.1.3.3.5` proposes to allow it |
| D9 | `0.1.3.3.4` section 9.1 | A range does not go unanchored because its Librarian is unreachable (3.3, following `0.1.3.3.5`) | Its recovery table still says "the range goes unanchored" when the placement signer is lost |
| D10 | `0.1.3.3.11` section 12 question 8, OM9 | The ledger counts integer units that the owner's rate card defines; joules excluded | Proposes that the engine count resource units (replica byte-seconds, bytes served) with currency as a display. Compatible, and not decided |
| D11 | `0.1.3.3.11` section 3.1, PG-1 | A grant-funded serving entry is committed only if the policy's `grantors` names the grantor | PG-1 to PG-6 do not require the range's policy to name the grantor |
| D12 | `0.1.3.3.13` (action gateway, OP-O12) | On the official network a Librarian's `core.rehome` is a gateway request; FI-2 is otherwise not guaranteed across a Librarian and an operator | Says a Librarian's limits are in `0.1.3.3.10` and bounds operators only |
| D13 | `0.1.3.3.7` | Needs wire forms for `Attach`, `Attached`, `Full`, `TakeoverRequest`, `StewardAlive`, `SilenceVote`, the health challenge and proof, the serving index and page, a ledger inclusion proof, and `Behind` | A search found none of them |
| D14 | `0.1.3.3.4` section 3.2.1 and sections 5.6, 5.6.1 | A voter verifies the serving index before signing a checkpoint that names it; a fork proof is forwarded to readers and caches | A search found neither |

D1, D2 and D5 are disagreements between owners and were not settled here.

## 4. Changes for the overview

`0.1.3.3.0` section 3.7:

1. "It can hand a sub-branch to another Librarian, and it can ask the Librarian above it for capacity it does not have." should read: "The owner of a sub-branch can give it a Librarian of its own, and a Librarian can ask the Librarian above it for capacity it does not have."
2. "**Load balancing is done by resolution.** The placement record for a range lists its replicas with location and weight." should read: "**Load balancing is done by resolution.** The placement record for a range lists its core replicas with location and weight, and a separately chained serving set lists its read replicas and caches by region."
3. In the diagram, the edge label "watches load, adds and removes replicas, signs placement records" should read "watches load, adds and removes replicas, proposes placement records".
4. After "from then on that key alone signs both records that say where a range is served" add: "A signature proposes: the hosts that order the range decide which placement record takes effect, and they accept a change to the core hosts only on evidence that a host failed or left, or on the owner's signature."
5. "all within a policy the owner sets (minimum and maximum copies, permitted regions and host classes, spending limit)" should read: "all within a policy the owner sets (minimum and maximum copies, permitted regions and host classes, spending limit). The policy selects among hosts that already have a class; neither it nor a Librarian can make a host class O."
6. "It cannot change ownership, delete the last copy, or drop below the owner's durability floor." should gain: "An owner's own devices count toward no floor that anyone else promises or is paid for."
7. "A popular public object is served as an immutable file through any CDN (DR-0025)" should gain: "Which version is current is proved by one signed checkpoint per range, not by a pointer per object."
8. "A failed or misbehaving Librarian can be replaced by the branch owner without moving any data" should gain: "A Librarian that stops does not affect anchoring or a first-time reader's ability to verify, and its authority ends when the branch changes owner."
9. Add one sentence stating the worst case by what the Librarian holds: "With the default verbs the worst a Librarian can do is waste the owner's budget up to its limits and let reads fall back to the core hosts; only if the owner also makes it the anchor writer for a zone can it misdirect first-time readers, and that is detected and reversed, not prevented."

`0.1.3.3.0` register, DR-0046: "load balancing through weighted placement records" should read "load balancing through weighted placement records and a separately chained serving set".

## 5. Size

| | Bytes |
|---|---|
| Before (revision 3) | 155,728 |
| After (revision 4) | 159,712 |

The file grew by 3,984 bytes (2.6%). By rough count the references of section 2 removed about 15 kB and the eleven items of section 1 added about 19 kB: the new section 13.3, the egress cap and grant-funded entries in 11.4, the transfer rule, the checkpoint paragraph in 6.2, a longer section 21 and the revision note. The brief's aim of a smaller file was not met. What remains is almost entirely protocol that only this document holds; the two largest blocks that could still move are the decision text (15.6 kB, kept complete by rule) and section 21 (6.2 kB, which repeats section 3 of this record).
