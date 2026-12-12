Draft 24 adds one log record, a group, so two or more versions of one home range commit together. A closed cut has one position for that record, so it holds every member or none.

## 1. One range, one atomic step

**D50 (group).** A group request is a request (D36a, item 2). It asks the range to add versions of two entities or more. The range rejects it if the range is not the home range of each of those entities.

The request gives an ordered list of members and a finite list of conditions (D51). The condition list may be empty. Each member is a version of one entity. The byte form of a member has a kind. This draft defines one kind, a version. A range rejects a kind that this document does not define. Specification 0.1.3.3.1 gives the bytes.

The group digest is the digest of that ordered list of members and of the condition list. A member enters the digest by the identity digest of its entity and by its header. A condition enters it by the bytes of D51. The digest covers no signature, no cause, no height and no position. Its bytes begin with a tag that specification 0.1.3.3.1 uses for no other digest. Thus the request has one group digest. The same bytes have one digest (the requirement already stated for 0.1.3.3.1).

The range checks the request in this order. The check adds no record.

1. Each condition is true in the state before the group.
2. Each member, in the order of the list, is a valid version in the state that the earlier members give. Valid means: one row of D24 applies, and D32 applies where it is a "replaces" link; the causes are exactly the causes D43 requires; the height is the height D43 gives; each signature that the row requires is valid under D30. A cause is a record the range already holds, or an earlier member of this list. A member cites no later member.

If each check succeeds, the range writes one group record at the next position. The record contains the group digest, the conditions and the members. If one check fails, the range writes no record and does not examine the request again.

The range does not reorder the members. It does not write a group record by an automatic rule. After the group record, the automatic records of D36a run as they do after any other record. An automatic record is not a member. A closed cut can contain the group record and not contain an automatic record that follows it.

A member is at or before a cut exactly when the group record is at or before that cut. The current version of an entity (D6) is still the version with the largest number at or before the cut. If one group record holds two versions of one entity, both are at that one position, and the larger number is the current version.

A proof of a member is a proof of the group record. The smallest closed cut of a member is the smallest closed cut of that record. A range that holds the record holds each member.

The group record is one record of the log. This is a requirement on specification 0.1.3.3.3. A range holds all of it, or none of it.

**D51 (condition).** A condition has a kind. This draft defines two kinds.

| Kind | True when |
|---|---|
| version | The named entity exists, and its current version has the number the condition gives |
| absence | The named entity is absent |

A range rejects a kind that this document does not define. Specification 0.1.3.3.1 gives one byte form, with a kind tag, and room for a later kind. The check reads the state that D50 names. It reads no clock and no node. It has one result.

**Who signs.** Each identity that the row of D24 requires for that member signs that member. D27, D28 and D31 stay in force for the member. No identity signs the group record as a second act. The range adds no signature of its own. Each of those signatures covers the group digest, so each signer binds the same ordered members and the same conditions.

**D30, version row.** The signature covers the identity digest of the entity, the header, the digest of the set of causes, and, when the version is a member of a group, the group digest. The signed bytes begin with a domain tag. Specification 0.1.3.3.1 gives one tag for each row of D30. The signature covers neither the height nor the position.

**Causes and height.** Each member cites the causes its own rows of D43 require, and no other cause. An earlier member may be that cause: the first version of a link can cite a participant that an earlier member has just made. Such a cause is named by the address and the version number. It has no position of its own. The height of a member is 1 plus the largest height of its causes, as in D43. The height of the group record is the largest height of its members. Its cause set, for D43's rule that a log record has causes, is the union of the causes of the members that are not earlier members. That height is larger than the height of each cause in the union.

**D36a.** Item 2 also accepts a group request. The check and the one group record are the taking of that one item. The next state is still a result of the state and of that item. Steps 1 and 2 then run on the log that contains the group record. Between items the range still adds no first version of a link. A group can add a finite number of first versions, and that number is fixed before step 1 runs, so the termination reason still holds.

In the requirement that names the inputs of a decision, "not the time" means not the clock of a node.

**Named version.** In D6a, for a member, "before the record" includes each earlier member of the same group. An earlier member can be the named version.

**D22a.** A group record is a record for each entity of which it contains a version. The home range of those entities is the range that writes it. Each other range rejects it.

**D44.** Add only this: a member version is at or before a cut when its group record is. The definition of a closed cut stays as it is.

**D45.** A member version is in history at a closed cut when the group record is at or before that cut. The visible state is still built from current versions at that cut. There is no closed cut at which one member is in history and another member of that group is not.

**Invariants.**

- INV-DM1, INV-DM3, INV-DM4 need no new words. A group writes no disposition. A hard-limit count changes when a disposition changes (D37), so D37 needs no new words either.
- INV-DM2: a version that a committed group record contains is a committed version of that link.
- INV-DM5: the group record is a record of D22a for each of its members, added by the one range that is the home range of each of them.
- INV-DM6: the reason gains one step. A cause that is an earlier member has a smaller height, because the later member's height is 1 plus the largest height of its causes. The index in the list also falls. The list is finite.

