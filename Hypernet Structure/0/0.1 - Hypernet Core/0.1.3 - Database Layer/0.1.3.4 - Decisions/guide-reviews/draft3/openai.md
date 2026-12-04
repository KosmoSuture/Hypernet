## 1. Accuracy

I did not reopen draft-2 findings that draft 3 correctly closed. The remaining or new faults are:

- **BLOCKING — Review status is unsupported by Part B.** Section 2 says: “For draft 17, the two reviews gave ‘sound after changes’,” and sections 6.1, 11 and 12 rely on those reviews. Part B reports reviews only through draft 16 and says draft 17 answers draft-16 findings. Correct from the supplied evidence: “Part B records no review result for draft 17.” Later reviews may exist in the cited folder, but they cannot be verified here.

- **MAJOR — Causes and signatures are described as alternatives.** Section 3 says: “Some records have signatures. Each other record names the earlier records that make it valid.” Signed records can also require causes, while root records have no causes. Validity additionally depends on state-table conditions and proofs. Correct: “Every non-root record cites its required causes; some records also require signatures, proofs, and other validity checks.”

- **MAJOR — The link type does not directly name the signer identities.** Section 5.2 says: “It says which identities are signers.” Normally it gives a consent rule from which identities are computed; the resulting identities are fixed in the link identity record. A “replaces” link instead uses the old link type’s replacement rule. Correct the sentence accordingly.

- **MAJOR — “In force” omits effective dispositions.** Section 5.3 says an answer must be “accepted” or the cited “reserved” record. D39 specifically uses the **effective disposition**, including D38’s immediate effect when a participant ends. Without that qualification, the guide gives the wrong result before the corresponding disposition record is written.

- **MAJOR — Withdrawal is overgeneralized.** Section 5.3 says: “A withdrawal of a participant … [means] the link is then not in force, and its home range ends it by a cause.” That is true when withdrawal invalidates a disposition required for a hard-limit role. Withdrawal from a no-hard-limit role changes the disposition to refused but does not, by itself, make D39 false or cause D29 to end the link.

- **MINOR — The new keeper’s authority is understated.** Section 6.1 says: “The new keeper controls the answers of that participant only.” For the existing link, the intended point is that the new keeper does not enter its fixed signer list automatically. More generally, a keeper can also change or end its own entity and participate in later keeper changes.

- **MAJOR — Query views are conflated.** Section 8.2 says: “The answer to a query is defined on this view,” referring to the viewer view. D45 says a query chooses visible state or history; D47 defines the viewer view and D47a separately defines the history view. Correct: visible-state queries use the viewer view; history queries use the history view.

- **BLOCKING — The acceptance diagram asserts more than Part B.** Section 11 diagrams two finding-free AI reviews followed by a model check and then panel acceptance. Part B requires a model checker to check sections 5 and 7 before approval; it does not make two AI reviews a formal gate, prescribe this order, or say that this limited check is sufficient for acceptance. The guide itself then says the order is unspecified. The diagram must distinguish project governance from requirements imposed by Part B.

I could not check claims summarized from the architecture overview, older object/storage/replication/resolution/security specifications, the Librarian specification, research reports, review folders, founder-decision document or milestone specification. In particular, I cannot verify the account-prefix meanings, three-map resolution process, Librarian properties, extra model runs, 37-decision count or milestone capabilities.

## 2. Honesty of status

- **BLOCKING — No, not entirely.** “No code exists. The plan is not accepted” and the warnings about stated invariants are appropriately candid. But the detailed draft-17 review status is not established by Part B.

- **MAJOR — Section 11 gives excessive confidence.** Its pipeline visually suggests that two model opinions plus a limited model check are sufficient grounds for acceptance. The guide later admits that the models omit later link versions, erase and replacement, and that no qualified independent person has reviewed the plan. Those limitations should appear at the acceptance point, not only below it.

## 3. Clarity

- **MAJOR — Versions, dispositions and “in force.”** A novice is unlikely to understand three simultaneous states. Use a table:

  | Question | Record consulted |
  |---|---|
  | What does the link currently say? | Current link version |
  | Does this participant attach it? | Effective disposition |
  | Does the graph currently count it? | All four D39 conditions |

- **MAJOR — Causes and closed cuts.** Explain them as receipts: “If snapshot A contains a record that depends on receipt B, it must contain B too.” Draw cut boundaries across two timelines and place every dependency arrow wholly behind the boundary.

- **MAJOR — Anchor versus participant.** Section 4 duplicates Anna and “wrote” in separate subgraphs. Use one link node with a solid address-parent edge to its anchor and dashed, labelled role edges to participants. State: “The solid edge names where the link address is allocated; dashed edges say what the link means.”

## 4. What is missing

- **BLOCKING — Failure and adversary model.** The founder is not told what happens if a home range censors, stalls, equivocates, loses data or behaves maliciously. “One logical writer” is an assumption, not a distributed-database guarantee.

- **MAJOR — Feasibility of global cuts.** A cut contains a position for every range, but the guide does not explain how ranges are discovered, how a finite client represents that cut, or what happens as ranges appear or disappear.

- **MAJOR — Fixed-signer security consequences.** Former keepers can remain authorized signers indefinitely. The founder needs an explicit account of compromise, key loss, death, revocation and recovery—not merely a promise that another specification will define keys.

- **MAJOR — Decision criteria.** The guide lists reviews and milestones but gives no measurable thresholds for safety, availability, latency, cost, privacy leakage or recovery that would justify accepting the design.

## 5. Readiness for code

**No.** Product code, record formats and architectural prototypes would prematurely freeze unresolved rules. Only disposable experiments aimed at answering open questions are defensible.

Required conditions, in order:

1. **BLOCKING:** Resolve the draft-17 blocking ambiguities, open design questions and founder decisions that affect specifications.
2. **BLOCKING:** Produce one internally consistent data-model draft and obtain independent human review in distributed systems, databases, security, privacy and law.
3. **BLOCKING:** Model-check that exact draft independently, covering later link versions, multiple participants and links, replacement, erase, handoff, failures and liveness—not merely the existing tables.
4. **BLOCKING:** Rewrite and review the object, security, storage, replication, resolution, link and query specifications against the accepted model; prove or demonstrate the invariants on the actual replication protocol.
5. **MAJOR:** Define canonical formats, cryptographic choices, threat model, conformance vectors, migration rules, recovery behavior and measurable acceptance tests.
6. **BLOCKING:** Have the founder accept the evidenced plan. Only then start format and product implementation.

OVERALL: NOT_SOUND
