Findings: none.

Section 16:

- D44 fully answers the closed-cut defect. Root records satisfy the single definition of “at or before.” An ordinary record whose only additional cause is a root record can now belong to a closed cut.
- No remaining use of “at or before,” “committed before,” or log position incorrectly requires a root record to have a position or a committing range.
- D6a and D18 fully answer root-record selection. A held root record can serve as the named version without proof. The exception applies only while validating the root record itself.
- This works for a later version of a root type, a root type used as a participant, D33 item 5, the first handoff, and a “ready” record.
- The totality fixes for access decisions and signature tests are sufficient. Their listed inputs contain the state-dependent information used by D30, D36, and D36a. The signature itself is part of the record being tested.
- Range identity and position 0 make the D36a transition deterministic for nodes of one range, conditional on the required deterministic security functions and common input order.
- The four genesis conditions are sufficient here. Condition 4 expressly requires 0.1.3.3.6 to recognize the root keepers’ keys without an earlier identity record. Therefore the first later signed version, first handoff, or other signed step is possible. The keeper need not itself be a root record.
- The two “incomplete answer” rows are consequently answered.
- The replacement-rank question remains intentionally unanswered in section 15. It does not make a stated invariant false.
- Therefore none of the draft-20 findings remains unanswered.

Other checks:

- D24 and D36 form defined state machines. I found no permitted transition that breaks INV-DM2, INV-DM3, INV-DM4, or INV-DM5, and no automatic transition required by D29, D38, or D42 that their tables prohibit.
- A hard-limit link cannot be active above the limit. Activation causally contains its reservations, reservations are serialized by the participant’s home-range log, and D39 stops counting a link as active as soon as a required effective disposition ceases to qualify.
- An inactive link whose version remains “active” has a defined interim meaning. D29 requires its home range to end it after the relevant cause reaches that range. Delivery and failure liveness correctly remain replication obligations.
- D25–D32 define satisfiable signature sets. Key loss can make later action impossible, but that is the acknowledged section 15 question and does not contradict an invariant.
- Strictly decreasing finite ranks prove INV-DM1. No participant cycle or unbounded participant-link chain remains.
- D43 supplies a cause for every non-root record kind. Root records make every first logged record possible, and decreasing heights prove INV-DM6.
- D44’s closed-cut and smallest-cut constructions are consistent with root records being present at every cut.
- D21, D22 and D42 give each existing entity one initial or handed-off writer. The handoff chain prevents two home ranges at one closed cut.
- D46 and D47 define one viewer view for each caller and closed cut, conditional on the explicitly required total access decision. Rank order makes covering-link inclusion well-founded.
- I found no new defect introduced by draft 21.

I could not assess whether the replication protocol actually establishes REQ-DM3, whether the security specification satisfies its totality and bootstrap requirements, or the required model-checker result. Those are explicitly external obligations, not missing rules in this model.

OVERALL: SOUND
