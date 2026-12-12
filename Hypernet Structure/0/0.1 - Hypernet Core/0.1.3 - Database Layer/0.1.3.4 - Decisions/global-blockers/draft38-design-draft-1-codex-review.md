Conclusion

The redesign has a plausible core. K1, K5 and the basic epoch idea are useful. The note is not yet sufficient to write a sound formal model. K4, K6, K7, K9 and K10 contain blocking gaps.

K1. Open and content parts

PARTLY COHERENT. It resolves I2. It partly resolves I1 and I3.

MAJOR K1 — The location of the content commitment is contradictory. K1 puts it in the content part. Erasure removes that part. C5 says the log keeps commitments.

Exact change: Put a canonical, fixed-length content commitment in the open part. Erasure removes ciphertext, envelopes and keys only. Define whether admission verifies that the ciphertext matches the commitment.

MAJOR K1 — “No field ... is a byte string” excludes keys, digests, signatures and commitments.

Exact change: Say that the open part has no unconstrained human text or application bytes. Permit bounded, typed octet strings with canonical encodings.

MAJOR K1 — A closed grammar does not stop rule fields from becoming an arbitrary personal-data channel.

Exact change: Enumerate every rule field, its bounds and its semantics. Do not permit extension blobs or uninterpreted parameters.

K2. Keys and persons

MOSTLY COHERENT. It resolves the central conflict in I1. It does so by weakening C5.

MAJOR K2 — The “one named exception” claim is false. K3 also permanently retains keeper addresses, signer addresses, identity digests and anchors. Those can remain person-linked.

Exact change: Replace the one-exception claim with an exhaustive permanent-metadata exception list. State that pseudonymous identifiers may still be personal data.

MAJOR K2 — Historical signature validity is clear only if a signature identifies one exact key-bearing identity version.

Exact change: Require every signature to name the identity address, stable identity digest and exact key version or key digest. Define key rotation and revocation as prospective only. They must not change historical verification.

K3. Header identifiers and recipients

PARTLY COHERENT. It addresses I3, but it conflicts with K10.

BLOCKING K3,K10 — K3 puts the recipient commitment in a version header. K10 permits visibility and named recipients to change through separate records. The note does not say which commitment controls.

Exact change: Put the audience commitment and envelope-set digest in each visibility grant record. Do not put a mutable audience in the immutable version header. Alternatively, require a new item version for every audience change.

MAJOR K3,K10 — A range cannot compute a named-recipient view from an opaque commitment alone.

Exact change: Either define canonical membership proofs against the commitment, or state that the data model records audience commitments but cannot compute recipient-specific views. Key custody outside the model does not resolve view semantics.

MAJOR K3,K10 — Removing an envelope does not revoke a key already obtained by a recipient.

Exact change: State that visibility changes affect future authorized service only. They cannot make previously disclosed plaintext or keys inaccessible.

K4. Lifetime, exact references and genesis

NOT YET COHERENT. It only partially resolves I9 and I10.

BLOCKING K4,K6 — An unresolved participant can make K6 vacuously true. K4 says it binds nothing. K6 only tests whether named ends are ended.

Exact change: Every required participant, keeper, signer and role reference must resolve at admission. A link with any unresolved required end is invalid, or at minimum is always inactive. Its first version must carry the referenced entity’s creation proof.

BLOCKING K4 — “Never becomes bound later” cannot be derived merely from the tuple at a later cut. The entity may exist by then.

Exact change: A bound reference must contain or cite the creation proof accepted with the referring record. A reference without that proof is permanently marked unresolved. Later entity creation must not alter that mark.

BLOCKING K4 — The genesis exception lacks bootstrap authorization and collision rules.

Exact change: Define one genesis context and one genesis group. Give every member a unique position, kind and address. Compute all member digests before validation. Resolve positional references only to members that pass the same atomic validation. Bind signatures to the database identifier, group digest and position. Define the external trust anchor that authorizes the one genesis group.

MAJOR K4 — It is unclear whether the D8 identity digest covers erasable content.

Exact change: Define the stable identity digest solely from permanent canonical fields, or retain a permanent commitment sufficient to verify the digest after erasure.

MAJOR K4 — Atomic genesis may rely on the undecided cross-range transaction mechanism.

Exact change: Require the genesis group to be processed by one writer in one range. Otherwise decide the cross-range atomic protocol before using this rule.

