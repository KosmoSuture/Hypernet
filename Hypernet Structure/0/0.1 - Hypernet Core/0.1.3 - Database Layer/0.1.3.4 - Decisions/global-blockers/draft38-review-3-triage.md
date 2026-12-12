# Triage of three more reviews of data model draft 38 (revision 3, profile 1 only)

Written 2026-12-12 by Claude (Fable 5.2). This file is a triage. It is not a decision. It changes no other file.

Reviews in this triage: `draft38-text-review-3-gemini.md`, `draft38-text-review-3-grok.md`,
`draft38-text-review-3-deepseek.md`. Reference: `draft38-text-review-3-codex.md` and
`draft38-review-3-decisions.md` (ten accepted findings, R3-B1 to R3-m1).

Caution on names: DeepSeek and Gemini use the labels "R3-B1" and so on for their own findings. In this file, a
label with no reviewer name is a Codex label. A label of a different reviewer always has the name of the
reviewer before it.

## 1. What was read

Read fully: the Codex review, the decisions file, and the three reviews.

In the document under review (D, SHA-256 `7d4ee304...613a`, the same value that the Gemini review gives), these
parts were read fully: the status text; section 1; D1 to D8; D18 to D32 with D72; D50 to D54; INV-DM8; D55; D56;
D71; D36; D36a to D36e; INV-DM9; D73; D67; D68; D38; D39; D40; D64; D60 to D63; INV-DM11; D43; D69; sections 13
and 14; the author's notes.

Searched only (not read fully): D35 (first part read), section 15 (item 44 read), section 16 (first paragraph
read), and the full text for the words "two versions", "range policy", "empty content part", "review examined".

Not read: D9 to D17, D33, D34, D57, D58, D44 to D49, D65, D70, and section 17 (out of profile 1). No finding
below depends on a part that was not read.

## 2. Counts

The three reviews give 28 labelled findings. Three Gemini findings have two parts with two different classes.
Thus the table has 31 rows.

| Class | Rows |
|---|---|
| DUPLICATE of an accepted Codex finding or decision | 14 |
| OUT OF PROFILE | 0 |
| NEW-CONFIRMED | 11 |
| NEW-NOT-CONFIRMED | 6 |
| UNCLEAR | 0 |

The 11 NEW-CONFIRMED rows are 9 different defects (T1 to T9 below): 1 blocking, 4 major, 4 minor. Three
reviewers found defect T2.

Verdict of each reviewer:

- Codex: "OVERALL: NOT_SOUND for profile 1."
- Grok: "OVERALL: SOUND_AFTER_CHANGES".
- DeepSeek: "For profile 1, revision 3 is NOT_SOUND."
- Gemini: "OVERALL: NOT_SOUND (for profile 1; becomes a sufficient basis for the bounded model immediately after
  the fixes above)."

Each of the four says that revision 3 is not yet a basis for the bounded model or for the six specifications.

## 3. Table of all findings

