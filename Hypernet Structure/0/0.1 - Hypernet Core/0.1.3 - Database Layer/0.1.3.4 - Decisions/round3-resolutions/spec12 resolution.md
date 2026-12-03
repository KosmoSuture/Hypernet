---
ha: "0.1.3.4.4.12"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "author's resolution; objections stay open until the reviewer withdraws them"
visibility: "public"
---

# Round 3 resolution: 0.1.3.3.12 Ownership, Lifecycle, Recovery and Legal

This is the author's answer to the two round-three ballots on `0.1.3.3.12 Ownership Lifecycle Recovery and Legal`. It records what was changed in revision 2 of that specification and what was not. It is not a ruling: every objection stays open until the reviewer who raised it withdraws it.

- **Reviewer A** = `ballots/round3/openai-spec12.raw.txt` (overall REJECT, confidence 0.97; 12 blocking, 3 major). A valid ballot.
- **Reviewer B** = `ballots/round3/xai-spec12.raw.txt` (overall REJECT, confidence 0.76; 11 blocking, 2 major, 1 minor). A valid ballot, on one line.
- Only `0.1.3.3.12` was edited. Everything that needs a change in another document is in section 3 and has **not** been made.
- **Nothing was measured, no formal model was run, no attorney was consulted, and the founder decided nothing.** Where a withdrawal condition needs any of those, or a change in another document, the objection is marked partly met or not met however complete the text is.
- The specification's legal content is a design proposal and not legal advice. The same is true of this record.
- The specification contains choices that are the founder's and questions that need an attorney. None was decided. They are in its sections 15 ("Founder decisions", F1 to F10) and 13 ("Attorney questions", A1 to A18), each with options, a recommendation with reasons, and what depends on the answer.
- No personal data about any person appears in the specification or in this record.

Classes: **a** real defect in the design, design changed; **b** text missing or ambiguous, normative text written; **c** cannot be settled on paper, declared open; **d** reviewer believed wrong, rebuttal given. Where two letters appear, the first is the main one and is the one counted.

Status words: **met in text** (the withdrawal condition is answered by text in this specification alone); **partly met** (answered here, but the condition also needs a model run, a measurement, an outside decision or a change in another document); **not met**.

Counts by main class: a 22, b 7, c 0, d 0. Class c appears as a second letter on 3 objections, and four rebuttals of parts of objections are in section 5. Met in text: 10. Partly met: 19. Not met in full: 0, but see section 6, which lists every part that is not met.

## 1. Objections

