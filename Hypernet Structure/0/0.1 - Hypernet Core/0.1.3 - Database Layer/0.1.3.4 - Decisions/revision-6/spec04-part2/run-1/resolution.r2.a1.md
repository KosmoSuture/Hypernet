## Resolutions

### A-N1 - FIXED
The objection is right: "a majority has it stored" is not Raft's commit rule and is unsafe for entries of an earlier term. Section 4 now defines commitment by rules CR1 to CR5: only the leader advances the commit position, it counts replicas only for a record of its own term, and both majorities are needed while a joint configuration is in force. A new leader commits a **term-start record**, a replicated Raft record that names the entry index and `entry_hash` it sits above. This also lets a new leader commit a closing entry its predecessor left uncommitted, where no further entry may be appended. A follower learns commitment only from its leader, and a checkpoint never advances a replica's commit position. The `Committed` row of 4.2 states the same rule. Blocks: `4. Cluster mode`, `4.2`.

### A-N2 - FIXED
The objection is right: the text gave no joint phase and no authority for a learner's vote. Section 4.1 now has rules MC1 to MC9 and a recovery table. A `Config` of phase `joint`, signed by the placement signer, authorizes the incoming voters. A `Config` of phase `final` carries the signed descriptor of epoch *N+1* and closes epoch *N*. The voting configuration is a function of the stored log alone (MC3), so two replicas with the same log use the same quorum, before and after a crash. The final checkpoint gates only sealing and the entries of epoch *N+1* (MC7, CL5). Blocks: `4.1`, `3.2.4`.

### A-N3 - FIXED
The objection is right: INV-RL4 as written rejected the `Unfence` it depends on. INV-RL4 now permits exactly one entry above a `Barrier`: an `Unfence` valid under CL6, whose validity depends only on the log and the signatures it carries. Entries above it are valid when that `Unfence` is in the log below them (CL7). A lifted `Barrier` sets no successor `log_start` (CL5). Blocks: `3.2.1` (INV-RL4), `3.2.4`.

### A-N4 - FIXED
The objection is right. CL1 is the one closing set: `Barrier`, `Split`, `Merge`, `Config` of phase `final`, `EpochClose`. Each must receive a final checkpoint (CL3), after which V1 and CL4 allow no other signature for the epoch. V10 fixes a final checkpoint's `valid_until` from the closing entry's log time, so repeating a final statement cannot keep a closed epoch fresh. Blocks: `3.2`, `3.2.1`, `3.2.4`, `4.1`, `4.1.1`.

### A-N5 - FIXED
The objection is right: optional trimming makes `state_root` differ between replicas. D5 now trims as part of applying each entry, at that entry's log time, on every replica and at no other moment. D6 removes a mark only by the same kind of rule, keyed to a record of the key's revocation or expiry committed in the range's own log. No document yet names that record, so no mark is removed until one does; this is recorded as open. Block: `3.3`.

### A-N6 - FIXED
The objection is right. V9 is new: a voter signs a statement carrying `journal_digest` only if the digest it computes over its own journal equals it. The field is optional per checkpoint; a checkpoint without it states nothing about the journal, and any rule that needs the digest accepts only a checkpoint that carries one. A closing entry at which the journal is sealed must receive a digest-bearing final checkpoint, with no fallback (CL3). A verifier uses a digest only from the latest checkpoint it holds for that position. Blocks: `3.2`, `3.2.1`, `3.2.3`, `3.2.4`.

### A-N7 - FIXED
The objection is right: Q1 and Q5 contradicted each other. Q1 is now the only transition to `Quiescent`. Q5 says a range that is read and not written is `Active`, and heartbeats, from each read that needs a round until Q1 completes again. A read answered from an unexpired checkpoint is a checkpoint-bounded read only; it wakes nothing and does not restart the quiesce period. Block: `4.3`.

### A-N8 - FIXED
The objection is right: the leader lease was never defined. It is removed. Every linearizable read runs a read-index confirmation round started after the read reached the leader (RD2). This holds whether or not an unexpired checkpoint exists (issuance table of 3.2.1, rule R1 of 3.2.2, rule Q2 of 4.3). A lease-based local read is not part of the specification (RD3) and is recorded as needing its own definition and model before it can return. Blocks: `4. Cluster mode`, `3.2.1`, `3.2.2`, `4.3`.

### B-N1 - FIXED
Same defect as A-N3 and A-N4 from the other side. CL1 is the single closing set and includes `Config` of phase `final` and `EpochClose`. `Unfence` stays in the same epoch: when committed it clears the seal, so later checkpoints of that epoch are valid (CL7, V1, INV-RL9). INV-RL4 and CL2 no longer reject the entries CL7 allows, and `log_start` is set only by the closing entry a succession is actually made on (CL5). `Unfence` and succession exclude each other by signature (CL8). Blocks: `3.2.1`, `3.2.4`.

### B-N2 - FIXED
The objection is right. V9 sits beside V7 and requires equality with the voter's own computed digest. The signature statement of 3.2.1 now includes the journal clause. Block: `3.2.1`.

### B-N3 - FIXED
The objection is right: two outcomes were specified for one client. The grace is kept and is now rule AG, an explicit substitute for F4 and not a way of satisfying it. Its outcome is **Current** marked `anchor_grace`. F5 is not waived: it is checked on every checkpoint against the leaf the client last verified. Section 3.5.4 states what a marked **Current** guarantees under each assumption, and limits "Unverifiable or Stale" to a reader with no earlier F4 pass or whose grace has ended. Blocks: `3.5.3`, `3.5.4`.

### B-N4 - FIXED
The objection is right. Section 4 now defines two reads. A checkpoint-bounded read (RD1) returns the state proven at the checkpoint attached to the response, with the currency bound of 3.5.4. A linearizable read (RD2) also returns the state at the attached checkpoint's index, but that checkpoint comes from a round started after the read arrived. Block: `4. Cluster mode`.

### B-N5 - FIXED
The objection is right. R4 now orders the steps: the voter checks every statement first and builds the tree only from the statements that passed, so a failed statement has no path under the signed root. Block: `3.2.2`.

### B-N6 - TEXT ADDED
The design never meant an unreplicated cluster write; the document did not say so. New section 3.5.1.1 states the 24-hour clause in cluster terms: which entries still commit under CR1 to CR5, that the orderer refuses the rest, and that no local or reduced-quorum write exists in cluster mode. "Local writes" is a personal-mode term that section 5 must define; that is listed under changes needed elsewhere. Block: `ADD AFTER 3.5.1 Anchors`.

### B-N7 - FIXED
The objection is right: 3.5.5 overstated the protection. It now limits the F4 claim to clients that evaluate F4. It states the interval in which a colluding former quorum still passes F1 to F3 for a client in continuous contact: one anchor bound from its last F4 pass, or the anchor grace if it is cut off from the witnessed log. It also states what still holds in that interval. Blocks: `3.5.5`, `3.5.3`.

### B-N8 - FIXED
The objection is right. Q6 now says one prober's report only nominates a node. Each remaining core replica signs a failure statement only on its own observation, and the closing entry of a repair is valid only with the majority of signatures U3 names. Block: `4.3`.

### B-N9 - FIXED
The objection is right. Section 3.2.3 now says a commit attestation proves inclusion under an F1 quorum signature of that epoch and nothing more, and that it is not the INV-F4 check. It also states what a verifier needs to place the entry on the anchored branch: a hash chain to an anchored or history-proven head. An index comparison against the leaf is not enough. Block: `3.2.3`.

## Replacement text

### REPLACE 3.2 Checkpoints

The range does not sign every entry. It signs **checkpoints**. One structure serves two purposes: it covers the log up to an index, and it states how fresh that position is.

```
Checkpoint = {
  range_id, epoch, index,
  entry_hash,          // hash(entry[index]); covers all earlier entries by the hash chain
  term,                // cluster mode: the Raft term of the leader that formed it. Personal mode: the lease number
  state_root,          // root of the range's owner state after applying entry[index] (see below). The journal is not under it
  journal_digest,      // optional. When present: the journal digest of 0.1.3.3.3 section 2.5.2 (6.3.4), checked by every signer (V9)
  placement_hash,      // hash of the signed descriptor for `epoch`
  serving_head,        // hash of the newest serving index for the range, if any (0.1.3.3.10 section 9.2)
  detached_head,       // hash of the newest detached index, if any (2.4)
  hlc,
  issued_at, valid_until,
  final,               // true exactly when the entry at `index` is a closing entry (3.2.4, rule CL1; condition V10)
  signers[]            // see below. A signature may be over a batch of checkpoint statements, with its path (3.2.2)
}
```

**What `state_root` commits.** The owner state of the range at `index`: every record that applying the log through `index` produces, which is the same on every replica (INV-RL3), in the tree form of `0.1.3.3.3`. The read proof of 3.5.2 is a path to this root. Records that other documents need a checkpoint to commit to are **reserved records** of range state, so one field covers all of them:

| Reserved record | Defined in | Why a checkpoint must commit to it |
|---|---|---|
| `public_root`, the root of the range's public head tree | `0.1.3.3.7` section 9.3 | The static read path and anonymous reads |
| The stored size of the range, in the unit a byte-month is metered in | `0.1.3.3.11` section 6.1 | So that an owner can check a meter record |
| The cold-manifest hash | `0.1.3.3.3` section 11.2 (INV-K5) | So that removing a hot copy rests on signed state |
| The policy epoch | `0.1.3.3.6` section 6.4 | Authorization at least as fresh as a version |
| The activations of the range | `0.1.3.3.13` OP-20 | So that a node knows whether it can serve the range |
| Holds and control records | `0.1.3.3.12` sections 1.2 and 7 | So that a hold is ordered against an erasure |

