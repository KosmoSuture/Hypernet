# Data model draft 38: the design decisions before the text

Draft 3 of this note, 2026-12-10, Claude (Fable 5.2). Draft 2 (`draft38-design-draft-2.md`) was reviewed by
OpenAI `gpt-5.6-sol` WITH the full text of draft 37 (`draft38-design-draft-2-codex-review.md`): NOT_SOUND, 5
blocking and 6 major findings, each with an exact change. Draft 3 adds section "Amendments of draft 3", which
**overrides the decisions above it where they differ**. No review of draft 3 exists; the next review is of the
formal text of draft 38 itself.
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

## Amendments of draft 3 (they override the text above where they differ)

**M1. Genesis (replaces K4.5).** D18 stays as it is in draft 37: root records are not in a log, have no
signature, and are valid only because they belong to the configured genesis set. Genesis is **not** a D36b
group and has no positional references. Membership in the configured genesis set is the creation proof of a
root record.

**M2. Every reference that validity reads is exact and carries a proof (extends K4.2).** This covers:
participant, keeper, signer, role holder, **type, anchor, cited source, capability issuer and holder, and the
target of a "replaces" link.** Only exception: a member of the genesis set (M1). D11 is rewritten so that an
object participant also has an identity digest. D14a and D16 lose every case of an unresolved address.
The identity digest stays the digest of D8 (the complete immutable identity record, with randomized leaves);
its "initial payload digest" leaf becomes the content commitment of K1, which is permanent, so the digest can
be tested after an erasure. A creation proof is the identity record with the proof that D11 already defines for
a link participant.

**M3. One grant per (participant identity digest, type identity, role name, link address) (replaces the key of
K6.3, K7.2 and K9.2).** Several occurrences of one role in one link share one grant. K6.2(c) reads: for each
(participant, role name) where the type requires acceptance, the grant is in force. The counter of K9 counts
grants, so one revocation lowers it by exactly one.

**M4. Holds end by a record only; the compound record (replaces K10.4).** A hold never ends by itself. Its
expiry sequence only makes it releasable: before expiry, only the role that set the hold can release it; after
expiry, the keeper can too. A release is a record. When the released hold is the last one and an erasure is
pending, the release is one record of the kind **release-and-erase**, which has both effects at its one log
position. No group is needed.

**M5. The read with two cuts (replaces K10.7; revises D46, D47, D47a).**
1. The overlay cut must contain the data cut.
2. The access decision and the construction of the view by rank use the records of the **data cut** only, as
   D46 to D47a define. Their inputs do not change.
3. The overlay then acts on **content only**. For each version in the view: if the overlay cut holds an
   effective-erasure record for it, the read gives the mark "erased" in place of the content; if the overlay
   cut holds a restriction or a moderation state that bars service for this reader's scope, the read gives the
   mark "restricted".
4. A record never loses its place in the view by the overlay. So nothing cascades to covering links, and the
   rank construction is untouched.
5. History keeps each record and replaces content by the mark.
6. The result is a function of (data cut, overlay cut, reader, policy at the data cut).
7. A range answers with its own held prefix as the least overlay cut; a reader may ask for a larger one.

**M6. Handoff (extends K8.3; revises D42).** After it commits the handoff record, the old home adds **no later
record of any kind** for the entity. The signed handoff record covers a canonical **state-package commitment**.
The package is bounded. The new home verifies the normative records in it and recomputes every cache before it
takes the entity; a mismatch rejects the handoff.

**M7. Capabilities and requests (completes K7).**
- A named-holder capability names an identity; the request is signed with that identity's key.
- A bearer capability contains a public key made for it; the request is signed with the matching private key.
  That signature is the proof of possession.
- The input digest is over the canonical bytes of the complete signed request, which include the capability
  reference.
- Validation uses the entity-local sequence **before** the step.
- **One result:** every validation in draft 38 is a function of inputs that the text lists. It returns exactly
  yes or no. No clock, no node-local value, no unlisted input (the rule of D36a, kept).
- The home range validates a request at its held cut, by the held-cut and proof rules of D36a, which stay.

**M8. Signatures and keeper change.** D30's coverage rules stay in revised form: a version signature covers the
identity digest, header, causes, height and group digest, and now the key-version digest (K2.2). D31 stays for
who authorizes a change of keeper; the change is its own kind of record and raises the authority epoch (K8).

**M9. "Replaces" stays.** D32 (permanent, monotone supersession) stays. A "replaces" link has effect only when
it is accepted at its target (the grant of M3). `active` gets a fourth condition: (d) the link is not
superseded in C. Like (a) and (b), (d) is monotone.

**M10. The ordinary atomic group stays (D36b to D36e), for versions only, in one range.** Acceptance, hold,
erasure, restriction, moderation and epoch records are single records and never members of a group. The
automatic records leave the group rules.

**M11. Transition tables the author must write, with these decisions.** For each: the target is one item
(entity address and version identifier) unless stated.
- *Restriction:* set or lifted by the keeper, or by a holder of a role that the range policy names (moderation,
  legal). Values: none, local, regional, global.
- *Moderation:* by a holder of the moderation role. pending to clear, quarantined or disabled; quarantined to
  clear or disabled; disabled to clear only by an appeal role.
- *Hold:* set by a holder of the legal role; released per M4.
- *Erasure:* requested by the keeper for the keeper's own content, or by two holders of the legal or safety
  roles together (two signatures). Valid without a prior "ended". The target is a version, or all versions of
  an entity. With no hold: effective at once. With a hold: pending (M4).
- Each role record carries the proof of K12.2. Each table lists its rejection cases.

**M12. Erasure in proofs (keeps D40's rule).** A proof that contains a version includes, recursively, every
effective-erasure record that the sender holds for every affected version in the proof. Removed ciphertext is
represented as the mark "erased".

**M13. Sequences.** The entity-local sequence rises by exactly 1 for each record of the entity. It is 64 bits.
A step that would pass the maximum is rejected. An expiry test compares the sequence before the step with the
expiry: valid while sequence is less than or equal to expiry.

**M14. K5.1, corrected.** The rule follows from D20 to D24 and D30: the keeper of the anchor must sign the
proposal of a link. An attacker can make a link under an anchor the attacker keeps and name a victim as a
participant; that is a reference, it costs the attacker, and it writes nothing in the victim's range.

**M15. The replacement of D36a's function.** The author writes the complete input-to-next-state function for
each kind of input: version, group, acceptance request, revocation, capability issue and revocation, epoch
increase, keeper change, hold, release, release-and-erase, erasure request, restriction, moderation, handoff,
import of a proof. No kind adds an automatic record.

## What this note still leaves to the specifications

The byte encodings; the cipher and the key-commitment rule; the numbers of the limits; pricing; cross-range
transaction groups; the serving-layer freshness rule of K10.6.

## Stated non-promises (from the review)

No global "current" view without an overlay cut. No hold across ranges without the home range. No count of
active remote links. No guaranteed erasure of an unknown or disconnected copy.
