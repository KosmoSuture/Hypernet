The core graph model is coherent, and the new D32 argument is sound. Draft 18 still needs several localized changes before it is safe to hand to protocol and formal-model authors.

## Findings

1. **D36a and D43 — BLOCKING — automatic records are not deterministic.**  
   An automatic record must give a height larger than every cause, but no rule selects one height. Two replicas with the same state and input can choose different valid heights and therefore add different records at the same position.  
   **Smallest sound fix:** Set the height of every automatic record to `0` when it has no causes, and otherwise to `1 + maximum cause height`. If causes are represented as a list rather than a set, also require a canonical order and removal of duplicates.

2. **D44 and INV-DM6 — MAJOR — a finite record set can have an infinite log-prefix closure.**  
   INV-DM6 controls causal past, but D44 also imports every earlier record in every required log prefix. With infinitely many ranges, construct range \(R_i\) so that its position 1 cites position 2 of \(R_{i+1}\), while its own position 2 is the record required by \(R_{i-1}\). Every record has a finite causal past, but the smallest closed cut containing the first record has nonzero positions in infinitely many ranges. D44 permits that mathematical cut, but D29 case 3 would require infinite evidence and section 14’s cut computation could not terminate.  
   **Smallest sound fix:** Require every finite record set to have a finite log-prefix closure, or require every usable closed cut to have finite support. Strengthen INV-DM6 accordingly. A protocol assumption such as “each event has only finitely many earlier committed events” is another equivalent route.

3. **D36a — MAJOR — the log is not the complete transition state.**  
   Record validity, named versions, automatic records and policy decisions depend on external proven records that the range holds. Those records need not appear in its log. Two replicas can therefore have the same log but different held records; the same next request can be accepted by one and rejected by the other. This contradicts the claim that the same starting log and input produce the same records.  
   **Concrete case:** One replica already holds the remote type version required by a proposed entity; another with the same local log does not. The proposal is valid only at the first replica.  
   **Smallest sound fix:** Define range state as at least `(log, held proven records, input position)`, and state determinism for equal complete states. Alternatively, record external-record receipts in replayable consensus state.

4. **D36, D36a and INV-DM3 — MAJOR — acceptance can occur after the policy ceases to permit it.**  
   The `reserved → accepted` row does not test “the policy permits.” It copies the participant version from the reservation. But specification 0.1.3.3.6 is allowed to use other held records as policy inputs. A policy can permit the reservation, subsequently deny the link because an input changes, and D36a item 4 will still add `accepted`. On the natural add-time reading of INV-DM3, this violates the invariant. Rechecking only in item 4 is insufficient because D39 also treats the cited `reserved` record as sufficient for activity.  
   **Smallest sound fix:** State explicitly that a reservation is durable authorization for the later acceptance and that INV-DM3 evaluates such an acceptance at the reservation decision. Otherwise, rework D39 and activation as well as item 4 to handle a failed recheck.

5. **D46–D47 — MAJOR — the viewer view is not yet guaranteed to be a function of caller and cut.**  
   Section 14 lets the security specification choose the inputs of an access decision. It does not require those inputs to be determined by the caller and records at or before the named cut. A policy based on current time, current host holdings, or a later record could give different views for the same caller and cut.  
   **Smallest sound fix:** Require view-time access decisions to be deterministic functions of the caller, the relevant policy version, and explicitly defined data at or before the cut. Environmental inputs must either be excluded or represented in the cut.

6. **D13, D14 and D32 — MAJOR — a permitted replacement rule can be unusable at the rank ceiling.**  
   D13 permits an old link to have the largest rank. D32 makes that old link a participant of the `replaces` link, so the replacement must have a strictly larger rank. No such rank exists. The same problem applies to `new` if the standard type requires it to be a link of maximum rank. Thus a type can give a replacement rule even though some valid links of that type cannot be replaced.  
   **Smallest sound fix:** Reject a first version whose type has a replacement rule when its rank is the maximum, and require any link used as `new` to leave room for the replacement rank. Alternatively, explicitly restrict replacement rules to links below the maximum rank.

## Section 16

All draft-17 findings that claim a direct correction are answered narrowly:

- Exactly one `old`, and signer deduplication: answered.
- One ordered input sequence, including signed versions and stale keeper inputs: answered.
- D29 case 3 and its smallest-cut test: answered.
- Multiple witnesses in D29 cases 1 and 3: answered.
- The testable rank inequality: answered.
- Position 0 and uniqueness of the smallest closed cut: answered.

Three rows are not complete as broader resolutions:

- **D36a input ordering:** the ordering conflict is fixed, but the resulting-record determinism claim is not, because of findings 1 and 3.
- **Guide 12.3, policy:** naming the participant version does not settle the time and inputs of the decision; findings 4 and 5 remain.
- **Guide 12.4, cuts in practice:** position 0 fixes uniqueness, but no finite-support rule makes computation and evidence necessarily achievable; finding 2 remains.

Rows explicitly marked “Not changed” or “Open” are accurate deferrals rather than false claims of correction.

## Points that are sound

- **D32 theorem:** If `R` is active at any closed \(B\) containing its first active version, it is active at the smallest such cut \(M\). Later loss of a hard disposition and participant ending are terminal or monotone; supersession is monotone. Hence D29 case 3 may use \(M\).
- **Unrelated prefix records:** They can make `R` inactive at \(M\), but then they occur in every closed cut containing the active version, so `R` is never active in such a cut. The model does not produce contradictory closed states.
- **D36a finiteness:** For a finite starting state and processed input prefix, automatic processing terminates. Each link can acquire only one end version, and every disposition sequence has a finite automatic path. Keeper-driven reopening requires another input.
- **D38:** Its effective values agree with item 2 of D36a.
- **D29/D43 witnesses:** “One or more” in D29 supplies the threshold; D43 requires all applicable witnesses held at that position. The combined rule is determinate apart from record-height selection.
- **D14 and INV-DM1:** The home range can test the digest, committed identity record, recorded rank and strict inequality. Rank strictly decreases through participant links, so no cycle or unbounded participation chain remains.
- **Hard limits:** No permitted transition was found that exceeds INV-DM4. Reservations are serialized by the participant’s one home range, and D39 requires the cited reservation or its accepted successor.
- **D42 and INV-DM5:** Ready records do not transfer authority. The single handoff chain gives exactly one home range at every closed cut under the one-log assumption.
- **D25–D32 signatures:** Signer lists are nonempty, deduplicated and derived from cited versions. Apart from the rank-ceiling replacement case and the acknowledged lost-signer question, no ambiguous or intrinsically unsatisfiable signature set was found.
- **Exactly one `new` and `old`:** It supports ordinary one-to-one replacement. Fan-in or fan-out can use several replacement links, but the model provides no atomic many-to-many replacement; that is a capability limitation, not an invariant failure.

A link can retain an `active` version while D39 says it is not active, until its home range receives the terminating cause. This state has defined meaning. The model alone provides no liveness guarantee that the cause arrives, but that is correctly assigned to replication and does not itself falsify an invariant.

I could not assess the future access-policy semantics, key-loss behavior, root-record bootstrap, protocol liveness, finite cut evidence, or cryptographic requirements because their supplying specifications are not present.

OVERALL: SOUND_AFTER_CHANGES