The journal has no order relative to the log, so it is not under `state_root`. `journal_digest` commits to it when the field is present. A checkpoint without the field states nothing about the journal (3.2.1, "The journal digest"). Node-local records (`0.1.3.3.3` lists them) are under neither.

*Rationale, history and discussion: companion, section 3.2.*

### REPLACE 3.2.1 What a signature on a checkpoint states

A signature on a checkpoint is the statement: **"As of `issued_at`, `index` is the highest committed position of this range that I know of, I hold the entry there, I have signed nothing for this range that this contradicts, and if `journal_digest` is present it is the digest of the journal I hold for this range."**

**Cluster mode, how one is formed.**

1. Only the leader forms a checkpoint, and only after it has committed a record of its own term (section 4, rule CR3). `index` is the index of the highest entry at or below the leader's commit position (section 4, rule CR2).
2. The leader chooses `issued_at` and then runs a leadership confirmation round in its current term. This is Raft's read-index round. Leadership is confirmed only when the answers given in that term satisfy the voting configuration in force (section 4, rule CR1): a majority of the voters, and while a joint configuration is in force a majority of the old voters and a majority of the incoming voters (4.1, rule MC4). The checkpoint is signed only by `voter`s of the descriptor for `epoch`, and needs a majority of them. A voter's answer carries its signature, so confirmation and signing are one round. An incoming voter of a joint configuration answers the confirmation and does not sign.
3. A voter signs only if all of these hold:

   | # | Condition |
   |---|---|
   | V1 | It is a `voter` in the descriptor for `epoch`, and it is not sealed for that epoch (3.2.4, rule CL4), unless the statement is a final checkpoint for the closing entry it is sealed at |
   | V2 | The request comes from the leader of the voter's current term, and `term` is that term |
   | V3 | It holds the entry at `index` and its hash is `entry_hash` |
   | V4 | `index` is not below the highest entry index at or below the commit position the voter itself knows |
   | V5 | It has not signed a checkpoint for this range with an earlier or equal `issued_at` and a higher `(epoch, index)` (INV-RL10) |
   | V6 | `issued_at` is within the clock tolerance of its own clock |
   | V7 | It has applied the log through `index`, and the state root it computed there equals `state_root` |
   | V8 | It has verified the serving index that `serving_head` names (`0.1.3.3.10` section 9.2) and the detached index that `detached_head` names (2.4): each is signed by the placement signer and its counter is not lower than the last this voter verified |
   | V9 | If `journal_digest` is present: the voter has computed the journal digest of 6.3.4 over the journal it holds for the range, and the result equals `journal_digest` |
   | V10 | `final` is true if and only if the entry at `index` is a closing entry (3.2.4, rule CL1). If `final` is true, `valid_until` equals the log time of that closing entry plus the range's freshness period, whatever `issued_at` is. If `final` is false, `valid_until - issued_at` equals the range's freshness period |

   A voter for which a condition fails does not sign and tells the leader which condition failed. If V2 holds it still answers the leadership confirmation. If fewer than a majority of the descriptor's voters sign, no checkpoint exists (3.5.8).

**Personal mode.** The lease holder signs, under a lease it holds a certificate for (5.2). `index` is the last entry it has on stable media. Conditions V5 to V10 apply to it.

| Mode | Who signs | When one is issued |
|---|---|---|
| Cluster | A majority of the `voter`s named in the descriptor for `epoch`, by the procedure above | At least every 256 entries or 1 second of activity (proposed); for each batch of writes whose clients are waiting to confirm them (INV-F4); always at a closing entry, as its final checkpoint (3.2.4, rule CL3); always after a committed `Unfence` and after a committed `Config` of phase `joint` or `abort`; on demand when a checkpoint-bounded read arrives and no unexpired checkpoint exists; and for every linearizable read, whether or not an unexpired checkpoint exists (section 4, rule RD2) |
| Personal | The lease holder's device key | Same triggers, when the device is running |

- **Validity.** `valid_until - issued_at` is the freshness period, except for a final checkpoint (V10). It is a value of the range's policy: by default 30 seconds in cluster mode and 5 minutes in personal mode (proposed), never under 5 seconds (the energy floor of `0.1.3.3.8` section 5.1) and never over the anchor bound of 5 minutes (a ceiling, proposed). A new checkpoint may repeat the same `index` with a later `issued_at` **only when no entry above it has committed**; that is how a range with no writes proves it is still current.
- **Idle ranges stay idle.** A range nobody reads or writes issues no checkpoints and sends no messages. The first read after a quiet period costs one confirmation round among the voters, and checkpoint-bounded reads reuse its result for the whole validity period.
- Because entries are hash-linked, one checkpoint covers every entry up to its index.
- Object versions carry the author's own signature in their manifest independently of the log. A reader verifying that one object is authentic does not need the log. A reader deciding whether it is **current** needs a checkpoint (3.5).
- **The final checkpoint.** A checkpoint with `final = true` is formed at every closing entry and seals the epoch at each replica that signs it. A replica may sign more than one final statement for the same closing entry, and nothing else for that epoch, until a committed `Unfence` clears the seal. The rules are in 3.2.4.
- **The journal digest.** The leader includes `journal_digest` when a rule needs it: a closing entry at which the journal is sealed (3.2.4, rule CL3), an attached-state export (3.2.3), or a rule of section 6.3. Otherwise it may leave the field out. If a round that carries the digest gets no majority because V9 fails, no checkpoint results from that round. The leader then forms a new statement with a new `issued_at`: with a digest computed again, or, where only a read or a write confirmation is waiting, without one. A digest is a statement about the journal at that checkpoint's `issued_at` and about no later time. A verifier applying a rule that needs the digest takes the checkpoint with the latest `issued_at` among those it holds that pass F1 for that `(epoch, index)`. If that checkpoint carries no digest, the verifier has no digest and asks for a checkpoint that carries one. It never falls back to an older checkpoint that does.

**What the attestation is worth, and under which assumption.**

| Assumption about the range's voters (or the lease holder) | What a **Current** answer guarantees |
|---|---|
| They follow the protocol and may crash, restart, be slow or be partitioned. This is the cluster-mode trust scope of section 4 | The state is at most one freshness period plus the clock tolerance behind the committed head. A leader confirmed in its term after `issued_at` holds every committed entry (INV-R1), and it signs only at its commit position |
| A majority of voters, or the lease holder, signs dishonestly | They can sign a fresh checkpoint over an old index. The answer is then not behind the committed head by a bounded time. What still holds: it is not below the index in the newest leaf the client has verified for the range (rule F5), which can be as old as the range's last epoch change or head refresh (3.5.1); it is not below any position token the caller holds (INV-RC1); and if any party holds a checkpoint by the same key with an earlier `issued_at` and a higher position, the two are transferable proof of the fault (INV-RL10) |

The entry for DR-0039 item 4 (section 15) cites both rows.

**INV-RL1** `entry[i].prev_hash = hash(entry[i-1])` for every `i` above `log_start`.
**INV-RL2** For one range and index there is at most one entry that any checkpoint covers. Two checkpoints covering different entries at the same index are transferable proof of equivocation by every key that signed both.
**INV-RL3** An entry is **committed** when the mode's rule says so (sections 4 and 5). State is produced only from committed entries, in index order, and application is deterministic.
**INV-RL4** An entry of epoch *N* at index *i* is valid only if *i* is at or after epoch *N*'s `log_start` and, for every closing entry of epoch *N* (3.2.4, rule CL1) at an index *c* below *i*, one of these holds: *i = c + 1* and the entry is an `Unfence` valid for that closing entry under rule CL6; or *i > c + 1* and the entry at *c + 1* is such an `Unfence`. Only a `Barrier` can be lifted, so no entry of epoch *N* is valid above a `Split`, a `Merge`, a `Config` of phase `final` or an `EpochClose`. Every replica checks this from the log itself and from the signatures the entries carry. It does not depend on a replica learning of a closing entry, a descriptor or a certificate at any particular time. A replica rejects an entry that fails (4.2, `Rejected`).
**INV-RL9** A replica signs a checkpoint only under conditions V1 to V10 (in personal mode: only as the holder of a certified lease, with V5 to V10). Once it has signed a final checkpoint for a closing entry, it signs for that epoch only final checkpoints for the same closing entry, until a committed `Unfence` clears the seal (3.2.4, rule CL7).
**INV-RL10** No key signs two checkpoints for one range such that the one with the later `issued_at` has the lower `(epoch, index)`. Two such checkpoints are transferable proof of regression by every key that signed both.

*Rationale, history and discussion: companion, section 3.2.1.*

### REPLACE 3.2.2 Checkpoint rounds under load

Many ranges read inside one freshness period each need a signing round. These rules bound the cost. They are protocol; the values (a batching window of 5 milliseconds, 1,024 statements per message, 4,096 waiting ranges, all proposed) are budgets in `0.1.3.3.8` section 3.7.2, which states the same rules as CS1 to CS6.

