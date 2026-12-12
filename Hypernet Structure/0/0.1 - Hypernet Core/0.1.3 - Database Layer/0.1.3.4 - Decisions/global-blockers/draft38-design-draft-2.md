# Data model draft 38: the design decisions before the text

Draft 2 of this note, 2026-12-10, Claude (Fable 5.2). Draft 1 (`draft38-design-draft-1.md`) was reviewed by
OpenAI `gpt-5.6-sol` without the text of draft 37 (`draft38-design-draft-1-codex-review.md`): NOT_SOUND, with
blocking gaps in K4, K6, K7, K9 and K10 and six contradictions. Draft 2 takes each exact change of that review;
where the review offered two ways, the choice is marked "(choice)". Inputs as before: `SYNTHESIS.md`,
`RIGHTS-AND-LAW-FRAMEWORK.md` draft 6, `OPEN-ARCHITECTURE-DECISIONS.md`, `draft38-inventory.md` (I1 to I14).
No review of draft 2 exists. Draft 37 stays the last reviewed data model.

## Words used with one meaning

- **Home range** of an entity: the one range whose writer orders the records of that entity now.
- **Entity-local sequence**: a counter of the records of one entity. It continues across a handoff. Every
  expiry in this note is a value of this counter, never a range position and never a clock time.
- **Cut**: a closed cut as in draft 37. The word "current" is never used without naming a cut or a prefix.

## Decisions

**K1. Two parts of a version.**
1. The **open part** is clear and permanent. A range reads it for validity. It holds the header, addresses,
   digests, public keys, signatures, counters, enumerated kinds, the **content commitment**, the dissemination
   scope and recipient-set commitment (K3), and, for a type, a policy or an identity, the **rule fields**.
2. The open part has no unconstrained human text and no application bytes. It may hold bounded, typed octet
   strings with one canonical encoding (keys, digests, signatures, commitments).
3. Every rule field is listed in the data model with its bounds and its meaning. No extension field, no
   uninterpreted parameter.
4. The **content part** is ciphertext under a key of that item alone, and its key envelopes. A range never
   reads it. Erasure removes ciphertext, envelopes and keys. It never removes the commitment.
5. The content commitment has a fixed length and is made over the ciphertext with per-item randomness.
   Admission checks that the ciphertext it stores matches the commitment; a mismatch is a rejection.
6. No validity rule, invariant or step reads content.

**K2. Keys, persons, and the list of permanent metadata.**
1. A public key is in the open part of an identity version and is permanent.
2. Every signature names the identity address, the identity digest and the digest of the exact key version it
   was made with. Rotation and revocation of a key act on later records only. They never change the result of
   the test of an earlier signature.
3. **Permanent metadata, the full list:** addresses (and so the anchor of a link); identity digests; keeper and
   signer references; public keys and key-version digests; type references and rule fields; kinds; counters,
   epochs and sequences; commitments (content, recipient set); signatures; causes and proofs. Each of these can
   still be personal data when a person can be tied to it by other means. The model keeps all of them free of
   chosen text, and the framework must say this plainly. Everything else is content and erasable.

**K3. Scope and recipients are fixed per item (choice).**
1. Each item has an immutable **dissemination scope**, one of three closed names in the open part, in this
   order: `owner` < `named` < `public`.
2. An item of scope `named` has an immutable **recipient-set commitment** in the open part. The set itself and
   the key envelopes are content-side and erasable.
3. A different audience is a **new item** (K11). No record changes the scope or the recipient set of an item.
4. The data model records the commitment. It does not compute views per recipient; who may be served is
   decided by the key and delivery layer, which must show membership against the commitment.
5. Removing an envelope stops later service only. It cannot take back plaintext or keys already delivered.

**K4. Exact, proof-carrying references. No unresolved reference exists.**
1. An address has one lifetime. The **identity digest** (D8) names it. The identity digest is computed from
   permanent canonical fields only, so it can be tested after an erasure.
2. Every reference to a participant, keeper, signer or role holder names (address, identity digest), and the
   record that first makes the reference **carries the creation proof** of the referenced entity. The home
   range admits the record only if every such proof is valid. Otherwise the record is rejected.
