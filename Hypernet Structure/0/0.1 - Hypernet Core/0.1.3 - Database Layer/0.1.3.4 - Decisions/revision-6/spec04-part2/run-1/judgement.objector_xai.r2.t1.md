The resolution text is cut off in the middle. I will read that omitted section before judging each objection.

The two blocking gaps are in the checkpoint rules that the new commit and joint-membership rules have to use. A voter cannot follow the commit rule and the signature rule together, and a joint configuration can still produce a checkpoint that only the old majority has signed.

**A-N1 is NOT RESOLVED.** The signature statement says "`index` is the highest committed position of this range that I know of". Step 1 sets `index` to "the index of the highest entry at or below the leader's commit position". V4 allows a signature when "`index` is not below the highest entry index at or below the commit position the voter itself knows". The assumption table says the leader "signs only at its commit position". The resolution also says a checkpoint never advances a replica's commit position, and that a term-start record can sit above the last entry so a closing entry can commit when no further entry may be appended. A voter that holds an entry above the commit position it already learned passes V4 and is told to sign that this `index` is its highest committed position. A voter that already has a term-start record above a closing entry cannot sign that statement, so the final checkpoint for that closing entry has no signer that follows all of these sentences. I would approve if V4 required `index` to equal the highest entry index at or below the commit position the voter had already learned from its leader, and if the statement said the signer holds that entry, regards it as committed, and knows of no committed entry at a higher index. A term-start record above the last entry has to stay a committed record and stay outside the entry log, so INV-RL4 does not apply to it.

**A-N2 is NOT RESOLVED.** Step 2 says leadership is confirmed only when the answers "satisfy the voting configuration in force", including "a majority of the old voters and a majority of the incoming voters", and then says "A voter's answer carries its signature, so confirmation and signing are one round. An incoming voter of a joint configuration answers the confirmation and does not sign." The existence rule is separate: "If fewer than a majority of the descriptor's voters sign, no checkpoint exists." The incoming answer has no checks and no signature, and it is not part of that existence rule. A checkpoint signed by the epoch descriptor's majority can be served and can satisfy a write confirmation while the incoming majority never answered. I would approve if one existence rule required the descriptor signing majority and, while a joint configuration is in force, an authenticated answer from a majority of the incoming voters, with the checks stated: current term, and the voter holds the entry at `index` whose hash is `entry_hash`. Two conflicting answers by the same key have to be evidence in the same way INV-RL10 treats two checkpoints.

**A-N3 is RESOLVED.** INV-RL4 allows an entry above a closing entry only when it is the next index and is an `Unfence` valid for that closing entry under CL6, or when that `Unfence` is already at the next index. It states that only a `Barrier` can be lifted, so no entry of the epoch is valid above a `Split`, a `Merge`, a `Config` of phase `final`, or an `EpochClose`, and that every replica checks this from the log and the signatures the entries carry.

**A-N4 is RESOLVED.** The checkpoint field and V10 set `final` exactly when the entry at `index` is a closing entry. The issuance table requires that final checkpoint. V1 and INV-RL9 confine any later signature for the epoch to another final statement for the same closing entry, until a committed `Unfence` clears the seal. V10 fixes `valid_until` to the closing entry's log time plus the freshness period, so a repeated final statement cannot keep the closed epoch fresh.

**A-N5 is RESOLVED.** The stated D5 rule removes a dedup record while applying the entry whose log time crosses the threshold, on every replica, and at no other time, so `state_root` stays a function of the committed log. The mark-removal open item is accepted: D6 removes no mark until `0.1.3.3.6` names the committed revocation or expiry record, and until then every replica keeps the mark.

**A-N6 is RESOLVED.** V9 tells a signer who is given `journal_digest` to compute the digest over the journal it holds and to sign only when the two are equal. A closing entry that seals the journal still needs a digest-bearing final checkpoint; omitting the digest is limited to a round where only a read or a write confirmation is waiting.

**A-N7 is RESOLVED.** The stated Q1 is the only transition to `Quiescent`. A range that is read and not written stays `Active` and heartbeats from each read that needs a round until Q1 completes again. A checkpoint-bounded read served from an unexpired checkpoint wakes nothing and does not restart the quiesce period.

**A-N8 is RESOLVED.** The issuance table and R1 require every linearizable read to use a round whose `index` and `issued_at` the leader fixed after that read reached it, whether or not an unexpired checkpoint exists. The lease read is removed from the specification. The open item that a lease read needs its own definition and model before it can return is accepted.

**B-N1 is RESOLVED.** The same visible rules give one closing set, require a final checkpoint for `Config` of phase `final` and for `EpochClose`, and state that a committed `Unfence` clears the seal so later checkpoints of that same epoch are valid.

**B-N2 is RESOLVED.** V9 sits beside V7, and the signature statement includes the clause that a present `journal_digest` is the digest of the journal the signer holds.

**B-N3 is RESOLVED.** The stated rule AG keeps a **Current** outcome marked `anchor_grace` as a substitute for F4. The visible assumption table still applies F5 to the newest leaf the client has verified. A reader with no earlier F4 pass, or whose grace has ended, is the reader who gets **Unverifiable** or **Stale**.

**B-N4 is RESOLVED.** The issuance table, R1, and R5 separate a checkpoint-bounded read, which may reuse an unexpired checkpoint under the 3.5.4 bound, from a linearizable read, which takes a new round and on overload is answered with `Busy` and a `retry_after` only.

**B-N5 is RESOLVED.** R4 checks V1 to V10 for every statement first and builds the hash tree only from the statements that passed, so a failed statement has no path under the signed root.

**B-N6 is RESOLVED.** The stated 3.5.1.1 rule says which entries still commit under CR1 to CR5 after 24 hours, that the orderer refuses the rest, and that cluster mode has no local or reduced-quorum write. The open item that section 5 must define "local writes" for personal mode is accepted.

**B-N7 is RESOLVED.** The stated 3.5.5 text limits the F4 claim to clients that evaluate F4, and it gives the continuous-contact interval: one anchor bound from the last F4 pass, or the anchor grace while the client is cut off from the witnessed log.

**B-N8 is RESOLVED.** The stated Q6 rule says one prober's report only nominates a node, each remaining core replica signs a failure statement from its own observation, and the closing entry is valid only with the majority of signatures U3 names.

**B-N9 is RESOLVED.** The stated 3.2.3 rule says the attestation proves inclusion under an F1 quorum signature for that epoch and is not the INV-F4 check, and that placing the entry on the anchored branch takes a hash chain to an anchored or history-proven head.

The mark-removal record and the personal-mode meaning of "local writes" are concrete open items. They do not block their objections.

Two new defects in the replacement text block implementation. Both are quoted above: the commit-position statement against V4 and step 1, and the joint-confirmation rule against the checkpoint existence sentence. R5 also still answers a checkpoint-bounded read that cannot be given a round with "**Stale by a known age**" without saying the caller asked to accept stale data. That sentence needs the same caller condition 3.5.4 uses, with `Busy` remaining the overload answer.

The term-start record, as stated, needs to stay out of the entry log, name the entry index and `entry_hash` it commits, and be stored by the quorum in force. Those properties are what keep it consistent with INV-RL4 and with the V4 fix above.

VERDICT: REVISE