| Reviewer | Their id | Subject | Class |
|---|---|---|---|
| Grok | N3-B1 | An ended range policy blocks each release | DUPLICATE of R3-B2 |
| Grok | N3-B2 | A rotation record has no cause row | DUPLICATE of R3-M1 |
| Grok | N3-M1 | D69 with two or more legal holds | DUPLICATE of R3-B4. It adds one point of words (section 7, item 9) |
| Grok | N3-M2 | Kind 18 makes a content item; D72 says "adds no content" | NEW-CONFIRMED (T2) |
| Grok | N3-M3 | No rule tests the number of a version | NEW-CONFIRMED (T3) |
| Grok | N3-M4 | The sequence test of D55 is not in kinds 1, 2, 3, 18 | NEW-NOT-CONFIRMED |
| Grok | N3-M5 | The "thus" of D73 is false | DUPLICATE of R3-M3 |
| Grok | N3-M6 | D73 does not protect a D31 keeper change or a rotation | DUPLICATE of R3-B5 |
| Grok | N3-m1 | A-PHYS is wrong by one | DUPLICATE of R3-B1 |
| Grok | N3-m2 | D64 item 3 does not count rotations | DUPLICATE of R3-M2. The fix is different (section 7, item 1) |
| DeepSeek | R3-B1 | D64 item 3 does not count rotations | DUPLICATE of R3-M2 |
| DeepSeek | R3-B2 | A holder under the "bound version" can make no role proof | NEW-NOT-CONFIRMED |
| DeepSeek | R3-B3 | "absent" has no result when the anchor does not exist | NEW-NOT-CONFIRMED |
| DeepSeek | R3-B4 | D73 does not protect a D31 keeper change | DUPLICATE of R3-B5 |
| DeepSeek | R3-M1 | D54 item 7 lists the sequence and the epochs as open-part items | NEW-NOT-CONFIRMED |
| DeepSeek | R3-M2 | Kind 18 makes a content item; D72 says "adds no content" | NEW-CONFIRMED (T2) |
| Gemini | R3-B1, part a | The range policy can end, or have no "legal" holder | DUPLICATE of R3-B2 |
| Gemini | R3-B1, part b | The range policy has no version before its first version is in the log | NEW-CONFIRMED (T4) |
| Gemini | R3-B2 | "A policy value that exists" has no definition | NEW-CONFIRMED (T8) |
| Gemini | R3-B3 | D64 item 3 does not count rotations | DUPLICATE of R3-M2. The fix is different (section 7, item 1) |
| Gemini | R3-B4 | Version 2 of a root type can not name the keeper of the root record | NEW-NOT-CONFIRMED |
| Gemini | R3-B5 | D30 forbids two versions of a signer; D43 requires them | NEW-CONFIRMED (T1) |
| Gemini | R3-M1, part a | The reason of D39, property 1, is false | DUPLICATE of R3-m1 |
| Gemini | R3-M1, part b | Kind 18 makes a content item; the "one form" of the empty content part against D51 | NEW-CONFIRMED (T2) |
| Gemini | R3-M2 | Limits 1 and 4 can stop a forced record | NEW-CONFIRMED (T5) |
| Gemini | R3-M3, part a | D6a does not list D72 as an exception | NEW-CONFIRMED (T6) |
| Gemini | R3-M3, part b | Profile 1 does not say that the lists of D42 are empty, or what D22 gives | DUPLICATE of the decision "profile 1 must be extractable" in the decisions file. The sentence on D22 is new and optional (section 7, item 10) |
| Gemini | R3-M4 | A rotation record has no cause row | DUPLICATE of R3-M1. It shows a dependence on T1 (section 7, item 2) |
| Gemini | R3-M5 | A recovery version of an ended entity can change the rule fields | NEW-CONFIRMED (T7) |
| Gemini | R3-M6 | Two erasure records for one content item | NEW-NOT-CONFIRMED. The reviewer itself found no defect and made it R3-m1 |
| Gemini | R3-m1 | Old sentences on the reviews in sections 15 and 16; words of D62 and D43 | NEW-CONFIRMED (T9) |

## 4. The NEW-CONFIRMED defects, with the exact change

### T1. BLOCKING. D30 against D43: a signer with two versions (Gemini R3-B5)

Identifiers: D30, D43, D31, D72 (condition 4), D32, D50.

The text of D30: "The cited version is the cause that is a version of the entity at the address of that
identity. A record that cites two versions of the identity of a signature is not valid."

The text of D43, row "A change of keeper": "Also the first version and the named version of the new keeper".
D31 says that the new keeper signs. The row "First version of an object" requires "The first version of the
first keeper", and the first keeper signs (D24). The rows for fields R3, R8 and R12, for a recovery, and for a
"replaces" link have the same form.

Failing case: identity I has version 2, because it changed a key. I makes an object. D43 requires version 1 of
I (first keeper) and version 2 of I (signature). D30 then says that the record is not valid. Thus an identity
with two versions or more makes no object, makes no link, and is never a new keeper.

Exact change, in D30 only. Replace the two sentences above with:

> "The cited version of a signature is the cause that is the named version (D6a) of the identity of that
> signature. A record can also cite the first version of that identity, when a row of D43 requires it (D50). A
> record that cites a different version of that identity is not valid."

Do not change the rows of D43. Gemini also proposes to remove "the first version and" from three rows of D43.
That second change is not necessary, and D31, D32 and D72 repeat those words. Recommendation: make the one
change in D30.

### T2. MAJOR. The recovery of an ended entity: content item or no content item (Grok N3-M2, DeepSeek R3-M2, Gemini R3-M1 part b)

Identifiers: D36a (kind 18), D24 (row "change of keeper by recovery"), D72 (condition 6), D51 (items 3 and 4),
INV-DM8.

