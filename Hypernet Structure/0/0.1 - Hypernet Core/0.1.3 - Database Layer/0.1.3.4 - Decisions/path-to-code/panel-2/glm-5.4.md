# Draft 24: the smallest changes that open the way

Judgment first: the panel is right on one point and wrong on one point. A change of two entities of one range is impossible in draft 23 because a request is one record (D36a, item 2) and each record is one position (D44), so a closed cut can fall between the two writes. The repair is small. What must not change: one log per range, one order of input, causes, closed cuts, and the rule that validity is a function of records.

## 1. One atomic step for several entities of one range

**Form.** Member records with a group mark, all at one position. I reject the single group record: it would break D4 (a version is a header, a payload and signatures), D24, D30 and D40, and erase and history could not treat a member as a version.

> **D36b (group of one range).**
> 1. A request (D36a, item 2) can be a group request. It gives an ordered list of two or more member records and a list of zero or more guards. Each member is a record that item 2 permits, and the range is the home range of the entity of each member (D22a, D42). A disposition record can not be a member.
> 2. The range tests the whole group before it adds the first member. It adds all members or none. A group with one invalid member or one false guard is rejected. A rejected group adds no record and uses no position.
> 3. The members of one group are at one position of the log (D44). Each member gives the group mark: the number of members, its ordinal, the digest of the ordered list of the digests of the member records, and the list of guards. A guard names one record that the range holds and asserts that, in the state before the group, that record is the current version of its entity (D6), or a root record. Each member cites each guard as a cause (D43).
> 4. The range tests the member with ordinal *i* in the state at that position with the members of ordinals 1 to *i−1* added. In that state, the member obeys each rule of its kind: D24, D27, D30, D31, D43, D14, D14a, and the access decision of D36. A later member that is a version of the entity of an earlier member cites that member as the version before it. The numbers of one entity in a group obey D4.
> 5. The group mark is a part of each member, and each signature of the member covers it (D30). Thus each signer of one member authorizes the list of all members.
> 6. The group is one item for the steps of D36a. No automatic record comes between its members. Steps 1 and 2 run on the log that contains all members.
> 7. A record with a group mark is valid only in a complete group: each ordinal occurs one time, the number of members is the number of records at the position, and each digest is the digest of its member. A range that receives one member with its proof holds each member, because each member is at one position and the proof contains each record at or before the smallest closed cut (D36a, item 1).

**Validity rule chosen.** Each member is valid in the state that the earlier members give (item 4), not all in the state before the group. Reason: the second of two versions of one entity must cite the first as "the version before it", and that version exists only after the first member. For members of different entities the two rules give the same result. The order is fixed by the request, so the test is deterministic.

**Causes and height.** Unchanged: D43 per member. A member cites no other member, with the one exception of item 4. Members of one group can have different heights. Guards are causes, so a proof carries them, a closed cut contains them, and INV-DM6 holds without new words.

**What is signed.** Each member is signed as if it stood alone (D24, D27, D30, D31). The group mark inside each member binds the signer to the whole list: the keeper of A signs a digest that covers member 2. No group signature exists; none is needed, because no record exists besides the members.

**D45.** Add: "The members of one group (D36b) are at one position. Thus each closed cut contains all members of a group or none. No visible state at a closed cut contains a part of a group." Nothing else in D45 changes for this purpose.

**Cut and proof.** A cut gives one position for the range, so it can not split a group. The smallest closed cut of one member contains the position, hence every member. A proof of one member carries the group whole.

**Automatic records.** They run after the last member. A link that ends by a cause (D29) because of the group is ended after the whole group is in the log, never between members.

**Invariants.** No invariant changes its statement. INV-DM1, INV-DM2, INV-DM3, INV-DM4: untouched, since no disposition record is in a group. INV-DM5: item 1 already says the range is the home range of each member; add that clause to its reason if a review wants it explicit. INV-DM6: guards are held records, so the reason stands.

