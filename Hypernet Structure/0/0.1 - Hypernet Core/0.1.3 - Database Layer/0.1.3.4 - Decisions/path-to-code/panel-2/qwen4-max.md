# Draft 24: the exact changes

Notation: I write new rules as they could go into the text. Amendments are given as the sentence to add or replace. "Breaks" means: text of draft 23 that must change, or a property that is lost.

---

## 1. An atomic step for several entities of one range

**Form chosen: member records with a group mark.** One group record that holds several versions breaks D4 (each entity has its own sequence of versions), D6 and D6a, D15 and D40 (erase is per entity), D30 (a signature is per version) and section 11. Member records keep every record as it is. The change is in the header, in the step, and in the rule for a cut.

**D50 (group of versions).** A request can ask the range to add a group of versions. A group has two members or more, and no more than the limit that specification 0.1.3.3.1 gives. Each member is a version of an entity whose home range is this range. Each member obeys its own row of D24. The header of each member gives a group mark. The group mark gives:

1. the group tag: the identity of this range and a random value of a fixed length (0.1.3.3.1 gives the length). No two groups of one log have the same tag;
2. the ordinal of the member, from 1 to the count;
3. the count of members;
4. the group digest;
5. the completion mark. Draft 24 gives one value: "last member". A range rejects a mark that it does not know.

The member digest of a member is the digest of its identity digest and its header, with the group digest item left out. The group digest is the digest of the list of the member digests, in the order of the ordinals. Specification 0.1.3.3.1 gives one form of the bytes for that list. Thus a signer can compute the group digest before the range writes any record, and no item covers itself.

A version with no group mark is a group of one member. An erase record, a handoff record, a "ready" record and a disposition record have no group mark in draft 24.

**Who signs what.** Each member carries exactly the signatures that its row of D24, D27, D28 or D31 requires. There is no signature of the group as a whole. The group digest is in the header, and D30 covers the header. Thus each signer authorizes the content and the order of every member. Requirement on 0.1.3.3.7: the writer gives each signer the signed part of every member before it signs. A signer that signs one member of a group authorizes the other members.

**D50a (conditions).** A group request gives a finite list of conditions. A condition has a kind mark. Draft 24 gives two kinds:

1. "version": an address and a number. It is true when the current version of that entity at the cut before the group is that version, and its state is not "ended";
2. "absent": an address whose home range is this range. It is true when no version of an entity at that address is at or before that cut.

A range rejects a request with a condition of a kind that it does not know. It does not treat such a condition as true. A later draft can give more kinds (a predicate on content is the expected one); the byte form of a condition must therefore carry its kind and its length.

**Validity.** The range tests each condition at the cut before the first member, using only records that it holds. It then tests each member in the order of the ordinals, in the state that the members before it give. If one condition is false, or one member is not valid, the range rejects the request and writes no record. All members are written, or none.

**D36b (the group in the step).** Item 2 of D36a also permits a group request. A group is one item of the input. The range writes the members at consecutive positions, in the order of the ordinals. It takes no item and adds no automatic record between two members. After the last member, steps 1 and 2 of D36a run as before. A group is finite, so the reason of D36a for a finite number of automatic records stays. Requirement on 0.1.3.3.4: a log that a node recovers ends at the last member of a group, or the node removes the members of the incomplete group at the end. A member of an incomplete group is not committed.

**Causes and height.** Each member cites the causes of its rows of D43. Member k, for k larger than 1, also cites member k−1. The first member also cites, for each condition of the kind "version", the version that the condition names. The height of each member is 1 plus the largest height of its causes (D43). Thus the height increases along the group. A cause reference gives the digest of the record, and the range and the position when the record is committed. For a cause that is a member of the same group before this member, the position is 0 (see D43 below).

**D6, D6a.** Add to D6: "A version that is a member of an incomplete group is not at or before any admissible cut (D44a)." Add to D6a, case 1: "A version that is a member of an incomplete group is not the named version of a record outside that group. For a member of a group, an entity that has an earlier member in the same group has that member as its named version."

