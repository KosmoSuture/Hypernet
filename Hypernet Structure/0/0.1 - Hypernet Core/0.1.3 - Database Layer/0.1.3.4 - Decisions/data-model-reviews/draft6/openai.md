1. BLOCKING — D14a does not preserve link-type conformance for a missing object participant. It checks only that “each participant that exists has a type that the role permits.” A link can therefore name a nonexistent object under a role that permits only `Person`, become active, and later have an `Invoice` created at that address. The fixed role map then contains a participant forbidden by its link type, with no transition that invalidates or ends the link. Smallest sound fix: permit a missing participant only where the role permits every possible entity type; otherwise require the participant to exist and cite its current version when the link is proposed.

2. BLOCKING — D29 permits an unsigned end version to alter authenticated data. D4 puts the keeper, access policy and payload digest in every version header, while D29 requires “no signature” and constrains only the state and cause. A home range can consequently end a link while also replacing its access policy or payload digest without any authorized signer. This can alter disclosure and retained history. Smallest sound fix: an end-by-cause version must copy the keeper, access policy and payload digest from the preceding version; only its number and state may differ.

3. MAJOR — D36 can strand a valid reservation after a later active version. The `reserved → accepted` row requires “the current version of the link … cites this ‘reserved’ record.” Suppose active version 2 cites the reservation, but the link commits valid active version 3 before the participant processes version 2. Version 3 normally cites only version 2. Once the participant holds version 3, no D36 row permits acceptance, although D39 continues to treat the link as active using the reservation cited by the first active version. The reservation can consume capacity indefinitely without becoming an attachment. Smallest sound fix: use the same test as D39—require that the first active version cited the reservation and that the current version remains active.

4. MAJOR — D33 and D36 cannot represent the disposition that D16 promises for a nonexistent object. D36 permits `not known → refused` when the participant does not exist, but D33 requires every disposition record to give “the number of the version of the participant whose access policy the range used.” No such version exists. Smallest sound fix: allow a distinguished `none` policy-version value only for a refusal concerning an absent participant, and define that case explicitly in D36.

5. MAJOR — D28 does not require a nonempty end-signature set. It says the type specifies “which signers must sign,” but unlike D27 it gives no lower bound. An explicit rule selecting no signers would permit an ordinary unsigned end, contradicting D29’s statement that its two cases are the only unsigned ends. Smallest sound fix: require every explicit end rule to select at least one signer from the link’s fixed signer list.

6. MINOR — D43’s cause table is incomplete for a `replaces` link. D32 requires the first version to cite “the current version of each identity” in its signer list, but D43’s `replaces` row lists only the old link’s type version. D32 still imposes the requirement when the document is read conjunctively, but D43 cannot serve as the claimed complete cause table. Smallest sound fix: add the current versions of all D32 signer identities to that row.

Section 16: the D14a answer is not complete because of finding 1. The D36 exclusivity fix works, but it leaves the neighboring transition defect in finding 3. The other eight listed draft-5 findings are answered by the cited draft-6 changes.

Sound:

- INV-DM1 follows from the strictly decreasing, bounded positive ranks of participant links; no participant cycle or unbounded participant-link chain remains.
- D37–D39 prevent an active hard-limit count from exceeding INV-DM4; withdrawal makes the link semantically inactive immediately, and D29 permits its end.
- Apart from D28 and the D43 omission, D25–D27 and D31–D32 give determinate, nonempty signer lists and a sound keeper handoff.
- D42 and INV-DM5 establish one writer at a time and retain a home range for every present entity.
- The root exception, heights and closed causes in D43–D44 support INV-DM6 and allow non-root first records to reduce to root records.
- D46–D47 define the viewer view deterministically by caller, closed cut and increasing participant rank.

I could not assess protocol liveness, including whether an unavailable home range can delay D29 forever; that belongs to the missing replication protocol. I also could not assess key-loss satisfiability, access-policy decisions, address/hash assumptions, or model-checking claims because the referenced specifications were not supplied. I could not identify defects introduced specifically by draft 4 because neither draft 4 nor a diff was provided.

OVERALL: NOT_SOUND