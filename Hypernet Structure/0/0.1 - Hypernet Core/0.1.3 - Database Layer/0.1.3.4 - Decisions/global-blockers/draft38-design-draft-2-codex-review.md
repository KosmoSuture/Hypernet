1. Draft-1 findings

K4: Not fully resolved.

A adds exact identity references and creation proofs. That resolves the empty-address and later-creation problem in principle.

Two gaps remain. K4.2 does not cover every entity reference. It omits type references and anchors. K4.5 also does not define a genesis construct that is valid under draft 37.

K6: Resolved at the design level.

A no longer claims that activity is monotone. It defines activity at an explicit cut. It correctly states that acceptance can change in either direction.

K7: Not fully resolved.

A adds a domain-separated request digest, nonce, expiry, epochs, and consumed-input state. This answers the basic replay finding.

It does not define proof of possession for a bearer capability. It also does not restore draft 37’s total, one-result validation requirement.

K9: Not resolved.

A correctly replaces a cross-range count of active links with a local count of grants.

However, K7 grants are keyed by role occurrence. K9 counts by role without the ordinal. If one participant fills two occurrences of the same role in one link, two grants map to one counted key. Revoking one grant cannot always decrement the counter. K9.3 is therefore false as written.

K10: Not fully resolved.

A selects the home range as the only hold authority. It defines home-log ordering. It states the disconnected-copy limitation. Those points are resolved.

The last-hold transition is not representable as written. It appends both a release or expiry record and an effective-erasure record “in the same step.” Draft 37 permits one record, or a group containing versions only.

The two-cut read is also not reconciled with D46, D47, and D47a.

The six draft-1 contradictions are addressed as follows.

1. Permanent public keys versus erased content: resolved by K1 and K2. Keys are open, not content.
2. Permanent content commitments versus content erasure: resolved by K1.4.
3. Mutable audience versus immutable recipient commitment: resolved by K3 and K11.
4. “Monotone” activity versus revocable acceptance: resolved by K6.4.
5. Participant signatures versus the rule that a far participant cannot freeze a link: resolved by K7.7.
6. Cut-only views versus later restriction and erasure: not resolved. K10.7 introduces a second cut, but does not revise the view and access-decision rules that use one cut.

2. Comparison with draft 37

D8, D11, D14, D18

K4.1 misdescribes D8 slightly. In D8, the identity digest commits the complete immutable identity record. It does not merely name an address. It includes the type reference, first keeper, initial payload digest, and applicable link or type fields. It also uses randomized leaves.

K4 must say which of those fields draft 38 retains. It must say how a creation proof opens or verifies the randomized digest after erasure.

K4.2 changes D11. D11 requires an identity digest and rank only for a participant that is a link. An object participant is identified by address alone. Draft 38 may change this, but D11 must be rewritten.

K4.2 also changes D14a. D14a deliberately permits some unresolved object addresses. K4 prohibits them. D14a and D16 must therefore be removed or rewritten.

K4.2 omits type references and anchors. Both affect validity. Exact proof-carrying references must cover them too.

K4.5 conflicts directly with D18. D18 says root records are not in a log, have no signatures, and are valid solely because they belong to the configured genesis set.

K4.5 also does not fit D36b. A D36b group contains ordinary versions. Each member must have a home range and satisfy a D24 row. A root record satisfies neither condition.

D20-D23 and K5.1

The conclusion of K5.1 is substantially true for a committed link.

D20 lets the maker choose only the random suffix below the selected anchor. D21 requires the anchor’s home range to commit the link. D23 makes the anchor’s keeper the link’s first keeper.

However, D20-D23 alone do not establish authority. The decisive rule is D24: the keeper of the anchor must sign the proposal. D30 defines whether that signature is valid.

K5.1 must cite D24 and D30.

An attacker can still use an attacker-controlled anchor and name the victim as a participant. Draft 37 calls this out in section 15, item 3. K5.4 and K7 prevent unsolicited victim-side records, but K5.1 must not imply that the attacker cannot name the victim.

D30-D32