| # | Rule |
|---|---|
| R1 | **Single flight.** At most one round is in flight per range. A checkpoint-bounded read (section 4, rule RD1) that arrives meanwhile waits for it, up to its own deadline, and shares the result. A linearizable read (rule RD2) shares only a round whose `index` and `issued_at` the leader fixed after that read reached it. One that arrives while a round is in flight waits for the next round, and that next round serves every linearizable read then waiting |
| R2 | **Expiry triggers nothing.** A checkpoint is formed because a read or a write confirmation needs one, or a trigger of the table in 3.2.1 fires. It is never formed because the last one expired |
| R3 | **Several ranges in one message.** A leader with rounds due for several ranges that share a voter node may send that node one message carrying all of them |
| R4 | **One signature for a batch.** A voter may answer one message with one signature, in this order. First it checks V1 to V10 for every checkpoint statement in the message, each separately. Then it builds a hash tree whose leaves are exactly the statements that passed, in the order of the message. Then it signs the root of that tree in the domain `hn/checkpoint-batch/v1`. A statement that failed is not a leaf, so no path to the signed root exists for it. The voter returns the signature, a path for each statement that passed, and the failed condition for each that did not. Each checkpoint then carries that signature and its path. Wherever this document speaks of a signature on a checkpoint (F1, INV-RL2, INV-RL9, INV-RL10), a batch signature with a valid path is one |
| R5 | **Bounded queue, honest overload.** A node holds a bounded number of ranges waiting for a round. A checkpoint-bounded read that cannot be given a round is answered with the newest checkpoint held and its true age (**Stale by a known age**), or with `Busy` and a `retry_after`. A linearizable read that cannot be given a round is answered with `Busy` and a `retry_after` only. No read is ever answered with an unsigned, extended or re-dated checkpoint |

### REPLACE 3.2.3 Attestations made from a checkpoint

**Commit attestation.** `0.1.3.3.1` section 3.5.3 needs evidence that a version was committed at a position and a time, to decide whether a delegate's key was still authorized. It is entry inclusion under a checkpoint:

```
CommitAttestation = {
  range_id, epoch, index,      // of the entry
  hlc,                         // the entry's log time
  prev_hash, header_hash,      // of the entry, so that its hash can be recomputed (3.1)
  item_hash, item_path,        // the manifest hash or batch root in question and its path to hash(ops)
  chain[],                     // for each later entry up to the checkpoint's index: (header_hash, hash(ops))
  checkpoint                   // 3.2, with its signatures
}
```

The verifier recomputes the entry hash, walks `chain` to `checkpoint.entry_hash`, and checks the checkpoint's signatures by rule F1 against the descriptor of that epoch. An attestation is made from the first checkpoint at or after the entry, so `chain` is at most one checkpoint interval long (256 entries, proposed). It is encoded in the canonical deterministic encoding with the fields in the order shown; the byte widths are fixed together with the entry and checkpoint encodings (section 17.1, OI-1).

**What it proves and what it does not.** A commit attestation proves one thing: a majority of the voters of that epoch's descriptor signed a checkpoint whose hash chain includes this entry at this position with this log time. It is not the check of INV-F4 and does not confirm a write. Rules F2 to F5 are not applied to it: its checkpoint is normally expired, and nothing in it shows that the checkpoint lies on the branch of the log that anchoring fixed. A dishonest majority that forked the log can produce a valid commit attestation for an entry on either branch.

A verifier that must exclude a forked branch needs more than the attestation. It needs a hash chain, in the form of `chain`, from `checkpoint.entry_hash` forward to the entry hash of a head it has itself verified as anchored: the tuple in the range's witnessed leaf (rule F4), or a head with a history proof (3.5.1). Comparing the attestation's index with the index in the leaf is not enough, because an entry above or below the leaf's index can be on another branch. The hash chain is what ties the two together. Whether a consumer needs that stronger evidence is the consumer's rule (`0.1.3.3.1` section 3.5.3).

**Attached-state attestation.** When a capsule is exported with attached state (inbound stubs, decisions), the keys that sign checkpoints for the range and epoch sign, to the same threshold, the attestation of `0.1.3.3.1` section 8.1.1 in the domain `hn/attached-attest/v1`. The checkpoint it is stated at must carry `journal_digest` (V9); one without the field cannot be used. A signer signs only if it holds the range's state and journal at the stated checkpoint index and its own computation of the attached sets agrees. In personal mode the lease holder signs. It is a second signature and not a proof, because `journal_digest` proves equality of sets and not membership (6.3.4).

### ADD AFTER 3.2.3 Attestations made from a checkpoint

#### 3.2.4 Closing, sealing and reopening an epoch

These rules apply in both modes. "Committed" means committed under the mode's own commit rule (INV-RL3): section 4 rules CR1 to CR5 in cluster mode, section 5 in personal mode. A **complete** final checkpoint is a final statement signed by a majority of the `voter`s of the epoch's descriptor (in personal mode: by the lease holder).

| # | Rule |
|---|---|
| CL1 | **The closing set.** The entries that close an epoch are `Barrier`, `Split`, `Merge`, `Config` of phase `final` (4.1) and `EpochClose` (4.1.1). No other entry closes an epoch. A `Config` of phase `joint` or `abort` does not, and neither does `Unfence` |
| CL2 | **Nothing above a closing entry, with one exception.** Above a closing entry at index *c* of epoch *N*, the only entry of epoch *N* that is valid at *c + 1* is an `Unfence` under CL6, and only when the closing entry is a `Barrier`. The orderer proposes no other entry of epoch *N* there, and a replica rejects any other. Entries of epoch *N* above *c + 1* are governed by CL7. This is INV-RL4 |
| CL3 | **The final checkpoint.** When a closing entry at index *c* is committed, the leader (or lease holder) forms a checkpoint with `index = c` and `final = true` (V10). If the round does not complete (a crash, a lost term, no majority), the leader of any later term forms a new final statement for the same closing entry with a later `issued_at`, and a sealed voter signs it (V1). A voter that already holds a complete final checkpoint for that closing entry answers the leader's round with it; the leader adopts it and forms no other. For a closing entry at which section 6.3 seals the journal, the final statement must carry `journal_digest`. A voter does not sign one that lacks it, and there is no fallback to a statement without it. The sealed journal no longer changes, so voters whose digests differ reconcile their journals (6.3.4) and the round is repeated until a majority signs |
| CL4 | **The seal.** A replica that has signed a final statement for the closing entry at *c* of epoch *N*, or that holds a complete final checkpoint for it, is **sealed** for epoch *N* at *c*. It records the seal on stable media before its signature leaves it. While sealed it signs no checkpoint of epoch *N* other than a final statement for the same closing entry, issues no receipt for epoch *N*, and returns a checkpoint of epoch *N* to a client only inside a `Moved` notice (INV-F2). It still answers the leader's final round as CL3 says, stores Raft records, votes in elections, and stores and votes for an `Unfence` under CL6. The seal forbids signatures and receipts, not storage |
| CL5 | **The successor waits for the seal.** A replica issues a receipt, stores or votes for an entry of epoch *N+1*, or signs a checkpoint of epoch *N+1* only when it holds all three: the descriptor of epoch *N+1*, the succession certificate (INV-M6), and a complete final checkpoint for the closing entry the succession is made on. The successor's `log_start` is *c + 1*, where *c* is the index of that closing entry. A `Barrier` that has been lifted by `Unfence` sets no `log_start` and supports no succession |
| CL6 | **`Unfence`.** An `Unfence` at index *c + 1* of epoch *N* is valid only if all of these hold: (a) the entry at *c* is a `Barrier` of epoch *N*; (b) the `Unfence` names that `Barrier` by `(range_id, epoch, c, hash of the Barrier entry)`; (c) it carries the orderer's signature and, over the tuple of (b), the signature of the placement signer named in the descriptor of epoch *N*. Its validity depends on nothing else. In particular it does not depend on whether the replica holds a descriptor, a succession certificate or a final checkpoint. Every replica therefore reaches the same decision for the same log. An entry that fails (a), (b) or (c) is rejected |
| CL7 | **Reopening.** An `Unfence` is stored and committed like any entry, under the voting configuration of epoch *N* (in personal mode, by the lease holder). When a replica knows it is committed, it clears its seal for that `Barrier` on stable media. Epoch *N* is then open at that replica from *c + 1*: it signs ordinary checkpoints of epoch *N* at indexes at or above *c + 1* under V1 to V10 and issues receipts again. The orderer appends an entry at *c + 2* or above only after the `Unfence` is committed, and such an entry is valid under INV-RL4 because the `Unfence` is in the log below it. The final checkpoint at *c* remains valid evidence for the entries through *c*; it is no longer the last statement of the epoch. A later closing entry of the same epoch closes it again under CL1 to CL5 |
| CL8 | **`Unfence` and succession exclude each other.** The placement signer of epoch *N* signs an `Unfence` for a `Barrier` only if no descriptor has been signed for a successor made on that `Barrier`, and once it has signed the `Unfence` no such descriptor may be signed. A descriptor for a successor made on a `Barrier` is invalid if a valid `Unfence` for that `Barrier` exists. A replica that holds a committed `Unfence` for a `Barrier` does not act in a successor made on it (CL5). If both an `Unfence` under CL6 and a signed successor descriptor for the same `Barrier` exist, the two signatures are transferable proof that the range was forked at *c*. A replica that holds both reports them, and the range is handled as a fork under section 5.6 |