K5. Link-local validity

COHERENT IN PRINCIPLE. It resolves I5 and I6. Separating validity from derived activity is the right move.

MAJOR K5,K7 — The effect of a new link version on an old acceptance is missing.

Exact change: State that acceptance is keyed by link address, exact link-version digest and role occurrence. A new current version is inactive until accepted where required. A new acceptance for the same link may supersede the old local grant without consuming another cardinality slot.

MAJOR K5,K12 — Per-item limits do not stop an unbounded sequence of individually valid versions.

Exact change: Add a deterministic per-principal or per-link cumulative budget. Charge the maker’s authority account. A far-end range must not be required to store unsolicited link versions or proofs.

The dead-link attack is otherwise avoidable. The dead link may keep growing only in the maker’s home range. It becomes a victim-cost attack if D20-D23 allow an attacker to choose an anchor controlled or funded by the victim, or if far ranges must ingest updates. The text of D20-D23 is needed to decide that point.

K6. Derived activity

NOT COHERENT AS “MONOTONE.” I4 is not resolved as claimed.

BLOCKING K6 — Activity is not monotone. Its history can be true, false after an acceptance-epoch increase, and true after a new acceptance.

Exact change: Rename it “cut-relative derived activity.” Prove only that endpoint ending and the link’s own ending are monotone. Remove the requirement to prove activity itself monotone.

BLOCKING K6 — “A closed cut that holds both ends” is insufficient. A link may have several role occurrences. Acceptances may be in several participant ranges. Handoffs add old and new home ranges.

Exact change: Define the required cut as containing the link-home prefix, the exact type version, every required participant creation, every relevant participant authority prefix, and every handoff segment needed to determine those prefixes.

BLOCKING K6 — “An acceptance is in force” is not defined precisely enough.

Exact change: Define it by the tuple:

participant identity digest;
role occurrence;
link address;
exact current link-version digest;
acceptance epoch;
acceptance record identifier.

It must be unrevoked. Its epoch must equal the latest acceptance epoch in that participant’s projection of the cut.

MAJOR K6 — The endpoint set used by activity is unclear.

Exact change: Make participants and role occurrences immutable at link creation. If they may change, say that K6 uses the current link version and requires fresh acceptance for the complete new set.

At one fully specified closed cut, activity can be deterministic. It is not a global “current” fact. Different closed cuts may legitimately return different answers.

K7. Acceptance and capabilities

THE ARCHITECTURE IS COHERENT. The protocol is incomplete. I7 and I8 are therefore only partly resolved.

BLOCKING K7,K8 — A capability is not bound to the acceptance epoch. Raising that epoch can invalidate acceptances while leaving an old capability able to recreate them.

Exact change: Bind every capability to both the authority epoch and the acceptance epoch. Reject it when either differs from current state.

BLOCKING K7 — “One signed input gives one record” does not by itself prevent replay across handoff.

Exact change: Give every request a domain-separated input digest and nonce. Record consumed input digests. Transfer that set, capability-use counters and capability revocations during handoff.

BLOCKING K7 — Capability use and expiry are underspecified.

Exact change: A capability must identify its subject or explicitly be a bearer token. It must bind the participant, type identity, role, permitted source, maximum uses, both epochs and an entity-local expiry sequence. Define the boundary comparison for expiry.

MAJOR K7 — The signed material is not enumerated.

Exact change: The request signature must cover the participant identity, role occurrence, link address, exact link-version digest, type identity, capability identifier, epochs, nonce and expiry information.

MAJOR K7 — “When the link arrives” is ambiguous.

Exact change: The participant’s current home range writes the acceptance only after validating the exact link-version proof. A capability holder signs a request. The range log then records the verified request and its input digest.

Races are implementable once all requests are serialized in the participant’s range. One request wins the next log position. Later conflicting requests are rejected or treated as idempotent.

K8. Epochs

COHERENT AT THE CORE. It resolves the main problem in I11. Its transferred state is incomplete.

BLOCKING K8,K9 — Carrying only two epoch counters is insufficient.

Exact change: Handoff must transfer, in one authenticated state package:

both epochs;
the live acceptance-grant map;
cardinality counters;
consumed input digests;
capability-use counters;
capability revocations;
holds;
pending erasures;
the erasure state;
the entity-local sequence number.

