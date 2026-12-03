### A-N1  [BLOCKING]
Target: section 4 commit rule; DR-0011
Claim: The stated Raft commit rule is unsafe for entries from an earlier term because it treats stable storage on any majority as commitment without the current-term commitment restriction.
Evidence: Section 4 says an entry is committed when a majority has verified and stored it, whereas standard Raft cannot advance commitment of an earlier-term entry merely by counting replicas; INV-R1 does not repair the conflicting normative rule.
Would withdraw if: Define commitment by the Raft leader's commit rule, including joint configurations and the rule that commitment is advanced by counting replicas only for an entry from the leader's current term.

### A-N2  [BLOCKING]
Target: section 4.1; DR-0010 and DR-0011
Claim: The membership transition cannot be implemented consistently with the descriptor roles.
Evidence: New nodes are learners that do not vote, yet the closing Config requires both the old and new majorities before the epoch N+1 descriptor makes the new nodes voters; the text supplies neither a joint descriptor nor the two committed configuration phases needed to authorize those votes.
Would withdraw if: Specify a crash-safe two-phase joint-consensus transition, including exactly when learners become authorized joint voters, which descriptor applies at each phase, and recovery before the N+1 descriptor is published.

### A-N3  [BLOCKING]
Target: INV-RL4; DR-0045
Claim: INV-RL4 makes Unfence impossible to commit.
Evidence: It invalidates every entry after an unlifted Barrier, but the Unfence entry that would lift that Barrier must itself be appended after it and is therefore invalid while being checked.
Would withdraw if: Explicitly exempt a correctly authorized Unfence from the post-Barrier prohibition and define the atomic validation rule that makes only that entry reopen the epoch.

### A-N4  [BLOCKING]
Target: sections 3.2.1, 4.1 and 4.1.1; DR-0010, DR-0011 and DR-0039
Claim: Config and EpochClose end epochs but cannot produce the final checkpoint that stops old-epoch signing.
Evidence: The Checkpoint definition and final-checkpoint rule allow final=true only for Barrier, Split or Merge, while sections 4.1 and 4.1.1 close epochs with Config and EpochClose; conforming old replicas can therefore continue re-signing the closed epoch, contrary to section 3.5.5.
Would withdraw if: Make every epoch-closing entry, including Config and EpochClose, eligible and required to receive the unique final checkpoint, after which V1 prohibits all further signatures for that epoch.

### A-N5  [BLOCKING]
Target: section 3.3 rule D5; DR-0011
Claim: Deduplication state is not deterministic because eligible trimming is optional at each replica.
Evidence: D5 says an entry may be removed after a log-time threshold, while the dedup table is range state and INV-RL3 requires state to be a deterministic function of committed entries; replicas trimming at different times compute different state roots.
Would withdraw if: Define expiration as a deterministic logical-state rule at a specified log position, or perform trimming through a committed operation so every replica excludes the same records from state_root.

### A-N6  [BLOCKING]
Target: sections 3.2 and 3.2.1; DR-0039
Claim: Checkpoint signers do not validate the journal_digest they sign.
Evidence: V7 checks only state_root and none of V1-V8 requires journal_digest to equal the signer's computed journal state, even though the digest is inside the majority-signed checkpoint and is later treated as evidence of journal-set equality.
Would withdraw if: Require the applicable journal quorum to verify and attest the exact journal_digest, or remove the digest from the checkpoint and use a separately defined journal attestation.

### A-N7  [MAJOR]
Target: section 4.3 rules Q1 and Q5; DR-0011
Claim: The quiescence rules give contradictory heartbeat behavior for a read-only range.
Evidence: Q1 keeps an active range heartbeating until the quiesce period passes and every voter acknowledges Quiesce, while Q5 says a range that is read but not written has no heartbeat between checkpoint rounds.
Would withdraw if: State whether Q1 always governs after each read and revise Q5 accordingly, or define a distinct immediate re-quiescence transition with its required acknowledgements.

### A-N8  [MAJOR]
Target: section 4 Reads; DR-0011
Claim: The claimed local linearizable-read path relies on an undefined leader lease.
Evidence: Section 4 says a leader holding a valid lease serves linearizable reads locally, but this part defines neither lease acquisition and expiry nor the clock and partition assumptions required to make that safe.
Would withdraw if: Define and model the leader-lease protocol and its timing assumptions, or require a Raft read-index confirmation for every linearizable read.

### B-N1  [BLOCKING]
Target: 4.1 / 4.1.1 / INV-RL4 / 3.2.1
Claim: The operations that close an epoch are not the operations that seal it, so a membership or signer change can leave epoch N signable, and Unfence cannot reopen an epoch whose final checkpoint already forbids every later signature.
Evidence: 4.1 step 2 makes Config the closing entry of epoch N. 4.1.1 makes EpochClose the closing entry and sets the next log_start after it. INV-RL4 bounds epoch N only by a Barrier, Split or Merge that Unfence has not lifted. 3.2.1 sets final=true only at a Barrier, Split or Merge and then signs nothing for that epoch, while the same subsection also triggers checkpoints at Unfence and Config.
Would withdraw if: One list is the epoch-closing set. Config and EpochClose seal the epoch with a final checkpoint as Barrier, Split and Merge do. Unfence is specified either as a new epoch that can still be checkpointed, or as clearing that seal so later checkpoints of the same epoch are valid.