A sealed epoch whose closing entry is a `Barrier` therefore ends in exactly one of two ways, and the choice is recorded in signatures: the `Unfence` at *c + 1* of the same epoch, or the successor's descriptor with `log_start` *c + 1*. The order in which messages reach a replica decides neither.

### REPLACE 3.3 Idempotency

A retried request must not apply twice, and a delayed duplicate must not undo a later change.

**State, per range.** It is part of range state, is under `state_root`, and moves with the range (INV-M4).

| Item | Content |
|---|---|
| Dedup table | `idem` to `(result, issued_at, ops_hash)` for requests applied in this range. `ops_hash` is the `hash(ops)` the author signed |
| Marks | For each `author_key`, the highest `client_seq` applied. For each enrolled device key of a personal range, also a **fold mark**: the highest device-log index folded and the hash of that entry |
| Inherited tables | One per predecessor range after a split or merge (2.3.2), labelled with the predecessor's `range_id`, read-only except for trimming under D5 |

**Time base.** Every rule below uses **log time** *T*: the physical part of the `hlc` of the entry being decided or applied. Log time never decreases along the log. A replica refuses to store, vote for or issue a receipt for an entry whose log time is ahead of its own clock by more than the clock tolerance, so an orderer cannot run log time into the future. Because the rules use log time and not each replica's clock, every replica reaches the same decision for the same entry and holds the same idempotency state at the same index.

| # | Rule | Result on failure |
|---|---|---|
| D1 | **Window.** `T - W <= issued_at <= T + tolerance`, where *W* is the dedup window (proposed 10 minutes) and the tolerance is the clock tolerance (proposed 5 seconds) | `Expired` if too old; `NotYetValid` if too far in the future |
| D2 | **Duplicate.** If `idem` is in the dedup table and the request's `hash(ops)` equals the stored `ops_hash`, the original result is returned and nothing is appended. If the hash differs, the key was reused for a different request; it is refused and nothing changes | `IdempotencyMismatch` on a different hash |
| D3 | **Stale.** If `client_seq` is at or below the mark for `author_key` and `idem` is not in the table, the request is refused | `Stale` |
| D4 | Otherwise the request is applied, the result is recorded under `idem`, and the mark is raised | - |
| D5 | **Trimming the table is part of applying an entry.** When a replica applies the entry at index *i*, whose log time is *T*, it first removes every record of the dedup table and of every inherited table for which `T > issued_at + W + tolerance`, and then applies the entry's operations. Trimming happens at no other moment and is not optional. A record is therefore present in the state at index *i* on every replica or on none, and `state_root` at *i* is the same everywhere (INV-RL3). After a record is removed, D1 refuses the same signed request for ever, because log time does not go back | - |
| D6 | **Marks last as long as the key.** The mark of a key is never removed for inactivity. It is removed only as part of applying an entry, by the same kind of rule as D5: when the range's own log holds, at log time *R*, a committed record that the key was revoked or has expired, the mark is removed while applying the first entry whose log time *T* satisfies `T > R + W + tolerance`. A replica never removes a mark on the strength of key history it has read outside the range's log, because replicas can learn of that history at different times. **Until `0.1.3.3.6` names the record that brings a key's revocation or expiry into a range's log, no mark is removed at all.** That record is an open item of section 17.1 ("mark removal record"). Keeping marks is safe; the cost is one mark per key that ever wrote to the range | - |
| D7 | **Retry across a split or merge.** A request with `retry_of` is looked up in the inherited table of that predecessor. Found: the original result is returned. Not found, and D1 passes: it is applied as new. Inherited tables are trimmed by D5 | - |
| D8 | **Device-log entries.** An entry folded from a device log (5.2) is exempt from D1, because a device may be offline for longer than any window. Its replay protection is the fold mark of its device key: an entry at or below the mark is skipped, and the next entry must chain to the hash in the mark (INV-P2). **A fold mark is never trimmed** while the range exists. The number of fold marks is the number of devices | - |

A decision under D1 to D4 is made by the orderer when it proposes and is checked by every replica when it stores the entry (4.2). Both use the state at the index immediately below the entry, after the trimming that D5 would do at the entry's own log time. So the decision depends only on the log.

**Outcome lookup.** A client that does not know whether a request was applied asks `CommitStatus(author_key, client_seq)` (wire form `COMMIT_STATUS`, `0.1.3.3.7` section 16.9 rule 4). It is a read of this state, appends nothing, and carries the freshness outcome of 3.5 like any read.

| Answer | Condition |
|---|---|
| `applied`, with the stored result | The key is in the dedup table or in an inherited table |
| `not_applied` | `client_seq` is above the mark of `author_key`. Once the request's window has passed (D1) it never will be applied |
| `at_or_below_mark` | Neither: the request was applied and trimmed, or a later request by the same key was applied |

**INV-RL5** No operation takes effect twice, and no operation takes effect after a later operation signed by the same key has been acknowledged with a higher `client_seq`, unless it is that later operation.
**INV-RL11** Log time never decreases along a log, and no conforming replica stores an entry whose log time is ahead of its own clock by more than the clock tolerance.
**INV-RL12** At every log time, for every signed request that rule D1 would accept, the range holds either that request's dedup entry or a mark for its key at or above its `client_seq`, or the request has never been applied.

*Rationale, history and discussion: companion, section 3.3.*

### ADD AFTER 3.5.1 Anchors

#### 3.5.1.1 The unanchored rule in cluster mode

The unanchored rule of 3.5.1 ends with "after which only local writes are accepted". "Local writes" is a term of personal mode and is defined in section 5. Cluster mode has no local write. This section states the rule in cluster terms.

| Time unanchored | What a cluster-mode range commits |
|---|---|
| Up to `UNANCHORED_WIDEN_LIMIT` (1 hour, proposed) | Every valid entry |
| From 1 hour to `UNANCHORED_WRITE_LIMIT` (24 hours, proposed) | Every valid entry except the writes that widen access or authority (the "refused while unanchored" list of `0.1.3.3.6` DR-0035 item 5). A repair replacement under U1 to U4 is permitted |
| After 24 hours | Only two kinds of entry: (a) the writes of the "always accepted while unanchored" list, which narrow access; (b) the entries of a repair replacement under U1 to U4: the `Config` entries of 4.1 or, for the standby takeover of U1, the `EpochClose` of 4.1.1 |

- **Every entry that commits, commits under the ordinary rule.** Each entry of rows two and three is proposed by the leader and committed under section 4 rules CR1 to CR5, on a majority of voters with the entry on stable media. No write is accepted by one replica alone, by a minority, or under any reduced quorum, however long the range has been unanchored. No unreplicated cluster write exists.
- **Who refuses.** The orderer refuses a write this table excludes before it proposes it, and the refusal names the limit that was passed. The refusal is not a commit check of 3.1.1. Whether a range is anchored is a fact about the proofs its core replicas hold (3.5.1) and not a function of the log, so a voter does not reject a stored entry on this ground. A client whose write is refused keeps it `unconfirmed` and may retry it with the same idempotency key once the range is anchored again, inside the window of rule D1.
- **What continues.** Reads, checkpoints, term-start records (section 4, rule CR3) and elections are not writes and continue. Read outcomes are governed by 3.5.3 and 3.5.4 as usual.
- **When the anchor returns.** The range is anchored again when a core replica holds a history proof for a head at or above the oldest unanchored entry (3.5.1). From then on the orderer proposes every valid entry.

### REPLACE 3.5.3 Client rule

The client keeps, per range: the highest `(epoch, index)` it has verified; the time it last passed rule F4 for the range, with the **leaf tuple** it verified then (the epoch, `placement_hash`, index and entry hash the leaf commits to); and the newest witnessed log checkpoint it has verified. "The leaf" below is the range's leaf in its zone's placement anchor (3.5.1), shown by the first-contact proof of `0.1.3.3.5` section 4.7.1.

| Check | Rule |
|---|---|
| F1 Signatures | The checkpoint is signed by a majority of the voters named in a descriptor whose hash equals `placement_hash`, and that descriptor is signed by the range's placement signer under INV-G5. In personal mode: it is signed by the device that holds a lease the client has a certificate for (5.2), and that device key is not revoked (5.7) |
| F2 Monotonic | `(epoch, index)` is not lower than the highest the client has verified for this range, or for a predecessor of it by lineage (2.3.6) |
| F3 Unexpired | `issued_at - tolerance <= now <= valid_until + tolerance`, with the stated clock tolerance (proposed 5 seconds). `now` is the later of the client's own clock and the time of the newest witnessed log checkpoint the client has verified, so setting a client's clock back cannot make an expired checkpoint pass |
| F4 Anchored placement | The leaf, proven against a witnessed log checkpoint no older than the anchor bound (proposed 5 minutes), commits to **exactly the `epoch` and `placement_hash` of this checkpoint**. A leaf for any other epoch, earlier or later, fails F4. A terminal leaf means the range was split or merged, and the client follows the bundle. There is no chaining from an earlier anchored epoch to a later descriptor |
| F5 Anchored floor | The checkpoint's `index` is not below the index in the leaf; and if the two are equal, `entry_hash` equals the entry hash in the leaf |

**When F4 is required.** A new proof of the leaf under F4 is required in these cases:

- The client has no verified position for the range (first contact).
- The client last passed F4 for this range longer ago than the anchor bound. A client in continuous contact therefore re-checks the anchor once per anchor bound; the proof is stapled, so this costs bytes and no round trip.
- After any `Moved`, `WrongEpoch`, `SplitBundle` or `MergeBundle`: that is, whenever the epoch or the `range_id` the client is talking to changes.