| Reviewer | ID | Severity | Claim, in one line | Class | What was done | Section changed | Status |
|---|---|---|---|---|---|---|---|
| A | R1 | BLOCKING | Whether the holder's signature is needed to change a prefix holder is contradictory | a | Four disjoint transitions: transfer, key recovery, a parent's contested re-delegation, retirement. Who starts each, whether the PID changes, delay and record. DR-0052 governs transfer only. A parent's re-delegation carries a reason, is limited for official parents to holder recovery or an authenticated order, never dormancy or non-payment, and counts as a change of owner | 2.3 (OL-42); DR-0052 items 1, 9; DR-0053 item 5 | Partly met: the `reason` field is a change in `0.1.3.3.5`; the evidence standard for holder recovery is founder decision F8 and attorney question A7 |
| A | R2 | BLOCKING | Transfer signatures have no replay protection or state binding | a | Offer and acceptance cover asset kind and identifier, owner and key-history position, recipient, ownership epoch, log head, a 32-byte transfer identifier, terms hash and expiry. One conditional commit that requires the epoch to match and raises it | 1.1 (OL-35), 2.1; DR-0052 items 2 to 4 | Partly met: written, not model-checked (LO-1). Replay tracking is the monotonic epoch, not a list of spent identifiers (rebuttal 1) |
| A | R3 | BLOCKING | Takedown both commits an operator tombstone and forbids the operator to alter the object | a | The operator-authored tombstone is withdrawn. An operator acts only by a host-signed restriction record outside the owner's history. Only an owner-authorized key signs a version | 1.2 (OL-36), 11 (OL-30); DR-0058 item 4 | Met in text |
| A | R4 | BLOCKING | A resolver's "restricted" answer is an existence oracle | a | A signed restricted answer only for objects that were public. For any other object, restriction information only to the owner and to callers whose grant would have allowed the read; everyone else gets the INV-14 response | 11 (OL-54); DR-0058 item 6 | Partly met: the response and its timing class must be specified in `0.1.3.3.7`, and the INV-14 threshold is itself unmeasured (`0.1.3.3.6` O-11) |
| A | R5 | BLOCKING | A hold cannot block destruction of an owner-held key, and no ordering rule against a concurrent erasure | a | The guarantee is narrowed to system-mediated destruction and stated as such. Hold and erasure are ordered by the range log; across ranges an erasure step needs hold state at most 5 minutes old and otherwise waits. Loss of an owner-held key is stated as unavoidable | 7 (OL-46, OL-48, OL-49); 1.2; DR-0056 items 2, 3, 5 | Partly met: the erasure-step check and the hold in move state are changes in `0.1.3.3.4`; not model-checked |
| A | R6 | BLOCKING | A universal consent-lapse rule is adopted while its scope is declared open | a | Decided: a per-type property `on_owner_change` (`end`, `reconfirm`, `keep`), with which types must use which. Open question 1 is closed. The same words are in section 2.2 and DR-0052 item 6 | 2.2 (OL-41); 12.1; DR-0052 item 6 | Partly met: the condition names the link-type schema, which is in `0.1.3.3.2` and is not edited |
| A | R7 | BLOCKING | Dormancy both does and does not end hosting; export has no testable completion | b | Dormancy is a label and ends nothing. One non-payment state machine with numeric timers. Export has a form, a signed manifest, a completeness check against the range state root, a 180-day retrieval period, authentication, a retry minimum, a deletion condition, and a stated exception for a failed host | 3 (OL-6, OL-7, OL-44); DR-0053 | Met in text. The periods are proposals and the founder's (F3) |
| A | R8 | BLOCKING | Succession can be cancelled by an unauthorized or compromised device | a | A cancel counts only from the current signing keys in a fresh, verified key history: not superseded, not voided, not on a removed device. One cancel per plan version, then a dispute. A suspect key history stops the clock. An incapacity grant is ended by a narrowing record, whose misuse denies service and grants nothing | 4.2, 4.4; DR-0054 items 4, 7 | Partly met: plan versions and revocation are written; "witnessed freshness" of the claim needs the change in `0.1.3.3.6` (LO-5); not model-checked |
| A | R9 | BLOCKING | Succession triggers and plan lifecycle are incomplete | b | A state machine: plan versions, amendment, revocation and expiry; qualifying activity defined; claim, cancel, re-assertion, dispute, withdrawal; one claim at a time; per-bequest atomic outcomes with recorded failure and retry | 4.1, 4.2, 4.3; DR-0054 items 3 to 5 | Partly met: as R8 |
| A | R10 | BLOCKING | Independence of recovery paths and periodic testing are undefined | b | Six failure domains; two devices kept together are one path; recorded acknowledgements; a check per path with evidence; 180-day interval, 30-day grace, the stale state and the "unable to promise recovery" label; no check removes access | 5 (OL-11, OL-13); DR-0055 | Met in text. The declaration of where a device is kept cannot be verified, and the text says so. Intervals unmeasured (LO-6) |
| A | R11 | BLOCKING | Unconditional notice can warn an offender | a | Notice is immediate unless delayed on one of four enumerated grounds, by a named human, with a 30-day review and automatic notice when the ground ends | 11 (OL-31, OL-53); DR-0058 item 7 | Met in text. Lawfulness of the grounds is attorney question A18 |
| A | R12 | BLOCKING | The lawful-request workflow omits non-disclosure, retention and access controls | b | Named reviewers and a second signer; authentication; the intersection rule; non-disclosure recorded with expiry and 90-day review; notice within 7 days of its end; a request log with fields, minimization, protection, integrity and retention; emergencies; a six-monthly report | 9.1, 9.2 (OL-23, OL-24, OL-25, OL-51, OL-52); DR-0057 | Partly met: the reviewer roster is in `0.1.3.3.13`; the retention period is an attorney's (A16) |
| A | R13 | MAJOR | Eager consent lapse is an unbounded cross-range write storm | a | Lapse is derived from the ownership table when read. One owner-change record per peer zone, rate-limited; no write per link or stub; counts kept per ownership epoch | 1.2 (OL-37), 2.1 (OL-39), 2.2 (OL-41, cost paragraph) | Partly met: needs two fields and a record mode in `0.1.3.3.2`; unmeasured (LO-1) |
| A | R14 | MAJOR | Permanent unreachable inbound stubs are unbounded | a, c | A dormant list: packed, cold, outside live queries and counts, re-checked with back-off, restored by the source, dropped only by the target owner's own retention setting | 3 (OL-45); DR-0053 item 7 | Partly met: the state and its storage are changes in `0.1.3.3.2` and `0.1.3.3.3`; unmeasured (LO-4). Storage is compacted, not bounded: nothing is deleted for unreachability alone (rebuttal 2) |
| A | R15 | MAJOR | Transfer effects, holds and restrictions should be one control-record model | b | Section 1.2: typed records with issuer, scope, storage, end, precedence and freshness rules; never a write into owner-signed history without the owner; evaluated lazily | 1.2 (OL-36, OL-37) | Partly met: the domain tags must be added to `0.1.3.3.6` section 10.7, and byte formats are not given for every record |
| B | R1 | BLOCKING | One device key can complete an irreversible prefix transfer with no delay | a | The offer needs the principal signing keys and a second-key confirmation. Every transfer waits 72 hours of witnessed log uptime, during which any current device of the owner, or a compromise rotation, cancels it. The epoch moves only at commit | 2.1 (OL-38); DR-0052 items 2, 3 | Partly met: `0.1.3.3.5` DR-0044 item 1 still lets a change with the child's signature take effect on inclusion and must be changed. Whether a single object may have a shorter delay is founder decision F10 |
| B | R2 | BLOCKING | Surviving signed link state still authorizes the previous relationship; no-consent stubs keep their meaning | a | For authorization a link or capability counts only if its issuer is the current owner and it was signed in the current ownership epoch. The previous owner signs one owner-change record, committed in the same entry as the transfer. No-consent stubs (`keep`) are always shown with the ownership epoch they were signed in | 2.1 (OL-39), 2.2 (OL-41); DR-0052 items 5, 6 | Partly met: one record covering the scope, not a deactivation per link (the form `0.1.3.3.2` section 14 already uses for deletion). Needs the epoch fields and the `owner_changed` mode in `0.1.3.3.2` |
| B | R3 | BLOCKING | Raising the epoch at commit retires the placement signer before a new one exists | a | The acceptance carries the new authority's placement certification; the commit installs it; the old signer stays acceptable for each range until that range's closing entry naming the new signer is durable | 2.1 (OL-40); DR-0052 item 5 | Partly met: needs a fourth case in `0.1.3.3.5` section 4.6 rule 3 and a lease-takeover evidence rule in `0.1.3.3.4`. Part of the premise is disputed (rebuttal 3) |
| B | R4 | BLOCKING | Succession by key recovery unwraps keys the plan withheld and contradicts the incapacity rule | a | Succession is a deferred transfer that never runs a recovery and unwraps nothing. Only keys wrapped in advance to a succession key move. Incapacity is only a revocable agent grant | 4 (OL-8), 4.3, 4.4, 4.5 (OL-10); DR-0054 items 2, 6, 7 | Partly met: sealed keys move by no succession wrap at all, only by the `sealed_recovery` route of DR-0033, which differs from the condition's words (rebuttal 4). The succession envelope type is not defined in `0.1.3.3.6` (LO-3) |
| B | R5 | BLOCKING | Device possession is treated as proof of life; plan storage hides the plan or exposes guardians | a, c | A device cancels once; a re-asserted claim is disputed and then takes effect unless the offline rotation key ends it. The plan is a private object readable by owner and successors; only its hash and version are public; successors may use single-purpose principals | 4.1, 4.2; DR-0054 items 3, 4 | Partly met: a claim reveals the claimants' PIDs, and fraud aimed at successors is not solved (LO-5) |
| B | R6 | BLOCKING | A host-authored tombstone rewrites owner history; a restriction naming a content hash is a locator | a | As A-R3. A restriction names an address and a version number and never a content hash | 11 (OL-30, OL-33); DR-0058 items 4, 5 | Met in text. Cached copies remain fetchable by anyone who already has the address; stated, and unmeasured (LO-8) |
| B | R7 | BLOCKING | Immediate notice lets the owner destroy keys before a hold or report exists | a | As A-R11, and a preservation hold is durable on the operator's hosts before any notice is sent | 11 (OL-53, OL-55); DR-0058 items 7, 8 | Met in text, with the stated limit that for private content the hold preserves ciphertext only |
| B | R8 | BLOCKING | A hold cannot stop a keyholder, and the owner can delete a hold | a | The decision says a hold stops host deletion and network erasure transactions only, that a keyholder can still destroy a key, and that an organization or order hold is released only by its issuing class. Residency is in separate sentences | 7 (OL-46, OL-47); DR-0056 items 2 to 4, 7, 8 | Met in text |
| B | R9 | BLOCKING | Decision says dormancy ends hosting; an export offer with no retention | a | As A-R7 | 3; DR-0053 items 1 to 4 | Met in text |
| B | R10 | BLOCKING | Two co-located devices count as independent paths; "none" is both offered and undecided | a, c | Independence is by failure domain; two devices together are one path unless the owner signs acceptance of that single failure. DR-0055 item 7 says "or with none" is recommended text, not in force until the founder signs (F2) | 5 (OL-11); DR-0055 items 1, 2, 7; 15 (F2) | Partly met: the founder has not settled it |
| B | R11 | BLOCKING | Facial review and no scope limit let a forged request extract more than the order covers | a | Authentication with the issuer through an independently obtained channel; production is the intersection of what that operator holds and the order's valid scope; the duty binds official operators; AI preparation without third-party models or new content | 9.1 (OL-23, OL-51); DR-0057 items 1 to 4 | Met in text |
| B | R12 | MAJOR | Consent lapse is an unbounded cross-range fan-out | a | As A-R13. The commit waits for no other range; the interim state at a target grants nothing | 2.1, 2.2 | Partly met: as A-R13; no energy figure is given |
| B | R13 | MAJOR | No appeal deadline, restore action, distinct reviewer for volunteer hosts, or export format and retention | b | Appeal filed within 30 days, decided within 14, serving restored within 24 hours of success; a proposed listing minimum with a shared second reviewer; export format, integrity check and 180-day retention | 11 (OL-56); 3 (OL-7); DR-0058 item 9 | Partly met: who provides the second reviewer for volunteer hosts is founder decision F6 |
| B | R14 | MINOR | Three control-change paths where one primitive would do | b | Three paths are kept, and a table states for each the delay, who can cancel and which keys move | 4 (table after OL-8) | Met in text |

