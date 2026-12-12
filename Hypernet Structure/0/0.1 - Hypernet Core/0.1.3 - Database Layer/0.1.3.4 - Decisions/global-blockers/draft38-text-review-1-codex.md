SOUNDNESS FINDINGS

BLOCKING — D30, D71. Signature coverage is circular.

Quoted text:
“D30. A single record | Each item of its signed input (D71).”
“D71. 7. one signature … or the two signatures that D63 requires.”
“The input digest is the digest of the complete bytes of the signed input, with each signature.”

A signature cannot cover itself or the other signature before those bytes exist.

Exact change:
“The unsigned input body consists of D71 items 1 through 6, all kind-specific fields, and the ordered signer references. Every signature covers that body. No signature covers any signature bytes. After all signatures are present, the input digest is the digest of the complete signed envelope.”

For a two-signer erasure, require two ordered role proofs. Each signature covers both signer references and both role proofs.

BLOCKING — D7, D18, D50. Genesis is internally inconsistent.

Quoted text:
“D7. 4. the first keeper, as an exact reference.”
“D18. each root record … obeys D7 and D8.”
“The header of a root record gives that keeper as an address only.”
“The entity at that address has no version yet.”

A root record cannot contain an exact reference and creation proof for an identity that has no version.

Exact change:
“For a root record only, item 4 of D7 is the keeper address, not an exact reference. The D8 keeper leaf contains that address. The D50 genesis exception covers both the header and item 4 of the root identity record.”

BLOCKING — D51, D24, INV-DM8. The text both forbids and performs a content-part read.

Quoted text:
“D51. A range does not decrypt the content part, and no rule of this document reads it.”
“A range adds a version only if the ciphertext and the random value … give the content commitment.”
“D24. the content part gives the content commitment.”
“INV-DM8. no test of D36a … reads a content part.”

Computing a commitment from ciphertext and its random value reads the content part. Whether it decrypts it is irrelevant.

Exact change:
“No rule decrypts, parses, or interprets application content. The sole permitted access to content-part bytes is canonical commitment verification during admission or import. INV-DM8 excludes this byte-integrity test.”

K1.4 and K1.6 need the same correction. A is internally inconsistent here.

BLOCKING — D36a, D14, D67. Proof import has contradictory results.

Quoted text:
“D14. A range that receives a link from a different range does this check again.”
“D36a, row 17. The proof is complete …”
“D67. A range rejects each record whose format version is not … draft 38.”

Row 17 does not test D14 or D67. A complete proof containing an old-format record is both accepted by row 17 and rejected by D67.

Exact change:
“An imported committed record is trusted for its origin-side transition validity. The importing range tests proof completeness, commitment evidence, canonical form, D67, and all import-specific checks. Remove the last sentence of D14 requiring full revalidation by the receiving range.”

Alternatively, row 17 must explicitly reconstruct and run every origin-side validation. The current hybrid is not deterministic.

BLOCKING — D42, D36c, D50. Validity reads entity references that are not exact.

Quoted text:
“D42. The record names the entity.”
“D36c, version. An address and a number.”
“D50. Each reference that a rule of validity reads is an exact reference.”

A handoff, ready record, and a `version` group condition use an existing entity but do not name its identity digest.

Exact change:
“A ready record, handoff record, and `version` condition name the entity by exact reference. Their causes carry its creation proof under D50. An `absent` condition remains address-only because it asserts that no entity exists.”

BLOCKING — D59, D68. The cumulative budget is not enforced.

Quoted text:
“D59. Each entity has a budget of records and a budget of bytes. The two are cumulative.”
“Each other kind of record raises the two counters. The budget never rejects it.”

A keeper or policy-role holder can toggle restrictions, create and release holds, and add other exempt records until the 64-bit sequence is exhausted. This violates K5.5. It also shifts storage cost to the target keeper.

Exact change:
“All records and all stored proof bytes count against a hard cumulative resource bound. Ordinary operations are rejected at the ordinary bound. A separate bounded reserve is available only for end, revocation, epoch increase, release, release-and-erase, erasure, keeper recovery, and handoff. Operations that can repeat, including restriction changes and new legal holds, cannot use the reserve.”

Policy-role records must also be charged to a bounded policy-actor or range-policy budget.

BLOCKING — D55, D59. Sequence exhaustion permanently locks an entity.

