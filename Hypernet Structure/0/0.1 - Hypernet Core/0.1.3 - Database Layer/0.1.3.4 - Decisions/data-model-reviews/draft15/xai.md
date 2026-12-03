Section 16: all five draft-14 answers meet the finding they name. The D24 and D36a edits leave holes beside the rules they changed (findings 1 and 2).

**1. BLOCKING — D32, the D24 activate row, and D29 case 3.** A replaces link that never becomes active under D39 still ends the old link for good.

D32 supersedes the old link when the cut contains a version with state "active", and it says this test does not use D39. The activate row says a later withdrawal does not make that version invalid. D29 case 3 then ends the old link because it is superseded.

Concrete case. One range is the home of P, of a healthy link L, and of a "replaces" link R whose role "old" is L and whose role "new" is P, with a hard limit. The log order is: P's disposition for R is "reserved"; P withdraws and the disposition becomes "released"; the range then commits R's first version with state "active", citing that "reserved" record. Every closed cut that contains R's active version also contains the withdrawal, so D39 item 2 is false at every such cut. R is never active under D39. D32 still supersedes L, and D29 case 3 ends L. L stays ended after R itself is ended by D29 case 2.

Smallest fix. Supersede L at a cut only when that cut contains a witness that R is active under D39 (R's first version with state "active", plus the disposition and participant records D39 needs). Any later cut that still contains that witness keeps L superseded after R ends. D29 case 3 uses the same test. A version with state "active" and no such witness does not supersede.

**2. MAJOR — D36a.** The next record is not determined, which falsifies the determinism sentence in that definition.

D36a orders "sequences of one participant" by link-type address, then link address, and says that two ranges with the same log and the same input add the same record. It does not order sequences of different participants. It does not say whether a lower item number beats a lower address. D29's unsigned end is a different record kind and is not in that order.

Concrete cases.
- One range is home of two participants, and item 3 is due for both because one link has ended. Nothing picks which disposition is the next log record.
- Same participant, limit 1. Link B (higher address) is "accepted" and its version is "ended", so item 3 is due. Link A (lower address) is "not known", still "proposed", and the count is 1, so item 5 does not apply and item 6 does. If the range handles the lower address first, it writes "refused" for A and only then releases B. Hard-limit "refused" has no exit, so A can never be reserved. If B is handled first, the slot is free and A can be reserved.

Smallest fix. Among every sequence where some item applies, choose the smallest item number. Break ties by participant address, then link-type address, then link address. On a range that is also the link's home, put a due D29 end in that same order at a stated place.

**3. MINOR — D14a.** The type check has no meaning for a root-type participant.

D14a: "each participant has a type that the role permits." D18: a root type has no type reference. D18a makes a root type a type, and D19 allows a link type as a participant. A role whose permitted list is a list of types cannot be evaluated when the participant is a root type.

Smallest fix. For that check, a root type is permitted when the role's list contains its address. "Any object" already covers an object root type.

**4. MINOR — D43, row "A version active after proposed".** The cause is defined in terms of the version being defined.

That row requires "each reserved record of D39, item 2". D39 item 2 is a cut condition whose reserved record is "the record that the first version active cites".

Smallest fix. Cite the "reserved" records required by the D24 activate row, one per hard-limit participant.

What is sound.
- The five section 16 rows do answer the draft-14 findings: permanence of supersession, activate judged from cited "reserved" records, D18a for erase, D2's address order, and a D48 node for an object address with no object.
- INV-DM1 holds: D11, D13 and D14 make participant-link rank a strictly decreasing positive integer, so there is no cycle and the chain is at most the largest rank.
- I do not find a D24 or D36 transition that breaks INV-DM2, INV-DM3, INV-DM4 or INV-DM5. A D39-active hard-limit link still has a "reserved" or "accepted" disposition, and those records are serialised on the participant's log.
- A hard-limit link is not left neither active nor ended with no actor: once D39 item 2 is false, D29 case 2 lets its home range end it. The void "replaces" case wrongly ends the old link.
- D25–D28 and D32 give a finite signer list. While those identities can sign, the counts in D27 and D28 can be met. D31 is an extra pair of signatures on an active version.
- D43's other rows, D44 and INV-DM6: every listed first record has a finite cause set, height drops, and a closed cut contains the causes it needs.
- D42 and INV-DM5: handoffs of one entity form one chain, a "ready" record adds no writer, and a closed cut has one home range.
- D46 and D47: for a fixed access decision, the viewer view is a function of caller and closed cut. Rank is strictly lower on participant links, so the rank sweep is well-founded.
- D18a makes "type" fixed from the first version, so D4 and D40 have one erase effect.
- D2 is a total order of addresses if the component order in 0.1.3.3.1 is total.

I could not assess 0.1.3.3.1 through 0.1.3.3.7, the model-check programs, or drafts 1–14. The document itself says those programs use one participant and omit later link versions, erase, and "replaces" links, so they do not cover finding 1. I did not treat section 15 as defects. INV-DM4's use of the largest hard limit among the counted type versions is consistent with D37; I am not calling it a hole.

OVERALL: SOUND_AFTER_CHANGES