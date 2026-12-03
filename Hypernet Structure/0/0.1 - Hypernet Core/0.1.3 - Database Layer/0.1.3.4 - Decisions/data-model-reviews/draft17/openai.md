1. **BLOCKING — D32 does not define the signer list for all permitted “replaces” links.**  
   D32 refers to “the old link,” but it only says the standard type has roles `"new"` and `"old"`; it does not require exactly one `"old"` occurrence. D17 otherwise permits a role to have any finite occurrence interval. A replaces link with two old links whose type versions give different replacement rules therefore has no defined signer list. Separately, D32 permits a replacement-rule “list” containing the same identity more than once, unlike D25, which explicitly removes duplicates. D27 then cannot determine whether that identity counts once or multiple times.  
   **Smallest sound fix:** Require exactly one `"old"` occurrence for a replaces link, or explicitly define how rules from multiple old links combine. Also require the replacement-rule identities to be unique or apply D25’s deduplication rule.

2. **MAJOR — D36a gives contradictory ordering for keeper inputs.**  
   D36a says, “An input of a keeper is item 1” and that inputs are processed “in the order in which it received them.” Later it says an input is either a withdrawal or `"accept again"`, while `"accept again"` is handled by item 5. The selection algorithm chooses the smallest item number first. If an `"accept again"` for one sequence arrives before a withdrawal for another, FIFO requires the acceptance first, but the numbered ordering requires the withdrawal first. The next record is therefore not well-defined.  
   **Smallest sound fix:** Put all eligible keeper inputs in one FIFO priority class ahead of automatic changes, then apply the withdrawal or accept-again transition appropriate to that input. Define when a queued input that has become stale is rejected.

3. **MAJOR — D29 and D43 do not determine causes when one numbered case has multiple witnesses.**  
   D36a and D43 cover “more than one case,” and D43 expressly covers multiple records for case 2. They do not cover multiple witnesses inside cases 1 or 3. If two participants have ended, case 1 says to cite “the end version of the participant,” without identifying which one. If two active replaces links name the same old link, case 3 says to cite “the ‘replaces’ link,” again without choosing one. Different replicas can consequently construct different ended versions despite D36a’s deterministic-order claim.  
   **Smallest sound fix:** For each case, select the witness deterministically, for example by participant or link address, and require exactly that witness’s causes. Alternatively, define a sound all-witness rule and its cut semantics.

Section 16 assessment:

- Row 1 is answered. D44 defines “part of” and the smallest closed cut, and D32 uses the defined relation. I found no neighboring contradiction.
- Row 2 is answered only for a single selected replaces link. It is **not fully answered** because D29 and D43 do not select among multiple qualifying replaces links.
- Row 3 is **not fully answered**. It orders competing ended links, but not multiple witnesses within cases 1 and 3, and its keeper-input ordering is contradictory.

Sound checks:

- I found no D24/D36 transition that breaks INV-DM2, INV-DM3, or INV-DM4 apart from the ordering ambiguities above.
- D38–D39 do not permit a hard-limit excess: reservations are serialized at the participant, and an active link must retain its cited reservation or an acceptance.
- I found no model-internal state in which an inactive current-active link has no authorized writer: D29 permits its home range to add an unsigned end version. Protocol liveness is separate.
- D25–D31 give determinate signature requirements for ordinary links; the defect is confined to D32 replacement signers.
- INV-DM1 follows from the strictly decreasing positive ranks.
- D42 and INV-DM5 maintain one home range through a causally chained handoff.
- D43–D44 give finite causal pasts and satisfiable first-record cause chains, assuming the externally defined root records exist.
- D46–D47 define the viewer view as a function of caller and closed cut; rank ordering ensures participants are considered before links.

I could not assess the replication protocol, model-checker results, key lifecycle, access-policy decision, root-record bootstrap, or the actual standard link-type definitions because those documents were not provided. Draft 4 was also not provided, so I could not identify which defects it introduced.

OVERALL: SOUND_AFTER_CHANGES