3. So a link to an empty address, or with a wrong digest, is never admitted. Nothing can be attached to an
   address that has no entity. A later creation at that address changes nothing, because no stored record
   waits for it.
4. Cost, stated: a reference to an entity of another range brings that entity's smallest closed cut into the
   maker's range (I10), paid by the maker.
5. **Genesis.** One genesis context, one genesis group, one writer, one range. Each member has a unique
   position, kind and address. All member digests are computed before validation. A positional reference
   resolves only to a member that passes the same atomic validation. Each signature covers the database
   identifier, the group digest and the position. The group is authorized by the external trust anchor that the
   formats specification already uses (the configured genesis digest). The group is bounded.

**K5. A link lives with its maker; validity is local.**
1. D20, D21 and D23 stay. A link lives in the range of its anchor. The maker must hold authority over the
   anchor at the making; so an attacker cannot choose an anchor that another person keeps or pays for. (The
   author must confirm this against D20 to D23 and state it as a rule.)
2. The participants and role occurrences of a link are immutable from its first version.
3. The validity of a version of a link depends only on the link's home prefix and the proofs the record
   carries. It never depends on the later state of a far end.
4. A far range is never required to take or store a link version it did not ask for. It takes one only inside
   an acceptance request (K7).
5. Each maker has a cumulative budget of records and bytes per entity, charged in the maker's home range. The
   data model defines the counter, its inputs, the failure result and its transfer at handoff; the numbers are
   parameters.

**K6. Cut-relative derived activity.** (Not "monotone": the review is right.)
1. `active(link, C)` is defined only for a cut C that contains: the link's home prefix; the exact type version
   the link names; the creation of every participant; the authority prefix of every participant whose
   acceptance the type requires; every handoff segment needed to find those prefixes.
2. `active(link, C)` = (a) the last version of the link in C is not "ended"; AND (b) no participant is ended in
   C; AND (c) for each role occurrence where the type requires acceptance, an acceptance is **in force** in C.
3. An acceptance is in force in C when C contains an acceptance record for the tuple (participant identity
   digest, role occurrence, link address, **digest of the last link version in C**), that record is not revoked
   in C, and its acceptance epoch equals the participant's latest acceptance epoch in C.
4. Proved properties: (a) and (b), once false in a cut, are false in every larger cut. (c) can change both
   ways; each change is caused by an explicit record. Two different cuts may give different answers; one cut
   gives one answer in every range.
5. D29, the automatic rows of D36a and D43, and steps 1 to 3 of D36a go. D38 and D39 are the pattern.

**K7. Acceptance, capabilities, requests.**
1. One mechanism replaces the consent rules of D25/D27 and the disposition records of D33 to D36: the
   **acceptance record**, written only by the participant's home range, in its log order.
2. An acceptance record is keyed by (participant, role occurrence, link address) and binds the exact
   link-version digest. A new version of the link is not accepted until a new acceptance record names it. The
   new record replaces the old grant for the same key.
3. A **request** asks for an acceptance. It is signed by the participant's keeper, or by the holder of a
   capability. The signature covers: participant identity digest, role occurrence, link address, exact
   link-version digest, type identity, capability identifier (if any), both epochs, a nonce, and an expiry as
   an entity-local sequence. Every request has a domain-separated input digest.
4. The home range writes the acceptance only after it validates the exact link-version proof, the signature,
   the epochs, the expiry (valid while the entity-local sequence is less than or equal to the expiry), and
   that the input digest is not consumed. It records the input digest as consumed. Consumed digests may be
   dropped after their expiry sequence has passed, because the expiry test then rejects them.
5. A **capability** is issued by the keeper. It binds: the participant, the type identity, the role, the
   permitted source (a named identity, or "bearer", stated), the maximum number of uses, the authority epoch,
   the acceptance epoch, and an expiry sequence. The range rejects it when either epoch differs from the
   entity's state, when uses are spent, when it is revoked, or after expiry.
6. A **revocation record** ends one grant. An acceptance-epoch increase ends all grants.
7. The signers of a link are its maker's side only. A far keeper that cannot sign cannot freeze a link.

**K8. Epochs and the entity state package.**
1. Each entity has an authority epoch and an acceptance epoch in the state of its home range, not in a header.
   Both start at 0. An increase is by exactly 1. Overflow is a rejection. Order against other records is the
   writer's log order.
