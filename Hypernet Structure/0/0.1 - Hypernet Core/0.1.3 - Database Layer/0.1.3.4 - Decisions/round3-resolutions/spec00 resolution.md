---
ha: "0.1.3.4.4.14"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "author's resolution; objections stay open until the reviewer withdraws them"
visibility: "public"
---

# Round 3 resolution: 0.1.3.3.0 Architecture Overview

Ballots: `ballots/round3/openai-spec00.raw.txt` (reviewer A, REJECT, confidence 0.98) and `ballots/round3/xai-spec00.raw.txt` (reviewer B, ACCEPT_WITH_CHANGES, confidence 0.7). Both are valid ballots. They reviewed revision 4 of the overview. This record covers revision 5.

How to read this record. The overview is a summary: it owns no mechanism. Where an objection is to a mechanism, the fix is in the specification that owns it, made in that specification's own round-three revision and reconciliation, and the overview now states the owner's rule and points to it. "Section" below is the section of the overview that changed, with the owner in brackets. Classes are those of the revision brief: (a) real defect, fixed; (b) text missing or ambiguous, now stated; (c) cannot be settled on paper; (d) the reviewer is wrong. "Partly met" and "not met" are the author's own judgement and are stated wherever they apply. No objection is closed by this record.

Counts for the 30 numbered objections: class (a) 22, class (b) 6, class (c) 1, class (d) 1. Of these the author judges 15 only partly met, not met or declined; they are listed in section 7.

## 1. Objections

