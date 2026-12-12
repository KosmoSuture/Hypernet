I choose **member records with a group mark**, not one group record. A single group record would force versions to become sub-records and would break D4, D24, D43 and D45. Member records keep each entity’s version, causes, height and signatures intact; they only share one log position.

Nothing is stored yet, so “breaks” below means: which draft-23 wording, invariant or requirement must change.

---

## 1. An atomic step for several entities of one range

### New rule text for draft 24

**D4a (group item and reserved header fields).** The header of a version has two optional items, absent unless a rule below gives them:

1. `group`: the digest of the group request and the ordinal of this version in that group;
2. `tx`: reserved for a later two-range step; in draft 24 it is always empty.

Specification 0.1.3.3.1 gives one form of the bytes for both items. A signature of a version covers the whole header, including these items (D30a).

**D5a (reserved state).** The state of a version is “proposed”, “prepared”, “active”, or “ended”. No row of D24 in draft 24 permits “prepared”; it is reserved for a later two-range step. D45a makes a “prepared” version invisible.

**D24a (group request).** A request of item 2 of D36a may ask for a group: an ordered list of two or more versions such that:

1. every member is a version of an entity whose home range is the range that commits the step;
2. no two members are versions of the same entity;
3. no member is a version “ended” by a cause, an erase record, a “ready” record, or a handoff record.

Each member header carries the same `group` digest and its own ordinal, 1, 2, …, with no gap.

**D24a.1 (validity rule).** The range tests the members in ordinal order. For member *i*, the state is the state before the step plus the members 1 … *i−1*, exactly as if those earlier members were already in the log at the new position. Member *i* is valid only if it obeys D24, D25–D32 and D43 in that trial state, and its signatures are valid. If any member is invalid, or any guard of D50 is false, the range rejects the whole request and adds no record of the group. If all members are valid, the range adds all members at one new position, in ordinal order.

**D30a (signature covers the whole record).** Amend D30: for a version, the signature covers the identity digest of the entity, the header of the version, the causes, and the height — equivalently, every item of the record except the signatures. For a disposition record, the signature likewise covers every item except the signatures. For a handoff record this is already so.

**D36b (one step at one position).** Amend the first sentence of D36a to: “A range adds one step at one position of its log. A step is one record, or a group of records as D24a. All records of one group have the position of the step and their order is the order of their ordinals.” Item 2 of the input becomes: “a request, which asks the range to add one step: one record, or a group of versions as D24a.” After the range takes a group request and adds the step, it adds automatic records exactly as D36a says, on the state that includes the whole step. Automatic records are never members of a group.

**D6a addition.** In a group, “before the record” means before it in the order of the ordinals of the group. Thus the named version of an entity changed by an earlier member of the same group is that earlier member.

**D43a (causes, ordinals, height in a group).** A record is identified by its range, its position, and its ordinal in the step; a record not in a group has ordinal 1. A member of a group may cite as a cause a member of the same group with a smaller ordinal, when a row of D43 requires that record. It cites no member of the same group with a larger ordinal. The height of each member is computed by D43 from its causes, also when a cause is in the same group. The group itself has no height and no cause.

**D44a (cut and group).** Amend D44: the steps of a log have positions 1, 2, 3, …; each record of a step has the position of its step. If a cut contains one record of a group, it contains every record of that group, because all have the same position. A proof of a record of a different range contains each record at or before the smallest closed cut; therefore a proof that contains one group member contains the whole group.

**D45a (visible state).** Amend D45: the visible state at a closed cut is computed from the records at or before the cut. If the cut contains one record of a group, it contains the whole group, so no closed cut shows part of a group. A version whose state is “prepared” is not in the visible state. The rest of D45 is unchanged.

**D37a (counts in a group).** Amend D37: the counts for a member of a group are computed in the trial state that includes the earlier members of the group, as D24a gives.

