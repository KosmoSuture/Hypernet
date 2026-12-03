---
ha: "0.1.3.4.5.13"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "complete"
visibility: "public"
---

# Reconciliation of 0.1.3.3.13 Operations with the other specifications

This record covers one file: `0.1.3.3 - Design/0.1.3.3.13 Operations.md`, taken from revision 2 to revision 3. No other design document was edited. Section 14 of the specification (founder decisions) is byte-for-byte unchanged, and nothing listed there was decided.

Method: the brief `0.1.3.2 - Process/prompts/reconciliation-brief.md`. The "Changes needed elsewhere" section of every record in `round3-resolutions/` was read (process, spec01 to spec13). The owners' current text was read for each mechanism this specification uses. Nothing was measured, and no model was run.

The other specifications were read as they stood on disk during this pass. Some were being reconciled at the same time, so a statement here about another document's text may already be out of date.

## 1. Items addressed to this specification

Records process, spec01, spec02, spec03, spec04 and spec10 address nothing to `0.1.3.3.13`.

| # | Source record | Item | Result | Section changed | Reason |
|---|---|---|---|---|---|
| 1 | spec05 | The root recovery set, the `resolve` record in a release, and their ceremonies | Aligned to owner | 7.1 (recovery-set row now cites rule P6) | Already carried as OP-58 in revision 2. Checked against `0.1.3.3.5` section 8.5: 5 of 7, 4 of 6, 30 days and 72 hours of log uptime, the disputed state and operator confirmation all agree. The ceremony stays here; the powers are referenced |
| 2 | spec05 | Delays are counted in witnessed-log uptime | Aligned to owner | None | Already in 2.2 and 5.1. Checked against `0.1.3.3.5` sections 7.9 and 8.2 (10-minute gap credit; 72 hours and 30 days) |
| 3 | spec06 | The named human security owner; the release-bound claim process | Adopted (in revision 2) | None | OP-50 and the role in 9.1 are the mechanism. Checked against `0.1.3.3.6` section 18: 12-month expiry and the fall-back to the first row agree |
| 4 | spec07 | The air-gap rejoin ceremony (its rules A1 to A9, open item OA-8) | Adopted, with one limit stated | New 7.3 (OP-59); OP-15; section 10; DR-0062 item 15; OP-O15 | Ceremonies are owned here. The six steps of A9 are referenced, not copied. Added: who runs it, its form as a ceremony, human signers, the case of a site with one human, the drill. The record did not exist when revision 2 was written |
| 5 | spec07 | The operator's list of its own networks for webhook rule W5, and the running of the egress proxy | Adopted | New 9.7 (OP-61); OP-7; section 10 | Operator authority is owned here. The list is a signed configuration file; adding to it is free, removing from it is proposed to need a human; a canary checks it; a bypass is a paging counter |
| 6 | spec08 | Set the convergence service level that its 3.7.1 is judged against | Adopted (in revision 2) | None | CS-1 to CS-4 in 2.7. The 7-day sweep matches row B-BG-04. `0.1.3.3.8` still says the level is not set (section 4 below) |
| 7 | spec08 | Charge efficiency-only moves to the error budget | Adopted (in revision 2) | None | Class C4 in 2.5, no exclusion. Agrees with `0.1.3.3.8` section 6 |
| 8 | spec09 | OP-18 becomes the floor rule of its section 6.3 | Aligned to owner | 6 (OP-18 reading half shortened to a reference) | Done in revision 2; the restatement is now one sentence |
| 9 | spec09 | OP-24 and the ceremonies carry rules U1 to U9 | Adopted (in revision 2); partly reduced | 7.1 (expiries now cite U5; the online-key limit cites U4) | Thresholds and holders stay here (its item D-7 gives them to this document). Expiries are that document's |
| 10 | spec09 | Map the audit severity classes of its 4.6 to incident severities | Adopted (in revision 2) | None | 4.1 |
| 11 | spec09 | Add the busy-poll fields to the telemetry allow-list | Adopted (in revision 2) | None | 3.1, per-node row |
| 12 | spec11 | The 99.9999999% durability objective has no model behind it | Adopted (in revision 2) | None | Withdrawn in 2.1 and 2.8; agrees with rule EC-28 |
| 13 | spec11 | Challenge coverage by attestation per period | Aligned to owner | 2.3 (audit paragraph); OP-O4 | Coverage was already by attestation. The period and byte budget were this document's own numbers and disagreed with `0.1.3.3.8`; they now follow the owners (section 3 below) |
| 14 | spec11 | Runbooks for a void period and an F4 appeal | Adopted (in revision 2) | None | Section 10, Hosts row |
| 15 | spec12 | The roster of legal reviewers, the abuse authority and the second reviewers | Adopted | New 9.7 (OP-60 items 1 to 3, 7); 9.1; 11 | Staffing is owned here. The roster names roles; who the people are is left to the founder (F6 of `0.1.3.3.12`; OP-O10 here). No AI is on it |
| 16 | spec12 | The review calendar for non-disclosure obligations and notice delays | Adopted | 9.7 (OP-60 items 4 to 6); OP-7; OP-11 exception X2; section 10 | The periods stay in `0.1.3.3.12` (OL-24, OL-53) and are referenced. Operations adds the calendar, the reminder, the overdue gauge and publication |
| 17 | process, item 8 | Specifications that cite "T2: this process" or the weight cap need the reference updated | Nothing to do | None | This specification cites neither. Its one reference to `0.1.3.2.0` (OP-13, section 8) still points at the right section |