Otherwise F1 to F3 and F5 suffice. A client's own memory is never the only defence on first contact.

**F5 is checked on every checkpoint.** When F4 is required, F5 is checked against the leaf just proven. When it is not, F5 is checked against the leaf tuple the client kept from its last F4 pass. F5 is never waived.

**A later leaf ends the earlier epoch for that client.** Once a client has verified a leaf for the range that commits to another epoch, or a terminal leaf, every checkpoint of the earlier epoch fails F4 for that client from then on, whether or not F4 would otherwise have been required. The outcome is **Unverifiable**, and the client follows the new epoch or the bundle.

**Rule AG: the anchor grace.** F4 as stated needs a witnessed log checkpoint no older than the anchor bound. A client that cannot obtain one cannot pass F4. Rule AG is a substitute for F4 in that one situation. It does not satisfy F4, and the answer says that AG was used. AG applies only if all of these hold:

| # | Condition |
|---|---|
| AG1 | The client has passed F4 before for this `range_id` and for exactly the `epoch` and `placement_hash` of the checkpoint in hand, at a time *t4* |
| AG2 | F4 is required only because the anchor bound has passed since *t4*. AG never applies to first contact, and never after a `Moved`, `WrongEpoch`, `SplitBundle` or `MergeBundle` |
| AG3 | The client has tried and cannot obtain a witnessed log checkpoint no older than the anchor bound: not stapled by a replica, and not from the map directly |
| AG4 | `now - t4` is at most the anchor grace (proposed 1 hour), with `now` as in F3 |
| AG5 | The checkpoint passes F1, F2 and F3, and passes F5 against the leaf tuple kept from *t4* |

When AG applies, the outcome is **Current** marked `anchor_grace`, and the answer carries *t4*. A marked **Current** is **Current** for INV-F1, INV-F3 and INV-F4; what it guarantees is stated in 3.5.4. When any of AG1 to AG5 fails, the outcome is **Unverifiable**. When the client next obtains a witnessed checkpoint inside the anchor bound it evaluates F4 at once, and the grace ends whatever the result.

*Rationale, history and discussion: companion, section 3.5.3.*

### REPLACE 3.5.4 The contract: three outcomes

| Outcome | Condition | What the reader may rely on |
|---|---|---|
| **Current** | F1, F2, F3 and F5 hold, and F4 holds where 3.5.3 requires it | Under the first assumption of 3.2.1: the data reflects every write committed to the range up to at most one freshness period plus the clock tolerance before now, under the placement that was the latest witnessed one at most one anchor bound before now. Under the second assumption: the data is not below the index of the newest leaf the client has verified and not below any position token the caller holds |
| **Current**, marked `anchor_grace` | F1, F2, F3 and F5 hold, F4 is required and cannot be evaluated, and rule AG applies in its place | Under the first assumption: the same bound on the data, one freshness period plus the clock tolerance. The placement is the one witnessed at the client's last F4 pass *t4*, which is at most the anchor grace ago; the client has not checked that it is still the latest. Honest replicas of an epoch that has since closed are sealed and sign nothing (INV-RL9), so the data bound does not depend on that check. Under the second assumption: the data is not below the index of the leaf verified at *t4*, and not below any position token the caller holds. See 3.5.5 for what a colluding former quorum can do in this interval |
| **Stale by a known age** | F1, F2 and F5 hold, F4 holds where required or rule AG applies in its place, and F3 fails because the checkpoint has expired | The data was current at `issued_at` in the same sense. The age `now - issued_at` is reported. Returned only to a caller that asked to accept stale data; never used to grant anything |
| **Unverifiable** | Anything else: no checkpoint; F1, F2 or F5 fails; F4 is required and neither F4 nor rule AG can be shown; or F3 fails and the caller did not ask for stale data | Nothing about currency. The object may still be authentic. It is never presented as current, and nothing may be granted on it |

A caller that did not ask for stale data and reaches a replica whose checkpoint has expired is told **Unverifiable** with the reason `expired`, and the client library tries another replica before it reports that to the application.

**Stated bounds.**

- **Data, voters that follow the protocol.** In cluster mode a **Current** answer, marked or not, is at most `freshness period + clock tolerance` behind the range's committed state (35 seconds as proposed). A linearizable read (section 4, rule RD2) is not behind it at all.
- **Placement, voters that follow the protocol.** For an unmarked **Current** the placement is the latest witnessed one as of at most `anchor bound` ago (5 minutes as proposed). For a **Current** marked `anchor_grace` it is the placement witnessed at *t4*, at most `anchor grace` ago (1 hour as proposed).
- **Against a dishonest majority.** The bound is the anchored floor of rule F5: the index in the newest leaf the client has verified for the range. For an unmarked **Current** that leaf was proven at most one anchor bound ago. For a marked one it was proven at *t4*. In both cases the leaf's index can be as old as the range's last epoch change or head refresh (3.5.1).
- A position token (6.2) tightens the data bound to zero for the caller's own writes under either assumption.

All of these are parameters of the range's policy and are returned with the answer.

**What this does not do.** It does not make a reader who is cut off from the witnessed log able to tell current from stale beyond the anchor grace. A reader who is cut off gets one of three results. If it passed F4 for this range and epoch no longer ago than the anchor grace, it gets **Current** marked `anchor_grace`. If it has never passed F4 for this range and epoch, or its grace has ended, it gets **Unverifiable**, or **Stale by a known age** if it asked for stale data and holds an earlier F4 pass for the same epoch. This is by design.

*Rationale, history and discussion: companion, section 3.5.4.*

### REPLACE 3.5.5 Former hosts

A host that was replaced at epoch *N+1* holds state of epoch *N*. What a client can be told from it depends on which assumption of 3.2.1 holds for the former voters.

**Former voters that follow the protocol.** Each one signed the final checkpoint of epoch *N* and is sealed (3.2.4, rule CL4). It signs nothing more for epoch *N* and returns a checkpoint of epoch *N* to a client only inside a `Moved` notice (INV-F2). A final checkpoint expires one freshness period after the closing entry's log time (V10). A former host therefore cannot produce a **Current** answer for epoch *N*, to any client, later than that.

**A former quorum that colludes and keeps signing for epoch *N*.** This is the second assumption of 3.2.1. Its checkpoints pass F1, because F1 accepts a majority of the voters named in the descriptor of epoch *N*. They can pass F2 and F3. What stops them is F4, and F4 is not evaluated on every answer:

| Client | Outcome |
|---|---|
| First contact, or redirected by `Moved`, `WrongEpoch`, `SplitBundle` or `MergeBundle` | F4 is required. The leaf shows *N+1* once it is witnessed, so F4 fails for epoch *N*: **Unverifiable**. A first-contact client that reaches only the former host is told **Unverifiable** |
| Any client that has verified a leaf for epoch *N+1* | Every checkpoint of epoch *N* fails F4 from then on (3.5.3): **Unverifiable** |
| A client in continuous contact with epoch *N* that passed F4 at time *t4* and has not been redirected | F4 is not required again until *t4* plus the anchor bound. Until then the colluding quorum's checkpoints satisfy F1 to F3 and the client reports **Current**. The exposure ends at the next F4 check, at most one anchor bound (5 minutes, proposed) after *t4* |
| The same client, also cut off from the witnessed log | Rule AG applies in place of F4, and the exposure lasts until *t4* plus the anchor grace (1 hour, proposed). The answers are marked `anchor_grace` |

In the two exposed intervals these still hold. The answer is not below the index of the leaf the client verified at *t4* (F5), not below the highest position the client has verified (F2), and not below any position token the caller holds. No object version, link, grant or consent in it is forged (INV-RL8). Every revocation, refusal or withdrawal the client holds is applied whatever the freshness outcome (INV-F3). If any party later holds a checkpoint of epoch *N* signed after the final checkpoint by a key that signed the final checkpoint, the two are evidence that the key broke INV-RL9. The collusion can therefore hide writes of epoch *N+1* from such a client for a bounded time. It cannot forge state.

### REPLACE 3.5.7 CDN and caches

The static read path is owned by `0.1.3.3.7` section 9.3. Freshness is carried once per range:

- immutable version files and tree nodes, named by content hash and cacheable for ever;
- the range's **public head tree**, whose root `public_root` is a reserved record under `state_root` (3.2);
- one **range freshness file** per range, `{ checkpoint, public_root, root_proof }`, where `checkpoint` is the ordinary range checkpoint of 3.2 and `root_proof` is a proof in the form of 3.5.2.

A client evaluates the checkpoint in the freshness file by the same rules F1 to F5. The file is cacheable only until `checkpoint.valid_until`, and a CDN that keeps serving an expired one yields **Stale by a known age**, never **Current** (DR-0025). Nothing is signed for the static path that the range would not sign for an ordinary read.

