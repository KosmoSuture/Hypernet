REVISION-2 FINDINGS

- N-B1 — RESOLVED. D59 is removed. Quote: “This model has no budget, no quota and no reserve.” INV-DM9 no longer reconstructs quota counters.
- N-B2 — RESOLVED, conditional on A-PHYS and on “chain” counting records, including the root. Quote: “The height: 2^64 - 1.” A height-overflow state requires a chain excluded by A-PHYS.
- N-B3 — NOT RESOLVED. Quote: “No entity gets 2^64 records.” D55 nevertheless permits an entity to reach sequence `2^64 - 1`, after `2^64 - 1` records. In that reachable state, every later record is rejected. This is the same permanent terminal lock, one record earlier than the assumption excludes.
- N-B4 — RESOLVED. The cumulative entity quota and its terminal reserve are gone. Quote: “No rule of validity counts the records or the bytes of an entity.”
- N-B5 — OUT OF PROFILE 1. Ready-record exhaustion is listed in section 17, item 5. Profile 1 rejects kinds 15, 16, 17 and 19.
- N-B6 — OUT OF PROFILE 1. The no-home-range interval is section 17, item 2.
- N-B7 — OUT OF PROFILE 1. Failed-package stranding is section 17, item 3.
- N-B8 — NOT RESOLVED. Expiry and cumulative hold counting are fixed, but release can still be permanently impossible. Quote: “If the range policy is ended, no party releases a legal hold of that range.”
- N-B9 — RESOLVED as to the original policy-cut error. Quote: “The policy and its version are those that the record binds, as the range holds them at O.” There is a new multi-hold ambiguity below.
- N-M1 — RESOLVED. Quote: “The recovery authority is a standing co-authority.” No assertion of key loss or delay remains.
- N-M2 — RESOLVED. Quote: “If the version before it is ‘ended’,” recovery produces another ended version with an empty content part.
- N-M3 — OUT OF PROFILE 1. Non-canonical chunks are section 17, item 4.
- N-M4 — RESOLVED. Quote: “The limit counts active legal holds only: a release frees a place.”
- N-M5 — RESOLVED. Its cumulative quota/account mechanism was removed with D59.
- N-M6 — RESOLVED. Its cumulative quota/account mechanism was removed with D59.
- N-m1 — RESOLVED. Quote: “The empty recovery authority has one explicit form of its bytes, and its leaf is never omitted.”

The revision-2 PARTLY carry-overs have these results:

- PARTLY—Blocking D36a, imported-record trust: OUT OF PROFILE 1. All import rules are in section 17.
- PARTLY—Blocking D55, terminal sequence: NOT RESOLVED. A-PHYS has the off-by-one error above.
- PARTLY—Blocking D59, quota/reserve: RESOLVED. D59 is removed.
- PARTLY—Blocking D36/D66, transported derived state: OUT OF PROFILE 1.
- PARTLY—Blocking D42, handoff validity: OUT OF PROFILE 1.
- PARTLY—Blocking D69, policy used by a read: RESOLVED for the old finding. The effective-overlay-record rule is now at O.
- PARTLY—Major D43, terminal height: RESOLVED under A-PHYS, after “chain” is defined to count records.
- PARTLY—Major D62, release authority: NOT RESOLVED. The one-range fallback is the same ended or empty policy.
- PARTLY—Major D66/D42, package and chunk form: OUT OF PROFILE 1.
- PARTLY—Major D60, restriction authority: NOT RESOLVED. Its fallback is unusable in one of the states that supposedly invokes it.

AUTHOR’S NOTES

1. Do not accept the proposed rule by itself. Preventing the policy from ending fixes one case, but a version can still have no legal holder.

Exact rule:

“The identity of a range names one range-policy entity for the whole life of the range. No version of that entity with state ‘proposed’ or ‘ended’ is valid. Every version of the range policy has at least one holder of the legal role. A valid release or release-and-erase signed by such a holder is protected by D73. For those two kinds, D30 permits the listed holder’s signature from an ended identity version, provided the key is otherwise valid.”

