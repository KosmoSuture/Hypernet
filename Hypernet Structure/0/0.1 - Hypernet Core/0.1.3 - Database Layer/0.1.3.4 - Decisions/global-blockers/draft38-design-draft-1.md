# Data model draft 38: the design decisions before the text

Draft 1 of this note, 2026-12-10, Claude (Fable 5.2). Inputs: `SYNTHESIS.md` (two independent answers),
`RIGHTS-AND-LAW-FRAMEWORK.md` draft 6, `OPEN-ARCHITECTURE-DECISIONS.md`, `draft38-inventory.md` (inventory of
draft 37: 70 identifiers; its section 6.4 lists 14 dependencies, cited here as I1 to I14). This note decides
each dependency so that an author can write draft 38. Nothing here is reviewed. Draft 37 stays the last
reviewed data model until draft 38 is reviewed.

## The changes (from the synthesis)

C1 no cascades, derived link state. C2 unilateral reference and accepted link. C3 a reference binds to one
exact entity. C4 epochs. C5 payloads encrypted and erasable; the log keeps commitments. C6 state in
independent dimensions; hide, hold and erase are separate acts. C7 three scopes. C8 no fan-in rule that can
block a lifecycle act.

## Decisions

**K1. Each version has two parts (I1, I2, I3).**
- The **open part** is clear, permanent and fixed-form. A range reads it for validity. It holds: the header;
  addresses; digests; public keys; counters and epochs; enumerated kinds; and, for a type, a policy or an
  identity, the **rule fields** (the structured rules that D14a, D17, D18b, D25, D27, D28, D30, D32, D39 and
  D47 read today). No field of the open part is a byte string or text of free choice. Each open-part form is a
  closed grammar given in the formats specification.
- The **content part** is ciphertext under a key of that version alone, plus a commitment over the ciphertext
  with per-item randomness. A range never reads it. Names, labels, descriptions, documentation of a type and
  all user data are content. Erasure removes the content part and its keys and leaves the open part.
- Consequence: no validity rule, invariant or step reads content. This extends what D36c and D40 already say.
- A type's name and human description are content; a type is identified by its address.

**K2. Keys and persons (I1).** A public key is in the open part of an identity version and is permanent; the
test of a signature gives the same result for all time, as in draft 37. What ties a key to a human (name,
contact, account) is content and erasable. The model permits an identity per purpose, so that a person can use
signing identities that do not link to each other. Stated limit: a permanent key that was once publicly tied
to a person can stay tied in copies outside the system; whether a bare key is personal data is a question for
counsel. This is the one named exception to "each person-linked field is erasable".

**K3. Header identifiers (I3).** The header may name identities only by address and identity digest. Keeper and
signers stay in the open part (authority needs them). A **recipient set is not in the open part**: the open
part holds a commitment to it; the set itself is in the key envelopes, which are erasable. A link address
shows its anchor (D20); that stays and is stated as a cost.

**K4. One lifetime per address; a reference names the identity digest (I9, I10).** An address is never used
again after its entity ends (D40: "the address stays"). So "incarnation" is not a new identifier: it is the
identity digest of D8, which signatures and role occurrences already use. Rule: each reference to a
participant, in a link and in a header, names (address, identity digest). A reference with no digest, or to an
address with no entity, is **unresolved**: it binds nothing, reserves nothing, counts in nothing, and never
becomes bound later by itself. The paragraph of D33 on a sequence at an empty address goes.
Genesis: the root records form one atomic group; inside one group a member may name another member by its
position in the group, and the group digest fixes the binding. This is the only place where a reference to a
not-yet-existing entity binds, and it binds inside one atomic step.

**K5. A link lives with its maker and reads only its own range for validity (I5, I6).** D20, D21 and D23 stay:
a link lives in the range of its anchor, and the maker keeps the anchor. The validity of each version of a link
depends only on records of the link's home range (the link's own log, the anchor, the maker's authority) and on
the proofs it carries. It never depends on the present state of the far end. So a link that is derived as not
active can still get versions; they are valid; only the derived state says "not active". The D24 two-test
problem does not return.

**K6. Derived state of a link, monotone (I4).** At a closed cut C that holds both ends:
`active(link, C)` = the link's own current version is not "ended" AND no end named by the link is ended at C
AND, for an accepted link, an acceptance is in force at C (K7).
- "An end is ended" is permanent (no version after "ended"; one lifetime per address). So "not active because
  an end ended" never reverses.
- Acceptance uses epochs that only rise (K8). A link that lost its acceptance is active again only by a **new
  acceptance record**, which is an explicit, recorded act. This return is permitted and stated.