### 1.1 Votes

| Decision | A | B | What was done |
|---|---|---|---|
| DR-0052 | REJECT | ACCEPT_WITH_CHANGES | Rewritten as 10 items: disjoint transitions, bound signatures, delay and cancel, conditional atomic commit with placement and handoff, the consent rule, lazy evaluation |
| DR-0053 | ACCEPT_WITH_CHANGES | ACCEPT_WITH_CHANGES | 7 items: dormancy ends nothing; numeric non-payment sequence; export manifest, retention and deletion condition |
| DR-0054 | ACCEPT_WITH_CHANGES | REJECT | 9 items: deferred transfer, plan versions, claim and dispute, per-bequest outcomes, sealed data, incapacity as a grant |
| DR-0055 | ACCEPT_WITH_CHANGES | ACCEPT_WITH_CHANGES | 7 items: failure domains, acknowledgements, the check and its consequence |
| DR-0056 | ACCEPT_WITH_CHANGES | ACCEPT_WITH_CHANGES | 8 items: hold narrowed and ordered; residency in its own sentences with an evidence minimum |
| DR-0057 | ACCEPT_WITH_CHANGES | ACCEPT_WITH_CHANGES | 8 items: official operators, authentication, intersection, AI limits, non-disclosure tracking, request log, schedule |
| DR-0058 | REJECT | ACCEPT_WITH_CHANGES | 10 items: residual schedule, host removal, restriction overlay, no content hash, audiences, notice delay, preservation first, appeal |