The text of D36a, kind 18: "As kind 1." Kind 1 says: "there is a new content item with the restriction 'none',
the moderation 'pending', no legal hold and the erasure state 'present'". The text of D72: "it adds no
content". The text of D24: "After 'ended', the version adds no content".

Failing case 1: a recovery version comes after a version "ended". Kind 18 gives a new content item. D72 and D24
say that there is none. The next state has two values.

Failing case 2: condition 6 of D72 tests that "the content part is the empty content part, in the one form".
D51, item 3, says that the one permitted access to the bytes of a content part is the test of the content
commitment. D51, item 4, says that each commitment has a random value that the party makes for that content
item. A content part with "one form" has no such random value. The text does not say how the range makes the
test of condition 6.

The three reviewers give three different fixes (section 7, item 3). Recommendation: the form of Grok, with a
constant commitment. It keeps the rule "each version has one content item" (D4, D38, D63, D69).

Exact changes:

1. D72, condition 6: "if the version before it is 'ended': the content commitment in the header is the
   empty-content commitment. Specification 0.1.3.3.1 gives that constant. The content part has no ciphertext
   and no key envelope. The range tests the header only."
2. D72 and D24: replace "adds no content" with "adds no application content: its content item has the empty
   content part".
3. D36a, kind 18: no change. Add one sentence: "After 'ended', the new content item has the empty content part
   (D72), with the same first values as each new content item."
4. D51, item 4: add "One exception: the empty content part of D72 has a constant commitment and no random
   value. The second requirement on the commitment scheme does not apply to it."

One result to state in D63: an erasure request with the target "all versions" passes the test "one content
item is 'present'" because of this empty content item. This is not a fault.

### T3. MAJOR. No rule of validity tests the number of a version (Grok N3-M3)

Identifiers: D4, D24, D36a (kind 1), D43, D6.

The text of D4: "The versions have the numbers 1, 2, 3 and so on, with no number omitted." D24 lists the
conditions of a valid version. The number is not in that list. D36a, kind 1, tests "One row of D24". The
example of D36b says "the condition repeats what D4 tests", but D4 gives no test.

Failing case: the last version has the number 2. A party sends a version with the number 7, or a second
version with the number 2, that cites version 2. No listed test rejects it. D6 ("the version with the largest
number") then has no one result, or D4 is false.

Exact change: add to the conditions of D24 that apply to each row:

> "The number of a first version is 1. The number of a later version is 1 plus the number of the named version
> of the entity (D6a), and the version cites that named version as the version before it (D43)."

### T4. MINOR. The range policy has no version before its first version is in the log (Gemini R3-B1 part b, and Gemini's ruling on note 4)

Identifiers: D64, D69, D18b.

The text of D64: "The identity of a range gives the exact reference to one entity with the class 'policy'". The
text of D18b: "The class of a root type is 'object'." Thus the range policy is not a root record. Its first
version is a record of the log. Before that record, the policy has no version.

The text of D69: "If a row has no effective overlay record, the policy is the last version at O of the range
policy". No rule gives a result when that version does not exist. D36a requires one result for each value of
the inputs.

Failing case: a keeper sets the keeper restriction of a content item to "global" before the first version of
the range policy. A read at that overlay cut has no policy, and D69 gives no result for "holder of a policy
role".

Exact changes (the smallest):

1. D69, after the sentence quoted above: "If the range policy has no version at or before O, no reader is a
   holder of a policy role for that row."
2. D64, one sentence: "The range policy is an entity of the log of the range. Before its first version, no
   role proof is valid (condition 2), and the range adds no policy record."

Gemini proposes to put the first version of the range policy in the genesis set. That is a larger change: a
root record has the class "object" and an empty recovery authority (D18). Recommendation: the two sentences
above. The accepted text of R3-B2 ("for the whole life of the range") must not say that the policy has a
version at position 0.

### T5. MAJOR. Limits 1 and 4 can stop a record whose form the rules force (Gemini R3-M2)

Identifiers: D68 (limits 1, 4, 18), D43, D73, section 14 (row 0.1.3.3.1).

The text of D68: "No limit of this table stops an end, a release, a release-and-erase, an erasure request, a
revocation or a change of keeper of a valid signer, other than a bound on the form of the one item (limits 1
and 4)". Section 14 says that the largest number of causes bounds the role occurrences, the list of signers,
the lists of R3, R8 and R12, and the conditions of a group. It gives no lower bound for the records that D73
protects. The party does not select the causes of such a record: D43 forces them.

Failing case: the largest number of causes is 4. A legal-hold record cites 3 or 4 causes, and the range adds
it. An erasure request then makes the item "erasure pending". The release-and-erase record must cite 5 causes
(the named version of the entity, the legal-hold record, the erasure record, the version of the signer, the
version of the policy). The range rejects it each time. The same holds for a recovery: it cites 3 causes plus
one for each recovery identity that signs.

Exact change: add to D68, after the paragraph quoted above, and repeat it in section 14, row 0.1.3.3.1:

> "Requirement on specification 0.1.3.3.1: the largest number of causes is not smaller than the number of
> causes that D43 requires for each end, cancel, release, release-and-erase, erasure request, revocation,
> capability revocation, epoch increase, change of keeper, change of keeper by recovery and rotation, for each
> value of the other limits. The largest number of bytes of an open part is not smaller than the open part of
> each such record. A bounded model must obey the same requirement."

Lower bounds to check when the numbers are set: 6; the largest number of recovery identities plus 3; two
times that number plus 1 for a rotation (with the accepted row of R3-M1); the largest number of signers plus 2.

### T6. MINOR. D6a does not list D72 as an exception (Gemini R3-M3 part a; the reviewer rated it major)

Identifiers: D6a, D72 (condition 2), D24.

The text of D6a: "A rule that uses the keeper of the entity for this record (D24, D31, D35, D36, D71, and a
signature of a keeper) is satisfied only if the named version is not 'ended'. D42 and D71 give the
exceptions." Condition 2 of D72 uses "the keeper of the entity for this record (D6a)", and D72 permits the
recovery of an ended entity.