| Reviewer | Id | Severity | Claim | Class | What was done | Section |
|---|---|---|---|---|---|---|
| A | R1 | BLOCKING | Target-veto rule contradicts the non-vetoable review link of 8a | a | Link types now declare `target_veto`: `full` (refusal is terminal and wins over repair) or `none` (cannot be declined, withdrawn or hidden; right of reply stored with the link). Storage for either is inside the target's hard byte budgets. No `none` type may be registered until open item O6 is settled, so abuse handling and liability for that class are not yet defined. **Partly met** | 3.2, 8a, DR-0007 [`0.1.3.3.2` sections 2, 8.2, 23] |
| A | R2 | BLOCKING | Fork rules cannot both serve the last common state and honor a revocation on either branch | a | The sentence that listed revocations as refused is removed. A restricted replica serves the last common position after applying every revocation, refusal and withdrawal on either branch, never as current. The state is per replica, from when it holds the proof; before that the protection is the rule that a personal-mode grant has no effect without a quorum-receipted checkpoint, which only one branch can obtain. Stated as not model-checked. **Partly met**: the model the reviewer asks for has not been run | 3.3, DR-0011 [`0.1.3.3.4` section 5.6] |
| A | R3 | BLOCKING | Freshness rests on unspecified quorum, recency and map-consistency rules | b | Stated with values and pointers: checkpoint validity 5 seconds to 5 minutes by range policy (30 seconds and 5 minutes proposed); anchor proof under a witnessed checkpoint no older than 5 minutes; the leaf must commit to exactly the epoch and placement hash; witness quorum by stage with one organization per witness; unreachable log fails closed for anything that widens. All numbers are unmeasured proposals | 3.3, 3.4, 5.1, DR-0017, DR-0035, DR-0039 [`0.1.3.3.4` 3.5; `0.1.3.3.5` 4.7, 7] |
| A | R4 | BLOCKING | Serving set "changes without a new epoch" yet must match the anchored head | a | The owner changed the mechanism. The serving index is a separately chained record, in force when the placement signer has signed it and a range checkpoint carries its hash. It needs no anchor update. The anchor leaf changes only when the epoch changes | 3.7, DR-0046 [`0.1.3.3.10` DR-0046 item 8] |
| A | R5 | BLOCKING | DR-0022 names no algorithms | b | The register row now names suite HN-1 and its algorithms and points to the full table, negotiation, floor and batch rule. **Not met in full**: the owner states that sizes and the hybrid KEM details were not verified at the primary standards and that test vectors do not exist (its open item O-2). Which records carry dual signatures is XQ-1 | DR-0022 [`0.1.3.3.6` section 23] |
| A | R6 | BLOCKING | Capsule boundary is inconsistent; a copy can omit acknowledged backlinks | a | Section 1 no longer says "without loss". Section 3.1 states the closure: inbound stubs, decisions, counts and envelopes are attached state not named by the manifest; a range move carries them in full; from a lone capsule a stub is kept only with its proof and the complete attested set of decisions, otherwise it is a hint | 1, 3.1, DR-0004 [`0.1.3.3.1` section 8, DR-0004 items 8 and 13] |
| A | R7 | BLOCKING | The engine cannot enforce "never as instructions" | a | The absolute claim is removed. Section 3.6 lists the enforceable controls (non-delegable capability, a mediator that is code, untrusted-channel marking, read and send separated, single-use action authorization) and says what they do not prevent | 3.6, 9, DR-0037 [`0.1.3.3.6` DR-0037] |
| A | R8 | BLOCKING | Stub-journal merge is not a total, authorization-aware state machine | a | The owner defines one record per link key and one merge rule that does not depend on arrival order: higher revision wins; same statement is idempotent; two statements at one revision are a conflict; owner decisions are ordered by their own counter; host refusals are temporary and not stored per link. Removal is a committed log entry. **Partly met**: not model-checked | 3.2, DR-0042 [`0.1.3.3.2` 4.5; `0.1.3.3.4` 6.3] |
| A | R9 | MAJOR | A shared proposal budget permits censorship by exhaustion | a | Budgets now have a share per charge principal, which is the owner of the sending range's delegated zone and not an individual account, and a message that adds no key is never refused for a budget. **Partly met**: an attacker with many delegated zones can still fill shares; the owner says so and ties it to the unsolved personhood problem | 3.2, 9, DR-0008 [`0.1.3.3.2` section 9] |
| A | R10 | MAJOR | Migration recovery can leave a range read-only indefinitely | a | A range is fenced only if its policy names a fallback signer; the signer may cancel when a majority of targets is lost; unfence on timeout alone is withdrawn. **Partly met**: if neither the authority nor a standby steward can be reached there is still no bound, and the overview now says so | 5.3, DR-0045 [`0.1.3.3.4` sections 8, 9.1] |
| A | R11 | MAJOR | Freshness creates control-plane work with no budget | b | The overview points to the capacity model and states the structural bound: one entry per zone, a fixed cap on anchor updates per checkpoint per shard, a leaf that changes only on an epoch change, head anchors batched by hosts once a minute. **Partly met**: nothing is measured (class c for the measurement) | 3.3, 3.4, 6 [`0.1.3.3.5` section 11] |
| A | R12 | BLOCKING | A parent can seize a prefix by waiting | a | The holder can cancel until the deadline with a current key and can give the cancel to the witnesses, who then refuse to co-sign a checkpoint that omits it. Every parent-only change is delayed, not only a change of principal. Delays are counted in log uptime. A parent-only change of principal must state a reason | 3.4, DR-0044 [`0.1.3.3.5` section 8.2] |
| A | R13 | BLOCKING | Erasure and legal hold lack precedence and an atomic transition | b | Stated: hold and erasure are ordered by the range log; while a hold covers data no erasure transaction is accepted and the request is answered as held and queued; a hold cannot stop a keyholder destroying a key | 3.5, DR-0020, DR-0056 [`0.1.3.3.12` DR-0056 items 2 to 5] |
| A | R14 | MAJOR | Cold tier ratio has no durability, repair or energy assumptions | a | "For the same durability" is withdrawn, and so is every durability percentage. The register states the receipt and failure-domain rule. **Partly met**: code parameters are policy values, the loss model has not been run, and the two owners differ on the release rule (XQ-10) | 3.3, DR-0015 [`0.1.3.3.3` section 11; `0.1.3.3.4` section 10] |
| A | R15 | MINOR | The plan couples a minimal core to unresolved policy decisions | d | Rebuttal 1. One sentence added to section 4 pointing to the staging and gates | 4 |
| B | R1 | BLOCKING | A hosting quorum can truncate an acknowledged write and anchor the prefix | a | The overview now says plainly that a dishonest majority is detected and not prevented, gives the separate bound that holds against one, says a client reports success only after verifying a checkpoint covering its write, and says hosts anchor heads without the signer. **Partly met**: the reviewer's three conditions (durable only after a witnessed head; a shorter head is equivocation; the owner can submit the head) are met only for the second. Stated as XQ-17 | 1.2, 3.3, 9, 10 [`0.1.3.3.4` DR-0039 items 4 and 6] |
| B | R2 | BLOCKING | A serving-set change breaks journal quorum intersection | a | The journal set is the voters and followers named in the placement record, at most 16; read replicas are never in it; membership changes only with the epoch; two different statements at one revision cannot both stand | 3.2, 3.7, DR-0042 [`0.1.3.3.5` DR-0016 item 4; `0.1.3.3.4` section 7] |
| B | R3 | BLOCKING | An attacker can make a target pay to store the attacker's links | a | Hard byte budgets now cover stubs accepted under open admission and sealed stubs, not only proposals; the free quota is the target's budget with a share per sending zone, not a quota per linker; a stub over budget is refused and not stored. **Partly met**: who bears the cost of the free budget for a non-vetoable type is open (`0.1.3.3.11` OM10) | 3.2, DR-0008, DR-0047 |
| B | R4 | MAJOR | Section 1.1 overclaims what agreement exists | a | Rewritten as the reviewer asked: no global object log or index; agreement on witness signatures over delegation and key logs and over per-zone commitments | 1.1, 6 |
| B | R5 | MAJOR | Section 5.1 is weaker than the freshness rule | b | Section 5.1 now shows the anchor check on first contact and on any change of epoch or range, and says each host reached by a moved notice is held to it | 5.1, 3.4 |
| B | R6 | MAJOR | The link rules forbid the reputation system | a | As A-R1 | 3.2, 8a |
| B | R7 | MAJOR | Freshness and scale-out are serialized through a witnessed append | a | As A-R4 and A-R11: per-zone entries, capped updates, no anchor update on a serving-set change | 3.3, 3.7 |
| B | R8 | MAJOR | A cutover can stick read-only; no recovery path is a precondition | a | The fallback signer is now a precondition of fencing. **Partly met**: the author did not verify that majority is defined for every target-set size | 5.3, DR-0045 |
| B | R9 | MAJOR | A parent can seize a prefix from an offline holder; delays only proposed | a | Holder cancel exists; a pending change is not used or cached. **Partly met**: the delays are named parameters in the decision text but still unmeasured proposals, and an offline holder with no witness contact for the whole delay is not protected. Rebuttal 2 on the cache point | 3.4, DR-0044 |
| B | R10 | BLOCKING | DR-0033 approves an empty override power | c | The row now states the proposed rule (no founder, Foundation, operator or escrow path) and that no option is in force and the engine refuses the sealed class until the founder signs. **Not met**: it is a founder decision | 3.5, DR-0033 |
| B | R11 | MAJOR | Fork rules can widen access | a | As A-R2: the union of revocations from every branch is applied before the common prefix is served | 3.3 |
| B | R12 | MAJOR | Continuous repair keeps a phone doing network work | b | "Continuously" is removed. On a battery-powered node the checker runs on change and only while charging or awake | 3.2, 5.2 [`0.1.3.3.2` section 7] |
| B | R13 | MAJOR | The durability floor cannot be operated; the audit artifact is unspecified | a | The artifact is named: a quorum of auditors attesting a response to a challenge derived from a witnessed beacon. Section 8 item 6 is no longer its only description, and says what the audit does not prove. Volunteer capacity never counts | 8, DR-0015, DR-0048, DR-0050 |
| B | R14 | MAJOR | Read-all-earlier formats contradicts the downgrade floor | a | Withdrawn. Formats and suites at or above a published floor on the serving path; lower only by offline conversion | 8, DR-0062 |
| B | R15 | MINOR | "Placement is not made public" overstates | a | Section 1 and 3.4 now say placement resolves for anyone only where the range's policy is open, and that placement is kept out of public logs, not that it is private | 1, 3.4 |

