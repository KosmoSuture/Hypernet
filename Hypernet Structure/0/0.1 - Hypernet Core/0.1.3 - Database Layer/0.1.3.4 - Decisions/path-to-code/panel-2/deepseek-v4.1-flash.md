## 1. Atomic step for several entities of one range

**Smallest exact change: one group record.** Do not put member versions at separate log positions. Add:

**D50 (group record).** A request can be a *group request*. It names two or more versions of entities whose home range is the range that takes the request. The range writes **one group record** at one position of its log. The group record contains: a group identity, a finite ordered list of member records, the causes of the group record, and the height of the group record. Each member is a version record with the fields of D4 and the causes and height of D43. A member record has the position of its group record for D44. A group record has at most one member for one entity. The member records are not separate records of the log. The group record is valid only if each member is valid by D24 or D29 against the state **before the group**, and no member cites another member of the same group as a cause. The group record cites exactly the union of the causes of its members, and no other cause. Its height is 1 plus the largest height of those causes. The group record needs no signature. Each member’s signatures obey D24, D27, D28, D30 and D31. The home range commits the group record after it checks every member and the guard of D50a.

**D50a (guard).** A group request can carry a guard. A guard is a finite list of conditions. A condition is one of:
1. no version of entity E is at or before the held cut;
2. the named version of E is version N, with identity digest H and state S;
3. the payload of the named version of E satisfies a predicate P, where P is a pure function of that payload and of the payloads of the named versions in the guard, with exactly one result.

The range tests the guard at the held cut before it adds the group. If a condition is false, it rejects the request and adds no member. If true, it adds the group. A version-only condition is enough for a unique name and for optimistic concurrency. It is **not** enough for a stock count that must not go below zero or for a transfer. Those need condition type 3, or a counter type. A counter type is only a special case of condition type 3; it is not the minimal general rule.

**D50b (D45 amended).** At a closed cut, a member record is at or before the cut if and only if its group record is at or before the cut. If the group record is not at or before the cut, no member is in the visible state. If the group record is at or before the cut, every member enters the visible state by D45. Thus no closed cut holds a part of a group.

**D36a placement.** A group request is an item of kind 2. The range adds the group record as that one request. It is not an automatic record. After the group record is added, D36a steps 1 and 2 run on the log that contains the group. No automatic record is ever inserted between two members of one group.

**Causes and height.** Each member keeps the causes and height that D43 gives it. The group record cites the union of those causes. A cut that contains the group contains every cause of every member. A proof of a member must contain the whole group record and the group’s proof. A proof of one member alone is not valid.

**Invariants.** INV-DM1, INV-DM2, INV-DM3, INV-DM4 and INV-DM5 need no new words. INV-DM6 needs: “and each group record has a finite member list.” REQ-DM3 is unchanged because the member list is finite.

**Example: transfer between two accounts of one range.**
Let A have version 7, payload balance 100, height 20. Let B have version 3, payload balance 50, height 12. The request is a group:
- guard: A named version is 7 and payload.balance ≥ 10; B named version is 3.
- member A: version 8, state active, payload balance 90, causes {A7, type A, …}, height 21, signed by KA.
- member B: version 4, state active, payload balance 60, causes {B3, type B, …}, height 13, signed by KB.
- group record at position p: group id g, members [A8, B4], causes {A7, B3, type A, type B, …}, height 22.

At a cut before p: A is 100, B is 50. At a cut at p: A is 90, B is 60. There is no closed cut with A8 alone or B4 alone.

**What this breaks.** It breaks D4’s implicit one-version-one-record assumption. It breaks D44’s one-record-one-position rule unless D50b is added. It breaks any proof form that assumes each version has its own position. It does not break links or dispositions, because dispositions are not grouped here.

## 2. The same for two ranges

Draft 24 must **not** implement cross-range atomicity now, but it must reserve the record form.

Add:

**D4a (reserved header items).** The header of a version has room for a record kind, a state code, and a group or transaction identifier. The state codes reserve at least “prepared” and “aborted”. No row of D24 in this draft makes a version “prepared” or “aborted”.

**D5a (prepared state reserved).** A version can have the reserved state “prepared”. A prepared version is written but is not visible. It does not replace the current visible version for D45, D46 or D47. It can be a cause for history and for a later commit record.

