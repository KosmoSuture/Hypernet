The replacement text was cut off in the middle. I am reading that section before judging each objection.

A-N2 is **NOT RESOLVED**. The resolution says "a replica leaves the joint configuration only when it holds the majority-signed final checkpoint" and, in the same fix, "The epoch-N descriptor applies until the final entry closes the epoch." Those are different events, and only the replica that holds the checkpoint leaves, so two replicas with the same log can vote under different quorums. I would approve if the voting configuration changes only when the `Config` entry is stored, identically on every replica and after a crash, and the final checkpoint gates sealing and epoch N+1 appends only.

A-N3 is **NOT RESOLVED**. C2 says "A replica rejects any other entry there" and "The succeeding epoch's `log_start` is *c + 1* in every case. This is INV-RL4," while C7 says "An entry at index *c + 2* or above is valid when the entry at *c + 1* is a valid `Unfence`." C6 also accepts an `Unfence` only when "the replica holds no descriptor and succession certificate," which depends on which message arrived at that replica. I would approve if INV-RL4 says a committed C6 `Unfence` reopens indexes above *c + 1*, a lifted `Barrier` sets no successor `log_start`, and the choice between `Unfence` and succession is fixed by the log and the signatures, so message order cannot split the replicas.

B-N1 is **NOT RESOLVED**. C1, C3 and C7 name the right closing set and treat `Unfence` as clearing the seal, but C2 still rejects the later entries C7 allows, so the epoch does not reopen as specified. The same C2 and C6 wording above is what I need changed.

A-N1 is **NOT RESOLVED**. Section 4.2 is explicitly not replaced, and its `Committed` row still says "A majority of voters have it stored and the leader has advanced its commit index," which is the rule the objection rejects. The new marker "is not an entry and takes none" and sits "outside the hash chain," with no stated binding to a prefix. I would approve if that `Committed` row states the leader-only rule, current-term advancement, and both majorities while joint, and the marker is a replicated Raft record that names the entry index and `entry_hash` it commits.

A-N8 is **NOT RESOLVED**. The new 3.2.1 issuance rule still forms a read checkpoint only "when a read arrives and no unexpired checkpoint exists," so an unexpired checkpoint answers the read with no round. I would approve if a linearizable read always runs the read-index round and the checkpoint in the response is at the commit index that round establishes.

A-N4 is **RESOLVED**. C1 puts `Config` of phase final and `EpochClose` in the only closing list, C3 requires the final checkpoint there, and V1 with C4 allows no other signature for that epoch. V10 fixes `valid_until` from the closing entry's log time, so a later final statement cannot keep the epoch fresh.

A-N5 is **RESOLVED**. Trimming while applying an entry, at that entry's log time, on every replica, and at no other moment, makes the dedup table part of deterministic range state. Leaving marks in place until `0.1.3.3.6` names the revocation record is an acceptable open item.

A-N6 is **RESOLVED**. V9 lets a voter sign a present `journal_digest` only when the digest it computes over its own journal equals it, and a rule that needs the digest accepts only a checkpoint that carries one.

A-N7 is **RESOLVED**. Q1 is the only way into `Quiescent`, and a range that is read and not written stays `Active` and heartbeats until Q1 completes.

B-N2 is **RESOLVED**. V9 is the check beside V7, and the signature statement says that a present `journal_digest` is the digest of the journal the signer held.

B-N3 is **RESOLVED**. The grace has one outcome, **Current** marked `anchor_grace`, F5 stays in force against the leaf from the client's last F4 pass, and 3.5.4 states that guarantee and who receives **Unverifiable**.

B-N4 is **RESOLVED**. Section 4 returns the state proven at the checkpoint attached to the response and gives that read the currency bound in 3.5.4.

B-N5 is **RESOLVED**. The voter checks every statement first and builds the signed tree only from the statements that passed, so a failed statement has no path.

B-N6 is **RESOLVED**. After 24 hours a cluster range commits only the always-accepted narrowing writes and a U1–U4 repair, each under the ordinary commit rule, and it introduces no unreplicated write. What "local writes" means in personal mode is an acceptable open item for section 5.

B-N7 is **RESOLVED**. The F4 claim is limited to clients that evaluate F4, the continuous-contact interval is stated, and a witnessed leaf for a later epoch fails F4 for the earlier epoch once the client has verified that leaf.

B-N8 is **RESOLVED**. One prober's report only nominates the node, and the closing entry is valid only with the majority of per-replica signatures that U3 requires.

B-N9 is **RESOLVED**. The attestation proves inclusion under an F1 quorum signature of that epoch and is no longer described as the INV-F4 check.

New defects:

C4 contradicts C3. C4 says a sealed replica "returns no checkpoint of epoch *N* except inside a `Moved` notice," while C3 says a voter that already holds the final checkpoint "answers with it, and the leader adopts it." A sealed voter needs an allowed reply to the leader of a final round, and INV-F2 needs that same exception. Client replies stay limited to a `Moved` notice.

The journal rule drops the digest and then keeps both statements. It says the leader "forms the statement again without the digest," and that of two F1 checkpoints at one `(epoch, index)` "the one with the later `issued_at` is the newer statement about the journal." A later checkpoint with no digest must make the earlier digest unusable. Otherwise a verifier can still satisfy a digest rule from the older checkpoint after the signers have withdrawn it.

VERDICT: REVISE