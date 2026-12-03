## Most serious findings

1. The Raft commit defect is not fully resolved. CR6 says a follower treats an entry as committed “when it holds a checkpoint that covers the entry and passes F1,” but F1 proves only an old-descriptor signature majority. It does not prove the current-term restriction of CR2 or, during joint consensus, the required incoming-majority acknowledgements; V4 even allows a voter to sign above its locally known commit index. Remove this CR6 alternative, or make the checkpoint carry verifiable evidence of the CR2/joint quorum that actually committed the record.

2. Linearizable-read behavior remains contradictory. Section 4 requires every linearizable read to obtain a new confirmation round, while Q1 says, without qualification, “A read that finds an unexpired checkpoint is answered from it and wakes nothing.” Q1 must say this applies only to a non-linearizable read; a linearizable read must always wake the range and follow section 4/R1.

## Objection dispositions

- **A-N1 — NOT RESOLVED.** CR2 and CR3 correctly state Raft’s current-term rule, but CR6 permits commitment to be inferred from F1 evidence that does not establish that rule or the joint quorum.

- **A-N2 — RESOLVED.** The joint and final phases, authorization of incoming joint voters, applicable descriptor, abort behavior, and crash recovery are now specified.

- **A-N3 — RESOLVED.** C6 expressly permits the correctly authorized `Unfence` immediately above its `Barrier`, and C7 defines when subsequent entries become valid.

- **A-N4 — RESOLVED.** C1 includes final `Config` and `EpochClose`, and C3–C5 ensure that an epoch is sealed before its successor acts. Permitting repeated final statements is sound because they cannot extend `valid_until` or authorize ordinary old-epoch checkpoints.

- **A-N5 — RESOLVED.** D5 makes trimming a deterministic part of applying each entry, and D6 conservatively retains marks until the referenced committed key-history record is defined.

- **A-N6 — RESOLVED.** V9 requires every checkpoint signer to compute and match the exact `journal_digest`; checkpoints without one explicitly attest nothing about the journal.

- **A-N7 — RESOLVED.** Q1 is now the sole transition to `Quiescent`, and Q5 consistently keeps a read-active range heartbeating until Q1 completes.

- **A-N8 — NOT RESOLVED.** Section 4 removes the undefined lease and specifies read-index confirmation, but Q1 still permits an unexpired checkpoint to satisfy an unqualified “read” without waking or confirming.

- **B-N1 — RESOLVED.** C1 supplies one closing set, and C6–C8 consistently define `Unfence` as reopening the same epoch while excluding concurrent succession.

- **B-N2 — RESOLVED.** V9 directly requires local computation and equality of the signed journal digest.

- **B-N3 — RESOLVED.** Grace behavior is consistently identified as marked **Current**, F5 remains checked against the previously verified leaf, and the guarantees and expiry of the grace are stated.

- **B-N4 — NOT RESOLVED.** Section 4 correctly distinguishes checkpoint-bounded reads from linearizable reads, but Q1 contradicts that distinction by allowing any read with an unexpired checkpoint to avoid the required round.

- **B-N5 — RESOLVED.** R4 now builds the signed tree only after validation, from exactly the statements that passed V1–V10.

- **B-N6 — RESOLVED.** Section 3.5.1.1 defines the post-24-hour cluster behavior in ordinary replicated-commit terms and introduces no local or reduced-quorum cluster write.

- **B-N7 — RESOLVED.** Section 3.5.5 now limits the F4 claim appropriately and bounds the continuous-contact and anchor-grace exposure.

- **B-N8 — RESOLVED.** Q6 makes one report only a nomination and requires U3’s independently observed majority-signed evidence for removal.

- **B-N9 — RESOLVED.** Section 3.2.3 now limits a commit attestation to F1 inclusion evidence and explicitly says it is not an INV-F4 confirmation.

## Additional defects introduced

- Section 3.2.3 incorrectly says that adding “the leaf of rules F4 and F5 for that epoch” can exclude a forked branch. If the leaf is at index *j* and the attested fork is above *j*, F5 can pass without linking that fork to the anchored head. Require a cryptographic hash-chain link from the attested entry/checkpoint to an anchored or history-proven head; an index comparison alone is insufficient.

- The optional-journal fallback can permanently prevent an attached-state export. The text says a failed V9 round is retried “without the digest,” C3 says a completed final checkpoint is adopted and checkpoint formation stops, while 3.2.3 requires an attached-state checkpoint to carry `journal_digest`. Closing operations that need attached state must require a digest-bearing final checkpoint, or use a separately specified journal attestation.

- C2 says, “The succeeding epoch’s `log_start` is *c + 1* in every case,” even when a valid `Unfence` occupies *c + 1* in the same epoch and the eventual successor closes at a later entry. Say that *c + 1* is the successor’s `log_start` only when that closing entry is actually used for succession.

- The C rules claim to apply in both modes, but C7 clears the seal when commitment is known specifically through “section 4, CR6.” Personal mode needs the mode-neutral rule: clear the seal when `Unfence` is committed under the applicable mode’s commit rule.

- The grace text says old evidence “satisfies F4,” although F4 itself requires a witnessed checkpoint no older than the anchor bound. Define the grace as an explicit substitute for F4, rather than claiming the stale leaf meets F4’s stated predicate.

VERDICT: REVISE