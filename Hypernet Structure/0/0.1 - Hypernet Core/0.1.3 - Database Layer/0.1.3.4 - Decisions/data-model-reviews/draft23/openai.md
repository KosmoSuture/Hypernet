No blocking, major, or minor findings.

Section 16: every finding is answered. None is NOT answered.

1. D42 inherited list: sound. For a handoff \(A \rightarrow B\), the smallest closed cut of the handoff contains the prefix of A’s log through that handoff. Because the handoff cites the preceding handoff, closure recursively includes that handoff and the necessary prefixes of every earlier home-range log. Those prefixes contain every first link version whose address belongs to the inherited list. Before B can add any record—including an immediate handoff \(B \rightarrow C\)—D43 requires B to hold the prior handoff with its proof. B can therefore reconstruct the canonical inherited list from its range state. There is no counterexample under D36a, D43, and D44.

2. Digest binding: sound. D42 makes collision resistance an explicit requirement on the hash function, states the consequence if it fails, and section 14 assigns the requirement to the Object Model. A logical model may depend on that cryptographic requirement without naming an algorithm. The stated “no party can find” property also covers a second-preimage attack on a known true list.

3. Canonical list: sound. Membership is exact, duplicates are removed, D2 fixes address order, and 0.1.3.3.1 must define one byte representation. Consequently, subject to the hash requirement, the list has one digest.

4. D24 and D36: sound as state machines. Every reachable state has defined meaning; the permitted transitions preserve INV-DM2 through INV-DM5; and the automatic-transition rules cover releases, participant or link endings, activation after reservation, and end-by-cause records.

5. D38, D39, and D29: sound. A hard-limited link cannot remain active after its required reservation or acceptance becomes ineffective. D29 and D36a require its home range to end it after the relevant cause enters its held state. Delayed delivery or a failed/non-acting home range remains a replication/liveness matter already assigned to section 14 and section 15.

6. D25–D32: sound. Each applicable rule determines the signer set and required signatures. Duplicate identities are normalized, required participant keepers and replacement signers must exist and are tied to named versions, and the known permanent-signer/key-loss limitation remains the stated open question in section 15.

7. INV-DM1: sound. Every link-to-link participant step strictly decreases rank; link identity and rank cannot change; object addresses cannot later become link addresses. Cycles and chains beyond the largest rank are excluded.

8. D43, D44, and INV-DM6: sound. The cause rows compose when several apply, every non-root record has at least one available cause, heights strictly decrease through causes, and closed cuts cannot omit a cause. The first-record-after-handoff rule also prevents a closed cut from showing a new home range’s records without the handoff that authorized them.

9. D21, D22, D42, and INV-DM5: sound. Handoffs form one cause-linked chain, only the current home range may add the next entity record, and every closed cut selects exactly one first or latest home range. There is no reachable two-writer state. The interval after commitment but before the new range receives the handoff is an availability interval, not an absence of logical ownership.

10. D46 and D47: sound. Given the required deterministic access decision, rank supplies a well-founded construction order, and caller plus closed cut uniquely determine entity inclusion, covering-role inclusion, redaction, and disposition inclusion.

Draft 23 does not disturb a rule that was sound in draft 21 and introduces no new defect.

I could not assess whether the replication protocol actually preserves these rules, whether its proofs and finite-cut requirement are practical, whether the access and signature specifications meet their stated determinism requirements, or whether a selected hash and encoding meet D8 and D42. Those are correctly left to the documents named in section 14 and to model checking.

OVERALL: SOUND
