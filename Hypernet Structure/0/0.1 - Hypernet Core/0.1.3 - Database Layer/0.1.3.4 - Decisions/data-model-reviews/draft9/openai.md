1. **BLOCKING — D25/D26/D43 do not define the snapshot used to compute signers.** D25 says signers are the participants’ current keepers “at the time of the first version,” while D26 and D43 require causes containing their “current version.” No cut or causal snapshot defines “current.” Concrete case: participant version 1 names keeper A; its range then commits version 2 naming B while another range constructs a link from version 1. It is undefined whether A or B must sign. A closed cause set can even include version 2 through another cause while the link explicitly cites version 1. Requiring globally freshest versions would be impossible for independent asynchronous ranges to verify. Smallest sound fix: define a creation cut from the causes, require every cited participant version to be current at that cut, and compute D25’s signer list from those exact versions.

2. **BLOCKING — D33 item 5 has no defined value for several D36 transitions.** Every disposition for an existing participant must name “the version of the participant whose access policy the range used”; only a refusal for a nonexistent participant may use `none`. But transitions such as `accepted → ended` because the link ended, or `reserved → released` because the keeper withdrew, do not use an access policy. A validator therefore cannot determine which version number is valid. Smallest sound fix: define item 5 per transition—for example, carry forward the previous record’s policy version when no new policy decision occurs, and use the explicitly current participant version when D36 tests the policy.

3. **BLOCKING — D35 and D43 disagree about the causes of later disposition records.** D35 requires every disposition record to cite a version of the link. D33 has no separate link-version field, so this citation must be among its D43 causes. D43, however, requires a later disposition to cite only its predecessor plus “the version of the link or of the participant that caused the change, if there is one.” For a keeper-signed withdrawal, no version caused the change, leaving D35’s required link version unspecified. Different implementations can select different versions or omit it. Smallest sound fix: give every D36 transition an exact cause rule, including the precise link version and participant version used to evaluate that transition.

4. **MAJOR — D30 is internally inconsistent about handoff signature coverage.** It says a handoff signature covers “Each item of the record,” then enumerates the entity, ranges, causes, and list digest. D43 also makes the height an item of every record, but height is absent from that enumeration. One verifier can treat height as signed while another can treat it as mutable. Smallest sound fix: explicitly include height in the signed handoff material, or replace “Each item” with an expressly exhaustive list that excludes it. This means section 16’s second answer is not complete.

Section 16:

- The `withdraw`/`accept again` distinction answers the first draft-8 finding without contradicting D36.
- The D30 answer is **not complete**, because handoff height coverage remains contradictory.
- Replacing the participant identity record with its first version answers the third finding and is compatible with D14 and D43.
- Limiting handoff causes to nonempty disposition sequences answers the fourth finding and is compatible with INV-DM5.

Sound points:

- Conditional on disposition-record validity being repaired, D24 and D36 contain no identified transition that violates INV-DM2, INV-DM3, or INV-DM4.
- D37–D39 conservatively retain reservations and prevent an active hard-limited link from exceeding the applicable bound.
- D11–D15 prove INV-DM1: participant-link ranks strictly decrease and have a finite upper bound.
- D42 gives only the named new range authority after handoff; the empty-sequence correction preserves one-writer handoff.
- The finite-height, finite-branching argument for INV-DM6 is sound once the disposition cause list is made exact.
- D46–D47 define a deterministic viewer view, assuming the delegated access decision is deterministic.

I could not assess the replication protocol, signature-key and access-policy rules, address/rank limits, model-checker results, or storage proofs because those specifications were not supplied. I also could not attribute defects to draft 4 because neither draft 4 nor a diff from it was provided.

OVERALL: NOT_SOUND