**What this breaks.**
- D36a, title and item 2: "one record for each position" becomes "one write for each position"; a request can ask for one record or one group.
- D44, first sentence: each record has the position of its write; the records of one group have one position.
- D30, row "a version": the signature covers the group mark (and see question 3).
- D43: new causes: the guards, and the in-group "version before it".
- Section 14, row 0.1.3.3.7: "each record is one step" becomes "each write is one step; one step can hold several records of one log; no step holds records of two logs".
- 0.1.3.3.3 must make one position durable as one unit; a crash can not write part of a position. This is storage, not model.

**The condition on the step.** The guards are the condition. Three examples:

- *Unique name.* Put the name in the address (D1, D2, D22): two makers of "bob" send to the same range, and the row "make an object" of D24 accepts the first version only from no version. This needs no guard. A name kept in a payload needs a guard on a registry entity: read registry v12, write v13 with the name, guard "registry at v12".
- *Stock not below zero.* The writer reads stock v7 (stock 5), builds v8 with stock 2, and member 1 cites v7 as the version before it. That citation is already a compare-and-set: if another writer made v8 first, the cited version is not the current version, the group is rejected, and the writer reads again. "No entity exists at this address" is already structural for a first version (D24); a guard on absence is needed only for an entity the group does not write, and it can not cite a record, so draft 24 should say that an absence guard names an address and asserts no version at or before the position.

**Is a condition on versions enough?** For atomicity and isolation: yes. Versions plus guards give optimistic concurrency, which is what a relational server does under MVCC. The invariant "stock ≥ 0" then holds if writers follow the discipline; a hostile keeper can write −5 with no guard. For invariants that the range itself enforces (a CHECK constraint), the model needs a predicate on content, and that needs the query language that section 1 excludes. A counter type is one such predicate made cheap. Both are too early; reserve guard kinds now (question 5) so that a content guard later changes no byte.

**The transfer, in records.** Range R is the home range of A and B. Log before position 17: A v5 (balance 100), B v8 (balance 50). Group request:

| Member | Record | Causes | Height | Signature |
|---|---|---|---|---|
| 1 | A v6, active, keeper K_A, payload {balance: 70} | A v5; guard B v8 (optional: B is active) | 1 + h(v5) | K_A |
| 2 | B v9, active, keeper K_B, payload {balance: 80} | B v8 | 1 + h(v8) | K_B |

Group mark in both: count 2; ordinal 1, 2; digest of the list [d(member 1), d(member 2)]. R tests at 17: A is at v5, B is at v8, each signature and policy is good; it writes both at 17. At each closed cut before 17: (100, 50). At each closed cut from 17: (70, 80). No closed cut gives (70, 50) or (100, 80). If another request made A v6 at position 16, member 1 is not valid and the group is rejected whole.

## 2. The same for two ranges

Draft 24 must contain three things and must not forbid two things.

It must contain:

1. **The rule of D45.** Define visibility per state, not per current version: "The visible version of an entity at a closed cut is the last version at or before the cut whose state is 'active', if no version with the state 'ended' is at or before the cut. A version of any other state at or before the cut is not visible and does not hide the visible version." D39, item 1, and D46 use "the visible version (D45)" in place of "the current version". For the three states of D5 this gives exactly the result of draft 23. It differs only when a new state exists, and it is what lets a later state "prepared" (written, not yet visible) leave the old balance visible during prepare.
2. **Reserved values, in D5 and D36a.** The state of a version is an enumerated field with unused values. The kind of a record is an enumerated field with unused values. The list of item kinds of D36a can grow. Assign the numbers to 0.1.3.3.1 in section 14.
3. **Signatures over causes (question 3).** A later commit record will cite prepare records of other ranges. If version signatures do not cover causes now, adding coverage later invalidates every stored signature.