**D44a (complete cut).** A position of a range is complete when it is 0, or it is the position of the last member of a group, or it is the position of a record that is not a member of a group with two members or more. A cut is complete when it gives a complete position for each range. A cut is admissible when it is closed and complete. Each rule of this document that says "a closed cut" says "an admissible cut". The smallest admissible cut of a finite set of records is the smallest closed cut of that set, with each position raised to the end of the group that contains it.

Reason that D44 stays sound: if two positions are complete, the larger is complete. Thus the largest of finitely many complete positions is complete, and the arguments of D44 for the smallest cut, and the induction of D32 (M is a part of B), hold with "admissible" in place of "closed".

**D45.** Replace the first sentence: "The visible state at an admissible cut is: …". Add: "All members of a group are in the visible state together, or none is. History at an admissible cut is the set of all records at or before the cut. Thus history also holds whole groups only."

**Cuts and proofs.** A proof of a member contains each record at or before its smallest admissible cut (D36a, item 1). That cut contains the whole group. Thus a range that takes one member holds every member, and no new item of the input is necessary.

**Invariants.** INV-DM1, INV-DM2, INV-DM3 and INV-DM6 need no new word. INV-DM4 and INV-DM5 say "at each admissible cut". Two new invariants, status "stated":

- **INV-DM7 (atomic group).** No admissible cut contains a part of a group.
- **INV-DM8 (conditions).** Each group in a log had each of its conditions true at the cut before its first member, in the state of the range that wrote it.

**What this breaks.** D6 and D6a as written; the sentence of D44 "Only a closed cut is a valid 'as of'"; every use of "closed cut" in D29, D32, D38, D39, D46, D47; the sentence of D36a that the range adds automatic records after each item. A proof is now never smaller than one group: a cost, not a fault. INV-DM8 is a claim about the home range only. A receiving range cannot test a condition, because it does not hold the same state. This is the same trust limit as INV-DM3, and it must be stated, not hidden.

**Is a condition on versions enough?** For atomicity, for a unique name, and for a transfer, yes: a version condition is a compare-and-swap, and the writer reads, computes and retries. "Absent" plus D1 and D22 gives a unique name, because only the home range of an address commits a first version there. It is not enough for two things. (a) An invariant that the range itself must hold, such as "a stock count is not below zero", needs a predicate on content; with version conditions only, the arithmetic is a convention of the writer, and a keeper that signs a wrong payload writes a wrong balance. (b) Under contention, every increment is a retry; a counter type would remove that cost, but it is a payload and type question (0.1.3.3.2), not a model question. Draft 24 must therefore reserve the condition kind and the rejection of unknown kinds, and may leave the predicate language to a later document, with the determinism requirement of D36a applied to it.

**Example: a transfer, one range R.** A at 1.4.2 is at version 7, balance 100. B at 1.4.3 is at version 4, balance 30. Request: conditions "version(1.4.2, 7)", "version(1.4.3, 4)"; two members; tag T = (R, r); group digest G.

```
pos 51  version 1.4.2 #8  active  keeper K_A  payload{bal:90}
        group(T, 1, 2, G, last member)
        causes: 1.4.2#7 (version before), 1.4.3#4 (condition)
        height 1+max(h(1.4.2#7), h(1.4.3#4))   signatures: K_A
pos 52  version 1.4.3 #5  active  keeper K_B  payload{bal:40}
        group(T, 2, 2, G, last member)
        causes: 1.4.3#4 (version before), 1.4.2#8 (member before)
        height 1+h(1.4.2#8)                    signatures: K_B
```

At the admissible cut R=50 the visible state gives 100 and 30. At R=52 it gives 90 and 40. R=51 is not complete, so no query reads it. The sum is 130 at each admissible cut.

---

## 2. Two ranges: what draft 24 must contain, and must not forbid

No protocol now. Four things must be in the text, because each is a byte or a definition that cannot change later.

