1. **BLOCKING — D33 item 6 and D36 make signed re-acceptance self-contradictory.**  
   D36 says: “If the ‘refused’ record is a withdrawal, the current keeper … also signs the new record.” It also defines: “A withdrawal is a disposition record that has the signature of item 6 of D33.”  
   Concrete case: a no-hard-limit attachment is withdrawn (`accepted -> refused`), then the keeper later permits `refused -> accepted`. The required signature on the new `accepted` record makes that record a “withdrawal” under the definition. If the signature is not item 6, the record schema has no other place for it. The priority rule for withdrawals then has no unambiguous application.  
   Smallest sound fix: distinguish a withdrawal signature from a re-acceptance authorization signature. Define withdrawal by both its signed purpose and its target transition (`released`, `ended`, or `refused`), not merely by the presence of a signature.

2. **BLOCKING — D30 does not define signatures on disposition or handoff records.**  
   D30 says a signature covers “the identity digest and the header of the version” and tests key validity when the range committed “the version.” D33 says D30 applies to a disposition record, which has no version header, while D42 merely says the keeper “signs” a handoff record and never states what fields that signature covers.  
   Concrete case: a verifier cannot apply D30’s validity instant to a withdrawal record, and the stated model does not establish that a handoff signature binds the new home range, causes, or link-list digest. These signatures control disposition withdrawal and writer transfer.  
   Smallest sound fix: define signature coverage and key-validity time separately for each signed record kind. A disposition signature must bind items 1–5 and its purpose; a handoff signature must bind the complete handoff record and be valid when that record is committed.

3. **BLOCKING — D43 requires a non-addressable subrecord as a cause.**  
   The “First version of a link” row requires “the identity record of each participant link.” D7 defines an identity record as part of the first version, while causes are committed records with positions and heights. No rule gives the contained identity record its own position, height, or causes.  
   Concrete case: for a link whose participant is another link, a formalizer cannot construct the required cause or decide whether a cut contains it. This affects the core link-to-link feature and INV-DM1’s validation premise.  
   Smallest sound fix: cite the participant link’s first version, or rely on the already-required current version from D14a and its causal chain to the first version. Do not cite the contained identity record as an independent cause.

4. **MAJOR — D42 cannot move an entity that has an empty disposition sequence.**  
   D33 creates a sequence for every participant/link pair and D34 explicitly permits a sequence with no record (“not known”). D42 and D43 nevertheless require a handoff to cite “the last record of each disposition sequence.”  
   Concrete case: create a link naming an object, but add no disposition record for that object. Its sequence is empty. The object then cannot produce a valid handoff because that sequence has no last record.  
   Smallest sound fix: require the last record of each **non-empty** disposition sequence represented in the old home-range log. Empty sequences require no cause. This also gives the needed finiteness directly from the finite log prefix, without relying on D43’s unsupported statement that an entity participates in finitely many links.

Section 16 assessment: the D14a participant causes, nonexistent-object writer, D39 participant ending, “any object,” and D7/D8 leaf fixes answer their stated findings. The withdrawal answer is **NOT** complete because of findings 1 and 2. The finite-list answer is **NOT** complete because D42/D43 still quantify over empty disposition sequences.

Sound: INV-DM1 follows from the address-kind distinction and strictly decreasing bounded ranks.

Sound: apart from the signed-reacceptance defect, D24 and D36 provide defined terminal outcomes; an inactive active-version link can be ended under D29, while a proposed link can be cancelled.

Sound: D37–D39 do not permit an active-link hard-limit excess. Reservations are counted before activation, and release or participant ending makes the old link inactive before a replacement reservation can count.

Sound: D25–D32 give finite, nonempty signer lists and satisfiable version-signature thresholds. No other ambiguous required version signature is apparent.

Sound: D42’s handoff ordering prevents two home ranges from writing once record-signature semantics and the empty-sequence cause are repaired.

Sound: D46–D47 define the viewer view deterministically by caller, cut, visibility, rank, and covering roles.

I could not assess the claimed model-checker result, the referenced external specifications, protocol liveness, or cryptographic and access-policy behavior. I also could not identify which new defects were introduced specifically by draft 4 because neither draft 4 nor a diff was provided.

OVERALL: NOT_SOUND