Reviewer A's required change to DR-0056 includes "cover every replica, backup, migration copy and journal": written in section 7 ("Every copy"), binding only hosts that follow the protocol. Reviewer A's required change to DR-0058 includes "residual-schedule verification semantics": the schedule is generated from a template and updated from signed host acknowledgements and peer-zone certificates, and an acknowledgement is a host's statement, not proof (`0.1.3.3.6` section 12.2a). No stronger verification exists.

### 1.2 Contradictions

| Reviewer | Contradiction | Class | Resolution |
|---|---|---|---|
| A 1, B 2 | Both signatures against re-delegation without the holder's signature; abandoned prefix not given away | a | Section 2.3 |
| A 2, B 1 | Dormancy changes nothing against "dormancy ends hosting" | a | Section 3; DR-0053 item 1 |
| A 3, B 10 | Consent lapse adopted and declared open | a | Section 2.2; 12.1 |
| A 4, A 6, B 6 | Operator tombstone against OL-30 and "without rewriting history" | a | Tombstone withdrawn; section 11 |
| A 5, B 7 | "Restricted" confirms existence | a | OL-54 |
| A 7 | Hold blocks destruction against owner-held keys | a | OL-46 |
| B 3 | "Never renames" against sealed data "under another address" | a | OL-43: copy to a new object, then erase. No address changes |
| B 4 | Access ends against signatures kept for ever and stubs kept | a | OL-41 |
| B 5 | Succession by key recovery against OL-10 and against incapacity as a capability | a | Section 4 |
| B 8 | Independent paths against two devices | a | OL-11 |
| B 9 | "None" offered and undecided | c | DR-0055 item 7; F2 |