2. A change of keeper raises the authority epoch. It ends old capabilities and requests not yet logged. It
   does not end logged acceptances, unless the same step also raises the acceptance epoch.
3. **Handoff (D42) transfers one authenticated state package:** both epochs; the map of grants in force;
   cardinality counters; consumed input digests; capability use counters and revocations; the hold set; pending
   erasures; the erasure state; the budget counters; the entity-local sequence. The old home accepts no later
   request for the entity; requests follow the authenticated handoff chain.
4. The grant map, the hold set and the records are normative. Counters are caches that must equal a
   recomputation from them; the model states each as an invariant.

**K9. Cardinality limits count local grants.**
1. A type may limit, per role, the number of **grants in force** at a participant. The limit and its namespace
   are in immutable rule fields of the type identity, so a new version of the type cannot bypass it.
2. The counted key is (participant, type identity, role, link address). A new acceptance for the same key
   replaces the grant and does not count again.
3. The counter rises at an acceptance for a new key, falls by one at a revocation record, and is set to zero
   in the same step that raises the acceptance epoch.
4. It never counts "active links". The ending of a far link does not lower it; the participant revokes the
   grant to free the place. A limit on active remote links is not offered: it would need cross-range
   transactions.
5. References without acceptance never count. No lifecycle act tests any count. D37, INV-DM4 and "reserved" go.

**K10. Holds, erasure, restriction, and reads.**
1. Dimensions with their own records: restriction (none, or a scope of local, regional or global; it narrows
   service and never widens the dissemination scope of K3); moderation (pending, clear, quarantined, disabled);
   the hold set; erasure (present, erasure pending, erased).
2. **Only the item's home range accepts, releases or expires a hold (choice).** A range that holds a copy
   routes a hold request to the home. A copy never makes a hold of its own that has effect.
3. **Order is the home log.** A hold wins over an erasure only if the home range accepted it before the
   effective-erasure record. Signing time and clock time do not count. A hold that arrives after the
   effective-erasure record is rejected; it cannot bring bytes back.
4. An erasure request while the hold set is not empty is recorded as "erasure pending". The step that releases
   or expires the last hold **appends the effective-erasure record in the same step.** Hold expiry is an
   entity-local sequence.
5. To end an entity and to erase content are independent acts. Content of one version can be erased while the
   entity lives.
6. The effective-erasure record travels in proofs (the rule of D40). **Guarantee, stated as it is:** a range
   that holds a copy erases its copy and keys when it receives the record. An unknown or disconnected copy is
   not reached. A serving rule that a copy may not serve content without a recent proof from the home is left
   to the serving layer and named as an option.
7. **A read has two inputs: a data cut and an overlay cut.** The overlay cut must contain the restriction,
   hold and erasure state that the read applies. The result is a function of the two cuts. The author must show
   that this fits the construction of views by rank (D47, D47a).

**K11. New items for new audiences.** To share, quote, forward or publish makes a new item with its own scope,
recipient-set commitment and key, and a citation of the source with its proof. The citation is an assertion:
the range checks its form and the source proof. It cannot check that encrypted content is a true copy, and it
does not enforce rules on copying.

**K12. The boundary of the step function.**
1. The step function checks form, proofs, authority, the local transition rules of K4 to K10, and resource
   limits. Derived activity is not part of it; it is evaluated at an explicit cut.
2. A record of an outside decision (moderation, legal review, a release under an order) carries a proof that
   its signer held the named role at the record's log position and authority epoch. The range checks only that.
3. The data model defines, for each limit: the inputs, the counter, the failure result and the handoff
   treatment. Records, groups, proofs and cumulative versions each have a bound, so that each step is total.
4. **Draft 38 is a new-genesis format.** No data exists under draft 37 (no program was written). A record
   carries a format version. No record of an older format is ever read under draft 38 rules.

## What this note still leaves to the specifications

The byte encodings; the cipher and the key-commitment rule; the numbers of the limits; pricing; cross-range
transaction groups; the serving-layer freshness rule of K10.6.

## Stated non-promises (from the review)

No global "current" view without an overlay cut. No hold across ranges without the home range. No count of
active remote links. No guaranteed erasure of an unknown or disconnected copy.