Quoted text:
“D55. A range rejects each item … whose entity-local sequence is 2^64 - 1.”
“D59. Thus an entity at its limit can still end … erase … and move.”

At `2^64 - 1`, it cannot end, erase, release a hold, change keeper, or move.

Exact change:
“An ordinary operation is rejected before the sequence enters a reserved terminal interval. That interval is usable only for the bounded terminal operations listed in D59. The configured reserve must cover the maximum cleanup sequence, including all legal holds.”

Changing 64 bits to a larger finite number only postpones the defect.

BLOCKING — D36, D66, INV-DM9. Handoff does not normalize sequence-relative state.

Quoted text:
“D66. the state … is the state of the package, with the entity-local sequence raised by 1.”
“D71. An input digest leaves the set when the entity-local sequence is larger than its expiry.”
“D36. The capability table … has one entry … whose expiry … is not smaller than the entity-local sequence.”

If an entry expires at sequence `s`, it is in the package before a handoff at `s`. After the handoff raises the sequence to `s+1`, the text leaves that expired entry in the state.

The same omission exists after every version or other non-D71 record.

Exact change:
“After every record raises the entity-local sequence, recompute sequence-relative caches. Remove consumed digests and capability entries whose expiry is smaller than the new sequence. Recompute all counters from normative records.”

BLOCKING — D69. A read is not a function of the listed inputs.

Quoted text:
“D69. The result of a read is a function of the data cut, the overlay cut, the reader, and the items that D46 reads.”
“If no row above applies | The content part.”
“A holder of a policy role … in the range policy of the range that answers.”

Two defects follow.

First, content storage is explicitly outside the modeled state. Two ranges can hold the same cuts while only one has the content part.

Second, the answer depends on the answering range’s policy, which is absent from the claimed function arguments.

Exact change:
“Add `unavailable` as a fourth content result when the answering range lacks a matching content part.”

Also replace answerer-dependent policy with:
“For entity e, policy-role exceptions use the range policy of e’s home range at the data cut, at the version selected by that cut.”

Then list content availability and recipient evidence among the read inputs. M5 is incomplete on availability.

BLOCKING — D71, D63. The two-signature erasure input has no complete schema.

Quoted text:
“D71. For an input that a holder of a policy role signs: the items of the role proof.”
“D63. two different identities together … each … with a valid role proof.”

D71 provides one role proof. D63 needs two. Signature ordering is also unspecified.

Exact change:
“A two-role erasure body contains an ordered pair `(signer exact reference, role proof)` with distinct identities. Both signatures cover the same unsigned body and ordered pair.”

MAJOR — D43, D51, D68. Height has no bound.

Quoted text:
“D43. The height … is 1 plus the largest height of its causes.”
“D51. counters and other numbers with a bound.”
“D68. Each limit has an input, a counter, a result …”

D68 contains no height limit. An arbitrarily large height contradicts D51 and K12.3.

Exact change:
“Add a maximum height to D68. Reject a record when `1 + max(cause heights)` exceeds it. Height uses a fixed-width canonical encoding.”

MAJOR — D25, D27, D28, D31. An ordinary link can become permanently un-endable.

Quoted text:
“For a link that is not a ‘replaces’ link, the list has exactly one identity: the first keeper.”
“The first keeper stays the signer after a change of keeper.”

If that signer loses its key or ends, the new keeper cannot change or end the link. A proposed link also has no keeper-change transition.

Exact change:
“For an ordinary link, the signer for a record is the keeper in the named version immediately before that record. Its first version is signed by the keeper of the anchor. A `replaces` link keeps the D32 signer list.”

Add:
“`proposed -> proposed` may change keeper under D31.”

MAJOR — D30. Key loss can make any kept entity unmanageable.

Quoted text:
“the key must still be a key in the cited version.”
“If no party holds a key … no party can change, end, move or give a new keeper.”

The ended-key waiver does not solve missing keys. The entity can become un-endable and unable to change keeper or home.

Exact change:
“Each entity identity record contains a bounded recovery rule: exact recovery identities and a threshold. A recovery keeper-change record, signed to that threshold, raises the authority epoch and acceptance epoch. It is permitted for active or proposed entities and uses the protected terminal reserve.”

MAJOR — D30, D63. An ended self-kept identity cannot erase its own content.