It must not forbid: D22a stays as it is (a prepared record goes only into the log of the home range, which is compatible), and D43 already permits a cause from another range with a proof (the handoff record is the precedent). With this, prepare, commit, abort and recovery fit the present cause, cut and proof machinery without a change of any record written before.

## 3. What a signature covers (D30)

Not a fault for authorization, but a gap that is cheap to close now. What a home range can do with the freedom:

- D43 lists causes that a record must cite, and no rule forbids extra causes. A range can add causes to a record that a party made. The signature stays valid. The height grows, and the smallest closed cut grows, so every proof of the record carries more records: a cost, and a way to burden receivers.
- For the row "activate" of D24 the home range chooses which "reserved" records the version cites, and the version is valid from those records only. The signers authorized "active" but can not show later which reservations were used.

It can not change the visible state beyond what the header fixes: number, state, keeper, policy and payload digest are covered, the version before it is forced by D43, and every condition that uses causes is tested again by a range that receives the record (D14, D29, D43).

The new rule:

> D30, row "a version": the signature covers the identity digest of the entity, the header of the version, the group mark (D36b), and the digest of the causes and the height, in the bytes that 0.1.3.3.1 gives for one set of causes (D43). The maker of a record computes its causes and its height before it signs. The range adds the record unchanged or rejects it (D36a).

Why the signer can know the value: a signed record is made by a party (D36a, item 2), from records that the party holds; the height is arithmetic on the causes (D43); the range can only accept or reject. The handoff row of D30 already covers the causes and the height, which shows that this is possible.

## 4. Time

Yes: time as an item of the input is the right smallest change. Time in each record header is wrong: it puts a clock into every record and into every signature test.

> **D50 (time record).** An item of the input can be a time item: one time value and its source. The range that takes it adds one time record at one position. The record gives the value and the source. Its cause is the last record of its log before it, or a root record if the log is empty. It has no signature. A rule can use a time value only as the value of a time record at or before a position that the rule names. No rule reads a clock.

What stays deterministic: the next state is a result of the state and of the next item only; time items come through the one order of input (0.1.3.3.4), so two nodes with the same input write the same records. Access decisions and signature tests still use records only. Change the D36a requirement "not the time" to "no clock; a rule can use a time record (D50)".

What can wait: the rules that end a wait (a reservation that expires, a proposed link that lapses). They belong to 0.1.3.3.6 and a later draft; each becomes an automatic record whose cause is a time record. The trusted source of time items is a decision for 0.1.3.3.4; I am not sure that an unsigned record is enough if time items can come from any node.

## 5. Before the byte form is fixed

- D30, new row: the current keeper signs an erase record (entity, the version "ended", the digest of the record before it). Today no signature protects erasure.
- D42: write down that a "ready" record has no signature because it gives no right.
- D5: reserved state values.
- D22a, D36a: reserved record kinds (time, prepare, commit, abort).
- D36b: reserved guard kinds; the bytes of the group mark.
- D43, 0.1.3.3.1: the bytes that name a cause (range and position; a root record by address) and the one form of the cause list, now that signatures cover them.
- D7, D8: state that the bytes of an identity record do not change (open question 12 must not touch them).

## 6. What not to change

- A step over two ranges in draft 24: too early; it needs the protocol of 0.1.3.3.4, and D45 with reserved values is enough for now.
- One group record that holds the payloads: it breaks D4, D24, D30 and D40.
- A time in each record header: it breaks the determinism of D36a and every stored record.
- A new definition of "closed" that forbids a cut inside a group: closedness carries the proofs and REQ-DM3; one position for one group gives the same result.
- A global log or a total order of all ranges: it removes the design of ranges.
- A counter type or a predicate language in this model: too early; guards and version citations already give a correct counter.
- Disposition records in a group: the participant can be of another range, and the sequences belong to the home range of the participant.
- A change to D25 (the list of signers) or to the type reference (D7): open questions 11 and 12, not draft 24.