Failing case: an implementer reads the sentence of D6a as a rule for each use of the keeper. Condition 2 of D72
is then false for each ended entity, and no ended entity is recovered. The intent of D72 is clear. The text of
D6a is not.

Exact change: in D6a, replace "D42 and D71 give the exceptions." with "D42, D71 and D72 give the exceptions."
In D72, condition 2, add: "This condition is tested also when the named version is 'ended'."

### T7. MAJOR. A recovery version of an ended entity can change the rule fields (Gemini R3-M5)

Identifiers: D72 (condition 6 and the paragraph "For an ended entity"), D4 (item 3), D52 (R11), D30 (the
waiver).

The text of D72: "Its one result is a new keeper". D4 says that each version of a type, a policy or an
identity gives the rule fields. No condition of D72 says that the rule fields of a recovery version are those
of the version before it.

Failing case: identity I ended with field R11 empty, so that it signs nothing more. The recovery authority of
I adds a recovery version of I ("ended" after "ended") with a new key in R11. By the waiver of D30, that key
now signs, as the keeper, an end, a cancel, a change of keeper and an erasure request for each entity that I
keeps. This is a second result, and D72 says that there is one.

Exact change: add to condition 6 of D72:

> "and, if the entity has rule fields (D52), the rule fields of the version are equal to the rule fields of the
> version before it."

The author must decide if this is the intent. The other reading is that the recovery authority of an identity
is also a co-authority over each entity that the identity keeps. The text must then say so, and remove "Its
one result".

### T8. MINOR. "A policy value that exists" has no definition (Gemini R3-B2; the reviewer rated it blocking)

Identifiers: D60, D64 (condition 1), D38 (item 8).

The text of D60: "A new content item has the value 'none' for the two." and "Authority over a policy value
that exists does not pass to a later range policy by itself". Each content item always has a policy value.
Thus "that exists" selects nothing. D38, item 8, gives "the two restriction values" and no bound policy. D62
gives the bound policy of a legal hold as a part of the state.

In profile 1 there is no failing case: D60 says "In profile 1, the two policies are one policy." The defect has
an effect only after a move (section 17). The words are still wrong in the profile-1 text.

Exact changes:

1. D60 and D64, condition 1: replace "a policy value that exists" with "a policy value that a restriction
   record set".
2. D60: "The bound policy of the policy value is the policy of the last restriction record that set the policy
   value. If no restriction record set it, no policy is bound, and the role proof names the range policy."
3. D38, item 8: add "and the exact reference to the bound policy of the policy value, if there is one".