MAJOR K8 — Increment and overflow rules are absent.

Exact change: Initialize both epochs explicitly. Require an increment of exactly one. Reject overflow. Order an epoch increase and an acceptance by their single-writer log positions.

MAJOR K8 — The effect of authority change on existing acceptance is unclear.

Exact change: State that an authority-epoch change invalidates old capabilities and unlogged requests. It does not invalidate already logged acceptances unless the same transition also raises the acceptance epoch.

K9. Cardinality

NOT SOUND AS WRITTEN. The idea from I13 is usable, but the counted object is undefined.

BLOCKING K9 — A counter cannot mean “currently active accepted links.” Remote link ending and remote version changes are not locally ordered.

Exact change: Count distinct, in-force local acceptance grants. Do not count active links. Remote lifecycle changes must not decrement the counter.

BLOCKING K9 — The counter does not survive handoff or epoch change under the present text.

Exact change: Transfer it in D42. Reset it atomically when the acceptance epoch rises, because all old grants become out of force. Recompute or verify it against the transferred grant map.

MAJOR K9 — There is no individual release operation.

Exact change: Add a local acceptance-revocation record. It decrements once for the corresponding counted grant. Epoch increase remains the bulk-revocation operation.

MAJOR K9 — Reaccepting another version of the same link may consume the limit repeatedly.

Exact change: Define the counted key as participant, type identity, role and link address. Accepting a newer version of the same link replaces the grant without incrementing the count.

MAJOR K9 — Type revisions may bypass the limit.

Exact change: Put the cardinality namespace and limit in immutable type-identity rule fields. Count across type versions, or define an explicit migration rule.

If the intended rule really is “at most N active remote links,” it is not implementable by this single-writer counter without cross-range transactions.

K10. Holds, erasure and visibility

NOT SOUND ACROSS RANGES. I12 is not resolved.

BLOCKING K10 — “Hold wins over erase” has no global meaning when copies can create independent holds.

Exact change: Choose one authority point. Only the item’s current home range may accept, release or expire an authoritative hold. A copy range must route a hold request to that home. It must not create an independent effective hold.

BLOCKING K10 — A signed hold issued before erasure but delivered afterward cannot restore erased bytes.

Exact change: Define “hold wins” only by authoritative home-log order. A hold wins only if accepted before the effective erasure record. Do not claim priority based on signing time or real time.

BLOCKING K10 — Pending erasure has no propagation event when the final hold disappears.

Exact change: The transition that releases or expires the last hold must atomically append an effective-erasure record. Copies propagate and act on that record.

BLOCKING K10 — Handoff must close the old writer before the new home tests holds.

Exact change: D42 must atomically transfer the hold set and pending-erasure state. The old home must reject all later hold and erase requests. Requests must follow the authenticated handoff chain.

MAJOR K10 — Log-position expiry is ambiguous after handoff.

Exact change: Use an entity-local sequence that continues across ranges. Do not use a range-local position for hold or capability expiry.

MAJOR K10 — Erasure cannot be guaranteed promptly at an unknown or disconnected copy.

Exact change: State the weaker guarantee: a copy erases when it receives an effective-erasure proof. If prompt global erasure is required, add a copy registry, acknowledgements and a rule that a copy cannot serve content without a fresh authority proof.

BLOCKING K10,K6 — “Current visibility and erasure” applied to an old cut is not a function of that old cut.

Exact change: Define reads with two explicit inputs: a historical data cut and an authority-overlay cut. Require the overlay cut to contain the visibility, hold and erasure state used by the read. Never use an unqualified word “current.”

K11. Scopes and sharing

PARTLY COHERENT. It is underdefined and conflicts with K10.

BLOCKING K10,K11 — K11 makes scope immutable. K10 appears to let visibility records change scope.

Exact change: Separate two concepts. Give each item an immutable dissemination scope. Give it a mutable visibility audience. Visibility changes must not change dissemination scope.

MAJOR K11 — The three scopes are not defined.

Exact change: Give each scope a closed name, order and exact transition rules. State which field is in the open part.

MAJOR K11,K12 — The model cannot determine whether encrypted content is a quote, copy or unauthorized forwarding.

Exact change: State that the source citation is an assertion. The range verifies only its form and exact source proof. It does not enforce semantic copying restrictions.