- Visibility, moderation and holds (K10) are **not** part of `active`. They change what a read shows, never
  what is valid or active. So a hide that ends, or a hold that ends, does not move link state.
D29 (end by a cause), the automatic rows of D36a and D43, and steps 1 to 3 of D36a with their termination
proof go. D38 and D39 are the pattern: state at a cut from the records of two ranges with no new record.

**K7. One acceptance mechanism (I7, I8).** The consent rules of D25/D27 and the disposition records of D33 to
D36 become one thing: the **acceptance record**.
- A link is a **reference** when it has no acceptance in force at an end, and **accepted at that end** when it
  has one. A type states, per role, whether acceptance is required for the link to be active.
- An acceptance record lives in the range of the accepting participant (as D33 today). It is signed by that
  participant's keeper or under a capability that the keeper issued (capability: link type, source scope,
  maximum uses, expiry by log position, the participant's identity digest, authority epoch).
- It cites the exact version of the link with its proof (INV-DM2 stays in this form). An acceptance in advance
  is the capability, not an acceptance record: the acceptance record is still written when the link arrives,
  by the target range, under the capability. One signed input gives one record (the replay rule of D36a).
- The list of signers of a link no longer includes keepers of far ends. A link is signed by its maker. So a
  far keeper that cannot sign no longer freezes a link (open question 11 closes).
- "Late consent" (a founder decision item of draft 37) is simply an acceptance record that comes later.

**K8. Epochs are state, not header (I11).** Each entity has two counters in its range's authority state: the
authority epoch (raised by a change-of-keeper record) and the acceptance epoch (raised by a record of the
keeper). Neither is in a version header, so raising one makes no signed version old. A capability and an
acceptance record name the epoch they were made under; an acceptance is in force while its acceptance epoch
equals the entity's current one. The handoff record (D42) carries both counters. D22a and D43 get the two new
kinds of record.

**K9. Cardinality limits of a type stay, over accepted links only (I13; C8).** A type may limit how many
accepted links of a role a participant has (a relational store needs "at most one"). The count has one place of
order: the acceptance records in the participant's range. The test is at acceptance, with a counter. A
reference never counts and can never fill or block a limit. "Reserved" (D37, INV-DM4) goes. No limit depends on
the number of references, and no lifecycle act (make, end, change of keeper, erase) tests any count of links.

**K10. State dimensions of an item (C6, I12).** Each is its own small state with its own records:
visibility (owner only; named recipients; public; each can be restricted with a scope);
moderation (pending, clear, quarantined, disabled);
holds (a set; each with authority, scope, expiry by log position or by a release record);
erasure (present, erasure pending, erased).
- **Hide** changes visibility. **Hold** adds to the hold set. **Erase** is valid only when the hold set is
  empty in the home range; with a live hold the request is recorded as "erasure pending" and takes effect
  when the last hold is released. Hold wins over erase; this is stated as a rule.
- An erase no longer needs a version "ended" first: content can be erased from a living entity (for example
  one version of a document). To end an entity and to erase content are independent acts.
- An erase record still travels in proofs to each range that holds a copy (the rule of D40, lines 1379-1389,
  stays), and a range that takes the record must erase its copy and keys. Holds move with the entity in D42.
- A read at an old cut applies the current visibility and erasure (as draft 35 decided for erase).

**K11. Scopes and sharing (C7).** Scope is a property of an item fixed at its making. To share, to quote, to
forward and to publish each make a **new** item that cites the source. The data model holds the records;
screening, admission, key custody and the order engine are outside it (framework draft 6).

**K12. What the range checks and what it does not.** The step function checks form, authority, proofs, the
monotone rules above and resource limits per item. It does not check: content, screening results, legal
sufficiency of an order, or votes. Those arrive as signed records of roles that a policy names (for example a
moderation role, a legal-reviewer role), and the range checks only that the signer holds the role.

## What this note does not decide

The format of the content commitment (ciphertext digest with a key-committing cipher, or a salted plaintext
commitment). The capability grammar in full. Resource limits and pricing. Cross-range transaction groups. These
go to the specifications after draft 38.

## Risks the author must watch

1. K1 moves type rules from "payload" to "open part": each of the ten rules that read a type payload must be
   restated against rule fields, and the grammar must stay closed.
2. K6 must be proved monotone for each condition, in the style of D32.
3. K7 removes far keepers from the signer list: D27, D28, D31, D32 depend on that list and all change.
4. The eight bounded models and every review of draft 37 do not apply to draft 38.
