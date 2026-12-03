1. **BLOCKING — D40 destroys link-type rules that later records still require.**  
   D40 says an erase record “removes the payload of each version.” The rules in D17 belong to a version of a link type and are not among the retained header or identity-record fields. If type `T` is ended and erased while a link referring to `T` remains proposed or active, ranges can no longer determine its signature rule, end rule, hard limits, participant constraints, or covering roles. D18’s promise to keep each type version does not help because D40 leaves that version without its payload. This makes D24, D27-D29, D36-D39, and D47 impossible to evaluate. Smallest sound fix: exempt the D17 rule data of referenced type versions from D40 and retain it for the life of the log.

2. **BLOCKING — D36a can require an invalid withdrawal after a participant ends.**  
   D36a gives withdrawal case 1 priority over participant-ended case 2. Its later text says case 1 uses the participant’s keeper and cites the named participant version. D6a says a keeper-signature rule is satisfied only when that named version is not ended. Concrete case: an accepted participant’s keeper submits a withdrawal; before the disposition record is added, the participant’s ended version is committed. Cases 1 and 2 now both apply, but case 1 must run first and cite the ended named version, making its keeper signature insufficient under D6a. Case 2 cannot run. Smallest sound fix: put case 2 before case 1, or make case 1 conditional on the named participant version not being ended.

3. **MAJOR — D43 does not completely incorporate the draft-11 disposition-cause fix.**  
   D6a and D36a require first disposition records from cases 5 and 6 to cite the named participant version. However, D43’s row “A first disposition record” requires only “The version of the link that D36a gives.” The later-disposition row explicitly imports all D36a causes, but the first-record row does not. Consequently, section 16’s third answer is incomplete and a formal modeler cannot tell whether D43 is exhaustive or D36a adds an unlisted cause. Smallest sound fix: make the first-disposition row require the link version and every additional cause specified by D36a, except the nonexistent preceding disposition record.

4. **MAJOR — D45 and D47 disagree about which dispositions enter the viewer view.**  
   D45 defines visible state as the visible entities “and their attachments”; an attachment is only an effective disposition of `accepted`. D47 item 4 instead puts “the effective disposition” in the view whenever the link and participant are visible. For a visible pair whose disposition is `refused`, `released`, or `not known`, D45 excludes that disposition while D47 appears to include it. This changes query results and potentially reveals refusal state. Smallest sound fix: state explicitly whether item 4 includes only attachments or all effective dispositions, and align D45 and D47 with that choice.

Section 16 status:

- The return-to-an-earlier-range finding is answered by D6a cases 1 and 2.
- The handoff-chain and first-record finding is answered by D42, D43, and INV-DM5.
- The disposition-cause finding is **not fully answered**, as finding 3 explains.
- The erroneous reference to item 5 is corrected; only items 3 and 6 permit an ended link version.
- The added named-version rule also exposes the neighboring D6a/D36a conflict in finding 2.

Sound points:

- D11-D15 and bounded ranks establish INV-DM1; no remaining cycle or unbounded link-participant chain is apparent.
- Apart from finding 2, D24 and D36 define the examined state transitions without an evident violation of INV-DM2-DM5.
- D37-D39 serialize hard-limit reservations at the participant’s home range; no hard-limit-exceeding active state was found.
- D29 covers every loss of D39 item 2 or item 4 identified in the material. Supersession intentionally affects activity through D39 item 3.
- D25-D32 give determinate signer sets and thresholds, provided the referenced type rules remain available.
- D42 and INV-DM5 establish a single handoff chain and therefore a single writer after each handoff.
- Heights and finite cause lists support INV-DM6 once finding 3 is repaired.

I could not assess the omitted model, the future replication protocol, access-policy and key semantics supplied by other specifications, or whether any defect originated specifically in draft 4 because earlier drafts were not provided.

OVERALL: SOUND_AFTER_CHANGES