## 2. Votes with a required change

Reviewer A attached a required change to 61 of 63 votes. Almost all ask for the full normative text of a decision that the overview only named. The overview does not carry that text and should not: each register row now summarizes the owner's decision text and its last column says where it is. That is class (b) by pointer for every row not listed below. The reviewer should vote on the owner's text; where the owner's own record says a condition is not met, that stands.

| Votes | Class | Disposition |
|---|---|---|
| A: DR-0001 (REJECT) | d | Rebuttal 3 |
| A: DR-0008, DR-0011, DR-0037, DR-0039, DR-0042, DR-0044, DR-0046 (REJECT) | a | As objections R1, R2, R7, R3, R8, R12, R4 |
| A: DR-0022 (REJECT) | b, c | As R5; verification at the sources is open |
| A: DR-0031, DR-0032, DR-0034, DR-0035, DR-0036, DR-0038 (REJECT, "not present") | b | The text exists in `0.1.3.3.6` section 23; the rows now state its substance |
| A: DR-0033, DR-0050, DR-0051 (REJECT) | c | Founder and legal decisions; the rows say what is and is not decided |
| A: DR-0053 (REJECT) | a | The owner now fixes the notice sequence, the export and its 180-day retrieval, and deletion not before day 300 |
| A: all other ACCEPT_WITH_CHANGES votes | b, and c where a model or measurement is asked for | Pointer to the owner's decision text; models and measurements are listed in `0.1.3.3.9` section 4.9 and none has been run |
| B: DR-0003 | b | The grammar and encoding are chosen in `0.1.3.3.1` section 15; the row no longer speaks of five versions |
| B: DR-0007 | b | As B-R12 |
| B: DR-0008, DR-0047 | a | As B-R3 and B-R6 |
| B: DR-0010 | b | The row names the detached-range exception |
| B: DR-0011, DR-0039 | a | As B-R1; **partly met**. The author did not find a maximum lease duration in the owner's decision text; takeover is by a majority of followers |
| B: DR-0015, DR-0048, DR-0050 | a | As B-R13; reconstruction includes a decode check |
| B: DR-0016 | b | As B-R5 |
| B: DR-0017 | b | Fail-closed rule stated in 3.3 and 3.4 |
| B: DR-0021 | b | 60 seconds where the issuer's log is reachable, otherwise at expiry within hard maxima |
| B: DR-0022 | c | A maximum signature cost per capsule is not set; XQ-1 and section 9 |
| B: DR-0025 | a | The head tree under a range checkpoint, evaluated like any read |
| B: DR-0033 | c | As B-R10 |
| B: DR-0034 | b | A device removal is a narrowing key event, effective when seen, and voids what the device signs afterwards |
| B: DR-0042, DR-0046 | a | As B-R2 |
| B: DR-0044, DR-0045 | a | As B-R9 and B-R8 |
| B: DR-0053 | d in part | Rebuttal 4 |
| B: DR-0062 | a | As B-R14 |

