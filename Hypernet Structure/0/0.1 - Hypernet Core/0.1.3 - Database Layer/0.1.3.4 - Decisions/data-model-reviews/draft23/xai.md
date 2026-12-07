The argument in draft 23 for D42 is right. The list is a function of the range state. A stated collision-resistance requirement is enough. The order and the byte form fix one digest. Nothing in these edits disturbs a rule that was sound in draft 21.

OVERALL: SOUND.

## (a) Finding 1

The proof rule already gives the new home range every address. No new condition is required.

Take a handoff H committed by range A. By D36a item 1, a range that takes H takes every record at or before the smallest closed cut of H. By D44 that cut contains every earlier record of A's log. H cites the previous handoff of the same entity when one exists (D43). That previous handoff's own smallest closed cut is a part of this one, because this cut is a closed cut that contains the previous handoff. By induction, the proof carries every earlier home-range log, up through that range's handoff of the entity.

D42 defines the list as exactly the addresses of the first versions of links directly below the entity committed by those home ranges. Each of those first versions sits in one of those logs. The address is item 1 of the identity record (D7) and stays there after an erase (D15, D40). Records are clear text to a range that holds them (section 1). So the new home range can read every address from records it already holds, including when it never took the separate list item and has committed no link of its own.

The same set is obtained without tenure bookkeeping. Only the home range of the anchor commits such a first version (D21, D22a), and every such log prefix is in the proof. D42 then says each address once, in the address order of D2. Section 14 gives those bytes one form. The digest test is therefore a function of the held records, the fixed byte form, and the hash. That is the same shape as the other deterministic tests in D36a.

## (b) Finding 2

A stated requirement is enough. Finding 3 makes the list one byte string, so the hash receives one input and returns one digest. The remaining obligation is that no party can find a second input with that digest. D42 states it, says that D1 can fail without it, and section 14 places it on the hash function in 0.1.3.3.1 for every digest comparison. The obligation is satisfiable by a collision-resistant hash. This model already treats D8, the access decision, and REQ-DM3 the same way: the assumption is named, the failure is named, and the proof is not claimed here.

## (c) Finding 3

Answered. Each address occurs once, the order is the total order of D2, and 0.1.3.3.1 supplies one byte form. Those three facts give one input and therefore one digest. Link addresses under one anchor are not prefixes of each other, so the sort has no ties.

## (d) Neighbouring rules

The new paragraph agrees with D21, D22, D22a, D6a, D36a item 1, the handoff row of D43, and INV-DM5. Section 14's general collision-resistance sentence covers the digest comparisons in D14, D18, D30, and D42, and it leaves the hiding requirement of D8 in place. No rule that was sound in draft 21 is weakened.

## Section 16

| Row | Verdict |
|---|---|
| OpenAI finding 1 (major) | Answered. The proof carries the addresses. The "cannot compute" claim is false under D36a item 1. |
| OpenAI finding 2 (major) | Answered. Collision resistance is stated on D42 and on 0.1.3.3.1, with the D1 failure named. |
| xAI finding 1 (minor) | Answered. Uniqueness, D2 order, and one byte form are stated. |
| Rank of a replacement | Left open as section 15 item 16. The text does not contradict that item. |

## Checks 2–9

D24 and D36 are closed. Every state in the two tables has a meaning. Reservations for one participant are one step of one log (D36a, D37), so two reservations cannot pass one hard limit together. A link that D39 still calls active has an effective disposition of "accepted" or the cited "reserved", so it is inside the D37 count. A later withdrawal removes it from D39 at the cut that contains the withdrawal, even before the end-by-cause version. INV-DM2, INV-DM3, INV-DM4, and INV-DM5 stay true. D41 is already enforced for an ended anchor, because a keeper signature is satisfied only from a named version that is not ended (D6a), and the propose row needs that signature.

D39 with D38 and D29 does not leave a link active past a hard limit. When item 2 or item 4 of D39 fails, the link is not active, and D36a step 1 adds the end-by-cause version. A link that stays "proposed" can be cancelled by its keeper. The cases where no signer remains, or where a reservation waits because a home range does not act, are section 15 items 11 and 2.

D25–D32 assign one satisfiable signer set. "Anchor only", "each participant", and "named roles" each produce one or more identities. D26 makes the cited keepers exist. D27 and D28 accept a threshold of at least one, and a threshold above the length of the list falls back to every signer. D32 replaces that list with a finite non-empty list and does not also apply D25.

INV-DM1 holds. Along a chain of participant links the rank is a positive integer and decreases at each step (D11, D13, D14). An object has rank 0 and no role occurrences. D11 forbids a link as its own participant.

D43 has a cause row for every kind of record, and stacked rows accumulate. Every first record has a cause the committing range can hold: a root record with no proof, or a record already in its log or its input. Height makes the cause relation well-founded, so INV-DM6 holds. A closed cut shows only states the model allows. REQ-DM3 remains a requirement on 0.1.3.3.4, as section 1 and D44 already say.

D21 and D22 name one first writer. After a handoff there is still one home range (INV-DM5): the old range adds nothing further for that entity, and the new range adds a record only after it holds the handoff and its causes. The new paragraph makes the inherited address set available at that same moment, so the new range can reject a repeated child address before it commits one.

D46 and D47 define one viewer view for one caller and one closed cut whenever the access decision is the function D46 requires. Participants have a strictly smaller rank than the link, so the rank walk is well-founded. D47a is the same walk over versions.

Draft 23 adds no new defect. The recursive list, the computed list, and a taken list item agree in every state the hash requirement allows.

## What is sound

- D1–D9, addresses, versions, and the identity digest, including the named-version rule in D6a.
- D10–D23 and INV-DM1: role maps, rank, home range, and anchor.
- D24–D32: entity states, signers, end-by-cause, keeper change, and replacement, including the rank induction for "superseded".
- D33–D39 and INV-DM2, INV-DM3, INV-DM4: one disposition sequence, automatic records, effective disposition, and activity.
- D40–D42 and INV-DM5: end, erase, and a single home range, including the draft 23 list.
- D43–D45 and INV-DM6: causes, heights, and closed cuts, with REQ-DM3 left to replication.
- D46–D49: viewer, history, and graph views.
- Section 14's division of obligations, and section 15 left open without making an invariant false.

## What I could not assess

I did not compare this text with the draft 22 file. I took the change record as the full diff. I did not run a model checker on the tables. Whether a protocol, a hash, or an access decision meets section 14 is outside this model, and the model already says it does not show those results. No open question in section 15 makes an invariant false.

OVERALL: SOUND
