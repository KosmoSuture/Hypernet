## Resolution of revision-2 findings

N-B1 RESOLVED. D59 is removed. D73 says: “This model has no budget, no quota and no reserve.”

N-B2 RESOLVED. D43 now uses 64-bit height with A-PHYS, not a smaller largest height.

N-B3 RESOLVED. D55 now says: “The sequence has no quota and no reserve.” Rejection only occurs past 2^64 - 1 under A-PHYS.

N-B4 RESOLVED. D73 says: “Thus no history that a range accepted makes a later end, release, erasure, revocation or change of keeper not valid.”

N-B5 OUT OF PROFILE 1. Ready-record exhaustion is now section 17, known defect 5.

N-B6 OUT OF PROFILE 1. The gap between handoff record and package test is section 17, known defect 2.

N-B7 OUT OF PROFILE 1. A failed state package standing the entity is section 17, known defect 3.

N-B8 RESOLVED. D62 says: “A legal hold has no expiry in this model. It ends only by a release record or a release-and-erase record.” It adds the fallback and says: “The keeper never releases a legal hold.”

N-B9 RESOLVED. D69 now decides policy-role exceptions using “the policy and its version . . . that the record binds, as held at O.”

N-M1 RESOLVED. D72 says the recovery authority is “a standing co-authority over the entity” with no loss test and no delay.

N-M2 RESOLVED. D72 adds rotation and limited recovery of ended entities. D8 gives the empty recovery authority one explicit leaf form.

N-M3 OUT OF PROFILE 1. Chunk non-canonicity is section 17, known defect 4.

N-M4 RESOLVED. D68 limit 12 counts active legal holds only; D68 says: “A release frees a place.”

N-M5 RESOLVED. Removed with D59.

N-M6 RESOLVED. Removed with D59.

N-m1 RESOLVED. D8 says the recovery leaf “is never omitted” and the empty recovery authority has one explicit form.

No PARTLY item was supplied in the decision text for revision-2 findings.

## Rulings on author’s notes

1. Accept the coordinator rule. Add to D64 exactly: the entity named by a range identity is a range policy; every version of that entity has state “active”; the row “end” of D24 does not apply to it; it changes only by new versions.

2. Accept with one correction. For an ended entity, a recovery version must change the last version, sequence and epochs, but must not create a new content item.

3. Accept. Rotation as a signed input with old recovery identities, threshold and the empty final form is coherent.

4. Accept. The “no effective overlay record” fallback is deterministic if note 1 is applied and the range policy cannot end.

5. Not acceptable as written. The fallback uses a later named policy version instead of the bound policy version. This is part of new defect R3-B2.

6. Accept. An epoch needs no separate bound because it never exceeds the entity-local sequence.

7. Accept. Stale requests can be signed again. An adversary cannot keep a party with valid keys permanently stale without independent authority, except through the admission defect R3-B4.

## Admission and lockout questions

No cumulative quota is coherent. Validity is separate from admission, and D73 removes cumulative counters. Static bounds remain.

A-PHYS holds as stated for sequence and height. Each value rises by at most one per record, and the width is 64 bits.

The validity rules do not create a permanent lockout for a party holding valid keys, except for the policy-version authority defect R3-B2 and the admission omission R3-B4.

End: stale causes or key-version digests reject, but the party signs again. No hostile party can force this forever without keeper authority.

Release and release-and-erase: a later policy version can currently remove the only release authority. That is permanent until the policy version changes again. This is R3-B2.

Erasure: legal holds can keep an item pending indefinitely, but a valid legal authority can release. No quota prevents the release.

Revocation: a later acceptance record replaces the acceptance that a revocation names. The keeper signs a new revocation. Not permanent.

Keeper change: ordinary D31 is not listed in D73 requirement 1. Admission can therefore refuse it forever. This is R3-B4.

Recovery keeper change: fixed recovery identities at threshold can sign again. No permanent stale loop.

## New profile-1 defects

R3-B1, BLOCKING. D64 item 3 defines the authority epoch of a policy as only the number of keeper-change versions. D56 says the authority epoch also rises at every rotation record. These two definitions conflict.

Exact change: in D64 item 3 and condition 4, use the authority epoch defined by D56, counting both keeper-change versions and rotation records before or at the cited policy version.

R3-B2, BLOCKING. D60 says an existing policy restriction is changed by the bound policy, not a later range policy. But D64 condition 2 requires the role proof to cite the current named version. After a range policy change, a holder under the bound version cannot form a valid role proof.

Exact change: for a change of an existing policy value, release, release-and-erase, or moderation of an existing row, permit the role proof to cite the version bound by the existing restriction, moderation or legal-hold record. Test R12 and R13 of that bound version. Apply the fallback only if that bound version is ended or lacks the role. Update D43 causes accordingly.

R3-B3, BLOCKING. D36c kind “absent” has no defined result for a link address whose anchor does not exist. The table needs an anchor list, but the paragraph requires an existing anchor entity.

Exact change: define “absent” for a link address as true when no version exists at that address and either no anchor entity exists at the anchor address or the address is not in that anchor’s D21 list. Make the testing range deterministic in both cases.

R3-B4, BLOCKING. D73 requirement 1 omits ordinary keeper change D31. Admission can refuse a valid ordinary keeper change forever without breaking the stated requirement.

Exact change: add “a version that changes the keeper (D31)” to the non-refusable admission list. Also add “capability revocation” explicitly if “revocation” is not meant to cover it.

R3-M1, MAJOR. D54 item 7 lists entity-local sequence, epochs and numbers of uses as items “in open parts.” D4 and D56 say entity-local sequence and epochs are in range state, not in a record header.

Exact change: remove derived state counters from the D54 open-part list, or mark them as derived state, not open-part record items.

R3-M2, MAJOR. D24 and D72 say an ended-entity recovery version “adds no content.” D36a kind 18 applies kind 1 and says a new content item is created. These conflict.

Exact change: for recovery of an ended entity, D36a kind 18 must not create a new content item; it only changes the last version, sequence and epochs.

## Overall

For profile 1, revision 3 is NOT_SOUND.

It is not yet a sufficient basis to build the bounded state-machine model or to start revising the six first-program specifications.

Fix R3-B1, R3-B2, R3-B3, R3-B4, R3-M1 and R3-M2 first.