This preserves a usable release authority when a listed holder still has valid keys.

2. Accept. An ended-to-ended recovery version is coherent. Change D39’s proof: later recovery versions can exist, but every such version remains ended.

3. Accept the old-threshold-alone form. The keeper-plus-threshold alternative adds no authority. Add the missing D43 causes for the identities in the new recovery authority.

4. Accept, subject to the range-policy rule above. A keeper-only restriction needs a specified policy for read exceptions. The last range-policy version at O is deterministic.

5. Reject the current text. In profile 1, the bound policy and fallback policy are the same. If R13 names no role, the fallback also has no eligible signer.

Exact rule:

“When the bound policy is ended or has no eligible holder named by R13, a current holder of the legal role of the range policy may change the policy value, irrespective of R13.”

6. Accept. Every epoch increment is also a record of the entity, so the epoch cannot exceed the entity-local sequence.

7. Reject the sentence “This is not a lock.” It is not a finite safety deadlock in every case, but it is an unbounded starvation execution. A policy-role holder can continually add restriction records, advance the target sequence, and expire another holder’s release, erasure or revocation request before processing.

Exact rule: lifecycle-unwind inputs must have no sequence expiry, and their kind-specific state tests must prevent replay. The admission/ordering specification must also give them anti-starvation: a valid-key party that repeatedly submits a protected operation eventually has one attempt evaluated before a conflicting later item.

ADMISSION AND LOCKOUT

No cumulative quota is coherent. Validity can be independent of storage price and load. Active grant and active-hold limits are state constraints that cleanup records can reduce; they are not cumulative history quotas.

A-PHYS does not work as stated for the sequence. The permanent state at sequence `2^64 - 1` is allowed by “no entity gets 2^64 records.” Rewrite it as:

“No entity reaches entity-local sequence `2^64 - 1`, and no causal chain contains `2^64` records.”

A bounded model must exclude the terminal sequence state, not merely the overflowing transition.

Lockout remains reachable in profile 1:

- At sequence `2^64 - 1`, every end, release, erasure, revocation and keeper change is rejected.
- An ended range policy permanently blocks releases, even when a legal holder retains valid keys.
- Admission may permanently refuse an ordinary D31 keeper change, a recovery rotation, a capability revocation or an epoch increase. D73 protects none of these unambiguously.
- The finite-expiry stale-request loop can continue forever under adversarial ordering.

Reasons for rejection:

- End or cancel: wrong state or number; failed signatures or threshold; stale previous version or signer version; wrong causes or height; malformed or oversized record; bad content commitment; sequence or height terminal.
- Release: expired or consumed input; stale role proof or signer version; hold absent; wrong choice between release and release-and-erase; unusable bound/fallback policy; sequence terminal.
- Release-and-erase: the same reasons, plus the hold is not the sole remaining hold, the state is not erasure-pending, or the cited erasure record is wrong.
- Erasure request: failed keeper or two-role-holder authority; stale role proof or signer version; expired input; wrong target; no targeted item remains present; sequence terminal. Holds do not reject the request, but they can make completion depend on an unreleasable hold.
- Revocation: expired input; wrong authority epoch; stale keeper identity; the named acceptance is no longer current; sequence terminal.
- Keeper change: wrong entity state; old or new keeper signature failure; link signature-rule failure; stale versions or causes; sequence or height terminal. Ordinary D31 change is also subject to unrestricted admission refusal.
- Recovery keeper change: empty recovery authority; insufficient threshold; failed new-keeper signature; stale recovery-identity versions; bad ended-content form; sequence or height terminal.

An adversary can keep requests stale forever. The model contains no fairness, protected ordering or retry bound. “Sign again” is not a liveness proof.

NEW PROFILE-1 DEFECTS

