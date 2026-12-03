## Findings

1. **BLOCKING — Root records cannot be created.** D18 says a root type has no type reference and its first version is a root record. D43 requires a root record to cite no causes, but also requires every first object or link version to cite “the version of the type that the type reference names.” Its final sentence requires all applicable rows. Every root entity is an object or link under D3, so its root record requires a nonexistent type cause. The database cannot bootstrap. Smallest fix: exempt root records from the two general first-version rows, or state that the root-record row overrides them.

2. **BLOCKING — Link-type constraints are never enforced.** D17 defines role names, occurrence bounds, permitted participant types, and covering roles. D24 permits a first link using only D14 and the anchor keeper’s signature; D14 checks only the identity and rank of participant links. A link can therefore cite a type while using unknown roles, too few or too many occurrences, or forbidden participant types. D25, D36, D39, and D47 then operate on a role map that does not conform to its cited type. Smallest fix: make conformity to every applicable D17 constraint a validity condition for the first link version.

3. **BLOCKING — D29 requires a transition that D24 forbids.** A proposed link can obtain a hard-limit reservation, after which the participant keeper withdraws. D36 permits `reserved → released`, making D39 item 2 false. D29 case 2 then says the link’s home range adds an unsigned ended version, but D24 permits `proposed → ended` only as a signed cancellation. Smallest fix: restrict D29 case 2 to links whose current version is active, or add an explicit unsigned `proposed → ended` transition with the same cause.

4. **BLOCKING — Address uniqueness is not preserved across an anchor move.** D20 uses a finite random suffix. D21 only requires the current anchor range to reject an address “that it holds.” After D42 moves an anchor, the new range need not hold links created under that anchor by the old range. It can therefore accept the same suffix again, producing two entities with one address contrary to D1. Smallest fix: transfer or causally reference an authoritative used-address commitment for the anchor namespace during handoff, and require allocation against it.

5. **MAJOR — A closed cut can show a link created by a range that is not yet the anchor’s home range in that cut.** D21 and D23 derive the first home range and keeper from the anchor at creation. D43 does not require the first link version to cite the anchor state or the handoff establishing its current range. After an anchor moves, a cut can include a link committed by the new range while omitting the handoff; D44 still calls that cut closed. Smallest fix: require every first link version to cite the anchor version and the handoff, if any, that establishes the committing range as the anchor’s home range.

6. **MAJOR — Erasure makes the history view undefined.** D9 puts access policy in the payload. D40 removes all version payloads from history after an erase, leaving only digest and state. D47a must nevertheless evaluate “the access policy of that version” for every historical version. For an erased entity, that information is no longer in the cut’s history, so the history view is not a function of caller and cut. Smallest fix: retain sufficient access-decision metadata outside the erased payload, or define a separate visibility rule for erased version tombstones.

7. **MAJOR — D36 still has overlapping transition rows.** With current disposition `reserved`, the range can hold an active link version and later receive an ended version. The conditions for both `reserved → accepted` (“holds the version active”) and `reserved → released` (“holds a version ended”) are then true. The same overlap occurs when the participant ends while the range still holds the active version. This contradicts D36’s claim that at most one row applies. Smallest fix: require acceptance to be triggered by the current activation version and to have no release condition present, or give release explicit precedence.

8. **MAJOR — D32’s application of D26 is undefined for replacement signers.** D32 says a replacement rule directly supplies identities and that “D26 applies to it.” D26 only defines what happens when a participant supplies a signer under the `each participant` or `named roles` consent rules. A replacement signer need not be a participant, so neither D26 nor D43 clearly requires that signer’s current version as a cause. Smallest fix: state directly that every identity in the replacement signer list must exist and that the first `replaces` version cites each signer’s current version.

9. **MAJOR — INV-DM5 is false for absent links.** D6 explicitly defines an entity as absent at a cut before its first version. D21 assigns a link’s first home range only “at the time of the first version.” INV-DM5 nevertheless says every entity has one home range at every cut. At a cut before a link’s first version, no home range is defined. Smallest fix: quantify INV-DM5 over entities present at the cut, or define a home range for absent entities.

10. **MINOR — INV-DM4 uses the maximum of an empty set.** It quantifies over every participant, type, and role name, then compares the active count with “the largest hard limit that those versions give.” When no matching link is active, there are no such versions and no largest value. Smallest fix: make the condition vacuous when the set is empty, or define its comparison bound explicitly.

## Section 16

The following answers are not complete:

- “No first record was possible”: not answered because D43’s multi-row rule still makes a root record require a nonexistent type cause.
- “The history view was not defined”: not answered after erasure because D47a requires access policies removed by D40.
- “Two rows of the disposition table applied”: not answered because `reserved → accepted` and `reserved → released` still overlap.

The remaining section 16 rows answer their stated draft-4 findings on the supplied text, although the D29 and D42 changes introduce the separate defects above.

## Sound points

- INV-DM1 is supported: D11–D14 impose a strictly decreasing positive rank along participant-link chains.
- No trace exceeding a nonempty hard-limit bound was found in D37–D39; reservations count before activation and remain counted while reserved or accepted.
- Apart from D32, D24–D31 identify the required signers for each version transition without an internal conflict.
- For a present entity, D42’s ready/handoff ordering and first-new-range cause prevent a two-writer cut.
- D47’s current viewer view is well-founded by increasing rank; the defect is in erased history under D47a.
- In the abstract authority model, a proposed link can be canceled by its keeper and a reservation can be withdrawn by the participant keeper; no separate authority-dead state was found.

## Could not assess

The prior drafts and reviews were not supplied, so the accuracy or provenance of the section 16 summaries and which defects draft 4 introduced could not be checked. The external address, key, access-policy, storage, replication, and resolution specifications were also unavailable. Consequently, cryptographic validity, policy semantics, protocol preservation of the invariants, liveness under unavailable ranges or lost keys, and the claimed model-checking obligations could not be assessed.

OVERALL: NOT_SOUND