## 3. Contradictions listed

| Reviewer | Contradiction | Disposition |
|---|---|---|
| A 1, B 3 | Target permission against the non-vetoable link | Removed: `target_veto` (3.2, 8a) |
| A 2 | "Self-contained" against inbound state outside the capsule | Removed: closure stated (1, 3.1) |
| A 3, B 1 | Section 1.1 against witnessed agreement per range | Removed: 1.1 rewritten |
| A 4 | Last common position against revocation on a branch | Removed (3.3) |
| A 5, A 6 | Serving set against anchoring; DR-0046 wording | Removed (3.7, DR-0046) |
| A 7 | Every read returns a checkpoint against CDN delivery | Removed: the static path is evaluated under the same checkpoint rule (3.7, DR-0025) |
| A 8 | "No component's size depends on the total" against 10^12 records | Removed: section 6 now says no entry per object outside its range, and that control state grows with zones and ranges |
| A 9 | Erasure against hold | Removed (3.5, DR-0056) |
| B 2 | Two sentences on a deletion at the same revision | Removed: one rule, the owner's (3.2) |
| B 4 | Placement "not public" against public resolution | Removed (1, 3.4) |
| B 5 | Section 5.1 against 3.3 | Removed (5.1) |
| B 6 | Continuous checkers against no busy polling | Removed (3.2, 5.2) |
| B 7 | Serving set of full replicas against the journal quorum | Removed (3.2, 3.7) |
| B 8 | Anchoring as the defence, yet only the signer can anchor and durability precedes it | Partly removed: hosts anchor heads; durability still precedes anchoring (XQ-17) |
| B 9 | DR-0062 against DR-0022 | Removed (DR-0062) |
| B 10 | DR-0053 against DR-0044 | Not a contradiction as the owners now state it; rebuttal 4 |
| B 11 | DR-0033 against DR-0054, DR-0055, DR-0057 | The proposed text agrees with them; unsigned (DR-0033) |