**The definition of cause** in section 2 gains a third case: an earlier member of the same group record. A cause is still at or before every closed cut that contains the record that cites it, because an earlier member lies at the same position.

### What this breaks

- One request can change several entities. The sentence in the row for 0.1.3.3.7 stays true in this form: a group record is still one step of one log, and no rule makes one step out of two logs. That row must gain: a group record is the step in which those entities change together.
- A valid member is not written when a later member of the same request is invalid. Under draft 23 the first request would have been a record of its own.
- A member can be valid because an earlier member made its participant. Under draft 23 that participant would have had to be committed earlier.
- A version that is a member has no position of its own. Anything that equated "one version" with "one position a cut can name alone" is false of members.
- A signature of a member fails if the cause set or the group digest changes. Draft 23 covered neither.
- The held-cut proof needs the clause that an earlier member is held when the group record is held. With that clause, the held cut stays a closed cut. D32 and REQ-DM3 stay as they are, because the definition of "closed" is untouched.

### Conditions, and the three examples

A condition on a version number, and the absence condition, are enough for the three examples the aim needs at this layer. A counter type is the wrong addition. It would fix one encoding of a number and would still leave the unique name and the transfer to the group. A predicate on payload content is a query language. Section 1 keeps that language out of this document. Limit 2 stays: a valid record does not make the payload true.

The kind tag of D51 is what lets a later draft add a payload predicate without rewriting a group record already stored.

How the three examples use D50 and D51:

- **Unique name.** The name is an address, by the grammar of 0.1.3.3.1. The member is the first version of that object. The absence condition, and D1, are checked by the range. A second object at that address is rejected. A unique field inside an opaque payload is a later condition kind, if the founder requires the range to enforce it.
- **Stock not below zero.** The keeper reads version 7, computes the new payload, and signs version 8. The version condition says the entity is still at version 7. The range checks that number. It does not read the quantity. The keeper can refuse to sign a negative payload. The range will store a negative payload if the keeper signs it. That is the limit of a version condition. It is the same limit as section 1, item 2.
- **Transfer.** The version numbers already say which record each leg replaces. The group digest binds the two payloads. The conditions make the read set part of what both signers sign, including an entity that is not a member.

**Example.** Range R. Account A is at version 7, keeper KA, payload digest d7, which KA read as balance 100. Account B is at version 4, keeper KB, payload digest d4, which KB read as balance 50. Both have this home range. The last position of R is 40.

The group request:

1. Conditions, checked before any member: A is at version 7. B is at version 4.
2. Member 1. Entity A, version 8, state active, keeper KA, payload digest d8. KA built that payload as balance 40. Causes: version 7 of A, and no other. Height: 1 plus the height of version 7 of A. Signature of KA over the domain tag, the identity digest of A, the header, the digest of that cause set, and the group digest.
3. Member 2. Entity B, version 5, state active, keeper KB, payload digest d5. KB built that payload as balance 110. Causes: version 4 of B, and no other. Height: 1 plus the height of version 4 of B. Signature of KB over the same group digest and over B's own cause digest.

The group digest covers both headers and both conditions, and covers neither signature. KA and KB can each compute it before R writes.

R checks the two conditions at its held cut. Member 1 is a valid change in that state. In the state member 1 gives, B is still at version 4, and member 2 is a valid change. R writes one group record at position 41.

A closed cut at position 40 has A at 7 and B at 4. A closed cut at position 41 has A at 8 and B at 5. No closed cut has A at 8 and B at 4.

If B is already at version 5 when R takes the request, the condition on B fails. Position 41 is not written. A stays at version 7.

The range never reads 100, 40, 50 or 110. If those payloads do not conserve money, the signatures still verify. Conservation is the signers' check, bound by the group digest.

## 2. Two ranges

No reserved field, and no state "written and not yet visible", belongs in draft 24.

A later prepare, commit and abort can be new record kinds. They are not versions, so D6 does not take them as the current version, and D45 does not put them in the visible state. Old version bytes stay as they are. A later, stronger rule for a valid "as of" can require a whole cohort once a record of that cohort is in the cut. The cohort list can live in a record that the version cites. The proof already carries the causes (D36a, item 1). The version itself needs no cohort field for that.

What draft 24 must contain, so that this door stays open, is D52. It adds no record and no field.

**D52 (two ranges, later).** This draft defines no step over two ranges. It does not forbid a later record kind that is not a version. Such a record can stand in history and stay out of the visible state. It does not forbid a later rule that a closed cut is a valid "as of" only when a set of records that names more than one range is wholly in the cut or wholly out of it. No version, disposition, erase record or handoff record gains a field for that rule.

D52 breaks nothing.

One caution: a new state on a version would be the wrong later trick. Under D6 the largest version number is the current version. A newer "prepared" version would hide the active version that a caller must still see. D52 is what tells the later author to use a record that is not a version.

## 3. What a signature covers

It is a fault of authorization. It is not a fault of the step function.

