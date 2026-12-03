The four draft-11 answers in section 16 hold, and they do not revive the two-move home-range bug. The cause list is still contradictory in one ordinary transition, so the model is not yet safe to hand to a formalisation.

**1. BLOCKING — D36a item 4, D6a, D43.** A normal `reserved → accepted` record has no legal cause list once the link has a later active version.

D36’s row requires “the current version of the link is `active`” and “the first version of the link with the state `active` cites this `reserved` record”. D6a says that wherever a record uses “the current version”, that named version is a cause. D36a item 4 cites only “the first version `active` of the link” (plus the participant’s named version in the text under the table). D43’s later-disposition row allows those causes and then says the record “cites no other cause”, apart from the new-home handoff.

Concrete case. Participant `P` reserves while link `L` is proposed (`v1`). `L`’s home commits `v2` active, citing that reservation, then commits `v3` active (a normal change). `P`’s range holds `v3`. Item 4 applies: the named current version is `v3`, and the first active version is `v2`. Citing only `v2` breaks D6a. Citing `v3` as well breaks D43. Citing only `v3` breaks D36a item 4, which exists so the record proves that `v2` cites this reservation. The accept record cannot be committed. D39 item 2 keeps the link active on the old reservation, so the link is not dead, but this permitted step has no valid record.

Smallest fix: in D36a item 4, cite the first active version and, when it is a different record, the named current version of the link. D43 already picks up causes that D36a lists.

**2. MAJOR — D36a items 1 and 2, D6a.** A withdrawal in hand blocks the disposition that records the participant’s end, and the prescribed record is illegal.

Item 1 is first: a received withdrawal while the disposition is `reserved` or `accepted`. Item 2 is next: the participant is ended and the disposition is still `reserved` or `accepted`. Item 1 is a signature of the participant’s keeper (D33 item 6). D6a says a rule that uses a signature of a keeper is satisfied only if the named version is not `ended`. The named version is the ended one, so the item 1 record is not valid. The case still “applies”, and the range “adds no other record at that position”, so item 2 never runs.

Concrete case. `P` is `reserved` on a hard-limit link. `P`’s keeper signs a withdrawal. Before the range appends it, `P` ends. Every later position matches item 1, and that record is illegal. The sequence stays `reserved`. D38 still treats the effective disposition as `released`, so D39 does not keep the link active. D34 and D37 read the record, not the effective value, so the recorded disposition and the hard-limit count stay `reserved` for an ended participant.

Smallest fix: if the participant is ended, item 1 does not apply. Item 2 then writes the same value with no keeper signature.

**3. MAJOR — D42, D6a.** A handoff of an ended entity requires a signature the keeper rule rejects.

D42: “The current keeper signs” the handoff, with no exception for state. The named version of an ended entity is the ended version. D6a: a signature of a keeper is satisfied only if that named version is not `ended`. Erase does not need this signature (D30, D40). Move does. An ended entity cannot leave its home range. D15 still forces that range to keep the identity record for the life of the log.

Smallest fix: one sentence on D42. If the named version is `ended`, the keeper named in that version may sign the handoff, and this use is exempt from the D6a ended-version ban. Erase stays unsigned.

**4. MINOR — D32, D37, D36a item 3, D29.** A superseded link keeps its hard-limit slot.

D39 item 3 drops a link from the active set when an active “replaces” link names it as `old`. Nothing ends its version. D29’s two unsigned cases are participant-end and hard-limit item 2. D36a item 3 rewrites the disposition only when “the current version of the link is `ended`”. D37 still counts a current disposition of `reserved` or `accepted`.

Concrete case. Limit 1. `L1` is active and `accepted`. A “replaces” link of another type becomes active and names `L1` as `old`. `L1` is not active at the cut. Its disposition stays `accepted`. The D37 count stays 1, so no new link of that type can reserve. INV-DM4 stays true, because it counts D39-active links and compares them with the largest limit. The participant’s keeper can withdraw, and `L1`’s signers can end it under D28. Until one of them does, the slot is held by a link the model already calls inactive.