**D50 (step guards).** A group request carries a finite list of guards. Each guard is evaluated in the state before the step, with the proposed member records available to predicates. Each guard is one of:

1. `at-version(addr, n, digest)`: true iff the named version of the entity at `addr` in the pre-step state is version `n` with identity digest `digest`; `n = 0` means the entity is absent at the cut;
2. `absent(addr)`: true iff no entity exists at `addr` in the pre-step state;
3. `predicate(record, expr)`: true iff the deterministic predicate named by `expr`, evaluated on the payload of the named version or proposed member record and on the records the range holds in the pre-step state, returns true. The predicate language is supplied by specification 0.1.3.3.7 and obeys the same requirement as D46: exactly one result for each value of its inputs, using no input except records held and the payloads named in the guard.

The group is valid only if every guard is true and every member is valid by D24a.

### Answers to the specific sub-questions

- **Form of request and log.** The request is an ordered list of member versions plus guards. What is written is one step at one position; each member record has the same position and a `group` field with the group digest and ordinal. I do not use one group record, because that would make a version a sub-record and break D4/D43.
- **Who signs what.** Each member version is signed by the signers that its own D24 row requires — for an object change, the current keeper; for a link, the signature rule. Because D30a makes the signature cover the header, and the header contains the group digest, each signer signs the whole group request, including guards and member order. The group envelope needs no separate signature.
- **Validity rule.** Sequential: each member is valid in the state that the earlier members give. This is needed for a group that creates an object and then a link to it. If one used “all in the state before the group”, such a group would be impossible without extra rules.
- **Place in D36a.** The group is one item of input type 2. The range validates the whole group before writing; then it writes all members at one position; then the existing automatic-record steps of D36a run on the state that includes the whole group. No automatic record is interleaved inside the group.
- **Causes and height.** Each member has its own causes and height by D43/D43a. A later member may cite an earlier member of the same group; then its height is larger than that member’s height. The group has no separate height.
- **D45.** A cut at or after the step position sees all members; a cut before it sees none. D45a says this explicitly.
- **Cut and proof.** D44a makes positions step positions. A closed cut that contains one member contains all members. A proof identifies records by `(range, position, ordinal)`; if its cut contains a group, the proof contains the whole group.
- **Invariants.** INV-DM1, INV-DM2, INV-DM3 need no new words. INV-DM4 gets: “a cut that contains a group contains all its members.” INV-DM5 gets: “a group has no member for an entity whose home range is not the committing range.” INV-DM6 gets: “the past of a record includes earlier members of its group; because a member cites only smaller ordinals, the past stays finite.”

### Are version conditions enough?

No. `at-version` and `absent` give optimistic concurrency and unique-name checks: “still at version 7”, “no entity at this address”. They do not give arithmetic invariants such as “the stock count after the change is not below zero”, because the amount is data in a payload. The model therefore needs a predicate on content: guard 3 of D50. A special counter type is not required in the data model now; a counter is one later use of that predicate guard.

### Transfer example

Range `R` is home of accounts `A = …/accounts/A` and `B = …/accounts/B`. Pre-step: `A` is at version 7, identity digest `dA`, payload `{"balance": 500}`; `B` is at version 12, identity digest `dB`, payload `{"balance": 200}`.

Group request with group digest `g`:

```text
guards:
  at-version(A, 7, dA)
  at-version(B, 12, dB)
  predicate(A.current, "balance >= 100")

member 1, ordinal 1:
  version 8 of A, state active, keeper kA,
  payload {"balance": 400}, group (g,1),
  causes: version 7 of A,
  signature: kA

member 2, ordinal 2:
  version 13 of B, state active, keeper kB,
  payload {"balance": 300}, group (g,2),
  causes: version 12 of B,
  signature: kB
```

`R` writes both at the next position `p`. A cut with position `< p` sees neither; a cut with position `>= p` sees both. If `A`’s balance were 50, the predicate guard is false and no record is written at `p`. If another step changed `