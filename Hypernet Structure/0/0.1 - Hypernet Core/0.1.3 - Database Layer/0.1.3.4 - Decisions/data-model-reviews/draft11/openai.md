1. **BLOCKING — D6a, D36a, and D43 impose contradictory cause requirements.** D6a says, “The record cites the named version as a cause.” D36a cases 1, 4, 5, and 6 use the participant’s named version to validate its keeper, state, policy, or item 5. But D43 says a later disposition record cites the previous record and D36a’s listed causes and “cites no other cause,” except the handoff. For example, `refused → accepted` must use the participant’s named version, while D36a lists only the link version as an additional cause; no record can obey both rules. The smallest sound fix is to add the named participant version to D36a whenever participant state, policy, or keeper authority is used, and remove or qualify D43’s “no other cause” prohibition. Consequently, section 16’s claim that the first disposition after a move can now obey all cause and signature rules is **not fully answered**.

2. **BLOCKING — D6a can roll authorization back when an entity returns to a former home range.** Case 1 selects “the last version of the entity in the log of the range” before considering the version cited by the handoff. Suppose A stored version 1 with keeper K1, the entity moved to B, B committed version 2 with keeper K2, and B handed it back to A. For A’s first new record, case 1 selects version 1 rather than the handoff’s version 2. D6a then lets K1 authorize an active-to-active version even though version 2 names K2. The smallest sound fix is to let case 1 select only versions committed during the current home-range tenure—after the handoff that most recently made the range home—and otherwise use the handoff-cited version before any historical local version.

3. **BLOCKING — D43 does not establish the handoff chain asserted by INV-DM5.** INV-DM5 says each handoff “cites, through its causes, the handoff record before it,” but neither D42 nor D43 requires this. After A hands an entity to B, B can immediately hand it to C; B’s handoff cites the ready record, the unchanged entity version, and disposition records, none of which need cite A’s handoff. The two handoffs can even have equal heights. A closed cut can therefore contain B’s handoff while omitting A’s, showing B writing when the cut says A was still home, or can contain two largest-height handoffs so that “the handoff … that has the largest height” is not unique. D43 also omits erase records and handoff records from “the first record in a new home range,” so those records can appear in a closed cut without the handoff granting authority. Require every handoff to cite the immediately preceding handoff, if any, and require the first record of every D22a kind at a new home range—including erase and handoff records—to cite the handoff that granted authority.

Section 16’s other seven answers address their stated findings in their narrow terms. The named-version ordering is deterministic, ended versions can be cited, disposition item 5 now has a value, withdrawal replay is prevented by binding the preceding-record digest, `accept again` is an input, INV-DM5 now identifies the new range, and D42 ties `ready` to the entity while requiring distinct ranges. Findings 2 and 3 show that those local fixes still break neighboring rules.

Sound: D24 has no uncovered entity-state transition; every required D29 end is permitted by its `active → ended` row.

Sound: D36’s terminal states and withdrawal/accept-again transitions have defined meanings apart from the cause contradiction above.

Sound: D37–D39 do not permit an active hard-limit link without a serialized reservation, and withdrawal or participant end makes it inactive before the ending version is committed. D29 leaves the home range able to end it without a signature.

Sound: D25–D32 otherwise determine finite signer sets and signature requirements; no independent ambiguous or inherently unsatisfiable signature rule was found.

Sound: INV-DM1 follows from the strictly decreasing positive ranks, so no participant cycle or unbounded link chain remains.

Sound: INV-DM6’s finite-past argument is valid for a correctly specified finite cause list.

Sound: D46–D47 define a deterministic viewer view once the external access-policy decision is supplied; rank order resolves participant membership before dependent links.

I could not assess protocol liveness, key validity and loss, access-policy decisions, proof verification, or enforcement under failures because their specifications were not provided. I also could not identify which defects were introduced specifically by draft 4 because no draft-4 text or diff was supplied. The cited model-checking result was not available and was not relied upon.

OVERALL: NOT_SOUND