Smallest fix: add a D29 case for supersession (unsigned `ended` version citing the active “replaces” link), and let D36a item 3 also run when the link is superseded. The disposition then leaves `reserved` and `accepted`.

Section 16, row by row:

- Return named version. Answered. D6a case 1 ignores versions from an earlier tenure as home; if this tenure has no version yet, case 2 uses the version the return handoff cites. After A→B→A, a version B added is the one cited. D36’s “largest version this range holds” matches that result, because version numbers only increase and a valid handoff cites the latest.
- Handoff chain, and erase or handoff as the first record of a new home. Answered. D42, the D43 handoff row, and the “first record in a new home range” row agree. The incoming handoff is the previous one, so the extra citation is the same record. INV-DM5’s “no handoff in the cut ⇒ first home range” covers the first handoff, which has no predecessor.
- Disposition cites the participant’s named version. Answered for that version. The text under D36a requires it for items 1, 4, 5 and 6, and the D43 later-disposition row takes causes from that text. The same “no other cause” sentence is what makes finding 1 illegal. It does not forbid the participant cause.
- Ended link versions only in items 3 and 6. Answered. Item 5’s rows require the link to be `proposed` or `active`. Item 3 and item 6 are the rows that run when it is `ended`.

Sound:

- INV-DM1. A participant link’s rank is checked against its committed identity (D14) and is strictly smaller (D13); D11 forbids a self-address; D3 fixes address kind. Chains are bounded by the largest rank.
- D24. The three version states and the seven rows cover object creation, link proposal, activate, cancel, change, signed end, and end-by-cause. No row produces a successor of `ended`.
- INV-DM4, as written. Each hard-limit reservation is atomic with the D37 count and is admitted only when the count is below that link’s own limit. Links whose limit is at most `t` number at most `t`, including after releases. Every D39-active hard-limit link is in that set, so the active count is at most the largest limit among them. D38 drops activeness as soon as the participant is ended, without waiting for the disposition write.
- D29’s two cases cover D39 items 2 and 4. The home range, or the signers under D28, can end the version. There is no hard-limit state in which the link is D39-active above the limit, and no state in which nobody is allowed to move a proposed or active link. The model does not force the home range to append the D29 version; that duty belongs in the replication protocol (section 15, item 2).
- D25–D28 and D32. Each consent rule yields a non-empty signer list; a threshold larger than the list means every signer; the end rule selects at least one signer; a missing replacement rule rejects the “replaces” link. One signature of an identity meets every requirement that names that identity.
- D43 genesis and INV-DM6. Root records have height 0 and no causes. Every other first record cites records that already exist (type, anchor, participant identity, link version, ready). Height decreases along causes. Direct mutual citation between an end-by-cause version and a disposition does not arise: item 3 runs only after an ended link version exists, and D29 runs only while the link version is active.
- D42 and INV-DM5. Ready gives no write. One handoff names one new range, cites the previous handoff when there is one, and after it only the new home adds a D22a record. A closed cut contains a handoff only together with its predecessors. An existing entity has one writer.
- D46, D47, D47a. Given the access decision, both views are fixed by induction on rank. Participants have strictly smaller rank, so same-rank links do not depend on each other. Covering roles are a precondition; “can be hidden” roles are the only ones omitted.

Could not assess: the three explicit-state models (not in the material; the two-move claim was not used). Which defects were introduced in draft 4, as opposed to merely still present. Specifications 0.1.3.3.1 and 0.1.3.3.3 through 0.1.3.3.7, including whether every address has a first home range, how a device that is offline allocates a link component, and when keys of an ended identity stop working. Whether “holds with its proof” is part of the log or extra-log replica state; that choice belongs to replication, and the committed record does cite the version it used.

OVERALL: SOUND_AFTER_CHANGES