### 1.3 Must settle before code

| Item | Reviewer | Now |
|---|---|---|
| Open question 1, consent scope | A, B | Decided in text; schema change pending in `0.1.3.3.2` |
| Open question 2, unreachable stubs | A, B | OL-45; LO-4 |
| Open questions 3 and 4, succession fraud and delay | A, B | Plan custody and windows written; fraud against successors open (LO-5); windows are F1 |
| Open question 5, residency evidence | A | OL-50; LO-7 |
| Open question 6, volunteer-host abuse authority | A, B | Minimum proposed; F6 |
| Open question 7, "restricted" | A, B | OL-54 |
| Open question 8, forwarding erasure requests | A, B | Proposal in 10.2; attorney question A1. **Not settled** |
| Transfer format, replay, conditional commit, crash recovery, key delivery | A | Section 2.1, 2.4; LO-1, LO-3 |
| Transfer, recovery, compelled re-delegation, reassignment | A | Section 2.3 |
| Succession amendment, revocation, activity, evidence, competing claims, cancellation keys | A | Sections 4.1 to 4.3; LO-5 |
| Independence classes, cadence, proof, consequences | A, B | Section 5; LO-6; F2 |
| Hold issuer, release, scope-to-key mapping, propagation, concurrency | A, B | Section 7 |
| Storage and precedence for restrictions, tombstones, responses, appeals | A | Sections 1.2 and 11 |
| Request-record retention, access, minimization, non-disclosure tracking | A | Section 9; A16 |
| Whether the transfer epoch is per object, range or prefix, and placement in the same commit | B | OL-35, OL-40 |
| Cancellation of a transfer by another device | B | OL-38 |
| Numeric grace, notice count, export retention | B | Section 3, as proposals; F3 |
| Attorney questions | A, B | Section 13. **None answered** |
| Founder decisions | A, B | Section 15. **None decided** |

## 2. Items applied from other round-three resolution records

The task asked that `0.1.3.3.12` be brought into line with revision 3 of `0.1.3.3.6`, and that the items other resolution records addressed to it be applied. Each is noted here.

