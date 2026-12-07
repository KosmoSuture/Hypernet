Draft 19 is not yet sound. The height, cut, policy-decision, replacement-cause, and viewer-view changes mostly work, but the model still lacks a valid genesis and D36a still omits state needed by one automatic transition.

## Findings

1. **D18, D24, D43, D6a and D44 — BLOCKING — root records have no defined valid genesis or cut placement.**

   Concrete case: take the first version of a root type. D43 requires it to be a root record with no causes. D7 and D9 nevertheless give it a first keeper, and D24 requires that keeper to sign. D6a requires a rule using a keeper signature to use a named, non-ended version and to cite that version as a cause. If no keeper version exists, the signature cannot satisfy D6a. If one exists, citing it violates the root-record rule. There is also no rule assigning an out-of-log root record a range position, although REQ-DM3 requires every record to be at or before a closed cut.

   The statement that ranges already hold root records does not choose between trusted axioms and normally committed records. A formal model cannot construct its initial state.

   Smallest sound fix: define a finite genesis set explicitly. For example, put the root records in a designated genesis log, make their validity axiomatic and exempt them from D24, D6a and ordinary signature validation, and require every closed cut to include that genesis prefix. Alternatively, define equivalent explicit cut semantics for out-of-log axioms.

2. **D36a state and D29 case 3 — MAJOR — the declared range state omits evidence needed to decide an automatic transition.**

   Concrete case: the home range of an old link receives the first active version of a `replaces` link. D29 case 3 requires it to determine whether that link was active at its smallest closed cut. Section 14 separately requires evidence showing which records were at or before that cut. D36a, however, permits input of a record with its commitment proof only; it defines neither cut evidence as an input item nor proof/evidence as part of range state.

   Two replicas can therefore have the same declared state—same log, held-record set, held lists and input index—while only one retains enough cut evidence to validate the automatic end. Conversely, if the evidence arrives later, D36a has no input item by which to take it. The claim that this state determines one fixed next record is not established.

   Smallest sound fix: say that the proof in input item 1 includes all canonical evidence needed for cut-dependent validity, and define “holds with its proof” as part of state. Alternatively, add verification evidence as an input and state component. Applicability must depend on the verified facts, not on incidental proof representation.

3. **D36a finiteness argument and D18 root records — MAJOR — finiteness of held records is assumed but not required.**

   D36a says that the range holds finitely many records. From its definition, this follows for its finite log and finite input prefix, but not for the root records that every range holds before its first input. No rule says that the root-record set is finite.

   This leaves the new termination proof incomplete, particularly if the root-record class can contain links or otherwise create disposition sequences. Even if the intended root types are a small fixed list of objects, that restriction is absent from the model.

   Smallest sound fix: require the genesis/root-record set to be finite. The genesis fix in finding 1 can supply this condition.

## Section 16 answers

The following answers are **not complete**:

- **OpenAI finding 3, complete range state:** not complete because proof and closed-cut evidence are absent from the state.
- **xAI finding 3, finite automatic processing:** the per-sequence bound is sound, but the proof assumes an unstated finite root-record set.

The remaining rows are answered:

- D43 now gives one height for a fixed finite cause set.
- REQ-DM3 is sufficient to obtain a finite-range closed cut for every finite record set and hence a smallest closed cut.
- One reservation decision can coherently authorize its later acceptance; it makes no claim of fresh consent at acceptance time.
- D29 now has one validity rule, distinct from the stronger deterministic rule followed by the home range.
- The “version before it” is no longer incorrectly excluded from D29 case 3.
- D14a and D32 fix the cardinality of `new` and `old`.
- D32 correctly relates effective and current dispositions at its two cuts.
- The D42 address list is now an input item.
- D46 makes the viewer decision a function, assuming the stated security requirement.

The replacement-rank answer is deliberately partial. Its residual limit is correctly stated and does not falsify an invariant: if the `replaces` type itself has a replacement rule, an old link at maximum-rank-minus-one cannot be replaced. It is harmless to well-foundedness, but not to any intended promise that every declared replacement rule is usable. No such promise is currently an invariant.

## What is sound

- Apart from the genesis issue, D43’s maximum-based height is unique and supports INV-DM6.
- D24 and D36 expose no permitted transition that breaks INV-DM2, INV-DM3 or INV-DM4.
- The bound of at most three automatic disposition records per sequence is correct once the number of relevant sequences is finite.
- Every way for an active-version link to fail D39 has a corresponding D29 cause; no permanent logically unactionable intermediate state was found.
- The signature requirements of D25–D32 are determinate, subject to the known key-loss question.
- Rank strictly decreases through participant links, so INV-DM1 has no remaining cycle or unbounded chain.
- Handoffs causally serialize writers and preserve one home range at closed cuts.
- D46–D47 define one viewer view for a caller and cut if the external decision requirement is met.

I could not assess whether replication can satisfy REQ-DM3, whether security can supply the required deterministic decisions and evidence, or the unchecked protocol invariants without the required model checker.

OVERALL: NOT_SOUND
