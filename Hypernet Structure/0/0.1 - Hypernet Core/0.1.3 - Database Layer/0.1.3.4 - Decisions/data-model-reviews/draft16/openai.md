1. **BLOCKING — D32 uses an undefined order on cuts.**  
   D32 says that closed cut B is “C or a part of C,” and that “each later closed cut contains B.” D44 defines closed cuts but never defines “part of” or “later.” For two cuts with different positions in different ranges, supersession—and therefore D39 activity—has no formal truth value. Define \(B \le C\) iff every range position in B is at or before its position in C, and use that relation consistently for “part,” “contains,” and “later.”

2. **MAJOR — D36a still does not define one next record for a range.**  
   It says that any permitted D29 end “comes before each record of this list,” but gives no order when two links can both end by cause. For example, two active links at the same home range can simultaneously lose required hard-limit dispositions. Either end record could be next, contradicting “two ranges that hold the same log and the same input add the same record.” There is also no selection rule when two withdrawals for the same predecessor arrive before either is committed; both pass the receive-time check, while the ordering chooses sequences rather than inputs. Extend the ordering to all D29 candidates, and define one deterministic pending input per sequence or a deterministic input tie-break.

Section 16:

- The never-active replacement finding is answered by D32, D29 case 3, and D43, subject to the missing cut-order definition above.
- The disposition-order finding is **not fully answered**: disposition sequences are ordered, but the newly preferred D29 records and multiple inputs are not.
- The root-type participant finding is answered by D14a without contradicting D17.
- The circular activation-cause finding is answered: D43 cites the reservations required directly by D24 rather than relying on D39.

Sound points:

- D24 and D36 define meanings for their listed reachable states; no permitted transition was found that breaks INV-DM2, INV-DM3, INV-DM4, or INV-DM5.
- D38–D39 prevent a hard-limit link from remaining active after a required disposition ceases to qualify; D29 then permits its recorded end.
- D25–D32 give determinate signer lists for the cases defined here; no internally unsatisfiable signature requirement was found.
- D3 and D11–D15 make participant-link chains strictly decrease in rank, so INV-DM1 has no cycle or unbounded chain.
- D43’s positive cause requirements are finite and compatible with INV-DM6.
- D21, D22, D42, and INV-DM5 leave the old range authoritative before handoff and the new range authoritative afterward; no two-writer or no-writer cut was found.
- Once the cut order is defined, D46–D47 give a rank-founded viewer view determined by caller and cut.

Could not assess the replication protocol or its model-checking claims, the key and access-policy rules delegated to 0.1.3.3.6, or the exact standard link-type constraints delegated to 0.1.3.3.2. Draft 4 was not provided, so defects introduced specifically by that draft cannot be identified.

OVERALL: SOUND_AFTER_CHANGES