| Source | Item | What was done | Section |
|---|---|---|---|
| `spec06 resolution.md` section 5 | The recovery dispute path and its windows | Stated for owners: 72 hours; one cancel; a 14-day dispute; the offline key decisive; restricted while pending; the 17-day loss case. The rule itself stays in `0.1.3.3.6` section 5.5 | 5; DR-0055 item 6 |
| `spec06` | The erasure confirmation rule | "A second reviewer" is replaced by the owner's own second key, with the 24-hour and 72-hour windows, and the three-reviewer gate only when the requester does not own the data | 10 |
| `spec06` | The new lines of the residual schedule | Added: envelopes and ciphertext a recipient kept; hosts that did not acknowledge; other owners' links that name the address; sealed stubs; the tombstone shown only to the owner unless the object was public. `0.1.3.3.6` section 12.3a governs where the two differ | 10.1 |
| `spec06` | The single retention outcome after erasure | The schedule's audit row no longer says "unless a retention duty applies": the account's audit events are erased with it and the operator's own record is separate | 10, 10.1 |
| `spec06` | Succession by delayed key events | Applied in part, on purpose. The plan is committed by a delayed, voidable `pol` event and the claim follows the delayed-event rules and clock. Succession is **not** a recovery event, because reviewer B's R4 on this document shows that would unwrap withheld keys. A claim event kind in `0.1.3.3.6` is still needed (section 3 below) | 4 |
| `0.1.3.3.6` rev 3, read directly | Identity: owner means a PID; key changes are not a change of owner | Stated | 1 |
| `0.1.3.3.6` rev 3 | Key events: effect classes, narrowing never blocked, `void_from`, freshness of a key-history view | Used for transfer cancel, the voiding of a pending offer, cancel eligibility in succession, and the freshness bound for control state | 1.2, 2.1, 4.2 |
| `0.1.3.3.6` rev 3 | Key envelopes: typed recipients, envelope-set records, INV-36 | Transfer and succession hand keys over by envelopes and handoff manifests; sealed keys go nowhere. Two gaps found (LO-3) | 2.4, 4.3, 4.5 |
| `0.1.3.3.6` rev 3 | Sealed data and recovery; DR-0033 unsigned | OL-10 rewritten; OL-43; the recovery section says sealed data is lost on recovery unless the flag is set | 2.4, 4.5, 5 |
| `0.1.3.3.6` rev 3 | Tombstone is not an oracle | Stated for erasure; the same audience rule is used for restrictions | 10, 11 |
| `spec01 resolution.md` | How erasure is recorded when the owner does not sign (its O-13) | Section 10.2: what is technically possible in three cases, and the host-removal record. The choice is **not decided**: founder decision F9, attorney question A17 | 10.2; DR-0058 item 3 |
| `spec01` | Who a "curator" is | Defined by reference to `0.1.3.3.1` section 7, with what a curator cannot do | 1 |
| `spec01` | A legal hold answers `HELD` and queues the erasure | Stated, with a new 24-hour cancel window on release | 7 (OL-17); DR-0056 item 2 |
| `spec01` | Superseded manifests are destroyed at erasure unless a hold or retention rule applies | Stated, and the retention rule is defined as a control record | 7, 10 |
| `spec02 resolution.md` | Residual-schedule entries for links | Added from `0.1.3.3.2` section 14 step 5: unconfirmed peer zones with counts, that removal cannot be forced, journal and log entries | 10.1 |
| `spec02` | Takedown stated as distinct from a target veto | Stated | 11; DR-0058 item 10 |
| `spec03 resolution.md` | The residual schedule has a storage-side content and three states | The receipt reports E1, E2 or E3 per host and never completion before E3; the node's `residual` counts feed the schedule | 10, 10.1 |
| `spec03` | The attorney review of its O-6 | Attorney question A2 | 13 |

The records for `0.1.3.3.4`, `0.1.3.3.5`, `0.1.3.3.8` and `0.1.3.3.9` address nothing to `0.1.3.3.12`.

## 3. Changes needed elsewhere

None of these was made. Until they are, the objections that depend on them are only partly met.