**INV-F1** No conforming client reports data as current unless the outcome of 3.5.3 is **Current**, marked or unmarked.
**INV-F2** A conforming replica never returns to a client a checkpoint for an epoch it is sealed for (3.2.4, rule CL4), except inside a `Moved` notice. It does return the final checkpoint it holds to the leader of a final round (rule CL3) and to a replica that needs it to act in the successor epoch (rule CL5).
**INV-F3** A decision to **grant** something (an authorization decision, a consent check) is made only on one of three inputs: (a) **Current** state; (b) state at or after a position token the caller holds; or (c) while the range is `Restricted`, the restricted permission set of section 5.6, which is the grants in state at the last common position minus every revocation, refusal and withdrawal on either branch that the deciding replica holds. Input (c) is valid although the read outcome is not **Current**, because it can only narrow. Independently of (a) to (c), **negative information is always applied**: a revocation, refusal or withdrawal that a replica or client holds is applied to every decision it makes, whatever the freshness outcome of the state it arrived with.
**INV-F4** A conforming client reports a write as successful only after it has verified a checkpoint whose `index` is at or beyond the write's index, together with the hash path from the write's entry to that checkpoint's `entry_hash`, under F1 to F3 and F5 and, where 3.5.3 requires it, F4 or rule AG in its place. Until then the write is `unconfirmed` and the client retries it with the same idempotency key. An acknowledgement that does not carry such a checkpoint is not success, whoever sent it. A commit attestation (3.2.3) is not such a checkpoint check. In personal mode the same rule yields the levels of 5.1.

*Rationale, history and discussion: companion, section 3.5.7.*

### REPLACE 4. Cluster mode

Used for organizations and hosted accounts. The replicas named `voter` in the descriptor run Raft over the commit log.

- **Trust scope.** Cluster mode tolerates crashed, slow and partitioned machines **inside one operator's trust domain**. It is not a defence against that operator. A dishonest majority cannot forge owner state (INV-RL8), and its withholding or forking is exposed by anchoring (3.5); it is not prevented by consensus. Ranges whose replicas are run by parties that do not trust each other get their protection from signatures, anchors and audit, not from Raft.
- **Commit rule.** Rules CR1 to CR5 below. An entry is not committed merely because a majority has stored it.
- **Library.** A Raft core with our own storage and transport, so the simulator drives both. The choice between raft-rs and openraft is a T1 decision under DR-0011.
- **Many ranges per node.** A server hosts many ranges. Heartbeats between two nodes are coalesced into one message regardless of how many ranges they share.
- **Quiescence.** A range with no requests stops heartbeating entirely and costs nothing until the next request wakes it. At 10^10 or more ranges, almost all idle at any moment, this is a requirement and not an optimization. The protocol is section 4.3.
- **Reads.** Rules RD1 to RD4 below. There is no leader lease.

**Raft records.** What Raft replicates for a range is a sequence of **Raft records**, each `(position, term, body)`. `position` is Raft's own log position and is dense. `term` is the term of the leader that created the record. `body` is one of two things:

| Body | What it is |
|---|---|
| An **entry** of 3.1 | Entries appear in `index` order. The entry's `index` counts entries only and is not the Raft position |
| A **term-start record** `{ covers: (epoch, index, entry_hash) }` | Created by a newly elected leader. `covers` names the last entry in that leader's log. It is replicated, written to stable media and counted toward majorities exactly as an entry is. It is not an entry: it has no `index`, is not in the hash chain, is not applied to state and is under no checkpoint. A replica stores it only if it holds the entry `covers` names, with that hash. INV-RL4 governs entries, so a term-start record may follow a closing entry |

Raft's log matching and its election rule ("at least as up to date") are over Raft records, by `(term, position)`. Terms, votes and Raft records are on stable media before a replica answers the message that produced them.

**The commit rule.**

| # | Rule |
|---|---|
| CR1 | **Voting configuration.** The set of nodes whose votes and stored copies count is a function of a replica's stored log: the `voter`s of the descriptor of the current epoch, changed only by the `Config` entries stored in that epoch (4.1, rule MC3). Under a joint configuration every decision needs a majority of the old voters and a majority of the incoming voters, each counted separately |
| CR2 | **Only the leader commits, and only at its own term.** The leader of term *t* advances its commit position to *p* only when the record at *p* has term *t*, the leader has verified it (for an entry: INV-RL6, INV-RL4, INV-RL11 and the rules of 3.3) and has it on stable media, and the nodes that have verified it and have it on stable media satisfy the voting configuration in force (CR1). Every record below *p* is committed with it. An entry is **committed** (INV-RL3) when it is at or below the commit position |
| CR3 | **Records of earlier terms are never committed by counting.** A leader does not advance its commit position to a record of an earlier term, however many replicas hold it. Such a record becomes committed only when a later record of the leader's own term commits under CR2. So that this always happens, a leader appends a term-start record as its first act in a term. Until that record is committed the leader forms no checkpoint (3.2.1 step 1), answers no read and reports no entry as committed |
| CR4 | **How other replicas learn of commitment.** A replica that is not the leader advances its commit position only on the commit position carried in a Raft message from the leader of the term it follows, and only as far as the last record it has matched against that leader's log. A snapshot installed from that leader is committed state through the snapshot's position. Nothing else advances it. In particular a checkpoint, whatever its signatures, does not: a replica that receives a checkpoint above its commit position fetches the log from the leader |
| CR5 | **When the condition fails.** A leader that cannot gather the majorities of CR1 for a record of its term does not advance its commit position; the entries above it stay uncommitted, their clients hold no confirmation and retry (4.2). A leader that learns of a higher term steps down at once and commits nothing more. A replica whose stored record conflicts with the leader's at a position (same position, different term) removes its own record and everything above it, as Raft requires. That is possible only for records that were never committed (INV-R1) |

CR1 to CR5 uphold INV-R1 and INV-RL3. They are to be checked in model M1 (section 17.1, OI-17), including the term-start record and the joint configurations of 4.1.

**Reads.**

| # | Rule |
|---|---|
| RD1 | **Checkpoint-bounded read (the default).** A replica answers from the state at the `index` of the newest unexpired checkpoint it holds, and attaches that checkpoint and the proof of 3.5.2. The answer is the state proven at the checkpoint index attached to the response, and nothing newer. Its currency is the bound of 3.5.4: it may be behind the committed head by up to one freshness period plus the clock tolerance. It is not a linearizable read. If the replica holds no unexpired checkpoint, a round is run (3.2.1, 3.2.2) |
| RD2 | **Linearizable read.** A caller asks for it explicitly. A replica that is not the leader forwards it. After the read reaches it, the leader fixes `index` at the highest entry at or below its commit position and chooses `issued_at`, runs the confirmation round of 3.2.1 for a checkpoint at that `index`, applies the log through `index`, and answers with the state at `index`, that checkpoint and the proof of 3.5.2. A round is run for every linearizable read, whether or not an unexpired checkpoint exists. Reads share a round only as rule R1 of 3.2.2 allows. With voters that follow the protocol the answer reflects every write whose commitment was complete before the read reached the leader. If the round fails (no majority, a lost term) the read is not answered from any earlier checkpoint: the caller gets an error or `Busy` and retries |
| RD3 | **No lease.** A leader never answers a read on the ground that it was leader a short time ago. This specification defines no leader lease. A lease-based local read may be added only after its acquisition, expiry, clock assumption and behaviour under partition are specified and included in model M1; until then RD2 is the only linearizable read (section 17.1, item "lease reads") |
| RD4 | **Read at a minimum index.** A follower serves a read at a client-supplied minimum index (section 6.2) when it has applied the log through that index and holds an unexpired checkpoint at or above it. The answer is then as in RD1 |

*Rationale, history and discussion: companion, section 4.*

### REPLACE 4.1 Membership change

Membership is part of the descriptor, so every membership change is an epoch change. It is made in two committed phases: a joint phase inside epoch *N*, and a final entry that closes epoch *N*.

`Config` entries have three phases:

| Entry | Content | Signed by |
|---|---|---|
| `Config { phase: joint, incoming, successor }` | `incoming` is the voter set of epoch *N+1*. `successor` is the core hash of the descriptor of epoch *N+1* (2.1.1) | The orderer, and the placement signer of epoch *N* over `(range_id, epoch, incoming, successor)` |
| `Config { phase: final, successor, descriptor }` | `descriptor` is the signed descriptor of epoch *N+1* | The orderer; the descriptor carries the placement signer's signature under INV-G5 |
| `Config { phase: abort }` | Nothing more | The orderer |

