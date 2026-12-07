The genesis and closed-cut changes largely work, but three definitional gaps remain. Two affect the claimed deterministic state machine. The model is sound after small changes.

## Findings

1. **D6a and D18 — MAJOR — a genesis root record cannot serve as the named version of its own entity.**

   Concrete case: let root type `T` have only its root record. Its first home range did not add that record, because no range commits root records. For the first later version of `T`, D6a case 1 finds no version added during the present home tenure, case 2 has no handoff, and case 3 requires a version held “with its proof.” The root record has no proof. The same problem occurs when a root type is a participant, anchor, signer source, or subject of a first handoff.

   D18’s statement that “D6a does not apply to [a root record]” does not solve this. It can mean that D6a does not validate the genesis record, but D6a must still be able to select that record for a later record.

   Smallest sound fix: explicitly make a held root record eligible in D6a without a proof. If no ordinary version or handoff-selected version exists, select the root record. Clarify that D6a is exempt only when validating the root record itself.

2. **D36, D36a and section 14 — MAJOR — the access-policy and signature dependencies are not required to be total functions.**

   Concrete case: from the same `not known` disposition state, a hard-limit participant gets `reserved` if “the policy permits” and `refused` otherwise. The current requirement says that the access decision uses only held records, but it does not say that it has exactly one result for a fixed state and fixed inputs. A security specification could satisfy the literal requirement with an incomplete or multivalued decision relation. The same omission affects signature tests and therefore acceptance or rejection of a fixed request.

   D46 contains the missing rule for viewer decisions: exactly one result for fixed inputs. D36/D36a need the equivalent rule.

   Smallest sound fix: require each disposition-policy decision and signature test to be a total deterministic function of its enumerated inputs and the held records. State all inputs, including the named participant version, link/version, purpose, signer and committed-key state.

3. **D36a — MINOR — range identity is not explicitly part of, or a parameter to, the stated transition function.**

   Concrete case: ranges `R` and `S` can both have empty logs, the same genesis records, and input count zero. Given the same request to make an object whose D22 home is `R`, `R` accepts and `S` rejects. Their enumerated state components are otherwise equal.

   The intended comparison is evidently between nodes of the same range, or between states whose logs retain their owning range identity. The statement instead says that “two ranges” with the same state produce the same result.

   Smallest sound fix: define the transition function as `next(range identity, range state, input item)`, or include the immutable range identity in the state and change the claim to nodes of one range.

## Section 16 audit

- **Genesis row:** The original invalid-genesis problem is answered: the finite genesis set can construct an initial state, root records need no causes, signatures or positions, and they are at every cut. The row is nevertheless **not fully clean** because it introduces the D6a defect in finding 1.
- **D29 case-3 proof row:** Answered. A proof supplies the unique smallest closed cut, including its log prefixes, so the case-3 test can be made from held records.
- **D29 case-2 cause row:** Answered. At a fixed held cut, the cause set is fixed: the end version when applicable, the current terminal disposition when applicable, and no other case-2 cause for that participant.
- **Finite genesis row:** Answered.
- **Component-wise maximum row:** Answered. Selecting one closed cut per record before taking the component-wise maximum fixes the earlier quantifier error.
- **“No more than three” row:** Answered.
- **Complete-state and finite-automatic-records row:** **Not fully answered.** Finiteness is answered, but determinism still needs findings 2 and 3.
- **Replacement-rank row:** **Not answered as a design question; explicitly deferred.** The stated limitations do not by themselves falsify an invariant.
- **Proof cost/privacy row:** Answered as a disclosed limit and open design cost.

## Requested checks

- **Genesis:** The initial state is now constructible. No validation rule requires a root record itself to have a cause, signature or log position. Later uses of that root record need the D6a correction above.
- **First identity:** Key bootstrap is outside this model and can be supplied by the Security specification under D30. It is not inherently circular because the model does not require an identity version to precede every valid key. The Security specification must nevertheless provide at least one satisfiable bootstrap route.
- **Held cut:** Sound. At every finite transition the range holds finitely many complete closed cuts and its own complete log prefix. Their component-wise maximum is closed, and every record at or before it is held.
- **Fixed proof set:** Sound. The smallest closed cut is unique, so the records required by a proof are fixed independently of proof encoding.
- **D29 automatic end:** Apart from the external-decision issue, the selected link, header, causes and height are functions of the held state. Cases 2 and 3 no longer permit competing automatic records.
- **Finiteness:** Sound. One input can introduce many links and sequences, but only finitely many. The bound is three automatic disposition records per sequence, not three records total.
- **Proof disclosure:** Sound as a stated limitation. D46 and D47 restrict caller views, not what a hosting range can read. The clear-text proof rule therefore does not contradict the viewer rules or promise host confidentiality.
- **D24/D36 invariants:** I found no permitted transition that breaks INV-DM2, INV-DM3, INV-DM4 or INV-DM5 once the policy decision is treated as a total function.
- **D38/D39:** A hard-limit link cannot remain active after its required disposition ceases to qualify. D29 case 2 then permits and D36a requires its end. A proposed link with an unusable reservation can still be cancelled by its keeper.
- **Signatures:** D25–D32 give unique signer sets and satisfiable signature thresholds, subject to the external key-loss and bootstrap rules. Duplicate signer identities are correctly collapsed.
- **INV-DM1:** Sound. Participant-link rank strictly decreases, so neither a cycle nor an unbounded participant chain remains.
- **Causes and cuts:** D43 provides a cause for every ordinary first record. Heights strictly decrease through causes, establishing INV-DM6. I found no closed cut that makes a permitted handoff chain yield two home ranges.
- **Writers and moves:** D21, D22, D42 and the handoff cause chain give one logical writer at every closed cut. Enforcing this against faulty or concurrent nodes remains correctly assigned to replication.
- **Viewer view:** D46 and D47 define one viewer view for a caller and cut when the required policy function is total. Rank ordering is well-founded because every participant link has lower rank.
- **D44 existence arguments:** Sound. Both the finite-set upper cut and the smallest closed cut arguments use valid component-wise constructions.

I could not assess the actual genesis contents, identity-key bootstrap, policy semantics, proof-completeness mechanism, or enforcement of REQ-DM3 because their supplying specifications and required model check are not present.

OVERALL: SOUND_AFTER_CHANGES