| Document | Change | Needed for |
|---|---|---|
| `0.1.3.3.0` Architecture Overview, section 4 | Replace the one-line statements of DR-0052 to DR-0058 with ones that match the new decision text. In particular: DR-0053 must not say "or dormancy"; DR-0054 must not say "the same … mechanism as key recovery"; DR-0056 must not say "blocks destruction"; DR-0058 must say the restriction is outside the owner's history | A-R1, A-R7, B-R4, B-R8, B-R9, A-R3 |
| `0.1.3.3.1` Object Model | An `owner_epoch` in the manifest for an object owned apart from its range. The ownership table as range state. Close its O-13 by reference to section 10.2 here, once F9 is decided. The export bundle as the form of OL-7 | A-R2, B-R2, A-R7 |
| `0.1.3.3.2` Link Model | The type property `on_owner_change` with its three values and the rule for which types must use which. The source's ownership epoch in a link statement and the target's in a consent. Mode `owner_changed` for the object-level and prefix record. Counts per ownership epoch. The dormant list for stubs with an unreachable primary, and the query flag | A-R6, A-R13, A-R14, B-R2, B-R12 |
| `0.1.3.3.3` Storage Engine | Storage for control records, the ownership table, staged transfer envelopes and dormant stubs. Held data excluded from compaction, cold rewrite and reclamation | A-R5, A-R14, A-R15 |
| `0.1.3.3.4` Replication | `TransferCommit` as a log entry with its commit checks. Rejection of erasure steps E5 and E6 behind a covering hold, and the freshness check on hold state. Holds and control records in the range state a move carries. Lease takeover evidence at a transfer. The transfer and succession machines added to the protocols to be modelled | A-R2, A-R5, B-R3, LO-1 |
| `0.1.3.3.5` Control Plane | DR-0044 item 1 and section 8.2: a change of `child_pid` that carries the child's signature takes effect only as the commit of a matured transfer, not on inclusion. A `reason` on a contested change of `child_pid`. The ownership epoch in delegation and placement records. A fourth case of section 4.6 rule 3: change of signer at a transfer | A-R1, B-R1, B-R3 |
| `0.1.3.3.6` Security | Domain tags for the control records of section 1.2. A succession claim as a delayed key-event kind signed by the plan's claim group, or admission of claim records to the key transparency log. A plan revocation classed as narrowing. A rule for transfer envelopes of class C3 and C4, and a recipient type for succession envelopes. Who signs the envelope-set record across a change of owner. The succession machine added to the model of its O-1. DR-0034 item 8 can now point here. Section 16 "Removal is a signed tombstone" corrected to the restriction record | A-R8, A-R9, A-R15, B-R4, B-R5, LO-3, LO-5 |
| `0.1.3.3.7` APIs | Wire forms and results: transfer offer, acceptance, cancel; `HELD`; `retry_later` for stale control state; the `restricted` answer for public objects and the INV-14 response otherwise; export retrieval; the residual schedule and per-host erasure state; appeal | A-R4, A-R7 |
| `0.1.3.3.8` Efficiency | Budgets for a transfer (entries, one record per peer zone, about 1.2 kB per staged envelope) and for dormant stubs | A-R13, B-R12 |
| `0.1.3.3.9` Testing | A model for transfer and for succession; simulations for LO-1 and LO-4; conformance tests that a host-signed version is rejected and that a restricted non-public address is indistinguishable from an absent one | LO-1, LO-4, A-R3, A-R4 |
| `0.1.3.3.10` Librarian | A Librarian's capability ends at a transfer commit and is re-issued by the new authority | B-R3 |
| `0.1.3.3.11` Economics | The non-payment sequence and its cost to a host; export escrow; funding of a shared appeal reviewer from the commons line | A-R7, B-R13 |
| `0.1.3.3.13` Operations | The roster of legal reviewers, the abuse authority and the second reviewers; the review calendar for non-disclosure obligations and notice delays | A-R12, A-R11 |
| `0.6.*` type registry | Every link type declares `on_owner_change` | A-R6 |

## 4. Declared open items

These are in section 12.2 of the specification with the same identifiers.

| ID | Open item | What settles it | Blocks |
|---|---|---|---|
| LO-1 | The transfer transaction, ownership epoch and lazy evaluation are unchecked and unmeasured | A model with cancel, voiding rotation, expiry, concurrent hold, concurrent re-delegation and crashes; then reviewer A's first prediction as a simulation | Format freeze (M1); transfer code (M5) |
| LO-2 | Whether a compromise rotation after commit can dispute a committed transfer | Panel decision with `0.1.3.3.5` and `0.1.3.3.6`; the model extended | M5 |
| LO-3 | Recipient rules for C3 and C4 transfer envelopes and for succession envelopes | Decision and field text in `0.1.3.3.6` section 5.1.1 | Envelope format freeze (M1) |
| LO-4 | Dormant-stub compaction values and effect | Reviewer A's second prediction as a churn simulation | M6 |
| LO-5 | The succession claim is not in a witnessed log, is not model-checked, and fraud against successors is unaddressed | Change in `0.1.3.3.6`; its O-1 model extended; user research; attorney question A8 | Succession code (M5); offering it to strangers (M7) |
| LO-6 | Recovery-check interval, grace and failure rate | Reviewer A's third prediction from opt-in pilot counts; a usability study | Fixing the constants; any recovery claim (M7) |
| LO-7 | False-accept rate of the residency timing check | An experiment with deliberately proxied hosts | Any residency statement (M7) |
| LO-8 | How much restricted public content stays in caches | Reviewer B's third prediction, measured from outside | Any statement about takedown (M7) |
| LO-9 | Guardianship renewal within the 90-day capability maximum | Design after attorney question A9 | Accounts for minors (M7) |
| LO-10 | Every period and count in the document | Measurement, founder decisions F1 to F3 and F6, attorney review | Fixing them as constants |
| LO-11 | Attorney questions A1 to A18 | Written advice per launch jurisdiction | Opening to strangers (M7); A1 to A3 before M1 if F7 is decided as recommended |
| LO-12 | Founder decisions F1 to F10 | The founder's signature | As each states |

Reviewer B's first prediction (disputed prefix transfers per 1,000) cannot be observed before a network exists. The delay and cancel of OL-38 are the design's answer to what it predicts.

