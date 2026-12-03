## Blocking findings

1. **A-N4 and B-N1 remain unresolved: checkpoint formation uses incompatible quorums.** Section 3.2.1 says confirmation requires “a majority of each voter set that elects a leader” and that “the voters’ answers carry their signatures on the checkpoint.” During the joint phase, however, 4.1 says incoming voters “do not sign checkpoints of epoch *N*,” and after final `Config` the electorate is the incoming set while the required final-checkpoint signers are the old set. Specify separate leadership-confirmation acknowledgements and checkpoint signatures, including exactly which quorums are required at each phase and how removed old voters satisfy V2.

2. **The required final checkpoint can become permanently impossible.** C5 permits a sealed voter to help complete the final checkpoint only if “it has signed no checkpoint for a later epoch,” but 4.1 step 5 allows epoch *N+1* to proceed upon receipt of its descriptor and succession certificate without requiring a completed final checkpoint for *N*. Overlapping voters can therefore sign *N+1* before an interrupted final round is recovered, after which V5/C5 prevent completing *N*’s final checkpoint. Require every signer of an *N+1* checkpoint to first hold the majority-signed final checkpoint for *N*, or provide another recovery rule consistent with INV-RL10.

3. **`TermStart` breaks the canonical-log/index model.** CR2 commits `TermStart`, but C2 then says that after `Barrier`, `Split`, or `Merge` it “is not a position of the epoch,” and the “Changes needed elsewhere” proposes putting it “outside the lineage” while starting the successor at *c* + 1. That leaves a committed entry potentially sharing an index with a successor entry or being discarded contrary to INV-R1, INV-RL3, and the dense hash-linked log. Approve only after `TermStart` is either defined as non-log Raft metadata, or consumes a canonical index that every successor preserves and that checkpoints and `log_start` rules consistently cover.

4. **C8 does not safely arbitrate `Unfence` against succession.** “A replica that has stored an `Unfence` … does not act on a succession certificate” while a replica that first receives the certificate rejects `Unfence`; this makes the outcome depend on message order at each replica. The promised elsewhere-rule only prohibits signing a successor after signing `Unfence`, not the reverse. Require a single durable, globally checkable choice—such as a non-equivocating signer rule in both directions or an ordered quorum decision—so an `Unfence` and a successor cannot both become actionable.

## Objection dispositions

- **A-N1 — RESOLVED.** CR2 and CR3 correctly restrict counting-based commitment to a current-term entry and commit earlier-term entries only through it. The separate `TermStart` indexing defect above must still be repaired.

- **A-N2 — RESOLVED.** The replacement identifies the joint voters, the applicable configurations, the two phases, abort behavior, and crash recovery. Its interaction with checkpoint quorums is defective as noted above, but the requested membership-transition mechanics are present.

- **A-N3 — RESOLVED.** INV-RL4 expressly exempts only an `Unfence` satisfying C6, and C7 defines when reopening and seal clearing take effect.

- **A-N4 — NOT RESOLVED.** `Config` and `EpochClose` are now nominally closing entries, but the mixed old/incoming quorum contradiction and later-epoch signing race mean their required final checkpoints cannot always be formed or recovered.

- **A-N5 — RESOLVED.** D5 and D6 tie removal deterministically to applying a committed owner-state entry at log time *T* and prohibit discretionary or clock-driven removal.

- **A-N6 — RESOLVED.** V9 requires every signer of a carried digest to compute the same digest, while omission has explicit semantics and digest consumers must require presence.

- **A-N7 — RESOLVED.** Q1 is made the sole quiescence transition, and Q5 now explicitly keeps a read-only range active until Q1 completes.

- **A-N8 — RESOLVED.** The undefined lease path is removed; linearizable reads require a new read-index confirmation round fixed after the request arrives.

- **B-N1 — NOT RESOLVED.** The closing list and `Unfence` mechanics are substantially specified, but final sealing can become impossible and C8 permits replicas to choose succession versus reopening by message arrival order.

- **B-N2 — RESOLVED.** V9 supplies the requested local computation and equality check for `journal_digest`.

- **B-N3 — RESOLVED.** Grace-mode `Current` is now explicit and marked, its conditions are concrete, and its dishonest-majority floor is F2 rather than an unevaluated F5.

- **B-N4 — RESOLVED.** Default reads are expressly checkpoint-bounded, while a distinct linearizable read forces a new confirmation round.

- **B-N5 — RESOLVED.** R4 unambiguously constructs the signed tree only from statements that passed V1–V9.

- **B-N6 — RESOLVED.** Cluster mode now explicitly has no unreplicated local-write path; after 24 hours only the always-accepted narrowing requests commit through the ordinary Raft rule.

- **B-N7 — RESOLVED.** The former-quorum claim is limited to clients evaluating F4, and the continuous-contact and anchor-grace exposure windows are stated.

- **B-N8 — RESOLVED.** One report merely nominates a host, while U3 still requires signed statements from a majority of the remaining core replicas.

- **B-N9 — RESOLVED.** The attestation is limited to F1 inclusion evidence and is expressly distinguished from INV-F4 write confirmation.

VERDICT: REVISE