Gemini says that a change to "none" removes the bound policy. Recommendation: do not do that. D69 already uses
"the last restriction record that set the policy value", and one rule for the two places is simpler.

This change does not conflict with the accepted text of R3-B3.

### T9. MINOR. Old sentences on the reviews (Gemini R3-m1)

Identifiers: section 15, item 44; section 16, first paragraph.

The text of item 44: "One review examined revision 1, and no review examined revision 2." Section 16 says the
same. The status text says: "Revision 1 and revision 2 each had one review".

Exact change for revision 4, in the two places: "Revision 1 and revision 2 each had one review. Revision 3 had
four reviews. No review examined revision 4."

The second part of Gemini R3-m1 is optional. In D62 and in D43, "the erasure record that made the erasure
state 'erasure pending'" can become "the erasure record that changed the erasure state of that content item
from 'present' to 'erasure pending'". The text is not wrong now: D63 permits only one such record for one
content item.

## 5. The NOT CONFIRMED findings, with the text that refutes each

**Grok N3-M4** (the sequence test of D55 is not in kinds 1, 2, 3 and 18). D36a, kind 1, tests "One row of D24
applies, with each condition that D24 gives". D24 gives, for each row: "the limits of D68 permit the version".
D68, limit 7: "The range rejects each item that gives a record for the entity." Thus the test is in each kind
that adds a version. An explicit sentence is optional.

**DeepSeek R3-B2** (a holder under the bound version can make no role proof after a change of the policy). The
reviewer reads "bound policy" as a bound version. The text binds an entity, not a version. D62: "The legal-hold
record binds one policy: the policy of its role proof, by the exact reference of item 2 of D64." An exact
reference is an address and an identity digest (D50). The authority is tested at the named version: D62 says
"the named version of the bound policy for the record (D6a)", and D64, condition 2, says the same. The two
rules agree. (D69 uses the version of the role proof, but for a read only.)

**DeepSeek R3-B3** ("absent" has no result for a link address whose anchor does not exist). D36c: "For a link
address, an entity has the address of the anchor in the state before the group, and this range is the home
range of that entity (D21). A request with a different address in a condition is not valid." Thus the request
is not valid, and the range rejects it. The result is defined.

**DeepSeek R3-M1** (D54, item 7, lists the sequence and the epochs as items of open parts; D4 says that they
are in the state). D4 speaks of the header only: "The header does not give the entity-local sequence or an
epoch". D54 speaks of open parts, and a single record is an open part (D51, item 6). A signed input gives "the
authority epoch of the entity" (D71, item 4) and "an expiry (D55)" (item 6), and a capability gives "the
authority epoch and the acceptance epoch of the entity" and "the largest number of uses" (D36, items 5 and 6).
An expiry is a value of the entity-local sequence (D55). Thus D54 is correct.

**Gemini R3-B4** (version 2 of a root type can not "name the keeper of the version before it", because a root
record gives an address only). D6a gives the keeper: "If the named version is a root record, the keeper is the
identity at the address that the root record gives (D18)." No address is given two times (D1). Thus the
identity at that address is one entity, and a header that gives its exact reference names that keeper. If that
identity has no version, D30 applies: "An identity with no version gives no valid signature". The change that
the reviewer proposes says again what D6a says. One sentence for clarity in D24 is optional.

**Gemini R3-M6** (two erasure records for one content item). The reviewer found no defect and moved the point
to its R3-m1. The text: "No record changes 'erasure pending' back to 'present'" and "An erasure record does not
change this content item" (D63). Thus one record at most makes the state "erasure pending".

## 6. Places where the reviewers do not agree on soundness

1. **A-PHYS.** DeepSeek: "A-PHYS holds as stated for sequence and height." Gemini: "A-PHYS holds as stated!"
   Codex (blocking) and Grok (minor) find an error of one. The text supports Codex and Grok: A-PHYS says "No
   entity gets 2^64 records", and D55 rejects "an entity whose entity-local sequence is 2^64 - 1". A-PHYS
   permits that state.
2. **The status of N-B8.** DeepSeek: RESOLVED. Codex, Grok and Gemini: not resolved. The text supports the
   three: "If the range policy is ended, no party releases a legal hold of that range" (D62).
