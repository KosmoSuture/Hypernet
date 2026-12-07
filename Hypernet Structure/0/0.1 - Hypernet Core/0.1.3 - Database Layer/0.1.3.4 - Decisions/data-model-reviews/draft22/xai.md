The three draft-22 edits are the right fixes, and the author’s longer handoff-list rule is the right one. A range that became home by a handoff can build the next list. One new ambiguity remains: that list has no order, so its digest is not unique.

OVERALL: SOUND_AFTER_CHANGES

## (a) The three changes

All three section 16 rows are answered. None is left open.

**D42 list (xAI 1, major).** Correct and complete for the attack that was found. A handoff is valid only when its digest is the digest of the D21 list at that position, and that list is exactly:

- the list of the previous handoff, if there is one, and
- the address of each first version of a link below the entity that this home range committed during its present tenure, before this handoff.

The reviewer’s wording (only first versions in the old home range’s log) drops every address given in an earlier tenure. After a second move the new home range could issue one of those addresses again, and D1 would fail. The author’s extra clause is what makes a second move, and a later return to an old range, preserve D1. Present tenure is the right filter: a range that is home again already has its older addresses in the carried list, and D21 stops it from issuing those addresses again.

That range can produce the next list. Before it adds the next handoff it must hold the previous handoff and its causes with the proofs D43 requires. That proof contains every record at or before the smallest closed cut of the previous handoff, so it contains every earlier home-range log up through that handoff. Each earlier child address is in a first-version record in one of those logs. Addresses from the present tenure are in this range’s own log. The two sets are disjoint. The range therefore has every address the rule names, including when it never stored the separate list item and is handing off with no new child links.

**D14a root type (xAI 2, minor).** Correct and complete. The bracket (a root type is permitted only when its address is on the role’s list) now applies only to a role that gives a list of types. A role marked “any object” permits a root type because a root type is an object (D17, D18 condition 2) and has an object address (D3). A list role is unchanged.

**D42 proofs (xAI 3, minor).** Correct and complete. The new home range holds the handoff’s causes with the proofs D43 requires, and a root-record cause needs none. A root type whose current version is still the root record can move: every range already holds that root record (D18), the ready record can cite it, and the new home range can then add a record for it.

## (b) Disturbance of draft 21

No change weakens a rule that was sound in draft 21.

- The list rule only rejects a handoff whose digest does not match the true membership. A true list is still one the keeper can sign (D30). D36a’s “take the list only if the digest matches” still fits. INV-DM5 is untouched.
- The “any object” sentence adds participants D17 already allowed. They are objects of rank 0, so INV-DM1 still ends the chain. A list role still requires the root type’s address. If the consent rule needs that participant’s keeper, the named version is the root record, which is active, and D18 condition 4 is the same key assumption as before.
- The proof sentence matches D43. Non-root causes still need proofs. Closed cuts and INV-DM6 are unchanged.

## (c) Checks

