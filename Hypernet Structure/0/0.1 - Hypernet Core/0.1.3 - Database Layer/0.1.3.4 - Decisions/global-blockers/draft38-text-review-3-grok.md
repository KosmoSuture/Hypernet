Revision 3, profile 1 only. Cross-range rules were not re-reviewed.

(1) Prior findings

N-B1 RESOLVED. D59: "This model has no budget, no quota and no reserve." D73: no validity rule counts records or bytes over time.

N-B2 RESOLVED. D43: a record is rejected when 1 plus the largest cause height is larger than 2^64 - 1. Section 1 puts that state outside the checked space under A-PHYS.

N-B3 RESOLVED. D55: the range rejects an item that would record an entity whose sequence is already 2^64 - 1. Same A-PHYS treatment.

N-B4 RESOLVED. D68 limits 16 and 17 are removed. Admission is outside the model (D73).

N-B5 OUT OF PROFILE 1. Section 17, defect 5: a "ready" record has no limit.

N-B6 OUT OF PROFILE 1. Section 17, defect 2: no home range between the handoff record and the package test.

N-B7 OUT OF PROFILE 1. Section 17, defect 3: a failed package leaves no home range that can act.

N-B8 NOT RESOLVED. D62: "If the range policy is ended, no party releases a legal hold of that range." In profile 1 the fallback is that same policy. An ended range policy still makes every hold unreleasable.

N-B9 RESOLVED. D69: the exception uses "the policy and its version ... that the record binds, as the range holds them at O." The first matching row is erased, then restricted, then unavailable.

N-M1 RESOLVED. D72: recovery authority "is a standing co-authority" and "can take the entity from its keeper in each state, with no act of the keeper." No loss test and no delay.

N-M2 RESOLVED. D72 permits recovery from "ended" with the empty content part, and defines the rotation record. It raises the authority epoch.

N-M3 OUT OF PROFILE 1. Section 17, defect 4: chunks have no one form.

N-M4 RESOLVED. D68 limit 12 counts "the active legal holds of one content item" and "A release frees a place."

N-M5 RESOLVED. INV-DM9 no longer has a quota counter. D59 is removed.

N-M6 RESOLVED. Same removal. No policy account and no admission account remain in profile 1.

N-m1 RESOLVED. D8: "the empty recovery authority has one explicit form of its bytes, and its leaf is never omitted."

No other PARTLY item from review 2 remains in profile 1. N-B8 is the one that was only half closed.

No profile-1 rule depends on section 17. Section 1 drops "with its proof", handoff clauses, and D6a cases 2 and 3 except a root record. D43 "if there is one" is false for every handoff cause. Kinds 15, 16, 17 and 19 are rejected as kind 20.

(2) Author's notes

Note 1. Do not accept the coordinator's sentence alone. Exact rule:

The identity of a range names exactly one range policy for the whole life of the range, and that name does not change. The range policy entity cannot end. Rows "end" and "cancel" of D24 do not apply to it. A version of it with state "ended" is not valid. It changes only by versions whose state is "active". Each of those versions is valid only if field R12 for "legal" has one or more identities. In profile 1 the bound policy and the fallback are that same entity, so the fallback adds no second authority. Delete the D62 sentence that an ended range policy makes holds unreleasable.

This must be a validity rule. D73 would forbid admission from refusing a valid end.

Note 2. Accept the form: a version "ended" after "ended", empty content part, no application content, entity stays ended. See N3-M2 for the state that must be written down.

Note 3. Accept. Signers are identities of the old recovery authority, at the threshold or more. The keeper's signature is not required. A rotation to empty is permitted and final. It raises the authority epoch by 1. An empty authority has no rotation. See N3-B2: the record is not yet validly causable.

Note 4. Accept. If the restriction row has no policy-value record, the policy is the last version at O of the range policy of the home range.

Note 5. Accept the reading of the condition. In profile 1 it is the same policy, so the fallback never enables a change the primary path cannot make. After the note 1 rule, the "ended" branch does not occur. An empty R13 list waits for a later version of that policy. That wait is reversible by the policy keeper.

Note 6. Accept. Each epoch rises by at most 1 on a record of that entity, and only on such a record. After the first version the epoch is at most the sequence minus 1. D55 is enough. No separate epoch cap.

Note 7. Accept for validity, not as a liveness theorem. A request built against the current state is not stuck. An outside party cannot advance that state (INV-DM3). A recovery authority, or an R13 holder flipping restrictions, can force another signature forever. That is authorized concurrency, not a permanent invalid state. No attempt cap is required in the model.

(3) Admission, A-PHYS, lockout

No cumulative quota is coherent. Validity does not read admission. Static per-item bounds and occupancy limits (D58, active holds) do not grow from accepted history. A release or revocation frees a place. Two ranges still agree on validity because admission writes no record.

A-PHYS holds as a physical assumption, not as a theorem. At 10^9 records per second, 2^64 records is about 584 years. The off-by-one in N3-m1 should be tightened. With that, overflow is outside the checked space and locks nothing inside it.

Inside the transition function, a party who holds the current keys and is the current keeper can still build a valid end, cancel, revocation, erasure request, or recovery keeper change, except the cases below. Admission must accept those D73 kinds. A silent drop would be a refusal.

Reasons that can reject, and whether they become permanent for a key-holder:

