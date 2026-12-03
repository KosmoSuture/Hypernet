Objection findings

- A-N1 — RESOLVED. CR2 and CR3 implement the Raft current-term commitment restriction, including joint configurations, and the term-start record safely provides the later current-term record needed to commit earlier-term entries.

- A-N2 — RESOLVED. MC1–MC9 define the joint and final phases, when learners become joint voters, which quorum applies, and crash recovery from each phase.

- A-N3 — NOT RESOLVED. CL6 makes `Unfence` valid, but CL7 permits it to commit before the final checkpoint for its `Barrier` completes; afterward V4 prevents signing that checkpoint at the lower barrier index. Require the complete final checkpoint before an `Unfence` may be proposed or committed.

- A-N4 — RESOLVED. CL1 includes `Config { phase: final }` and `EpochClose`, and CL3–CL5 require their final checkpoint before the successor epoch can act.

- A-N5 — RESOLVED. D5 makes trimming a deterministic part of applying a specified entry. The mark-removal open item is concrete and safely defaults to retaining marks.

- A-N6 — RESOLVED. V9 requires every checkpoint signer to compute and match the exact `journal_digest`; absence of the optional field is explicitly non-evidence.

- A-N7 — RESOLVED. Q1 is now the sole quiescence transition, while Q5 clearly distinguishes cached-checkpoint reads from reads requiring a round.

- A-N8 — RESOLVED. Undefined lease reads are removed, and RD2 specifies a read-index confirmation for every linearizable read. The future lease-read item is optional and concretely scoped.

- B-N1 — NOT RESOLVED. Although CL7 defines clearing the seal, the allowed ordering makes CL3 impossible if `Unfence` commits first: V4 then forbids the required final checkpoint at the preceding `Barrier`.

- B-N2 — RESOLVED. V9 and the revised signature statement expressly attest the locally computed digest.

- B-N3 — NOT RESOLVED. AG5 requires F3 to pass, while the `Stale by a known age` row requires F3 to fail and says “rule AG applies”; that outcome is unreachable. The closing paragraph additionally permits stale service after grace ends although neither F4 nor AG can then pass.

- B-N4 — RESOLVED. RD1 is explicitly checkpoint-bounded and non-linearizable; RD2 performs a new confirmation round and returns state at that newly fixed checkpoint index.

- B-N5 — RESOLVED. R4 now constructs the signed tree only from statements that passed V1–V10.

- B-N6 — NOT RESOLVED. The table says excluded writes do not commit after the cutoff, but enforcement occurs only before proposal and term-start records continue. A widening entry stored just before the cutoff can therefore be committed afterward by a new leader’s term-start record.

- B-N7 — RESOLVED. Section 3.5.5 now limits the F4 protection claim and explicitly states both the anchor-bound and anchor-grace exposure intervals.

- B-N8 — RESOLVED. Q6 makes one report only a nomination and requires the U3 majority’s independently signed observations in the repair entry.

- B-N9 — RESOLVED. A commit attestation is now identified as F1 inclusion evidence only, not an INV-F4 confirmation, and the stronger branch-binding requirement is stated separately.

New defects

1. Blocking: F5 still does not bind a checkpoint above the leaf index to the anchored branch. Section 3.2.3 correctly says, “Comparing the attestation’s index with the index in the leaf is not enough,” but F5 performs exactly that comparison whenever the checkpoint index is higher. A dishonest quorum can present a higher-index checkpoint from another fork and pass F4/F5. Require a hash-chain or authenticated skip proof from the leaf’s `entry_hash` to the checkpoint, or withdraw the anchored-floor and fork-resistance guarantees.

2. Blocking: CL3 and CL7 allow an impossible `Barrier` sequence. Once `Unfence` at `c+1` commits, V4 rejects a final checkpoint at `c` because it is below the signer’s known committed entry index. Require a complete final checkpoint for the barrier before accepting `Unfence`, and state that no later final round for that barrier occurs after reopening.

3. Blocking: conflicting journal digests can be signed for the same closing position. CL3 says voters with differing digests “reconcile their journals” and repeat the round, while V5 and INV-RL9 allow repeated final statements and do not prohibit changing `journal_digest`. A signer can therefore sign digest A, reconcile, and sign digest B, permitting contradictory complete checkpoints. Reconcile before signing and durably lock the digest per closing entry, or explicitly forbid signing a different digest for that position.

4. Major: the stale/AG contract is internally unsatisfiable. Remove F3 from the placement-grace predicate and apply F3 separately for Current versus Stale, or specify that loss/expiry of AG always produces Unverifiable; then make the closing paragraph agree.

5. Major: the unanchored cutoff has no rule for already-stored, uncommitted entries. Specify whether eligibility is determined at proposal or commitment time and how a new leader handles an excluded inherited entry before committing its term-start record. The table, CR3, and orderer-only enforcement must agree.

6. Major: “A linearizable read … is not behind [the committed state] at all” overstates RD2. RD2 guarantees inclusion of commitments completed before the read reached the leader; concurrent writes may commit before the response while the read linearizes earlier. State that precise linearization bound instead.

VERDICT: REVISE