## 5. Rebuttals

Each concerns part of an objection. No objection is rebutted in full.

**1. To reviewer A, R2: "permanent replay tracking".** The condition asks for a unique transfer identifier and permanent replay tracking. The identifier is there. A permanent set of spent identifiers is not, because it is not needed: the commit is valid only at the ownership epoch the offer names, and the commit raises that epoch, which never repeats or falls (OL-35). An old offer and acceptance pair names an epoch that can never be current again, including after the asset returns to the former owner, which is the reviewer's own case. One integer does the work of an unbounded set. If the reviewer sees a schedule in which an old pair commits under this rule, the rule is wrong and the set should be added.

**2. To reviewer A, R14: "retention".** The condition offers "a safe compacted state, retention or owner-controlled filtering policy". A compacted state and an owner-controlled retention are adopted. A system-imposed deletion after a period is not. A target cannot distinguish a primary that is abandoned from one that is offline for a long time, the overview says the checker "never deletes a stub merely because the primary could not be reached", and a source that returns must find its links restorable. The cost is that storage is compacted and not bounded. That cost is stated and is to be measured (LO-4).

**3. To reviewer B, R3: the failing schedule.** The objection says that once the old placement key is dead "existing checkpoints lapse, and fresh reads fail closed". Checkpoints are signed by a quorum of the range's replicas, or by the lease holder, not by the placement signer (overview 3.3), and `0.1.3.3.5` notes that hosts submit history anchors when the signer is absent. A range with no placement signer cannot change its placement; it does not become unreadable for that reason alone. The defect is real all the same: revision 1 left a range with no signer for an unbounded time, and in personal mode the previous owner's device would have kept the ordering lease. The required change is adopted in full (OL-40).

**4. To reviewer B, R4: "sealed keys move only under a separate wrap the plan lists".** The rest of the condition is adopted. This clause is not, because revision 3 of `0.1.3.3.6` forbids it: INV-36 says a sealed data key has envelopes to its owner's sealed encryption key only and that nothing releases it to another principal, and DR-0033 item 3 puts the sealed encryption key in the owner's offline recovery key and guardians' shares, when the owner sets `sealed_recovery`, "and to nothing else". A plan-listed wrap to a successor would be a second way to open sealed data. The specification therefore says that sealed data never passes by succession, and survives its owner only by that flag and a key recovery of the owner's own principal (OL-10). If the founder wants sealed data to pass by succession, that is a change to DR-0033 (founder decision F1, option c).

## 6. Not met

Stated plainly, so that nothing above reads as more than it is.

1. **No attorney has answered anything.** Every legal position in the specification is a cautious engineering default. A1 to A18 are open. DR-0054 to DR-0058 cannot go to the founder before that review.
2. **The founder has decided nothing.** F1 to F10 are open, including whether "none" is offered at setup (B-R10), every period, who the abuse authority is, and what an operator does about an erasure its owner does not sign.
3. **Nothing is model-checked.** The transfer machine (A-R2, B-R1, B-R3), the succession machine (A-R8, A-R9, B-R5) and the hold and erasure ordering (A-R5) are arguments on paper.
4. **Nothing is measured.** Every number is a proposal. The cost claims for lazy consent lapse (A-R13, B-R12) and dormant stubs (A-R14) are estimates.
5. **The design depends on changes in other documents that are not made**, most of all: `0.1.3.3.2` (the type property and epoch fields; without them A-R6 and B-R2 are text only), `0.1.3.3.5` (without the change to DR-0044 item 1 a thief with the signing keys can still go to the parent directly, so B-R1 is not closed), and `0.1.3.3.6` (without a witnessed claim record, succession is not safe to implement).
6. **Two gaps found by the author, not raised by a reviewer.** (a) A transfer envelope for class C3 or C4 data is an envelope to a non-owner, which `0.1.3.3.6` forbids; (b) a guardianship lasting years does not fit a 90-day capability maximum. Both are declared (LO-3, LO-9) and neither is solved.
7. **Limits that no revision can remove**, now stated in the text: a keyholder can destroy a key under a hold; a host that fails may produce no export; a threshold of successors holding a succession key can read early if they obtain ciphertext; a claim reveals the claimants' identifiers; restricted public content stays in third-party caches; residency evidence does not prove location; a forwarded erasure request often cannot hide who made it.
8. **Open question 8** (forwarding an erasure request without revealing the requester) has a proposal and no solution.