BLOCKING R3-B1 — A-PHYS has an off-by-one sequence error.

Exact change: exclude reaching sequence `2^64 - 1`, or use an unbounded mathematical sequence in the model.

BLOCKING R3-B2 — The range-policy fallback does not release holds in profile 1.

Quote: “the fallback names the same policy.” Exact change: apply the non-ending, nonempty-legal-role rule stated above.

BLOCKING R3-B3 — D60’s fallback has no signer when R13 names no role.

Quote: fallback applies when the policy “gives no holder of a policy role that its field R13 names.” D71 and the D60 table nevertheless require a role named by R13. Exact change: authorize a current range-policy legal holder independently of R13.

BLOCKING R3-B4 — D69 is non-total for multiple active legal holds.

Quote: for erasure-pending, the effective overlay record “is each legal-hold record.” It does not say whether a reader must be a legal holder under any one hold or every hold.

Exact change: choose a quantifier. The natural rule is: a reader has the exception if it is a legal holder under at least one active hold’s bound policy version. Also say that service is barred if any applicable state row bars that reader.

BLOCKING R3-B5 — Admission and D36a disagree about what an input item is.

D36a says the input is what the range receives and every item advances the taken-item count. D73 says an admission refusal changes no state, including that count.

Exact change: define an “offered item” outside the model. Only an admitted item enters D36a’s input sequence. Then `(state, next admitted item)` has the D36a result. Expand protected admission to ordinary keeper changes, capability revocations, epoch increases and recovery rotations.

BLOCKING R3-B6 — Protected operations have no anti-starvation rule.

Exact change: remove sequence expiry from release, release-and-erase, erasure, revocation, capability revocation and epoch increase. Use their state preconditions for replay rejection. Put fair ordering for protected operations in the admission specification.

MAJOR R3-M1 — A recovery rotation omits required causes.

D50 applies to each exact reference in the new recovery authority. D43 has no row requiring the first version of each new recovery identity.

Exact change: add to D43: “A recovery-rotation record also cites the first version of each identity in the new recovery authority.”

MAJOR R3-M2 — D64’s authority epoch excludes rotations.

D56 says a rotation raises the authority epoch. D64 defines item 3 only by keeper-changing versions.

Exact change: item 3 must be the policy’s authority epoch in the state before the policy record, including both keeper-changing versions and rotation records.

MAJOR R3-M3 — D73 makes a false absolute claim.

Quote: “no history that a range accepted makes a later end, release, erasure, revocation or change of keeper not valid.” Later records can stale signatures, role proofs, expiries and state-dependent kinds.

Exact change: replace it with: “No cumulative resource-accounting rule makes such an operation invalid.”

MINOR R3-m1 — D39’s monotonicity proof is false after ended-entity recovery.

Quote: “no version comes after a version ‘ended’.” D72 now permits one. Exact change: say each permitted later version remains ended.

Replay of an identical signed-input body is otherwise controlled by the consumed set and expiry. Version and group replay is rejected by the next-version/state tests. I found no profile-1 validity rule that requires a transport rule from section 17. References to proofs and handoffs are explicitly null in profile 1. They should still be removed from a profile-1 extraction to avoid accidental implementation.

READINESS

Revision 3 is not yet a sufficient basis to build the bounded state-machine model. The transition domain, the terminal-sequence assumption, D60, D64, D69 and recovery-rotation causes must first be made exact.

It is also not a sufficient basis to start revising the six first-program specifications. First make these changes:

1. Correct A-PHYS and the bounded-model boundary.
2. Make the range policy non-ending with a usable legal authority.
3. Repair the restriction fallback.
4. Define D69’s multi-hold and multi-state quantifiers.
5. Separate offered items from admitted input.
6. Add protected-operation admission and anti-starvation rules.
7. Add rotation causes and include rotations in D64’s epoch.
8. Correct D73 and D39.

OVERALL: NOT_SOUND for profile 1.