### B-N2  [BLOCKING]
Target: 3.2.1
Claim: Voters can sign a checkpoint whose journal_digest they have not computed, so the signed digest is not evidence of the journal they hold.
Evidence: Checkpoint carries journal_digest, and the signature statement is what the signer attests. V7 requires the signer's state_root and V8 requires the serving and detached heads. V1 to V8 never mention journal_digest. INV-RL2 catches two different log entries at one index and does not catch two digests at one index.
Would withdraw if: A voter signs only when its locally computed journal digest equals checkpoint.journal_digest, as a numbered condition beside V7.

### B-N3  [BLOCKING]
Target: 3.5.3 / 3.5.4
Claim: A client cut off from the witnessed log is both allowed to report Current for the anchor grace and required to receive Unverifiable or Stale, and the dishonest-majority bound cites F5 during the hour in which F5 is waived.
Evidence: 3.5.3 lets a client that already passed F4 continue on F1 to F3 for the anchor grace and report the outcome those rules produce. 3.5.4's Current row applies F4 and F5 only where required. Its closing paragraph states that a reader cut off from the witnessed log gets Unverifiable or Stale. The same subsection states that against a dishonest majority the bound is the F5 floor.
Would withdraw if: One outcome is specified for a client that cannot obtain a witnessed checkpoint: either grace Current is kept and 3.5.4 states what Current means while F4 and F5 are waived, or the grace is removed and the outcome is Unverifiable.

### B-N4  [BLOCKING]
Target: section 4 / 3.5.2 / 3.5.4
Claim: A cluster read cannot both be a linearizable read of the leader's commit head and be the state proven at a checkpoint that is allowed to trail that head by a freshness period.
Evidence: Section 4 Reads says a leader holding a valid lease serves linearizable reads locally. 3.5.2 says the response proves the returned version is the one at the checkpoint index. 3.5.4 says a Current answer may be freshness period plus clock tolerance behind the committed head, proposed as 35 seconds. An unexpired older checkpoint does not by itself trigger a new round.
Would withdraw if: Section 4 states that a lease read returns the state proven at the checkpoint index attached to the response, and that the currency of that read is the bound in 3.5.4.

### B-N5  [MAJOR]
Target: 3.2.2 R4
Claim: A batch signature can cover a checkpoint statement that failed V1 to V8 if the signer builds the root before dropping failures.
Evidence: R4 says the voter signs once over the root of the checkpoint statements of one message, and that it checks V1 to V8 for every statement and leaves out any that fails. It also says a batch signature with a valid path counts as a signature on that checkpoint wherever F1, INV-RL2, INV-RL9 and INV-RL10 speak of one.
Would withdraw if: The signed root's leaves are exactly the statements that passed V1 to V8, and a statement that failed is absent from that root.

### B-N6  [MAJOR]
Target: 3.5.1
Claim: After 24 hours unanchored the rule accepts only local writes, and cluster mode has no local-write path to implement.
Evidence: The unanchored rule says narrowing writes are always accepted, other writes continue for at most 24 hours, and after that only local writes are accepted. Section 4's commit rule is a majority of voters with the entry on stable media. No cluster state in sections 3 or 4 is a local write.
Would withdraw if: The 24-hour clause states the cluster result in cluster terms: which writes still commit under the section 4 commit rule, and that no unreplicated cluster write is introduced.

### B-N7  [MAJOR]
Target: 3.5.5 / 3.5.3
Claim: A colluding former quorum can still produce a checkpoint that a continuous-contact client accepts, because F4 is not required throughout the anchor bound.
Evidence: 3.5.5 says a colluding former quorum fails F4 because the anchor shows epoch N+1, so it cannot produce Current. 3.5.3 requires F4 on first contact, after an anchor-bound gap, and after Moved, WrongEpoch, SplitBundle or MergeBundle. Otherwise F1 to F3 suffice. F1 accepts a majority of the voters named in the epoch-N descriptor.
Would withdraw if: 3.5.5 limits that collusion claim to clients for whom F4 is required, and states the continuous-contact interval during which an unsealed former quorum still satisfies F1 to F3.

### B-N8  [MAJOR]
Target: 4.3 Q6 / 3.5.1 U3
Claim: One prober's liveness report is defined as satisfying the majority failure evidence that authorizes an unanchored replica removal.
Evidence: Q6 says a node that misses probes is reported failed by the prober and that this report is the evidence of condition U3 and starts a repair. U3 says each removed replica is shown failed only when a majority of the remaining core replicas have signed that it missed its audits or liveness probes.
Would withdraw if: Q6 states that one report only nominates the replica, and that the closing entry still carries the majority signatures U3 names.

### B-N9  [MAJOR]
Target: 3.2.3
Claim: A commit attestation is checked with F1 alone and is also described as the evidence INV-F4 requires, so a historical fork checkpoint can be treated as a write confirmation.
Evidence: 3.2.3 says the verifier checks the checkpoint by rule F1 against the descriptor of that epoch, then says this is the same evidence a client verifies under INV-F4. INV-F4 requires F1 to F3 and, where 3.5.3 requires them, F4 and F5, plus a hash path to entry_hash.
Would withdraw if: The attestation states that it proves inclusion under an F1 quorum signature for that epoch, and it no longer calls that the INV-F4 check.
