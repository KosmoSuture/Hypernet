Section 16, row by row:

- **Replaces link never active by D39.** Not answered. D32 states the right gate, and D29 case 3 plus D43 then give a witness that does not meet that gate.
- **One disposition order.** Answered for two participants and two items. The new “D29 end comes first” sentence has no order of its own.
- **Root type as a participant.** Answered in D14a. It does not break D17: “any object” is “each object, of each type”, and a root type has no type, so only an address in the role’s list permits it.
- **Activation causes used D39.** Answered. The activate row cites the reserved records from D24. D39 item 2 only reads that citation afterward.

1. **D29 case 3 with D32 and D43 — BLOCKING.**  
   D32 supersedes a link only when some closed cut makes the “replaces” link active by all of D39. Case 3 then says the ended version cites “the first version ‘active’ of the ‘replaces’ link” and “each disposition record that item 2 of D39 needs”, and that “These causes make a closed cut at which the ‘replaces’ link is active.” That claim is false, and D24 forbids any version after “ended”, so a bad end is permanent.

   Concrete case. One home range. Type “replaces” has no hard limit and does not end when a participant ends (both allowed: D36 “or it does not”, D17 item 8). Link L is active. Link R (proposed) names L as “old”. Link R2 names R as “old” and is activated first; R2 is active by D39 (items 2 and 4 vacuous, item 3 true). R is activated at a later position in the same log. Every closed cut that contains R’s activation contains R2, so R is superseded at all of them and is never active by D39. Case 3’s witness for L is still only R’s first active version. Following that sentence ends L. D32 does not supersede L.

   Same false positive if the “replaces” type does end when a participant ends and role “new” is already ended when R is created: D43 puts that end version in every closed cut of R, so D39 item 4 never holds, while case 3 still cites R’s active version.

   Smallest fix: make the case-3 version valid only when its cited causes have a minimal closed cut at which all four D39 items hold for the “replaces” link. Cite the participant versions that item 4 reads. A same-log superseding link inside that cut makes the version invalid.

2. **D36a, the D29 sentence — BLOCKING.**  
   “A range adds one record at one position.” If the range is the link’s home range, “a version ‘ended’ by a cause (D29) that is permitted comes before each record of this list.” It also says two ranges with the same log and the same input “add the same record.” Several D29 versions can be permitted at once, and several cases can apply to one link. Nothing picks the record or the cause set.

   Concrete case. The range is home of links A and B. One participant end makes D29 case 1 permitted for both. Each replica can append a different link’s end version at the next position. Separately, one link can be under case 1 and case 3 together, or case 2 can be made false by two withdrawals; each choice is a different cause list, and D30’s signature rules do not apply to this version, so nothing else forces the bytes to match.

   Smallest fix: if several D29 ends are permitted, add the one whose link address is first under D2. If several cases apply, cite every applicable case. If several records make D39 item 2 false, cite each of them.

3. **D32, “part of” and “later” — MAJOR.**  
   Superseded at C means there is a closed cut B, “which is C or a part of C”, at which the “replaces” link is active. Section 2 does not define “part of”. The next sentences say “Each later closed cut contains B. Thus the link stays superseded, also after the ‘replaces’ link ends.” Cuts are not a total order. Closed cut B can contain the “replaces” activation while closed cut C contains a later record of the old link’s range and does not contain that activation. The definition says the old link is not superseded at C. The “each later closed cut” sentence says C contains B.

   Smallest fix: B is a part of C when every range’s position in B is at or before its position in C. Replace the “each later closed cut” sentence with: every closed cut that B is a part of also supersedes the link.

Sound, one line each:

- **INV-DM1, D3, D11–D15.** A participant link’s rank is checked against its identity record and decreases, so a participant chain is finite and cannot cycle.
- **D24.** Each version state has one next-step meaning; nothing follows “ended”.
- **D36.** Every disposition value has a closed set of exits; “released” and “ended” have none, and “refused” is final for a hard-limit role.
- **D39, D38, D29, liveness.** A version-active link that fails D39 falls under case 1, 2, or 3; a proposed link can be cancelled. No state is stuck with no permitted act. Under INV-DM4 a link is not active above the largest hard limit among the versions those active links refer to; a smaller number on one of those versions does not bind, and D37 matches that.
- **D25–D28, D31, D32 signers.** The signer list is fixed, non-empty, and recomputed from cited versions; a threshold of at least 1 can be met.
- **D43, D44, INV-DM6.** Every non-root record has a finite cause list, height drops, and append-only logs cannot close a cause cycle, so each finite set has a closed cut.
- **D42, INV-DM5, D21, D22.** At a closed cut the handoff chain names one home range; a “ready” record does not add entity records; before the first handoff the D21/D22 range is the writer.
- **D46, D47.** For one caller and one closed cut, membership is fixed by induction on rank, using the access decision of 0.1.3.3.6.
- **Section 16 rows 2–4.** The disposition order is total on (item, participant, type, link); a root-type participant is permitted only by address in the role list; activation no longer cites D39.

Could not assess: the programs under `0.1.3.4 - Decisions/data-model-reviews/model-check/` (this text only says they stop at the first active version and omit erase and “replaces”); specifications 0.1.3.3.1–0.1.3.3.7, including the bytes of the standard “replaces” type and key loss; drafts 4 and 15 themselves, so only section 16’s four answers were checked for regressions.

OVERALL: SOUND_AFTER_CHANGES