| # | Rule |
|---|---|
| MC1 | **Learners.** New nodes join as `learner`: they receive a snapshot and the Raft records that follow, do not vote, count toward no majority and sign no checkpoint |
| MC2 | **The joint entry.** When every member of `incoming` that is not a voter of epoch *N* has stored the log through the leader's commit position, the leader appends the `joint` entry. A replica verifies both signatures before it stores the entry and rejects it otherwise. A `joint` entry is also rejected if an earlier `joint` entry of the same epoch has not been followed by an `abort`: one change at a time. The `joint` entry does not close the epoch. Ordinary entries continue |
| MC3 | **The voting configuration is a function of the stored log.** A replica finds the latest `Config` entry of the current epoch in its stored log. None, or an `abort`: the configuration is the `voter`s of the descriptor of epoch *N*. A `joint`: the joint configuration, with those voters as the old set and `incoming` as the incoming set. A `final`: `incoming` alone. A `Config` entry takes effect at a replica when the replica stores it, not when it commits. If Raft removes the entry from the replica's log (CR5), the configuration is again what the remaining log gives. After a restart the replica computes it again from stable media. It depends on nothing else: not on a checkpoint, a certificate or a message. Two replicas with the same log therefore have the same configuration |
| MC4 | **Joint voters.** Under the joint configuration an election is won only with the votes of a majority of the old set and a majority of the incoming set, and CR2 needs the record stored on both majorities. A member of `incoming` that was a learner becomes a joint voter when it stores the `joint` entry. Before that it grants no vote and is not counted. Its authority to vote is the placement signer's signature in that entry. It is still not a `voter` of the descriptor of epoch *N*: it signs no checkpoint of epoch *N* (V1), and F1 for epoch *N* counts only that descriptor's voters |
| MC5 | **The final entry.** After the `joint` entry is committed (CR2, both majorities), and when the leader holds the signed descriptor of epoch *N+1*, it appends the `final` entry. A replica rejects it unless all of these hold: a `joint` entry with the same `successor`, not followed by an `abort`, is below it in the epoch; the attached descriptor is signed under INV-G5; its core hash equals `successor`; its voter set equals `incoming`. The `final` entry is the closing entry of epoch *N* (3.2.4, rule CL1). From the moment a replica stores it, that replica's configuration is `incoming` alone (MC3), and the entry is committed under CR2 in that configuration. A leader that is not in `incoming` keeps replicating without counting itself until the final checkpoint is complete, then steps down |
| MC6 | **Sealing, and outgoing voters.** The final checkpoint of epoch *N* (rule CL3) is signed by a majority of the `voter`s of the descriptor of epoch *N*; the leadership confirmation of that round is a majority of `incoming`. A voter of epoch *N* that is not in `incoming` counts toward no majority once it stores the `final` entry. It keeps receiving records and answering the final round until it has signed the final checkpoint or holds a complete one. Then it follows section 8 from the barrier step onward |
| MC7 | **Acting in epoch *N+1*.** Rule CL5: a replica stores, votes for or acknowledges an entry of epoch *N+1*, issues a receipt or signs a checkpoint for it only when it holds the descriptor (it does, inside the `final` entry), the succession certificate (INV-M6) and a complete final checkpoint of epoch *N*. The final checkpoint gates sealing and the entries of epoch *N+1*. It does not change the voting configuration, which MC3 alone decides |
| MC8 | **Abort.** While the joint configuration is in force and its log holds no `final` entry, a leader may append an `abort`, for example when an incoming node has failed or the descriptor of epoch *N+1* does not arrive. From the moment a replica stores it, its configuration is the voters of the descriptor of epoch *N* (MC3), and the entry commits under CR2 in that configuration. Nothing was sealed, and epoch *N* continues |
| MC9 | **Scope.** A membership change that replaces a majority of the voters at once is a move and uses the whole of section 8 |

**Recovery.** In every row, a newly elected leader first commits its term-start record (CR3) under the configuration its own log gives (MC3).

| Crash or loss at this point | Outcome |
|---|---|
| The `joint` entry is stored on some replicas and not committed | A new leader that holds it finishes committing it under the joint configuration and goes on to MC5 or MC8. A new leader that does not hold it was elected under the old configuration; replicas that stored it remove it (CR5) and are back in the old configuration. The change may be started again |
| The `joint` entry is committed, no `final` entry appended | Every later leader holds the `joint` entry (INV-R1) and is elected under the joint configuration. It appends the `final` entry when it holds the descriptor of epoch *N+1*, or an `abort`. Until then the range is open, serves reads and commits writes under both majorities. If the descriptor never arrives nothing is sealed, and the leader aborts |
| The `final` entry is stored on some replicas and not committed | No final checkpoint exists yet, because a checkpoint is formed only at a commit position; no replica is sealed. A new leader that holds the entry was elected by a majority of `incoming` and commits it. A new leader that does not hold it was elected under the joint configuration; replicas that stored it remove it and are joint again; the leader appends it again or aborts |
| The `final` entry is committed, the final checkpoint is not complete | The leader of any later term repeats the final round (rule CL3). Voters that signed are sealed and sign only final statements. No replica acts in epoch *N+1* (MC7) |
| The final checkpoint is complete, a replica lacks it or the succession certificate | That replica does not act in epoch *N+1*. It obtains both from a peer; a sealed replica gives the final checkpoint to it (INV-F2) |
| A majority of the voters of the descriptor of epoch *N* is lost after the `final` entry commits and before the final checkpoint is complete | Epoch *N* cannot be sealed and epoch *N+1* cannot begin. No rule of this section seals an epoch without that majority. This is the loss of the epoch's signing majority |

**INV-R1** At most one leader can commit entries in a given term, and a committed entry is present in the log of every future leader (standard Raft safety, to be checked by model and simulation).
**INV-R2** A node counts toward a majority only as a `voter` in the descriptor of the current epoch or as an incoming voter of a `joint` entry in the stored log of the replica that counts (MC3, MC4). A learner, a `follower`, a node in neither set, and an outgoing voter after it has stored the `final` entry count toward none.

An epoch change made by a membership change is anchored like any other (3.5.1). Until the leaf for epoch *N+1* is provable, clients for which F4 is required get **Unverifiable**; that includes every client that was redirected to the new epoch.

### REPLACE 4.1.1 Epoch changes that keep the hosts, and activation entries

**Change of signer.** Starting or ending a placement delegation, a standby takeover, and the installation of a new authority's signer after an ownership transfer each change the epoch and no host. The closing entry is `EpochClose { successor, evidence }`. The orderer appends it and the voters commit it only with the evidence `0.1.3.3.5` section 4.6 rule 3 requires for the case: the authority's signed delegation or revoke; for a standby takeover, the delegation in force and the voters' own observation of the delegate's silence; for a transfer, the `TransferCommit` (`0.1.3.3.12` OL-40). A replica rejects an `EpochClose` without that evidence.

`EpochClose` is a closing entry (3.2.4, rule CL1). The voting configuration does not change: it has no `Config` entry, and the voters of epoch *N+1* are the voters of epoch *N*. When it is committed (section 4, rule CR2) the leader forms the final checkpoint of epoch *N* (rule CL3), and each voter that signs it is sealed for epoch *N* (rule CL4). An `EpochClose` cannot be lifted by `Unfence` (INV-RL4).

The descriptor of the new epoch is signed as INV-G5 says. The same replicas continue. No data is copied, the journal is not sealed, and its state stays in place; `log_start` is the index after the `EpochClose`. A replica issues a receipt, stores an entry or signs a checkpoint for epoch *N+1* only when it holds the descriptor, the succession certificate and a complete final checkpoint of epoch *N* (rule CL5). If the leader fails between the `EpochClose` and the complete final checkpoint, the leader of a later term repeats the final round. A journal operation addressed to epoch *N* after the replica acts in epoch *N+1* is answered `WrongEpoch` and is sent again.

**Activation.** A new behavior or format is enabled for a range by an `Activate { feature, format }` entry (`0.1.3.3.13` OP-20). It is valid only against the descriptor of its epoch: every `voter` and `follower` named there must have attested the capability in its signed node certificate. Activations are range state under `state_root`; they move with the range and are inherited by the successors of a split or merge. A node refuses to serve a range whose activations its binary cannot read, and reports it. The rules for a member that does not attest, and for rollback, are in that document.

### REPLACE 4.2 Life of an entry in cluster mode, with failures

| State | Entered when | Crash or message loss here |
|---|---|---|
| `Submitted` | The client sends the signed request with its `idem` | Request or response lost: the client retries with the same key. Rule D2 returns the original result, or the request is processed once |
| `Proposed` | The leader has checked INV-RL6, INV-RL4 and rules D1 to D4 and appended the entry to its own log as a Raft record of its term | Leader crashes: the entry survives the election or it does not. The client has no acknowledgement and retries; D2 answers if it survived |
| `Stored` | A node of the voting configuration in force (section 4, rule CR1) has verified the entry (INV-RL6, INV-RL4, INV-RL11) and has it on stable media | The node crashes: it recovers from its log. A torn write is detected by the hash chain and fetched again. A stored entry is not yet committed and can still be removed if a later leader's log conflicts (rule CR5) |
| `Committed` | The leader of the current term has advanced its commit position to or past the entry under rule CR2. Only the leader decides this. It counts stored copies only for a record of its own term; an entry of an earlier term becomes committed only when a later record of the leader's term, at the least its term-start record, commits (rule CR3). While a joint configuration is in force, the count needs a majority of the old voters and a majority of the incoming voters (4.1, rule MC4). Other replicas learn of it from the leader (rule CR4) | Leader crashes before answering: the entry is in the log of every later leader (INV-R1), and that leader commits it by committing its own term-start record. The retry returns the original result. Leader crashes before the count is reached: the entry was never committed and may be lost; the client retries |
| `Applied` | The replica has applied it, in index order, after the trimming of rule D5 at its log time | Replica crashes: it re-applies from the log. Application is deterministic |
| `Confirmed to the client` | The client holds a checkpoint that covers the entry and passes INV-F4 | No signing majority: the write stays `unconfirmed` at the client although it may be committed. The client retries and D2 answers |
| `Anchored` | A core replica holds a history proof for a head at or above its index (3.5.1) | Anchoring delayed: the unanchored rule (3.5.1, 3.5.1.1). The entry stays committed |
| `Rejected` | INV-RL6, INV-RL4, INV-RL11, a rule of 3.3, or a validity rule of 3.2.4 or 4.1 for the entry fails | Nothing is stored. The refusal names the rule. An entry that fails INV-RL6 is evidence against the orderer that proposed it |

### REPLACE 4.3 Quiescence and waking