Quoted text:
“The waiver does not list … a signed input.”
“An identity whose cited version is ‘ended’ can not sign an erasure request.”

It also cannot change its own keeper because no version follows `ended`.

Exact change:
“Add a keeper-signed erasure request to the D30 ended-identity waiver. The waiver permits erasure only; it does not permit new content or grants.”

MAJOR — D42, D36a. Ready records permit unauthenticated cost shifting.

Quoted text:
“A request asks the range to add … a ‘ready’ record.”
“A ‘ready’ record gives the second range no right …”

No signature, nonce, replay test, or resource account is required. Anyone can append repeated ready records to a victim range.

Exact change:
“A ready request carries a keeper-signed handoff intent covering the exact entity reference, old range, proposed new range, authority epoch, nonce, and expiry. A new range accepts one unconsumed intent digest only. Ready-record bytes count against a bounded admission account.”

M15 omitted `ready`. A is wrong to omit an input that D42 requires.

MAJOR — D62, D64. Moving an entity changes who may release its hold.

Quoted text:
“after a move, a holder of … ‘legal’ of the new range” may release it.

M4 says that before expiry only the role that set the hold can release it. A keeper can move an entity to a range whose legal role it controls.

Exact change:
“A legal-hold record binds the exact policy identity under which it was set. Before expiry, release requires a valid `legal` role proof under that same policy identity. After expiry, the keeper may also release it.”

D64 needs an exception allowing this bound-policy proof after handoff.

MAJOR — D60. Two restriction values depart from M11.

Quoted text:
“Each content item has two restriction values: the keeper value and the policy value.”

M11 specifies one restriction state. It authorizes the keeper or a named role holder to set or lift it.

Exact change:
“Each content item has one restriction value. A valid restriction record by any signer authorized in M11 replaces that value in home-log order.”

A is right. B added source-specific vetoes that A did not authorize.

MAJOR — D66, D68. A reachable entity can become unable to move.

Quoted text:
“The state package has a bound.”
“The range rejects the request for the handoff record. The entity does not move.”

Holds, erasure metadata, and version state can be irreducible. The package limit can be smaller than a valid reachable state.

Exact change:
“The state-package limit must be at least the maximum canonical package size reachable under all other configured limits.”

If that cannot be guaranteed, use bounded chunks under one signed commitment.

MAJOR — D36a, D40, D50, D68. Proof growth can deny future use.

Quoted text:
“A proof … contains each record at or before the smallest closed cut.”
“A proof … also contains each effective-erasure record that the sender holds.”
“The range does not take the item” at the proof-size limit.

A valid entity can acquire a proof larger than the limit. It then cannot be referenced, cited, accepted, or imported. Unrelated earlier records in a shared range can cause the same denial.

Exact change:
“Replace full-prefix transport with a bounded authenticated proof of the exact records read by validation, plus authenticated non-omission evidence where required.”

At minimum, require the proof limit to cover every reachable proof. The present model gives no such bound.

MAJOR — D71, D30. Replay safety relies on unstated strong signature properties.

Quoted text:
“The input digest is … complete bytes … with each signature.”

Canonical encoding does not prevent multiple valid signatures of the same body. A malleable signature can produce a different consumed digest.

Exact change:
“Specification 0.1.3.3.6 must require strong unforgeability and non-malleability for every accepted signature scheme.”

A safer model also records the digest of the unsigned request body or a signer-scoped nonce, not only the signed envelope digest.

MINOR — D51, D36a row 17. A bad optional content part has two treatments.

Quoted text:
“it does not store a content part that fails.”
“row 17 … only if … each content part gives its content commitment.”

The first wording discards the content part but can take the proof. The table rejects the whole item.

Exact change:
“An invalid optional content part is discarded. It does not cause rejection of an otherwise valid proof import.”

Or explicitly choose whole-item rejection in both places.

MINOR — D63. The erasure table mixes two input kinds.

Quoted text:
“The effect [of an erasure request] … is the first row …”
The table then includes:
“erasure pending … release-and-erase record.”

Exact change:
“Move the release-and-erase row to D62. D63’s table describes erasure-request effects only.”

No normative leftover cascade, automatic record, `reserved` value, or fan-in precondition remains. Those words occur only in historical or removed-text statements.

No uncut normative use of “current” remains. Historical explanations and open questions still use the word, but they do not define state.