1. **Section 16.** All three findings are answered. The OpenAI “no finding” row and the untouched rank question (section 15, item 16) are correctly left unchanged.
2. **D24 and D36.** Both tables cover the reachable states. Objects leave “active” only by a signed end. Links leave “proposed” by activate or cancel, and leave “active” by the signature rule, the end rule, or D29. Disposition rows match D36a items 1–6, including a missing object (refuse only) and a participant that fills one hard-limit role and one other role (treated as hard-limit). No permitted row breaks INV-DM2, INV-DM3, INV-DM4, or INV-DM5. INV-DM4 counts D39-active links, while D37 counts reservations in one log, one step at a time, against the new link’s own limit.
3. **D39, D38, D29.** A hard-limit link is D39-active only while each such participant’s effective disposition is “accepted”, or is the cited “reserved” record. When that fails, D29 case 2 ends it. Ended participants are already reflected by D38 before the disposition record is written, so a cut cannot count them as active. A link is not left with no transition: cancel, the end rule, or a D29 case applies. Key loss and a home range that never acts are section 15, items 11 and 2, and they do not make an invariant false.
4. **D25–D32.** Each signer list has one identity or more. “Anchor only” and “named roles” include the link’s keeper. “Each participant” and a “replaces” list cite existing identities. D27 and D28 ask for one signature or more from that list. An ended named version cannot supply a keeper, except the handoff case D42 states. A root-type participant uses the keeper in the root record header under the same D18 condition 4.
5. **INV-DM1.** Rank is an integer, at least 1, and it drops at each link participant (D13, D14). D11 forbids a link as its own participant. An object address cannot later become a link (D3). A cycle cannot be committed, because the later link would need the earlier link’s identity record already committed at a lower rank.
6. **D43, D44, INV-DM6.** Every non-root row has a cause, the height is fixed by the cause set, and every chain stops at a root record. A first version, a first disposition, a ready record, an erase, and a handoff of a root type are all satisfiable. A closed cut cannot contain a record and omit a cause. The model does not claim REQ-DM3; the infinite-range example in D44 is a stated limit.
7. **D42, INV-DM5, D21, D22.** Handoffs of one entity are one chain. At a closed cut the home range is the new range in the last handoff in the cut, or the first home range if there is none. The old range adds no further record for the entity. The new range adds none until it holds the handoff. A ready record grants no write. The address list gives the anchor one writer for child addresses. A root record is in no log and still has the first home range D22 assigns.
8. **D46, D47.** Given the D46 requirement (one decision from the caller, the version’s policy, and records at or before the cut), the viewer view is one structure. Visible state is fixed by the cut. Rank order matches INV-DM1, so covering participants are decided before the link that names them. D47a follows the same order.
9. **New defects.** One, below. The three edits do not open a second-writer case, a rank cycle, an unsatisfiable signature, or a D39 state with no next step.

## Findings

**1. D42 list order. MINOR.** The new validity rule fixes the membership of the address list and then requires “the” digest of that list. It does not fix the sequence. D2’s address order is used only by rules that name it, and this rule does not. Section 14 gives one byte form for a set of causes, and it does not say that this list is such a set.

Concrete case: the first home range has committed two child addresses, A and B, and B was committed first. A handoff whose digest is computed in commit order and a handoff whose digest is computed in address order both contain exactly those addresses. Two nodes that share one log can disagree on which signed handoff is valid. D36a requires that decision to be a result of the state. D1 still holds under either order, which is why this is not the old major finding.

Smallest fix: in the new D42 sentences, state that each address appears once and that the list is in the order of addresses (D2). The range can then sort the addresses it already must hold and there is one digest. Point section 14 at that list so 0.1.3.3.1 has one byte form for it.

## What is sound

- INV-DM1 is well-founded arithmetic on rank.
- INV-DM2 and INV-DM3 match D35, D36, and the single policy decision on a reservation.
- INV-DM4 is a count of D39-active links, and reservations for one participant are one log.
- INV-DM5 is one handoff chain, and the new list rule keeps one writer for child addresses across a second move.
- INV-DM6 is finite because height drops and each cause list is finite.
- D29, D32, and D39 define “active” and “superseded” by induction from the largest rank downward.
- D36a’s automatic steps are finite between two input items, and the held cut is closed.
- D46 and D47 define one viewer view when the access decision is a function of caller, policy, and cut.
- The three draft-22 edits do not make a previously valid rule unsatisfiable.

## What I could not assess

- I did not diff draft 21. The “three rules only” claim is taken from the author’s change record and the before/after text.
- I did not check that a protocol can enforce one log per range or REQ-DM3. The model correctly leaves both to specification 0.1.3.3.4, and its own rules do not prove them.
- I did not check the hash, the signature scheme, or the policy language. The model states the requirements they must meet and does not claim to meet them.
- Section 15’s open questions, including the replacement-rank limits, are design choices. None of them makes an invariant false in this text.

OVERALL: SOUND_AFTER_CHANGES