- Form bounds (D68 limits 1 and 4). Not permanent. A well-sized item passes.
- Sequence or height at the 64-bit bound. Not reachable once A-PHYS is tightened.
- Stale causes or key-version digest on a version (D30, D43). Not permanent. An outside adversary cannot add a version. The keeper signs the current causes. Recovery can add a version only by taking the keeper, which is the co-authority, not a stale loop.
- Expiry window on a signed input (D71 test 3). Not a stuck state. A fresh expiry against the current sequence passes. An R13 holder can win the race forever. An outside adversary cannot, because they cannot raise the sequence.
- Consumed digest (test 4). Rejects replay only. A new nonce is a new input.
- Wrong release kind when the last hold meets a pending erasure (D62). Not permanent. The other kind matches the current state.
- Value-before mismatch. Not in the end/release/erasure/revocation/keeper-change list. Re-sign matches the current value.
- Authority epoch mismatch. Not permanent for the current keeper. Re-sign the current epoch. Rotation by recovery forces that re-sign. That is the co-authority.
- Range policy ended, or R12 "legal" empty (D62, D64). Permanent for every party, including key-holders. Role proof requires a non-ended named version. Recovery of an ended policy stays ended, so it cannot restore a holder. This is N-B8 and N3-B1.
- All listed legal holders later ended, policy still active. Not permanent if the policy keeper still has keys: a new version can name a live holder. D31 is waived for an ended keeper identity that still has a key.
- Replaces-link end by an ended signer identity. Permanent for that signer. O4 withholds the waiver. Defined, not a contradiction.
- Empty recovery, or fewer live signers than the threshold. Recovery and rotation do not succeed. A keeper who still has keys can end and erase. Key loss with empty recovery is final, as D72 states.
- Ordinary keeper change (D31) and rotation. Not protected by D73 item 1. Admission may refuse them forever. Reachable only outside the transition function. See N3-M6.
- Grant limit and active-hold limit. They do not reject end, release, release-and-erase, erasure, revocation, or keeper change.

So the "sign again" loop is not a permanent validity failure against an outside adversary. It is a permanent failure if the range policy can end.

(4) New defects

N3-B1 BLOCKING. An ended range policy makes release, release-and-erase, moderation, policy restriction, and two-holder erasure impossible, and D73 claims no accepted history can do that. Exact change: the note 1 rule above. Replace the profile-1 paragraph of D62 with: the range policy is never ended and always has a legal holder, so a hold has a release authority in every state.

N3-B2 BLOCKING. A rotation record cannot be valid. D50 requires a cause for each new recovery identity. D43 says a single record cites exactly the listed causes and no other, and it has no row for those identities. Exact change: add a D43 row: a rotation record also cites the first version of each identity in the new recovery authority.

N3-M1 MAJOR. D69 is not a function when erasure-pending has more than one legal-hold record. "Each" record does not say any or all. "Holder of a policy role" is not tied to a role name, so "holder of legal" has no test. Exact change: a row bars a reader if any second-table row bars that reader. A reader is a holder of role R for a row if some effective overlay record of that row names a version whose R12 list for R contains that reader. "A policy role" means some role of that version. Several holds use "exists", not "all".

N3-M2 MAJOR. Kind 18 says "as kind 1", which creates a content item. D72 says the ended recovery version "adds no content". The next state is not unique. Exact change: that version is a content item; its content part is the one empty form; overlay state is restriction "none", moderation "pending", no hold, erasure "present". "Adds no content" means that empty part only.

N3-M3 MAJOR. D4 says version numbers are 1, 2, 3 with no gap, but D24 never rejects a wrong number. Two versions with one number make D6 not a function. Exact change: a version is valid only if its number is 1 for a first version, or one more than the number of the version it cites as the version before it.

N3-M4 MAJOR. D36a says the table is the complete function. D55's sequence rejection is not in kinds 1, 2, 3 or 18. D71 test 6 covers signed inputs only. Exact change: every kind that adds a record of an entity includes "sequence before the step is less than 2^64 - 1".

N3-M5 MAJOR. D73's "thus" is false. D55 and D43 are validity rejections that count records. The ended-policy case is another. Exact change: D73 says no quota count does this. The only count rejections of an otherwise valid end, release, erasure, revocation, or keeper change are D55 and D43, and under A-PHYS those states are not in the checked space.

N3-M6 MAJOR. D73 item 1 does not cover a D31 keeper change or a recovery rotation. Admission may refuse both forever. If recovery is empty, keeper change has no protected path. Exact change: add both kinds to D73 item 1.

N3-m1 MINOR. A-PHYS forbids 2^64 records. The rejection state is already at 2^64 - 1 records, or at a cause of height 2^64 - 1. Exact change: no entity reaches sequence 2^64 - 1, and no chain reaches height 2^64 - 1.

N3-m2 MINOR. D64 item 3 calls a keeper-change count an "authority epoch" and does not count rotations. D56 does. They must not be compared. Exact change: rename the role-proof field to "keeper-change count" and state that it is not the D56 epoch.

(5) Sufficiency

Revision 3 is not yet a sufficient basis for either task.

Before a bounded state-machine model of the profile-1 transition: N3-B1, N3-B2, N3-M2, N3-M3, N3-M4, and the A-PHYS sentence of N3-m1.

Before revising the six specifications: those, plus N3-M1, N3-M5, and N3-M6.

The quota split, profile-1 boundary, recovery co-authority, active-hold limit, and overlay-cut policy binding can stay.

OVERALL: SOUND_AFTER_CHANGES