**D45a.** D45 ignores a prepared version. A prepared version is at or before a cut for history, but it is not in the visible state. A later rule may make it visible only when a commit record at or before the cut cites it. D45 must be worded so that this later rule is an addition, not a change of the byte form.

**D30.** Any signature of a version must cover the group or transaction identifier. Otherwise a prepared version can be moved between transactions after signing.

If these reserved fields and the prepared-state rule are not present, adding two-range prepare/commit/abort later will change every stored header. So something is needed now. A full two-phase protocol is not needed now.

## 3. What a signature covers (D30)

Yes, it is a fault. A signature of a version covers the identity digest and the header, but not the causes and height. The home range can, after the signer signs, add or change causes and height while keeping the header and identity digest. It can make the version depend on records the signer never saw; inflate the height; delay the smallest closed cut; change proof size; and change the result of D29 cases 2 and 3, D32, D39 and D44. The signer did not authorize that causal position.

Exact new rule:

**D30a.** A signature of a version covers the identity digest, the header, the causes, and the height. A signature of a disposition record covers items 1, 2, 3 and 5 of D33, the purpose, the digest of the record before it, the causes, and the height. A signature of a handoff record covers all items of D42. A signature of a group member also covers the group identifier.

A signer can know the signed value before the range writes the record because the writer or the range computes the causes and height before signing. If the causes depend on the state at commit, the range must produce a prepared record and ask for the signature then. This breaks existing unsigned automatic records? No: D29 and most D36a automatic records are unsigned. It breaks every signed record format and every proof that omits causes/height from the signed bytes.

## 4. Time

Time as an input record is the right smallest change if reservations must expire and waits must have limits. A wall clock is not deterministic. Add:

**D51 (time record).** A time record is a version of a time entity whose payload gives a timestamp, and whose keeper signs that version. It is taken as an ordinary item of D36a: item 1 if from another range, item 2 if its home range is this range. No rule of this document reads a clock. A rule that needs time uses the current time record at the held cut or at the closed cut of the query.

What stays deterministic: the same input sequence gives the same time records and the same decisions. Reservation expiry becomes: a reservation can cite a time record and a limit; D36 can add a row “reserved to released” when a later time record at the held cut is at or after the limit. Three waits get a bound only when a later time record is present. This can wait if the payload form is extensible, because a time record can be an ordinary object or link. If the byte form will not be extensible, reserve a time record kind now.

## 5. Anything else before the byte form

- **D4:** add record kind and reserved state codes. Later “prepared”, “aborted”, group and commit records must fit.
- **D4a/D5a:** reserve group/transaction identifier and prepared state.
- **D30:** cover causes, height and group/transaction identifier in signatures.
- **D44:** define that a member record shares the position of its group record.
- **D43:** define the group record’s causes and height.
- **D36a:** define group request as an item of kind 2.
- **D45:** define that a prepared version is not visible and does not replace the current visible version.
- **D33:** make disposition signatures cover causes and height.
- **D6a:** say that no member of a group is “before” another member of the same group for named-version selection.
- **Section 14:** require one byte form for a cause set, one for a group member list, and one for a transaction/group identifier.

## 6. What not to change

- Do not make a link less than a full entity. That is the founder’s decision.
- Do not implement two-range atomicity now. Reserve the form only.
- Do not add a global clock or mandatory time authority. Time can be ordinary data.
- Do not add general SQL transactions, locks, triggers or foreign keys as core rules.
- Do not replace causes and heights with local sequence numbers only. Proofs and cuts need causes.
- Do not make D45 expose every version at a cut. That would expose uncommitted and partial groups.
- Do not allow arbitrary code as a guard. Only deterministic predicates with one result.
- Do not change the rank and replacement rules now. Section 15, item 16, is open.
- Do not require a group signature. The members’ signatures are the authorization.
- Do not remove D14a, D25 or D26 checks to make groups easier. They protect the link model.

Where I am not sure: whether D51 is needed before the first byte form depends on whether the payload encoding is extensible. If it is, time can wait. The group and signature changes cannot wait: they change the signed bytes and the meaning of a log position.