1. **The group tag names a range** (D50, item 1). Thus one tag can later name one step of several ranges, and a record of range S can name a group of range R without a new field.
2. **The completion mark** (D50, item 5), with the rule that an unknown mark is rejected. Draft 24 has "last member" only. A later draft adds "commit record": the group is written, and it becomes visible when a named record of a range is held. This is the whole of prepare and commit, and it needs no new state of a version.
3. **Visibility is a property of the cut, not of a version** (D44a, D45). This is the state "written and not yet visible" that prepare needs. Draft 24 must not define visibility by the state of D5, and must not add a state "prepared" to D5.
4. **D51 (reserve).** "A group of draft 24 has members of one range only. This is a limit of this draft, and not a part of the definition of a group. A later draft can permit a record that names a group of a different range, a completion mark of a different value, and a record that ends an incomplete group without making it visible (abort). No rule of this document forbids these."

Also: D24 must not be read as forbidding a record after an incomplete group; the home range must reject a handoff record of an entity while a group of that entity is incomplete (one sentence in D42); and 0.1.3.3.4 must be free to require that an incomplete group is either completed or truncated at recovery. Nothing else is needed now: prepare, commit, abort and recovery are records and protocol, and the format above already carries them.

---

## 3. What a signature covers (D30)

**It is a fault, for a version and for a disposition record.** The height is a function of the causes (D43), so the freedom is really over the causes. A home range can, without breaking any signature: cite a different "reserved" record for the row "activate" of D24, and so attach a participant by a reservation the signer did not choose, and consume a hard-limit slot (D37); add causes of other ranges, and so raise the height and force every proof of that record to carry a larger cut (a cost attack, and it changes the cut that D29, case 3, and D32 test); or drop a cause that a condition of D50a named, so that no reader can audit the condition. Two records with the same signed bytes and different causes are both valid and are different records. The signer authorized a statement; the range stores a different one.

**New rule, D30.** Replace the first two rows:

| A version | The identity digest of the entity, the header of the version (with the group mark), the causes, and the height |
| A disposition record | Items 1, 2, 3 and 5 of D33, the purpose, the digest of the record before it, the causes, and the height |

Add: "A range adds no cause that a signature of the record does not cover, and removes none. A record with a signature that does not cover its causes and its height is not valid. This rule does not apply to a record with no signature: an automatic record of D36a is a record of the range, and D36a and D43 fix its causes."

**Why a signer can know the value.** Every cause is a record that already exists, or an earlier member of the same group whose bytes the writer has fixed. The writer holds them, because it must give them to the range with their proofs. The height is 1 plus the largest height of the causes: arithmetic on values the writer holds. The one value the writer cannot know is the position, and the position is not signed and not covered. This is why a cause reference must be by digest, with the position 0 for a member of the same group (D43, and item 1 of section 5 below). Without that, signing the causes of a group member would be impossible.

---

## 4. Time

**Yes: time as an item of the input is the right smallest change, and it belongs in draft 24.** Not an expiry rule — only the item and the record. The reason to do it now is not liveness alone: a tick is a record, and it enters heights, cuts and proofs. If it is added after records are stored, the record set of a log and the computation of every proof change; and the atomic step of D50 has no bound without it.

**D36a, item 4 (new).** "A tick. A tick asks the range to add one tick record. A tick record gives a whole number, which is larger than the number of the last tick record in its log. The first tick record gives 0 or a larger number. A tick record is not a record for an entity, so D22a does not apply to it."

**D43, new row.** "A tick record: the version of its root type (a root record); and the tick record before it in this log, if there is one." Thus D43 keeps its rule that each record that is not a root record has one cause or more, and INV-DM6 keeps its reason.

**D52 (time).** "A rule of this document that reads time reads a tick record that the range holds. No rule reads a clock. The number of a tick record is a claim of the range that wrote it, and not a proof of real time. An order of time between two ranges exists only where a record of one range cites a tick record of the other as a cause."