`0.1.3.3.8` (INV-E4, section 5.1) allows a range with no requests to send no per-range message at all, and relies on the failed leader of an idle range being replaced when the next request arrives and not by a heartbeat timeout. This is the protocol. It changes no safety rule of Raft: terms, votes and Raft records are on stable media and are handled exactly as in section 4. It concerns liveness only, and model M1 must include it (section 17.1, OI-17).

**States of a range at a voter.** There are two, and rule Q1 is the only way from `Active` to `Quiescent`.

| State | Per-range messages it sends | Leaves when |
|---|---|---|
| `Active` | Raft heartbeats, coalesced per node pair. Election timers run | Rule Q1 completes |
| `Quiescent` | None. Its election timer for the range is stopped | A request that needs the orderer, a wake message or a vote request arrives |

A **request that needs the orderer** is a write, a closing entry, a linearizable read (section 4, rule RD2), or a checkpoint-bounded read (rule RD1) for which the replica holds no unexpired checkpoint.

| # | Rule |
|---|---|
| Q1 | **Entering.** When the leader has seen no request that needs the orderer and holds no uncommitted record for the quiesce period (proposed 10 seconds), it sends `Quiesce { term, commit_position }`. A voter that has applied through that position in that term stops its election timer for the range and answers. The leader stops heartbeating only when **every** voter has answered; a range with a voter that is behind or silent stays `Active`. No other event makes a range `Quiescent` |
| Q2 | **Waking, leader present.** A request that needs the orderer wakes the range. A replica that is not the leader forwards it to the leader it last knew. The leader answers with a heartbeat in its term, the range is `Active` at every voter that receives it, and the confirmation round for the checkpoint (3.2.1) doubles as the wake. A checkpoint-bounded read that finds an unexpired checkpoint is answered from it (rule RD1), does not need the orderer and wakes nothing. A linearizable read is never answered that way: it always wakes the range and runs a round (rule RD2). Stub-journal operations do not need the orderer and do not wake the range |
| Q3 | **Waking, leader gone: the request-driven election.** If the forwarded request gets no answer within one election timeout, the replica that holds the request runs a pre-vote and then an ordinary Raft election under the voting configuration its log gives (section 4, rule CR1). Pre-vote keeps a replica that is merely partitioned from raising the term of a healthy range. The new leader commits its term-start record before it serves (rule CR3) |
| Q4 | **Back-off.** A replica that does not win retries with a randomized delay that doubles from one election timeout to at most 32, and only while a request is waiting. With no request waiting it does nothing. An idle range whose leader has died therefore causes no traffic until someone asks for it |
| Q5 | **A range that is read and not written.** Reads answered from an unexpired checkpoint leave the range as it is and do not restart the quiesce period. A read that needs a round wakes the range (Q2). From then the range is `Active` and heartbeats, like any other, until the quiesce period passes with no request that needs the orderer and Q1 completes. There is no state in which a range is awake and sends no heartbeat. A leader that crashes while the range is `Active` is replaced by the ordinary election timeout. A leader that crashes while it is `Quiescent` is found by the next request that needs the orderer: the request times out and Q3 applies, at the cost of one election in the latency of that request |
| Q6 | **Node-level liveness.** Host failure is not detected per range. Two server-profile nodes that are core replicas of at least one shared range exchange one coalesced liveness message per probe period (proposed 60 seconds, at most 128 bytes, `0.1.3.3.8` budget B-BG-08) when they exchanged nothing else in that period. A prober that sees a node miss its probes for the range policy's failure period reports that node as failed for every range the two share. **One report is a nomination and nothing more.** It asks the other core replicas of each shared range to state what they have themselves observed. A core replica signs a failure statement for the node only if it has itself seen the node miss its liveness probes or its audits for the failure period; it never signs on another node's report. A repair replacement removes the node only when the closing entry carries failure statements signed by a majority of the remaining core replicas, which is condition U3 (3.5.1). A replica rejects a closing entry of a repair that carries fewer. A report is not a Raft message and causes no election. Phones send none; a home node's absence is judged by its audits |

| Failure | Outcome |
|---|---|
| `Quiesce` or its answer is lost | The leader keeps heartbeating and the range stays `Active`. Nothing else changes |
| A voter restarts while the range is `Quiescent` | It reads its term, vote and Raft records from stable media and stays `Quiescent` |
| The leader crashes while `Quiescent` | Nothing happens until a request that needs the orderer arrives; then Q3 |
| The leader crashes while `Active` | The voters' election timers expire; pre-vote and an ordinary election follow |
| Two replicas hold requests and both start an election | Ordinary Raft: at most one wins a term (INV-R1); the other backs off by Q4 and forwards |
| The former leader returns after another was elected | It learns the higher term from the first message it receives and steps down (section 4, rule CR5) |
| A node is nominated by one prober and the other core replicas have not seen it fail | Fewer than a majority sign. No repair starts and the node stays in the descriptor |

*Rationale, history and discussion: companion, section 4.3.*

## Changes needed elsewhere

- This part, 3.1.1, host-and-authority row: say that `Config` has the phases `joint`, `final` and `abort` with the signatures of 4.1, and that `Unfence` carries the tuple and signatures of rule CL6.
- This part, 3.5.6: no change in meaning. Section 5 must apply V5 to V10 (not V5 to V8) and rules CL1 to CL8 to the lease holder.
- This part, 3.5.8: in the `Confirmed and signed` row read "V1 to V10" and "the voting configuration in force". In the `Final` row read "signed at a closing entry (3.2.4); a sealed replica signs only further final statements for it until a committed `Unfence` clears the seal". In the `Witnessed` row read "continue under rule AG, marked `anchor_grace`".
- This part, 3.5.1: the italic unanchored rule keeps its wording; add a pointer to 3.5.1.1 after "only local writes are accepted".
- Section 2.1.1 and INV-M6: the succession certificate must be consistent with rule CL5 (complete final checkpoint required; a lifted `Barrier` sets no `log_start`), and with the `final` `Config` carrying the signed descriptor of epoch *N+1*.
- Section 5 (personal mode): define "local writes" for the 24-hour clause; state the lease holder's commit rule that 3.2.4 relies on; state that `term` is the lease number in V2 and V10 terms.
- Section 5.6: name the fork made by an `Unfence` and a successor descriptor for the same `Barrier` (rule CL8) as a case it handles, and who signs its `ForkResolve`.
- Section 6.2: align follower reads and position tokens with rules RD1, RD2 and RD4; no leader lease.
- Sections 6.3 and 6.3.4: list the closing entries at which the journal is sealed (rule CL3 relies on the list); state that each signer computes the digest over its own journal (V9); state that `journal_digest` is optional per checkpoint and how replicas reconcile journals when digests differ.
- Section 8 (moves): `Barrier`, final checkpoint, `Unfence` and succession follow rules CL3 to CL8; outgoing voters follow MC6.
- Section 15: the entries for DR-0010, DR-0011, DR-0015, DR-0039 and DR-0045 must cite the new rules (CR1 to CR5, MC1 to MC9, CL1 to CL8, V9, V10, RD1 to RD4, AG).
- Section 17.1:
  - OI-1 gains the encodings of the `Config` phases, the `Unfence` tuple, the optional `journal_digest` and the term-start record.
  - OI-17 (model M1) must cover Raft records and the term-start record, CR1 to CR5, the joint configurations of 4.1 with every row of its recovery table, the closing rules CL1 to CL8, and RD2.
  - New open item "mark removal record": settled when `0.1.3.3.6` names the record of D6.
  - New open item "lease reads": settled by a specified and modelled lease protocol, or by a decision to keep RD2 only.
- `0.1.3.3.6`: name the committed record by which a key's revocation or expiry enters a range's log (rule D6); confirm that DR-0035 item 5 agrees with 3.5.1.1.
- `0.1.3.3.5` section 7.9: state the 24-hour clause for cluster mode as 3.5.1.1 does.
- `0.1.3.3.8` section 3.7.2 (CS1 to CS6): mirror the new R1, R4 and R5. Section 5.1 and INV-E4: a range is `Active` and heartbeats for at least the quiesce period after each request that needs the orderer; budgets that assumed no heartbeat between read rounds must be recomputed.
- `0.1.3.3.1` section 3.5.3: a commit attestation is F1 inclusion evidence only; say whether the consumer needs the hash chain to an anchored head. Section 8.1.1: the attached-state attestation needs a checkpoint that carries `journal_digest`.
- `0.1.3.3.7` section 16.9: wire forms for the linearizable-read request, the `anchor_grace` mark with *t4*, and `Busy` for a linearizable read.
- Companion sections 3.2, 3.2.1, 3.3, 3.5.3, 3.5.4, 3.5.7, 4 and 4.3: rationale for the changes above.

## Not resolved

None. Two sub-points are recorded as open in the replacement text and do not block the objections they belong to:

- **Mark removal (A-N5).** Marks stay until `0.1.3.3.6` names the committed record that rule D6 keys on. Trimming of the dedup table is fully deterministic now.
- **"Local writes" in personal mode (B-N6).** Section 5 must define the term. The cluster-mode behaviour is fully stated in 3.5.1.1.

Three things I could not check from this part: the content of the succession certificate (2.1.1, INV-M6), the fork procedure of section 5.6, and the journal sealing rules of section 6.3. Rules CL3, CL5 and CL8 refer to them; the lines above say what each must state for the references to hold.