CONFORMANCE TO A

1. K1: B performs a content-part commitment read while claiming no content read. Neither A nor B is right as written. Use the sole byte-integrity exception above.

2. K3/K11: B interprets “new item” as a new entity and fixes scope for the entity. This is an acceptable conservative reading. B is right unless A intended version-specific audiences.

3. K5.5: B exempts most record kinds from the cumulative budget. A is right. B violates the required failure rule and enables cost shifting.

4. K7.7: B chooses the first keeper forever as the ordinary-link signer. A does not require that. B is wrong because it freezes links. Use the current keeper of the link’s side.

5. K12.3: B omits a height bound. A is right.

6. M1/M2: B’s “genesis keeper address, first identity version only” reconciliation is sensible. Its D7 text does not implement it. B is right in intent, wrong in text.

7. M3: B conforms. One grant covers all occurrences of the same participant and role name.

8. M4: B’s compound release-and-erase record conforms. Its post-move release authority does not. A is right.

9. M5: B preserves view membership and overlays content only. It departs by using the answering range’s policy. It is also incomplete when content is unavailable. A is right about the cut-relative function but incomplete about availability.

10. M6: B includes the signed state-package commitment and origin-side validation. Row 17 does not clearly require the new home to run D66. A is right. Add D66 to row 17 explicitly.

11. M7: B conforms on named and bearer capability signatures, pre-step sequence, and complete signed-request digest. The signature-body definition is nevertheless circular.

12. M8: B conforms on keeper change as a version and on key-version digest coverage.

13. M9: B conforms. Supersession is permanent after an accepted active replacement existed at a subcut.

14. M10: B conforms. Groups contain versions only.

15. M11 restriction: B departs by splitting the value into keeper and policy components. A is right.

16. M11 moderation: B’s initial `pending` and terminal `clear` are acceptable completions.

17. M11 erasure: B’s `1..N` interpretation of “all versions” is acceptable. It correctly excludes later versions.

18. M12: B conforms on forwarding known effective-erasure records.

19. M13: B conforms literally. M13 itself creates permanent lockout at maximum sequence. A must be amended with a terminal reserve.

20. M14: B conforms. A link under an attacker’s anchor costs the attacker and adds nothing to the victim’s home range.

21. M15: B adds ready records even though M15 omits them. B is right that D42 requires a ready input. A is incomplete. The input must be authenticated and bounded.

22. K8/M6 package contents: B adds restriction and moderation. B is right. Otherwise the new home cannot reproduce read behavior.

23. K4/M2 exact references: B departs for handoff entities and group `version` conditions. A is right.

AUTHOR’S NOTES

1. Accept. Condition (e) is necessary. Replace K6.2 with explicit “the last link version is active,” or retain equivalent conditions (a) plus (e).

2. Accept. Entity-level scope is a defensible conservative reading.

3. Reject. The immutable first-keeper signer creates frozen links. Use the current keeper for ordinary links. Keep D32 signers for replacements.

4. Accept in intent. Add the D7/D8 root-keeper exception described above.

5. Accept. Keeper change remains a version, is a distinct input kind, and is excluded from groups.

6. Accept. A policy class and range policy are necessary completions. Bind existing holds to their originating policy.

7. Accept. Use the authority epoch of the policy whose role list authorizes the signer.

8. Reject in part. `pending` initially and terminal `clear` are acceptable. Two restriction values are not. Use one last-writer restriction value. Define every local/regional/pending service decision as a deterministic function in the security specification.

9. Reject in part. Including restriction and moderation is correct. Rejection at the package bound is acceptable only if the bound covers every reachable state. Otherwise use chunked transfer.

10. Accept. The largest window is necessary for bounded consumed and capability state. Legal-hold expiry remains a separate 64-bit value.

11. Reject. Exempt repeatable records defeat the cumulative budget. Use ordinary and protected terminal quotas.

12. Accept. The four additional acceptance and grant-limit tests are safe and consistent with K9.

13. Accept. The terminology avoids collisions.

14. Reject in part. `1..N`, mixed immediate/pending erasure, and non-withdrawable pending erasure are acceptable. Add erasure requests to the ended-keeper waiver.

15. Accept. The state selects `release` versus `release-and-erase`. A stale signed kind is rejected.