**What stays deterministic.** The tick is an item of the input, so it is in the log, so the next state is still a function of the state and the next item. Two nodes with the same input write the same tick at the same position. The requirement of D36a stays as it is, and reads: the access decision and the test of a signature use no clock and no node identity; a tick record that the range holds is one of the records that it holds, and one of the records at or before the cut for D46. Requirement on 0.1.3.3.4: the nodes of one range get one order of the input, ticks included. A bound between ticks and real time is a liveness assumption of that specification, and no rule of this model uses it. Expiry of a reservation, of a "ready" record and of an incomplete group can then be written in draft 25 as rows of D36 and D24, with no change of any stored byte.

---

## 5. Other things to fix before the byte form (one line each)

- **D43**: the form of a cause reference — digest, plus range and position, position 0 for a same-group member; every stored record holds causes.
- **D30**: one canonical form of the signed bytes, with a mark for the record kind and for the signing scheme; a later change breaks every stored signature.
- **D4**: every header carries a format mark and a length or item count, so a later header item does not move old bytes; and the rule "an unknown mark or kind is rejected".
- **D7, D8**: the leaf list of the identity digest is frozen by D8; decide now whether it is extensible, because section 15, item 12 (a mutable type reference) would otherwise break every identity digest.
- **D13, D18, D18a**: the largest rank, the genesis set, its byte form and the type-making marks are inside identity records and cannot change later.
- **D2, D3, D20**: the total order of components, the `~` mark and the length of the random link component are inside every address and every identity digest.
- **D9, D4, D40**: the payload digest must cover a payload encoding mark, or a later encoding change breaks every header digest, which erase keeps.
- **D44**: the form and the width of a range identity and of a position; heights and positions need an unbounded or generous encoding.
- **D33**: reserve a group mark item in a disposition record, or an atomic attachment across ranges later needs a new record format.
- **D42**: reserve one item in a handoff record for the state of an incomplete group; a move during a prepare must be expressible.
- **D50a**: the kind mark and the length of a condition, as above.

---

## 6. What not to change

- **One group record that holds several versions.** Breaks D4, D6, D6a, D15, D40, D30 and section 11.
- **A state "prepared" or "pending" in D5.** Breaks the table of D24, item 1 of D39 and INV-DM4. Being written and not visible is a property of the cut (D44a), not of a version.
- **A "transaction" link or entity.** It needs a rank, signers, dispositions and its own home range; it cannot be atomic with its members, and no rule could enforce the group from a payload.
- **A wall clock, a global timestamp, or time inside the access decision.** Breaks the determinism of D36a and D46. Use the tick record.
- **A content-predicate language or a counter type now.** The language is a specification with the determinism requirement of D36a; the counter is a type question (0.1.3.3.2). Reserve the condition kind; do not define the language in the model.
- **Groups over two ranges now.** The protocol belongs to 0.1.3.3.4; only the reserve of D51 belongs here.
- **Removing causes or heights to save bytes** (section 15, item 8). Breaks INV-DM6, REQ-DM3, the held cut and the induction of D32. The cost is real; measure it, do not remove it.
- **A mutable signer list (D25) or a mutable type reference (D7)** to get schema change. Both are inside the identity digest of every stored record. Use "replaces" (D32), and answer section 15, items 11 and 12, as design questions.
- **Two home ranges for one entity, or a write by a range that is not the home range.** Breaks INV-DM5, D21, D22a and the reason for one log.
- **Snapshot isolation levels, a query language, or an aggregate/aggregate-root entity.** These belong to 0.1.3.3.7 and 0.1.3.3.2. D50 gives the one thing the model must give: which changes occur together.
- **Encryption or a class of data a host cannot read** (section 15, item 9), in the same draft. It changes D8, D14, D36a item 1 and every proof; it is a separate decision.

**Where I am not sure.** (a) Whether the group digest is worth one digest per member: a tag with ordinal and count only is cheaper, but then a signer cannot see the other members, and a transfer's debit signer would authorize a credit it never saw. I judged that insufficient. (b) The interaction of D44a with D29, case 3, and D32: I gave the maximum-closure argument, but no model checker has run on it, and the models of the front matter contain none of these rules. (c) Whether conditions should also be testable by a receiving range. I chose no, to match INV-DM3; the cost is that INV-DM8 is a claim about one range, and the founder should see that stated.