Counts: 5 adopted in this pass (items 4, 5, 15, 16, and the audit numbers of 13); 7 adopted in revision 2 and confirmed; 5 aligned to the owner; 0 declined.

## 2. Reduced to references

| Was restated in | Now a reference to |
|---|---|
| 2.1, "Freshness and checkpoint cost", items 1 to 4: on-demand checkpoints, the 8-byte identifier, single flight, coalescing, the bounded queue | `0.1.3.3.4` section 3.2; `0.1.3.3.8` rule E3 and section 3.7.2 (CS1 to CS6); rows B-WIRE-02 and B-REST-25. Kept here: how the overload answer is counted, and the acceptance gate |
| 2.3 item 1: the size and content of the view message | `0.1.3.3.5` section 7.8 item 2 |
| 2.3 item 2: the two forms of evidence | `0.1.3.3.5` section 7.8 item 5 |
| 5, items 1 to 3 under "What a stolen root or zone key can do" | `0.1.3.3.5` sections 8.5, 8.2 and 3.6. Six items became five; the publishing objectives and the "no bound on detection" statement stay |
| 5.1, witnessed-log row: the states | `0.1.3.3.5` section 7.9; `0.1.3.3.4` section 9.1 |
| OP-18, reading half | `0.1.3.3.9` section 6.3 |
| 7.1: what the recovery set signs | `0.1.3.3.5` section 8.5 rule P6 |
| 7.1: expiry of update root, release, snapshot and timestamp metadata; what a thief of the online keys can do | `0.1.3.3.9` section 4.5 rules U5 and U4 |
| 3.1, 3.3: "meter records are the owner's personal data" | `0.1.3.3.11` DR-0049, section 6.3, rules EC-8 and EC-31 (two records: the owner's meter copy and the settlement record) |
| OP-60: the review periods | `0.1.3.3.12` OL-24, OL-53 |
| OP-59: the rejoin steps | `0.1.3.3.7` section 15.1 rule A9 |

Left as they were, because only this document holds them: sections 2.5 to 2.9, 3.1 and 3.2, 4, OP-47, 6 (apart from OP-18), 7.2, 8, 9.2 to 9.6.

## 3. Numbers checked against their owners

| Number here | Owner | Result |
|---|---|---|
| Freshness period "default 30 s, floor 5 s" | `0.1.3.3.4` section 3.5; `0.1.3.3.8` section 5.1 | Corrected: 30 s is the cluster default; personal mode is 5 minutes; the floor is 5 s |
| Range move 1 s design, 5 s operational | `0.1.3.3.8` row B-RT-16 | Agrees; that row cites this document |
| Checkpoint 400 bytes, 8-byte identifier | `0.1.3.3.8` row B-WIRE-02 | Agreed; now referenced only |
| Placement cache "minutes" | `0.1.3.3.5` DR-0016 item 10 | Now 5 minutes, cited |
| Revocation lag "default ≤ 15 minutes" | `0.1.3.3.6` INV-12 | Corrected: 15 minutes, 24 hours or 90 days by token kind |
| Contest delays 72 hours and 30 days; gap credit 10 minutes | `0.1.3.3.5` sections 8.2, 7.2 | Agree |
| Thresholds 5 of 7, 4 of 6; root delay 30 days; recovery delay 72 hours | `0.1.3.3.5` section 8.5 | Agree |
| Update root 3 of 5; release at least 2 | `0.1.3.3.9` rules U2, U3 | Agree |
| Anchor grace 1 hour; fork restriction 72 hours | `0.1.3.3.4` section 9.1 | Agree |
| Audit: 6 days Quiescent, 2 KiB per period | `0.1.3.3.8` rows B-BG-07, B-SYS-10 | **Changed** to 7 days and 4 KiB per exchange. 7 days is inside the 5 exchanges per 30 days of B-SYS-10. The arithmetic was redone |
| Audit: 24 hours for an active range | `0.1.3.3.11` section 7.1 (24 hours); `0.1.3.3.8` row B-BG-07 (7 days) | **The owners disagree.** Kept at 24 hours and said so in the text; see section 4 |
| Moved notices "at most two" | `0.1.3.3.5` INV-CP9 | Agrees; now cited. `0.1.3.3.7` differs; see section 4 |
| Recovery check "every 6 months" | `0.1.3.3.12` OL-13 | Now "180 days as proposed there" |
| Sweep 7 days (CS-2) | `0.1.3.3.8` row B-BG-04 | Agrees |
| Floor-raise notice 12 months | `0.1.3.3.9` section 6.3 item 6 | Agrees |
| Statement expiry 12 months | `0.1.3.3.6` section 18 | Agrees |

## 4. Still disagrees

Each row gives both positions. None was settled silently.

| # | Subject | Position here | Other position |
|---|---|---|---|
| 1 | Does a range whose placement signer is lost go unanchored? | No. 5.1 follows `0.1.3.3.5` section 7.9: hosts submit history anchors, so writes stay anchored; only a change of epoch waits. Anchoring is owned by `0.1.3.3.5` | `0.1.3.3.4` sections 3.5.1 and 9.1 (row "The placement signer, no move in progress") still say the range goes unanchored, refuses widening writes after 1 hour and all but local writes after 24 hours. This is the most important open disagreement, because it decides what an operator must do and tell the owner in that case |
| 2 | Audit period of a range that is not Quiescent | 24 hours, following `0.1.3.3.11` section 7.1 | `0.1.3.3.8` row B-BG-07: 7 days for every counted replica. `0.1.3.3.3` uses 7 days for cold fragments. `0.1.3.3.11` says its 24 hours "matches `0.1.3.3.13` section 2.3", so the two documents cite each other and neither is the source. Open item OP-O4 |
| 3 | How many moved notices a client follows | At most two (`0.1.3.3.5` INV-CP9; `0.1.3.3.4` section 8.2 step 7) | `0.1.3.3.7` section 14.4 ("A moved notice is followed once per request; a second one is returned to the caller as `WRONG_EPOCH`") and the overview, section 5.1 ("retries once"). The difference changes whether a second notice is a good or a bad event in 2.6 |
| 4 | What happens to reads after the anchor grace during a witnessed-log outage | 5.1 references both owners and counts an *Unverifiable* answer as bad | `0.1.3.3.4` section 9.1: after the grace, answers are **Unverifiable**. `0.1.3.3.5` section 7.9: reads continue as stale by a known age for up to 24 hours, then unverifiable. The two owners differ; the availability figure during a log outage depends on which holds |
| 5 | A steady-state gate for checkpoint cost | 2.1 item 2 proposes 20% of server CPU and 10% of read-path energy | `0.1.3.3.8`, which owns CPU and energy budgets, has no such row. It has the pile-up test OE4 (voter CPU at most 80%, p99 at most twice steady state) and the measurement OE14. The gate is marked as a proposal to that document |
| 6 | The convergence service level | Set: CS-1 to CS-4 (2.7) | `0.1.3.3.8` section 3.7.1 and item OE15 still say `0.1.3.3.13` "has not yet set" it |
| 7 | Feature activation entry in the range log; capability attestation in the node certificate; the supported set in signed release metadata | OP-20, OP-48 and OP-49 rely on all three | `0.1.3.3.4` defines no activation entry and no refusal to serve a range with unknown activations. `0.1.3.3.5` defines no per-feature attestation in the node certificate. Asked in the spec13 resolution record; not yet present |
| 8 | A disputed mark on a log entry; validating replay as a restore mode | OP-47 relies on both | `0.1.3.3.4` section 11 has neither. Asked in the spec13 resolution record; not yet present |
| 9 | A trust-report endpoint and report format | OP-45 item 1 requires one per log operator | `0.1.3.3.5` section 7.8 says a client "reports the pair to the monitors" and passes proof "to every node"; it defines no endpoint or format |
| 10 | Whether a Librarian's placement changes pass fleet invariants FI-1 and FI-2 | 9.3 bounds AI operators only; OP-O12 asks for a joint model | `0.1.3.3.10` does not say. It sends significant actions to "the significant-action gateway (2.0.26) or a human", which is the governance process, not the engine gateway of 9.3 |
| 11 | Air-gap rules A1 to A8 | OP-59 adopts the ceremony (A9) on condition that the rules are adopted | `0.1.3.3.5` section 8.4 says a private network is a separate network whose records a client never mixes with another root set's. It has no rejoin. `0.1.3.3.7` rule A1 allows a site whose root set is a copy of the public one. OP-O15 |
| 12 | Rule A9 needs two named human operators | OP-59 item 5: a site with one human cannot rejoin by the ceremony | `0.1.3.3.7` rule A9 does not address the case |
| 13 | Operator roles as capabilities; the approver's device key; a domain tag for the approval object; time-limited suspension of an AI operator identity | 9.3 and 9.4 rely on them | `0.1.3.3.6` section 4.5 does not yet define them. Asked in the spec13 resolution record |
| 14 | The class of three new actions | OP-59 item 4, OP-60 item 2 and OP-61 item 2 each *propose* a class and cite founder decision 5 | The table in 9.2 and section 14 were not edited, so these three actions are not yet in the list the founder is asked to adopt |
| 15 | OP-60 has no sentence in the decision text | DR-0063 is the natural home and is a founder decision, so it was not touched | The author should decide whether the roster belongs in DR-0063 or DR-0061 |

## 5. Changes for the overview

Only the overview's author edits it. These are the sentences to change in `0.1.3.3.0`.

1. **Register, DR-0059.** Replace "changes halt when a budget is spent" with: "safety invariants have no budget; when a budget is spent, ordinary changes halt, and containment, rollback, security and restorative changes never do".
2. **Register, DR-0060.** Replace "and never collect content, keys, or per-user activity; address-bearing logs stay local and expire" with: "exported telemetry contains no content, keys, addresses or caller identity; local request records have enumerated fields, stay on the node, are destroyed after 7 days and are held longer only under a signed, bounded incident hold".
3. **Register, DR-0061.** Replace "containment first, preserved evidence, user notification" with: "volatile evidence captured before any state-altering containment, with four enumerated exceptions; notice to affected owners on stated clocks with three recorded exceptions".
4. **Register, DR-0062.** Replace "read-all-earlier formats" with "formats at or above a published floor on the serving path, lower formats by offline conversion"; after "verified updates" add "a security cutoff that may be shorter than the notice period; activation is one-way; a named human security owner binds each public security statement to a release; an air-gapped site rejoins by ceremony". Replace "root and release keys" with "delegation-root, recovery-set, update-root, release and log keys".
5. **Register, DR-0063.** Replace "without a human on call" with "without a rota of at least two named humans"; after "named human accountability" add "every action passes an action gateway that enforces fleet invariants and budgets; actions on the control path are never taken alone".
6. **Section 5.1, sequence note.** "the client retries once at the new host" should read "the client follows at most two moved notices" (also asked by the spec05 record). `0.1.3.3.7` must change with it, or the overview must say which document governs (section 4, row 3).
7. **Section 3.3 or 3.7, where a lost placement signer is described.** State once whether the range stays anchored (`0.1.3.3.5` section 7.9) or goes unanchored (`0.1.3.3.4` section 9.1). The overview is the place to settle section 4 row 1.
8. **Wherever "stage" is used.** Say that stages 0 to 3 are the root stages of `0.1.3.3.5` section 8.3, and that "stage one" in `0.1.3.3.13` section 11 is root stage 0.

## 6. Size

| | Bytes |
|---|---|
| Before (revision 2) | 109,593 |
| After (revision 3) | 120,280 |

The file grew by 10,687 bytes, so this pass did not make the document smaller. The references in section 2 removed restatement, but less than was added. The additions are the new revision note, the three adopted rules OP-59 to OP-61 with their runbook, drill and open-item entries, and the text that states the disagreements of section 4 rows 1 and 2 inside the specification. The parts were not sized separately.

## 7. What was not done

- No other document was edited, so every row of section 4 is still open.
- Rule numbers are continuous from OP-1 to OP-61. Three were added and none was renumbered.
- The decision text in section 13 changed in one place: DR-0062 gained item 15. DR-0059 to DR-0061 and DR-0063 are unchanged.
- The three new rules are text no reviewer has seen. They are proposals like the rest of the document.
- Section references into other documents were checked for the sections named in this record. Other cross-references in the specification that revision 2 already carried were not all re-checked.
