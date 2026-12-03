1. **BLOCKING — D6a conflicts with D36/D36a for an ended remote link.**  
   D6a requires a named version from another range to “not have the state `ended`.” But D36 defines the current link version as the last proved version held, and D36a case 6 requires a first `"refused"` record to cite “the current version of the link.” If that version is remote and ended, the transition is required because reservation and acceptance are false, yet its mandatory cause is forbidden by D6a. The same tension affects terminal cleanup in case 3.  
   **Concrete case:** A participant range first learns of a link after its remote home range has ended it. Its disposition is `"not known"`. D36 requires `"refused"`, but no valid record can cite the ended current version under D6a.  
   **Smallest sound fix:** Explicitly exempt D36a terminal/refusal records from D6a’s non-ended restriction, and state that they cite the last proved version even when ended.

2. **BLOCKING — D36a cannot assign item 5 after a participant moves.**  
   In cases 5 and 6, item 5 is “the last version of the participant in the log of the range before the record.” After D42 moves a participant, its existing versions remain committed in the old range’s log. The new home range holds them through the handoff causes but need not have any participant version in its own log.  
   **Concrete case:** Immediately after a handoff, the new home range must add the participant’s first disposition record there. The participant exists, but there is no participant version in the new range’s log. Case 5 has no value for item 5; case 6 cannot use `"none"` because that is reserved for a nonexistent participant.  
   **Smallest sound fix:** Define item 5 as the latest participant version in the record’s causal home-range history, including the current version cited by the handoff, rather than the latest version locally committed by the new range.

3. **BLOCKING — D30 does not bind a disposition request to its predecessor, contrary to D36a.**  
   D30 says a disposition signature covers items 1–5 and the purpose. It does not cover any cause. D36a nevertheless says, “The signature of a withdrawal covers no cause other than the record before it,” and relies on predecessor checking to reject stale withdrawals.  
   **Concrete case:** For a non-hard-limit role, a keeper signs `"accepted" → "refused"` with purpose `"withdraw"`. The keeper later signs `"refused" → "accepted"` with purpose `"accept again"`. If item 5 has not changed, the old withdrawal signature can be attached to the new accepted record’s predecessor and replayed, because the signed fields are identical and the predecessor is unsigned.  
   **Smallest sound fix:** Make the signed disposition request cover the identity or digest of the immediately preceding disposition record. Apply the same binding to `"accept again"` requests.

4. **MAJOR — The `"accept again"` transition has no defined input condition.**  
   D36 expressly defines withdrawal as an input received from the keeper. It does not define an equivalent input for `"accept again"`. Yet D36a case 5 says the range performs the transition when the D36 row applies, while D36 requires the resulting record to contain the current keeper’s signature.  
   **Concrete case:** A withdrawal leaves a non-hard-limit disposition `"refused"` while the link remains active and policy permits acceptance. The table appears to require case 5, but the range cannot generate the required keeper signature, and the model does not say that receipt of a signed accept-again request is a prerequisite.  
   **Smallest sound fix:** Define `"accept again"` as a keeper input parallel to withdrawal, and make receipt of a valid, predecessor-bound request an explicit condition of case 5.

Section 16 assessment:

- The D6a answer is **not complete** because ended remote versions conflict with D36a.
- The item-5 answer is **not complete** because it has no value immediately after a handoff.
- The D35/D43 cause sets now agree, but the predecessor cause is not covered by the disposition signature.
- The D36a ordering answers the overlapping-row finding.
- D30 now covers the height of a handoff record.
- D42 now names the old home range.

Sound points:

- INV-DM1 follows from the strictly decreasing bounded rank.
- No permitted transition was found that exceeds the D37/D39 hard-limit accounting.
- D38 and D39 prevent a link from remaining active after a required disposition or participant ends.
- D25–D32 otherwise give determinate signer lists and signature thresholds.
- D42 plus its causal handoff rule gives one writer and no writerless post-handoff interval at a closed cut.
- D43’s finite causes and decreasing heights support INV-DM6.
- D46–D47 define the viewer view by induction on rank.

I could not assess the referenced specifications, the claimed model-checker results, protocol enforcement, or which defects were introduced by draft 4 because those materials and prior drafts were not provided.

OVERALL: NOT_SOUND