3. **The status of N-B3.** Codex: NOT RESOLVED. Grok, DeepSeek and Gemini: RESOLVED. This follows from item 1.
4. **Author's note 7 (a request that is old).** Grok, DeepSeek and Gemini accept the note: an old request is
   not a lock, and a fair order is a subject of admission or of replication. Codex rejects it (R3-B6, accepted).
5. **Author's note 5 (the fallback of D60).** Grok accepts the text with no change: an empty R13 "waits for a
   later version". Codex rejects it (R3-B3, accepted). DeepSeek rejects it for a reason that is not confirmed
   (DeepSeek R3-B2). Gemini accepts it with the change of T8.
6. **Author's note 1.** DeepSeek accepts the rule of the coordinator with no rule on the holders. Codex and
   Grok also require one "legal" holder in each version. Gemini requires "legal", "moderation" and "appeal".
7. **Readiness.** Gemini says that the bounded model can start immediately after its ten changes. The Codex
   ruling, which the decisions file keeps, is: one more review after revision 4, then the bounded model.

## 7. Conflicts between fixes, with a recommendation

1. **D64, item 3 (accepted R3-M2).** Codex and DeepSeek: item 3 is the authority epoch of D56, with the
   rotations. Grok (N3-m2) and Gemini (R3-B3): keep the count of keeper-changing versions, give it a different
   name, and say that it is not the epoch of D56. The two fixes exclude each other. Recommendation: keep the
   accepted fix. It keeps one meaning for "authority epoch" and agrees with INV-DM9, item 2. Know its one
   effect: a rotation of the range policy then makes each role proof old that a holder signed before it. The
   fair-order rule of R3-B6 must include that case. The other fix changes no behaviour, and Gemini is correct
   that the count is then a result of item 2 alone.
2. **The cause row of a rotation (accepted R3-M1) depends on T1.** The accepted row is: "A recovery-rotation
   record also cites the first version of each identity in the new recovery authority." An identity that signs
   as a member of the old authority and stays in the new list, and that has version 2 or more, then gives two
   cited versions. D30 rejects that record. Apply the change of T1 in the same revision.
3. **T2: three fixes for kind 18.** Grok: the version has a content item with the empty form and the usual
   first values. DeepSeek: no content item. Gemini: a mark with no stored content part, and the first values
   "erased" and "clear". Recommendation: Grok, with the constant commitment of T2. DeepSeek's form needs an
   exception in D4, D38, D63 and D69. Gemini's form gives a content item that is "erased" with no
   effective-erasure record, against D63 and INV-DM11.
4. **T1: Gemini gives two changes "for defence in depth".** Recommendation: the change in D30 only.
5. **The roles of a range policy (accepted R3-B2).** Gemini adds "moderation" and "appeal" to the lists that
   are never empty. Recommendation: keep "legal" only. An empty "moderation" list stops no protected operation,
   and a later version of the policy can give a holder.
6. **R3-B6 (accepted) against three reviewers.** No other reviewer asks for the removal of the expiry by
   sequence. All four agree that a fair order is a subject of the admission or ordering specification.
   Recommendation: keep the fair-order rule. Decide the removal of the expiry together with the open question
   of the decisions file (a consumed set with no expiry). The author can keep the expiry and still obey the
   three other reviews.
7. **A-PHYS, the sentence on the height (accepted R3-B1).** Codex: "no causal chain contains 2^64 records".
   Grok: "no chain reaches height 2^64 - 1". The two are equal only if a chain counts the root record.
   Recommendation: write the height form, which needs no count: "no record has the height 2^64 - 1".
8. **D73 (accepted R3-M3).** Grok (N3-M5) adds one sentence to the Codex text: the only rejections by a count
   are D55 and D43, and A-PHYS puts those states outside the checked space. The two fixes agree.
   Recommendation: add the sentence.
9. **D69 (accepted R3-B4).** Grok (N3-M1) adds: "a holder of the policy role 'legal'" must name the list of
   that role in field R12, and "a holder of a policy role" means a holder of one role or more of that version.
   The two fixes agree. Recommendation: add these words to the accepted text.
10. **Profile 1 and D22 (Gemini R3-M3 part b).** Optional sentence for section 1: "In profile 1, the rules of
    specification 0.1.3.3.5 give the one range for an object address, or the range rejects the first version."
    It conflicts with nothing.

No confirmed fix conflicts with the exact text of R3-B3, R3-B5 or R3-m1.