Under draft 23 the required causes of a normal version are fixed by D43, and the height is fixed by those causes. An honest range has nothing to choose. The table in D43 is a minimum except where a row says "no other cause". A home range can add a further cause and keep a valid signature. The smallest closed cut of the version then includes that cause. A proof includes every record at or before that cut (D36a, item 1). The range can thus drag another log into every proof of this version, and can place the version after a record the signer never named. It cannot change the payload, the state, the keeper or the access policy, because those sit in the header.

The new version row of D30, with the exact cause set in D50, removes that freedom. Height stays outside the signature because, once the cause set is fixed, D43 gives one height, and a receiving range already rejects any other height. Signing the height would repeat that check.

A signer can know the signed value before the range writes. The header, the conditions and the other members' headers are the request. The causes are the set D43 requires from those headers, from records already committed, and from earlier members, which are in the request. The position is the only value the range chooses at the write, and the signature leaves it out. If a newer record arrives before the range takes the request, the signed cause set no longer matches D43, and the range rejects the request. The signer sends it again against the new state.

Dispositions stay as they are. The keeper signs before the range takes the input, and the link version that D36a will cite can still change. The keeper cannot know that cause. Handoff records already cover their causes and their height.

## 4. Time

It can wait. The clarification in D36a is the whole of the draft 24 change. A clock is not an input of a step. A later record that carries a number remains possible, because a decision may already read the records the range holds.

The three waits with no bound are these. I take them to be the three the model actually leaves open. If the panel counted a different three, the conclusion is the same.

1. A disposition "reserved" stays until the home range of the link activates or ends the link, or the keeper withdraws (D36, the caution under D39).
2. A link "proposed" stays until activate or cancel (D24).
3. A "ready" record stays until the old home range writes a handoff, or forever if it does not (D42).

Each already has an act of a party that ends it: withdraw, cancel, or a handoff. None has a bound. Section 15, item 2, and the row for 0.1.3.3.4 already give bounds to the protocol. A time record written now would fix an order of times, a rule for who may emit one, and a place in every proof, before that protocol exists. If the range wrote it from a local clock, two nodes with one input could add different records, which is the failure D36a is built to prevent. When the time comes, the record is an item of the input, the nodes already share one order of that input, and expiry is a read of that record. That later record kind is what D52 leaves open.

## 5. What else must be fixed before the bytes

- **D43.** A cause that is a version names the address and the version number, not the log position. An earlier member then has a name before the group record has a position.
- **D30.** The signed bytes of each row begin with a domain tag, one tag per row, fixed by 0.1.3.3.1.
- **D8.** The bytes of an identity digest name the set of leaves. Draft 24 adds no leaf. A later leaf is a new form. An old identity digest stays the digest of the old form.
- **D4, D40.** I do not change them. If an erase must also remove the payload digest, that decision has to be in this draft, because D30 signs the header that holds the digest. I do not have the founder's decision, so I leave the digest in the header.

## 6. What not to change

- **Member records at successive positions, joined by a mark, and a new clause in the definition of "closed".** The outcome can be made right, and the edit is larger. A cut could name the first position and omit the second. The new clause would make the held cut fail the proof that it is closed, for the whole stretch of the write. D32 and REQ-DM3 are built on that definition. One record leaves the definition alone.
- **A prepared state of a version, and spare fields on every record.** A newer version that is not active becomes the current version under D6 and hides the active one. A spare field enters a digest or a signature and stays forever. New record kinds do the later work.
- **A counter type, and a payload predicate, in this draft.** The version condition plus the signers cover the stock floor and the transfer. The address covers the unique name. The predicate is the query language.
- **Checking every member only in the state before the group.** That check rejects a link whose participant is an earlier member of the same group. Sequential validity is the smaller rule that still composes with D14a and D43.
- **Putting the automatic records of D29 and D36a inside the group.** A cut can already fall between a version and the automatic record that follows it. D39 already treats the link at the position of the cause. Folding the automatic records into the group reopens the order that section 15, item 15, left open.
- **A lock, a lease, or a time record.** Version conditions are the concurrency rule that matches this log. Locks need a lock manager. Time waits on 0.1.3.3.4.
- **Wrapping a single version in a group.** A request for one version stays one version record. Its next version number is already the compare-and-swap on that entity.
- **A change to the rank, to the signer list, to the type reference, or to the mark "any object".** Those are section 15, items 11, 12, 14 and 16. None of them is the gap the six models named. A new leaf or a new header field is safe only in the forms D8 and D30 now name.
- **A redesign of links, dispositions or handoff so that the model looks like tables.** The aim needs a joint step. It does not need a different graph.

## Where I am unsure

I am sure about the transfer, about one group record, and about leaving the definition of a closed cut as it stands.

I am less sure about unique names. If the founder means a field inside opaque payloads, D51 is not enough. The kind tag is the room for that later condition. I would not put the predicate in this draft.

I am less sure I have named the panel's three waits. The three unbounded waits in the text are the reservation, the proposed link, and the ready record. The reason for waiting on time does not depend on which three they are.

I am slightly unsure that a later cross-range proof will be content with a cohort list that lives only in a cited record. I judge a reserved field on the version to be the larger mistake. D52 is the hedge.