K12. Step-function boundary

COHERENT AS A BOUNDARY. It is not yet a complete deterministic transition definition.

MAJOR K12 — “Checks the monotone rules” is wrong because acceptance activity and visibility are not monotone.

Exact change: Say that the step function checks local transition rules. Derived activity is evaluated separately at an explicit cut.

MAJOR K12 — Role authority needs a time and proof rule.

Exact change: Every external decision record must carry a proof that the signer held the named role at the record’s authoritative log position and epoch.

MAJOR K12 — Resource limits cannot remain wholly unspecified.

Exact change: The data model may parameterize limits, but it must define the inputs, counters, failure result and handoff treatment. Bounds for records, groups, proofs and cumulative versions are needed for a total transition.

MAJOR K12 — I14 is not addressed at all.

Exact change: Add a format and protocol version. Either define a draft-37-to-draft-38 upgrade boundary and proof mapping, or declare draft 38 a new-genesis format. Old records must never be reinterpreted under draft 38 rules.

Direct contradictions

BLOCKING K1 — The commitment is both erased and retained. Move it to the open part.

BLOCKING K3,K10 — Recipients are committed in a fixed header but changed by visibility records. Put the commitment in the visibility record or require a new version.

BLOCKING K6 — Activity is called monotone but can reactivate. Remove that claim.

BLOCKING K7,K8 — Acceptance reset invalidates records but may leave capabilities usable. Bind capabilities to both epochs.

BLOCKING K9,K8 — Accepted grants stop being in force after an epoch increase, but the counter has no reset rule. Reset it atomically.

BLOCKING K10,K11 — Scope is both fixed and apparently mutable. Split immutable scope from mutable audience.

MAJOR K2,K3 — The public key is not the only permanent person-linked field. Publish an exhaustive exception list.

MAJOR K10,K47 — Historical views use present overlays but are also described as cut-derived. Define a two-cut view function.

Decisions still required before formal drafting

The note cannot defer all of these to later specifications.

BLOCKING K4 — Define mandatory versus optional references. Define proof-carrying binding.

BLOCKING K5,K7 — Define what happens to acceptance after every kind of link-version change.

BLOCKING K7 — Define the complete capability and request semantics. The byte encoding may wait. Replay and authority semantics may not.

BLOCKING K9 — Define the counted unit, supersession, revocation, epoch reset and handoff transfer.

BLOCKING K10 — Choose centralized holds or a cross-range hold transaction protocol.

BLOCKING K10 — Define the guarantee for copies that do not receive new proofs.

BLOCKING K6,K10 — Define every use of “current” as a specific range prefix or closed cut.

MAJOR K3,K10 — Define where recipient commitments and key envelopes live during visibility changes.

MAJOR K4 — Define the genesis trust anchor and whether genesis is confined to one writer.

MAJOR K8 — Define which state is normative and which counters are cached derivations.

MAJOR K11 — Define the three scopes and their relationship to visibility.

MAJOR K12 — Define draft-version migration and compatibility.

Text needed from draft 37

I would need D8, D11, D14 and D18 to verify identity-digest stability and creation-reference rules.

I would need D20-D23 to verify that an attacker cannot select a victim-funded anchor.

I would need D30-D32 to assess exact signature, key-version and supersession semantics.

I would need D33-D36a to inspect the existing replay identifier, held-cut rule and one-result rule.

I would need D36b-D36e to test whether the proposed genesis group can use the existing atomic-group construction.

I would need D37 to compare the old counter, reservation and handoff invariants.

I would need D38-D40 to define cut-relative state and erase propagation precisely.

I would need D42 to determine whether handoff already seals the old writer and transfers arbitrary state.

I would need D47-D47a to determine whether two-cut historical views are compatible with rank construction.

Deterministic implementation

Most of the design can be implemented as a deterministic single-writer step function after these changes. Epoch increments, capability consumption, acceptance, revocation, cardinality and centralized holds can all be serialized locally.

Four promises are not implementable as presently stated:

A globally current view without an explicit overlay cut.

A hold that defeats erasure across autonomous ranges without one ordering authority.

A counter of active remote links using only the participant’s local log.

Guaranteed erasure of every unknown or disconnected copy.

Genesis is implementable in one finite atomic step only if it is bounded and confined to one writer.

OVERALL: NOT_SOUND