## 4. "Must settle before code" items

All remain declared open; none is settled by an overview. Where each now lives:

| Item (reviewer) | Where it is declared |
|---|---|
| Key recovery without a compellable party (A) | Section 9; `0.1.3.3.12` DR-0055; founder |
| Offline validation and revocation bounds (A, B) | DR-0021; hard maxima stated; unmeasured |
| AI manipulation (A) | DR-0037; section 9 |
| Post-quantum signature cost (A, B) | XQ-1; section 9; `0.1.3.3.8` open item OE7 |
| Funding of the commons (A) | DR-0047, DR-0051; founder |
| Host-visible link metadata (A) | DR-0009 |
| Plaintext queries (A) | DR-0019 |
| Personhood before reputation (A, B) | Section 8a, 9; `0.1.3.3.2` O6 |
| Address grammar (A, B) | DR-0003, with its collision scan open |
| Capsule closure (A) | DR-0004; XQ-2, XQ-3 |
| Non-veto link types (A, B) | DR-0007; O6 |
| Personal-mode protocol and lease (A, B) | DR-0011; models in `0.1.3.3.9` section 4.9 |
| Witness rules and unreachable quorum (A, B) | DR-0017, DR-0035 |
| Cryptographic suite (A) | DR-0022; its open item O-2 |
| Hold, erasure, takedown, transfer, succession precedence (A) | DR-0052 to DR-0058; XQ-8 |
| Durability targets and failure domains (A) | XQ-10, XQ-11; the loss model |
| Capacity model for all scale claims (A) | `0.1.3.3.5` section 11; unmeasured |
| Non-payment handoff (A) | DR-0053; XQ-15 |
| Re-delegation challenge (A, B) | DR-0044 |
| Link state machine (B) | `0.1.3.3.9` section 4.9; not run |
| Durability ordered against a witnessed head (B) | XQ-17 |
| Journal membership and equal-revision merge (B) | DR-0042 |
| Admission policy and the free quota (B) | DR-0008, DR-0047 |
| DR-0033 text (B) | Founder |
| Audit artifact (B) | DR-0015, DR-0050; XQ-4 |
| Re-homing precondition (B) | DR-0045 |

## 5. Changes needed elsewhere

The overview's author may not edit the specifications. Found while revising:

1. `0.1.3.3.2`, revision note and section 22.3: still say `0.1.3.3.4` keeps a permanent revision floor. It withdrew it in revision 4 (XQ-5).
2. `0.1.3.3.12` section 10.1: the residual schedule still states both tombstone positions.
3. `0.1.3.3.13` section 2.3 and open item OP-O4: the quiescent audit period (7 days) and the recorded disagreement follow a superseded row of `0.1.3.3.8` (XQ-4).
4. `0.1.3.3.8` row B-RT-15: still one moved notice, citing overview 5.1, which now says two (XQ-7). Row B-DIST-03 cites a text of `0.1.3.3.4` section 7 that has changed (XQ-9).
5. `0.1.3.3.4` DR-0015 item 4 and `0.1.3.3.3` DR-0015 item 4 differ (XQ-10). `0.1.3.3.4` section 7 cites 100 milliseconds per level from `0.1.3.3.8`, which that document withdrew.
6. `0.1.3.3.9` and `0.1.3.3.8`: the minimal-object estimate is about 320 bytes; `0.1.3.3.1` section 4 now says about 325.
7. `0.1.3.3.3` section 17: four voted statements have no decision identifier. The overview has assigned DR-0065, DR-0066 and DR-0067 and the specification should adopt or correct them. `0.1.3.3.9` should take DR-0064 for the `hn-gql/1` profile.
8. `0.1.3.3.5` or `0.1.3.3.4`: say whether an owner who is not a host may submit a history anchor (XQ-17).
9. `0.1.3.2.0`: reviewer A asks that the binding process rules be visible to a reviewer of DR-0001 (rebuttal 3). The pack for a vote on DR-0001 should be the process document, not the overview.