K2.2 is compatible with the purpose of D30. It makes the key version even more explicit.

A does not preserve D30’s signed-message rules. It does not say that a version signature covers the identity digest, header, causes, height, and group digest. It gives complete signed fields only for requests and genesis.

D31 is not replaced. K8 says that a keeper change raises the authority epoch. It does not say who authorizes the keeper change or whether both old and new keepers sign it.

D32 is unaddressed. A does not say whether replacement links and permanent supersession remain.

If D32 remains, K6 is incomplete because its activity definition has no “not superseded” condition. If D32 is removed, D13, D14a, D29, D32, D39, and related type fields must be removed or rewritten.

D33-D36a

K7 intentionally replaces dispositions. That is coherent as a direction.

The replay design is incomplete. “Input digest” needs an exact canonical input. It must include the complete signed request and capability reference. Validation must use the pre-transition entity-local sequence.

A does not define how a bearer proves possession of a capability. A bearer has no named signing identity under K7.5.

A also loses D36a’s exact one-result rule. Draft 37 requires every access decision and signature test to return exactly yes or no for every complete input. K12.3 says that steps are total, but does not enumerate the inputs or prohibit hidden inputs.

The held cut is missing from the transition model. K6 uses cuts for derived activity, but A does not say what closed cut a range holds when it validates imported proofs or an acceptance request.

A removes the automatic loop of D36a without defining the complete replacement input-to-state function.

D36b-D36e

Genesis cannot use the D36b atomic group unchanged.

D36b permits only ordinary versions. It excludes erase, handoff, ready, and disposition records. It validates members sequentially. A member can cite an earlier member, but never a later member.

K4.5 instead appears to permit positional references among all genesis members after all digests are computed. That is different semantics.

Draft 38 must either define a separate genesis bundle or explicitly extend the group rules. A separate genesis bundle is safer.

A also does not say whether the ordinary one-range atomic group remains available. “Cross-range transaction groups” does not answer that question.

K7 acceptance records, K10 hold records, and effective-erasure records are not versions. They cannot be members of the existing D36b group.

K7’s sequence expiry replaces D36e’s absence of time. The sequence increment rule, maximum, overflow result, and pre-state expiry test remain to be specified.

D37

K9 deliberately replaces D37. The local-grant approach avoids the cross-range active-link count.

The role-occurrence mismatch makes the counter invariant invalid. The counted unit must be defined consistently.

D38-D40

K6 replaces D38 and D39. That is a deliberate model change.

K10 changes D40 more substantially than A acknowledges. D40 permits erasure only after the entity ends and erases all removable payloads of the entity. K10 permits erasure of one version while the entity remains live.

The target of an erasure record must therefore be specified as an item or version identifier. Its authorization rule is also missing.

K10.6 is weaker than D40’s proof rule. D40 recursively includes every erase record held by the sender for every erased version appearing in the proof. K10 merely says that the effective-erasure record “travels in proofs.”

K10 must retain the recursive closure rule and the rule that removed ciphertext is represented as absent or erased.

Restriction and moderation are new normative state. A gives their values, but not their authorized writers, transitions, or exact effect on service and views.

D42

K8.3 does not fully seal the old writer.

D42 says that after handoff the old home range adds no record for the entity. K8.3 says only that it accepts no later request. That leaves automatic or internally generated records open.

The required rule is: after committing the handoff, the old home range adds no later record of any kind for the entity.

The D42 handoff cannot carry the K8.3 package without a format change. D42 has a fixed signed record and a digest of the child-link list. It has no authenticated state-package field.

K8 must define a canonical package or package commitment. The handoff signature must cover it. The new home must verify the normative records and recompute every cache. The package and its proof must have a bound.

D47-D47a

K10.7 is not yet compatible with views by rank.

D46, D47, and D47a use one closed cut. Their access decisions may use only records at or before that cut. K10.7 lets a later overlay cut affect a read of an earlier data cut.

Draft 38 must define:

1. The required relation between the cuts. Normally the overlay cut must contain the data cut.
2. Which access policy is used.
3. Which overlay records apply to each item or version.
4. Whether restriction or moderation removes a participant’s place in the view.
5. How that removal cascades to covering links during rank-order construction.
6. Whether history keeps a record but replaces its content with an erased marker.
7. The exact inputs of the access decision.

Without these rules, the two-cut result is not a function.

3. New findings

BLOCKING — K4 — Genesis has no valid formal construction.

Exact change: Replace K4.5 with a separate bounded “genesis bundle.” State that it is not a D36b group. Define its canonical digest, authorization, member identifiers, allowed references, validation order, signature rules, and installation rule. Alternatively, rewrite D18 and D36b completely.

BLOCKING — K7/K9 — Grant identity and counted identity disagree.

Exact change: Choose one unit. Prefer `(participant identity digest, type identity, role name, link address)`. Permit multiple role occurrences to share that grant. If grants remain per occurrence, count a slot while at least one grant for that role and link is in force, and decrement only when the last such grant ends.

BLOCKING — K10 — The last-hold transition is not atomic under the retained group model.

Exact change: Define one compound `release-and-erase` record, or extend atomic groups to contain hold and erasure records. State its validation and visible effect at the single log position.

BLOCKING — K10 — The two-cut view has no formal result.

Exact change: Add a replacement for D46-D47a with the seven rules listed above. Require the overlay cut to contain the data cut unless a different relation is formally justified.

BLOCKING — K8 — Handoff neither fully seals the old writer nor authenticates the transferred state.

Exact change: Say that the old home adds no later record of any kind for the entity. Add a canonical state-package commitment to the signed handoff. Define package proof, bounds, new-home validation, and cache recomputation.

MAJOR — K7/K12 — Capability validation is incomplete.

Exact change: Define named-holder and bearer proof separately. Define the canonical request digest. List every validation input. Require exactly one yes/no result and no clock, node-local, or unlisted input.

MAJOR — K2/K8 — Keeper changes and ordinary signatures are underspecified.

Exact change: Retain D30’s coverage rules in revised form. Define the keeper-change record. Require authorization by both the old and new keeper, or state the selected alternative explicitly.

MAJOR — K6 — Replacement semantics are undecided.

Exact change: State either that D32 remains and add supersession to `active`, or remove replacement and enumerate every D13-D14a/D29/D32/D39 rule that goes.

MAJOR — K10 — New lifecycle dimensions lack transition rules.

Exact change: For restriction, moderation, holds, and erasure, specify the authorized signer, causes, permitted transitions, rejection cases, record target, and effect on reads.

MAJOR — K4 — Exact references do not cover all validity-bearing references.

Exact change: Extend K4.2 to type, anchor, cited source, capability issuer and holder, replacement target, and every other entity reference. State the explicit exceptions, if any.

MAJOR — K10 — Proof propagation is weaker than D40.

Exact change: Require recursive inclusion of every applicable effective-erasure record held by the sender for every affected version in a proof.

MINOR — K5 — The authority citation is incomplete.

Exact change: Replace “confirm this against D20 to D23” with “derive this from D20-D24 and D30.” Add that an attacker-controlled anchor may still name a victim participant.

4. Sufficiency

A is not sufficient for writing the formal text of draft 38.

The author still lacks:

1. A valid genesis construction.
2. A complete rewrite of D8, D11, D14, D14a, D16, and D18.
3. Complete signature coverage and keeper-change rules.
4. A decision on D32 replacement.
5. A deterministic request, capability, and acceptance transition.
6. A consistent grant-counting invariant.
7. The retained or revised ordinary atomic-group rules.
8. Atomic last-hold erasure semantics.
9. Full restriction, moderation, hold, and erasure transition tables.
10. Exact proof and held-cut rules.
11. A canonical authenticated handoff package and complete old-writer seal.
12. A formal two-cut replacement for D46-D47a.
13. Exact sequence increment, expiry, and overflow rules.
14. The complete replacement for D36a’s input-to-next-state function.

OVERALL: NOT_SOUND
