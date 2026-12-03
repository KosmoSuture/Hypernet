Section 16, row 3 is not finished. Rows 1, 2, and 4 are. The disposition rule still does not pick a unique next record.

**1. D36a, D2, D37, REQ-DM1. BLOCKING.**

Section 16 says the order is “the address of the link type, and then the address of the link.” D2 defines only “address a is a prefix of address b.” That is a partial order. Sibling addresses are incomparable.

Concrete case. Participant P, one role, hard limit 1, count 0. Links `1.1.~aaa` and `1.1.~bbb` are both proposed, both name P, both are eligible for “not known” to “reserved.” Neither address is a prefix of the other. One execution reserves the first and then refuses the second, because D37’s count and the new record are one log step. The other execution reserves the second and refuses the first. Both obey the tables. The resulting active link differs. The sentence “two ranges that hold the same log and the same input add the same record” is false. The same gap hits item 2 when a participant ends and several sequences move in one step: the next position’s record is not unique even when the final values are.

Smallest fix. Define one total order on addresses (lexicographic on components; component order supplied by 0.1.3.3.1 and listed in section 14). In D36a, take the eligible sequences of that participant in that order, append one record, then judge the next sequence on the log that already contains it.

**2. D4, D40. MINOR.**

“An entity that is not a type” and “the entity is a type” decide whether erase deletes payloads. Section 2 defines “link type” and D18 names root types. Nothing defines “type” for an ordinary object type.

Concrete case. End the object type that documents use, then erase it. One reading keeps every payload (case 2). Another drops them (case 1). INV-DM1 through INV-DM6 do not read that payload, so either reading preserves the invariants. History at that cut is still not a function.

Smallest fix. In section 2: an entity is a type if it is a root type or a link type. Erase uses that test.

**3. D48, D16. MINOR.**

D48: each role occurrence is an edge “to the node of the participant,” and each entity is a node. D16 allows a role to name an object address where no object exists. That address is not an entity, so the edge has no target.

Smallest fix. A missing participant is a node that has only that address, with no version.

Section 16. Row 1 is answered: D4 and D40 use the same two cases, and erase still leaves the identity record, headers, and signatures. Row 2 is answered: the “ended by a cause” row cites the participant end (case 1), the disposition or end that makes D39 item 2 false (case 2), or the first “active” version of the “replaces” link (case 3); those causes sit above the previous version in height, and they do not cite this new version. Row 4 is answered: for an ended participant, D38 now maps “accepted” to “ended” when the role has a hard limit and to “refused” when it does not, which is what D36a item 2 writes; “reserved” maps to “released.” Adding that item-2 record does not change the effective value. Row 3 is not answered (finding 1).

Sound. D24: a link starts “proposed,” an object starts “active,” and no version follows “ended.” D36 with D36a items 1–6: each stored disposition has one next record or is terminal; item order settles withdrawal versus participant end versus link end versus accept. INV-DM4 holds for a single log when each reservation is checked against the prefix: the number of D39-active hard-limit links is at most the largest limit on the type versions those links name. D39 with D38 and D29: a hard-limit participant who has ended is not an effective “accepted,” so the link is not active and is not over the limit; the home range can end it by case 2, a signer can end it by D28, and the keeper of a “proposed” link can cancel. D25–D32: a well-formed signer list is non-empty, a threshold of 0 is excluded, “all” and “one” are the fallbacks, and keeper change and replacement cite existing identities. INV-DM1: participant-link rank strictly decreases, a link rank is at least 1, and an address cannot change from object to link. D43, D44, and INV-DM6: non-root records have a finite cause list, height falls, a root record can be added with height 0, and the first object, link, refusal, and “ready” records have causes that can already exist. D42, INV-DM5, D21, and D22: a closed cut has one home range; “ready” does not add a writer; after a handoff only the new range may add a D22a record. D46 and D47: for a fixed access decision, membership is fixed by induction on rank, because a covering participant has a lower rank.

Not assessed. The programs under `0.1.3.4 - Decisions/data-model-reviews/model-check/` are not in the material. The document says those models omit later link versions, erase, and “replaces.” Specifications 0.1.3.3.1 through 0.1.3.3.7 are not in the material, so an address order may already exist there and is not cited. Key loss for an ended identity is entirely in 0.1.3.3.6. Section 15’s open questions do not, on these rules, make INV-DM1 through INV-DM6 false.

OVERALL: SOUND_AFTER_CHANGES