## 6. Declared open items

| Item | What settles it | Blocks |
|---|---|---|
| XQ-1 to XQ-18 of the overview, section 10 | A panel decision each, and the founder for XQ-4 (contract default), XQ-13 and XQ-14 | As stated per question; XQ-1 and XQ-3 block format freezes |
| No protocol model has been run (forks, link state machine, journal, cutover, transfer, key events) | The models of `0.1.3.3.9` section 4.9 | The format freezes and the milestones named there |
| No number in the overview is measured | The measurements of `0.1.3.3.8` and `0.1.3.3.9` section 4.9 | Any budget becoming binding |
| DR-0033, DR-0050 to DR-0051, DR-0054 to DR-0058, DR-0063 | Founder signature, after attorney review where the owner says so | The sealed class; revenue; opening to strangers |
| The new identifiers DR-0064 to DR-0067 | Confirmation by the owning specifications and the process | Nothing until a vote is called |
| Cryptographic suite verified at the primary standards | `0.1.3.3.6` open item O-2 | Signing DR-0022 |

## 7. Not met, or only partly met, in one place

A-R1 and B-R6 (the non-veto class exists but cannot be used until O6). A-R2 and A-R8 (no model run). A-R5 (suite not verified at the sources). A-R9 (many-zone flooding). A-R10 and B-R8 (no bound when no signer can be reached). A-R11 and A-R14 (unmeasured; no loss model). A-R15 (declined). B-R1 (XQ-17). B-R3 (cost of the free budget). B-R9 (delays unmeasured; long-offline holder). B-R10 (founder).

## 8. Rebuttals

**1. To reviewer A, R15 (the register couples a minimal core to policy decisions).** The reviewer's remedy is a staged baseline of core invariants with later features gated. The staging exists and is where it belongs: milestones and their gates in `0.1.3.3.9` section 5, the surface stages of DR-0024, the DR-0037 gate on agent access, and the rule that the network does not open to strangers before the conditions of DR-0051 and DR-0063. What the overview declines is to drop the legal, economic and operational decisions from the register. Rounds one and two rejected the plan in part because those decisions were absent, and several of them constrain core formats: the hold changes what compaction may remove, ownership epochs are in every link statement, and the audit protocol is in the range log. The reviewer is right that 67 decisions cannot all be accepted at once. Which subset is voted first is a matter for the process (0.1.3.2.0), and the author has no objection to the reviewer's list being that subset.

**2. To reviewer B, R9 (a delegation cache can outlive the revocation bound).** These are different mechanisms. A capability revocation travels through the issuer's range log and policy epoch and is bounded by DR-0021; it does not pass through the delegation cache. A contested delegation change is not used or cached by any resolver until it is effective, and its delay (72 hours at least) exceeds every delegation cache lifetime (24 hours at most), so no cache can carry a seized authority early. After it takes effect, a cache can hold the old authority for up to its lifetime, which favors the previous holder, not the seizer. The rest of R9 is accepted.

**3. To reviewer A, vote on DR-0001.** The reviewer rejects because the process is not reproduced in the overview. The process is a separate document, 0.1.3.2.0, with its own round-three ballot and resolution record. Restating its binding rules here would create a second text of the same rules, which is the fault this revision removes everywhere else. The complaint that a reviewer could not judge it from this pack is fair as a complaint about the pack and is passed on in section 5 item 9.

**4. To reviewer B, vote on DR-0053 and contradiction 10.** A parent-only re-delegation does not reassign an address: the address, its history and its objects are unchanged, and no address is given to a new holder for dormancy or non-payment. It does change the authority for a prefix, and the owner says it has the effect of a change of owner (`0.1.3.3.12` DR-0052 item 9). The reviewer asks that it never name a new principal without the two-party transfer. That would remove the only way to recover a zone whose holder has lost every key, which is the stated purpose. It is delayed, public, reasoned and cancellable by the holder. Whether that is enough is a fair question for the panel; it is not a contradiction between the two decisions.
