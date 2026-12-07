## Findings

1. **D42 with D36a — MAJOR.** A range that became home by handoff is not required to hold the inherited address list before making the next handoff. Consider A→B→C. B may receive the first handoff record and its causes without taking the separate list item. If B creates no links, D42 does not require B to obtain the list before handing the entity to C. B then cannot compute, validate, or supply the full list for its outgoing handoff. This also conflicts with D36a’s claim that record validity is a function of the range state.  
   **Smallest sound fix:** require the current home range to hold the full inherited list before it may add either a first link below the entity or another handoff record. Require the next home to take that list before exercising either authority.

2. **D42 with the definition of digest — MAJOR.** Equality of digests is not stated to bind a digest to one input. Suppose the true list is `L`, but a smaller list `L′` has the same digest. The handoff is valid because its digest is the digest of `L`, while D36a also lets the new range take `L′` because its digest matches. The new range can then reuse an address omitted from `L′`, breaking D1. D8 requires resistance to guessing hidden leaves, but neither D8 nor section 14 requires collision resistance or states a no-collision abstraction.  
   **Smallest sound fix:** require collision-resistant binding for every digest used as a commitment, and state that the logical invariants are conditional on no relevant collision. A formal model may represent this as an ideal, collision-free digest assumption. No particular hash function need be named.

## Section 16 answers

- **OpenAI, no finding:** answered; no change was needed.
- **xAI finding 1:** **NOT completely answered.** The cumulative content rule is correct, but list possession across a second handoff and digest binding remain incomplete.
- **xAI finding 2:** answered completely. The D14a addition resolves the root-type/“any object” conflict and remains consistent with D17 and D18.
- **xAI finding 3:** answered completely. The revised D42 correctly follows D43’s root-record exception.
- **Replacement rank row:** **NOT answered**, as the table itself says. It remains the disclosed design question in section 15 item 16; I found no resulting invariant failure.

The author was right to include the previous handoff’s list. Listing only links first committed during the current home tenure would lose addresses from earlier tenures. However, a range that became home by handoff cannot, under the present rules, always produce the list for its next handoff.

## Checks that are otherwise sound

- **D24 and D36:** I found no other reachable state without meaning, missing required transition, or permitted transition that breaks INV-DM2 through INV-DM5.
- **D38–D39 with D29:** Hard-limit reservations remain serialized by the participant’s home-range log. I found no cut at which a link is active above its hard limit.
- **Progress from inactive semantics to an ended version:** Once the home range holds the relevant cause, D36a requires D29’s automatic end. Nonacting or unreachable ranges and unusable signers are already disclosed protocol/design questions.
- **D25–D32:** Required signers and signature coverage are unambiguous and satisfiable, conditional on the delegated key rules and genesis assumptions.
- **INV-DM1:** Strictly decreasing positive ranks prevent cycles and unbounded participant-link chains.
- **D43, D44 and INV-DM6:** Every non-root record kind has a cause construction, root records are handled explicitly, and finite branching plus decreasing height gives a finite causal past.
- **D42, INV-DM5, D21 and D22:** Apart from the address-list transfer defect, handoffs form one causal chain. I found neither two authorized writers nor an entity without a defined home writer.
- **D46–D47:** Subject to the required total access-policy decision, the viewer view is a well-defined function of caller and closed cut.
- **Neighbouring definitions:** The D14a and root-proof changes do not disturb rules that were sound in draft 21. The cumulative-list addition is also conceptually correct.

I could not assess the absent replication protocol, its required model-checking result, actual proof construction, genesis contents, access-policy implementation, or cryptographic implementation. The conclusions above are conditional on the explicit requirements assigned to those specifications.

OVERALL: SOUND_AFTER_CHANGES