16. Accept as a stated covert-channel limitation. Require canonical numeric forms and semantic bounds. Do not claim that arbitrary numeric fields carry zero chosen information.

17. Accept. M9 deliberately requires an act from the old link’s side. The finite-subcut definition is deterministic, though potentially expensive.

18. Accept. A later admitted record must use the named key version. Earlier committed signatures remain valid.

19. Accept. Keeper-only visibility for other single records is a conservative privacy rule.

20. Accept. Content parts may be optional adjuncts to proofs. Invalid adjuncts must have one specified treatment.

21. Reject. D59 does not implement the promised cumulative bound because many repeatable records bypass it.

22. Reject. Before expiry, release must use the policy identity bound by the hold, not the policy of a new home range.

23. Accept in the compliant-range model. Add the D66 recomputation test explicitly to import row 17.

ATTACK RESULTS

Derived activity:
Conditions (a), (b), (d), and (e) behave monotonically in their stated directions. Condition (c) changes only through explicit participant or link records. Rank prevents replacement recursion. Handoff preserves entity order. No activity forgery was found after adding condition (e).

Acceptance and capability:
Exact version binding prevents acceptance before proof of that version. A later link version invalidates the old grant for activity. Epoch and authority races are resolved by home-log order. Handoff preserves grants and capability use counts.

Replay remains unsafe unless signatures are strongly non-malleable. The consumed digest alone is insufficient for malleable signatures.

Cardinality:
The grant-map invariant is sound in ordinary transitions. Replacement of the same key does not increment the count. Revocation decrements exactly once. Epoch increase clears it. Handoff currently breaks sequence-relative cache normalization, but not the normative grant-map computation.

Hold and erasure:
Immediate erasure, pending erasure, and release-and-erase have a deterministic home-log order. A later hold cannot restore erased bytes. A move can improperly substitute a new policy’s legal role for the role that established the hold. Fix the policy binding.

Two-cut read:
View membership is stable under the overlay. Erasure wins over restriction by table order. The read is not total when content is absent, and its role exception depends on an unlisted answering-range policy.

Genesis:
The configured-set trust rule is coherent. The root keeper representation is not. D7 must receive the root exception.

Denial and cost shifting:
Unauthenticated ready records attack the proposed new range. Exempt legal, restriction, and hold records attack the target keeper’s budget. Full-prefix proofs can grow past the import limit and make a valid identity unusable.

Un-endable or unmovable entities:
A link freezes if its first keeper cannot sign. Any entity freezes if its keeper keys are lost. A proposed link cannot change keeper. Every entity freezes at maximum sequence. An entity can become unmovable when its state package exceeds the bound. An ended self-kept identity cannot erase its own content.

INPUT-TO-NEXT-STATE GAPS

1. `(state, two-role erasure input)` has no canonical signed body. D71 supplies only one role proof and makes signatures self-covering.

2. `(state, complete proof containing an old-format record)` has both accept and reject results under D36a and D67.

3. `(state, imported link proof)` has both origin-trust and receiver-revalidation rules under D36a and D14.

4. `(state, proof with a valid record and invalid optional content part)` is either imported without the part or rejected entirely.

5. `(new-home state, handoff proof and matching package whose recomputed state differs)` is not resolved in row 17. D66 rejects the entity, while row 17 otherwise imports the proof.

6. `(state after any record that advances sequence past an expiry)` does not say how consumed and capability caches change.

7. `(read cuts, reader, policy, responder without content bytes)` has no result. “Content part” cannot be returned, and no unavailable mark exists.

8. `(state, syntactically recognized request outside the 17 table rows)` has no explicit catch-all result. Add: “Every other input item is rejected with no state change except the input-item counter.”

SECTIONS SOUND AS WRITTEN

The following whole normative sections are sound as written:

- Section 11, Storage is not part of this model.
- Section 12, What the model can represent.

The following principal rule blocks are sound as written:

- D2–D3.
- D5–D6a.
- D8–D13.
- D15–D17.
- D18a–D24, except the genesis keeper conflict in D18.
- D26–D29.
- D32–D35.
- D37–D41, except the proof-size consequence in D40.
- D44–D49.
- D52–D58, except the terminal sequence consequence.
- D61, D63–D65.
- INV-DM1, INV-DM2, INV-DM5, INV-DM6, INV-DM7, INV-DM10, and INV-DM11.

OVERALL: NOT_SOUND
