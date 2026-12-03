## Resolutions

### A-N1 - FIXED
The objection is right: "stored on a majority" is not Raft's commit rule and is unsafe for an entry of an earlier term. Section 4 now states the rule as CR1 to CR6: only the leader advances commitment, only by counting a record of its own term, and through both majorities when a joint configuration is in force. A new leader gets its own-term record from a **term marker**. The marker is a Raft record and not an entry of 3.1: it takes no `index`, is outside the hash chain and changes no state, so it cannot collide with a successor's `log_start` or sit above a checkpoint's `index`. Each entry now carries its `term` under `header_hash` (3.1). Blocks: 3.1, 4.

### A-N2 - FIXED
The objection is right: the old text needed votes from nodes that no descriptor or entry authorized. Section 4.1 now has two committed phases, `Config` joint then `Config` final, plus `Config` abort. The joint entry carries the placement signer's signature over the incoming set, and a learner becomes a joint voter when it has stored that entry. The epoch-N descriptor applies until the final entry closes the epoch, and a replica leaves the joint configuration only when it holds the majority-signed final checkpoint. A recovery table covers each crash point, including the gap before the N+1 descriptor exists. INV-R2 is amended to admit joint voters. Block: 4.1.

### A-N3 - FIXED
The objection is right. INV-RL4 now exempts exactly one entry: an `Unfence` that satisfies rule C6, at the index directly above the `Barrier` it names. C6 and C7 say how a replica validates it from its own log and when the epoch and the seal reopen. Block: 3.2.1.

### A-N4 - FIXED
The objection is right. Rule C1 is now the single list of closing entries and includes `Config` of phase final and `EpochClose`; C3 requires a final checkpoint at every one of them; C4 and V1 stop every other signature for the epoch. A final checkpoint's `valid_until` is fixed by the closing entry's log time, so a closed epoch cannot be kept fresh by signing again. The confirmation round now separates acknowledgements from signatures and states which quorum gives which at each phase. C5 requires a signer in epoch N+1 to hold N's completed final checkpoint first, so an interrupted final round never has to be finished after the successor has started. Blocks: 3.2, 3.2.1, 4.1, 4.1.1, 3.5.8.

### A-N5 - FIXED
The objection is right: optional trimming makes range state differ between replicas. D5 now makes trimming part of applying an entry, at that entry's log time, on every replica, and forbids removal at any other moment. D6 ties mark removal to the same step. The committed record that carries a key's revocation or expiry is owned by `0.1.3.3.6` and the material here does not name it, so D6 says no mark is removed until it is named, and records that as open. Block: 3.3.

### A-N6 - FIXED
The objection is right. New condition V9 lets a voter sign a statement carrying `journal_digest` only if the digest it computes over its own journal equals it. The digest is now optional, so a read or write confirmation does not wait for journals to agree, and a rule that relies on the digest accepts only a checkpoint that carries one. Two digests at one position and time mean the journal is unattested there. Blocks: 3.2, 3.2.1.

### A-N7 - FIXED
The objection is right: Q1 and Q5 contradicted each other. Q1 is now the only way into `Quiescent`. Q5 says a range that is read and not written stays `Active` and heartbeats until Q1 completes. Block: 4.3.

### A-N8 - FIXED
The objection is right: the lease was never defined. It is removed. A linearizable read now always takes a read-index confirmation round whose `index` is fixed after the read reaches the leader (section 4 Reads, R1). Blocks: 4, 3.2.2, 4.3.

### B-N1 - FIXED
The objection is right. C1 is the one closing set; `Config` final and `EpochClose` seal with a final checkpoint like `Barrier`, `Split` and `Merge`. `Unfence` is specified as clearing the seal of the same epoch (C6, C7), after which ordinary checkpoints of that epoch are valid under V1 and INV-RL9. C8 makes the placement signer the single decider between `Unfence` and succession for one `Barrier`, in both directions, so the result does not depend on message order at a replica. Blocks: 3.2.1, 4.1, 4.1.1.

### B-N2 - FIXED
The objection is right. V9 is the numbered condition beside V7, and the signature statement of 3.2.1 now says what the signer attests about the journal. Block: 3.2.1.

### B-N3 - FIXED
The objection is right: the text gave two outcomes for one case. The grace is kept, and its answer is **Current** carrying the mark `anchor_grace`. Section 3.5.3 lists the conditions G1 to G5, and 3.5.4 says what the marked answer guarantees. F5 is no longer waived in the grace: it is checked against the leaf the client verified at its last F4 pass, and the dishonest-majority bound is stated in those terms. The closing paragraph of 3.5.4 now says who gets **Unverifiable**. Blocks: 3.5.3, 3.5.4, 3.2.1.

### B-N4 - FIXED
The objection is right. Section 4 now says every read returns the state proven at the checkpoint attached to the response, and that its currency is the bound of 3.5.4. A read that needs the head as of its arrival is the linearizable read of A-N8. Block: 4.

### B-N5 - FIXED
The objection is right about the wording. R4 now orders the steps: the voter checks every statement first, then builds the tree whose leaves are exactly the statements that passed. A failed statement is not a leaf and has no path. Block: 3.2.2.

### B-N6 - FIXED
The objection is right: cluster mode has no local write. New section 3.5.1.1 lists what a cluster range commits in each unanchored interval. After 24 hours that is the always-accepted narrowing writes plus the entries of a repair replacement under U1 to U4, each by the ordinary commit rule; no unreplicated write exists. What "local writes" means in personal mode belongs to section 5 and is recorded as open. Block: 3.5.1.1.

### B-N7 - FIXED
The objection is right. Section 3.5.5 now limits the F4 claim to clients that evaluate F4, and states how long a colluding former quorum still gets answers accepted by a client in continuous contact. F4 is tightened: a witnessed leaf for a later epoch, once the client has verified it, fails F4 for the earlier epoch whatever older proof is stapled. Blocks: 3.5.3, 3.5.5.

### B-N8 - FIXED
The objection is right. Q6 now says one prober's report only nominates the node. The closing entry of the repair is valid only with the signed statements of a majority of the remaining core replicas, each from its own observation, as U3 says. Block: 4.3.

### B-N9 - FIXED
The objection is right. Section 3.2.3 now says the attestation proves inclusion under an F1 quorum signature of that epoch and nothing more. It no longer calls this the INV-F4 check, and it says what a verifier must add if it needs more. Block: 3.2.3.

## Replacement text

Each block starts with the section's own heading. The blocks for 3.2 and for 4 replace the text from that heading down to the next sub-heading (3.2.1 and 4.1); the sub-sections are replaced by their own blocks or stand unchanged.

### REPLACE 3.1 Entry

### 3.1 Entry

Entries are in the canonical deterministic encoding.

| Field | Meaning |
|---|---|
| `range_id`, `epoch`, `index` | Position. `index` is dense, starts at 1 for a range's first epoch, never restarts at an epoch change, and continues across a split or a merge (2.3). Only entries take an `index`. A term marker (section 4) is not an entry and takes none |
| `term` | Cluster mode: the Raft term of the leader that appended the entry. Personal mode: the lease number. It never decreases along the log. A replica rejects an entry whose `term` differs from the term of the Raft record that carries it |
| `prev_hash` | Hash of the previous entry. The hash of an entry is `H("hn/log-entry/v1", prev_hash, header_hash, hash(ops))`, where `header_hash` covers every other field, `term` included, and `hash(ops)` is the Merkle root over the entry's operations in order, the value `author_sig` covers. This form lets a commit attestation (3.2.3) prove one operation and one position without the rest of the entry |
| `hlc` | Hybrid logical clock timestamp from the orderer. Its physical part is the **log time** used by 3.3. It never decreases along the log |
| `author` | Principal that requested the change |
| `author_key` | Identifier of the key that made `author_sig`: one device key of the author, or one delegate key. Never a key shared by two devices (5.2) |
| `idem` | Idempotency key: `(author_key, client_seq)`. Each signing key has its own `client_seq` sequence for each `range_id`, starting at 1. |
| `issued_at` | Time the author created the request. Accepted only inside the window of 3.3: not older than the dedup window, and not later than the log time plus the clock tolerance |
| `retry_of` | Optional. `(predecessor range_id, client_seq)` when the request is a re-signed retry of one first sent to a range that has since split or merged (2.3.6) |
| `ops` | One or more operations, applied atomically |
| `auth` | Reference to the capability that authorized it |
| `author_sig` | Signature by `author_key` over `(range_id, author_key, client_seq, issued_at, retry_of, hash(ops), auth)`. Required for every owner-state operation (3.1.1). Made on the client; the orderer cannot produce it |

Operations are in two classes.

*Rationale, history and discussion: companion, section 3.1.*

### REPLACE 3.2 Checkpoints

### 3.2 Checkpoints

The range does not sign every entry. It signs **checkpoints**. One structure serves two purposes: it covers the log up to an index, and it states how fresh that position is.

```
Checkpoint = {
  range_id, epoch, index,
  entry_hash,          // hash(entry[index]); covers all earlier entries by the hash chain
  term,                // cluster mode: the Raft term of the leader that requested the signatures. Personal mode: the lease number
  state_root,          // root of the range's owner state after applying entry[index] (see below). The journal is not under it
  journal_digest,      // optional. The journal digest of 0.1.3.3.3 section 2.5.2 (6.3.4). Present only when every signer computed this value itself (3.2.1, V9)
  placement_hash,      // hash of the signed descriptor for `epoch`
  serving_head,        // hash of the newest serving index for the range, if any (0.1.3.3.10 section 9.2)
  detached_head,       // hash of the newest detached index, if any (2.4)
  hlc,
  issued_at, valid_until,
  final,               // true exactly when entry[index] is a closing entry (3.2.1, rule C1)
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

The idempotency state of 3.3 is range state and is under `state_root`.

The journal has no order relative to the log, so it is not under `state_root`. `journal_digest`, when present, commits to the journal each signer held when it signed. A checkpoint without it says nothing about the journal, and a rule that relies on the digest accepts only a checkpoint that carries one. Node-local records (`0.1.3.3.3` lists them) are under neither.

*Rationale, history and discussion: companion, section 3.2.*

### REPLACE 3.2.1 What a signature on a checkpoint states

#### 3.2.1 What a signature on a checkpoint states

A signature on a checkpoint is the statement: **"As of `issued_at`, `index` is the highest committed position of this range that I know of, I hold the entry there, I have signed nothing for this range that this contradicts, and, if `journal_digest` is present, it is the digest of the journal I held when I signed."**

**Cluster mode, how one is formed.**

1. Only the leader forms a checkpoint, and only after its term marker is committed (section 4, CR4 and CR5). `index` is the leader's commit index: the index of the highest committed entry. Term markers have no index, so `index` is always the index of an entry.
2. The leader chooses `issued_at` and sends the statement, in its current term, to every member of the configuration in force (section 4, CR1).
3. Each member answers in that term. Its answer is an **acknowledgement**: it recognises the sender as leader of that term. This is Raft's read-index answer. A member that is a `voter` in the descriptor for `epoch`, and for which V1 to V10 hold, adds its **signature** to the same answer. A member that is not in that descriptor (an incoming joint voter, 4.1) acknowledges and never signs.
4. The round is complete when the leader holds, all given in its current term, the acknowledgements and the signatures of this table. The leader's own count. A leader that loses its term before then discards the round.

| Configuration in force | Acknowledgements needed | Signatures needed |
|---|---|---|
| The voters of the descriptor for `epoch` | A majority of them | A majority of them. The same answers serve as both |
| Joint (4.1): from a stored `Config` of phase joint until the replica leaves the joint configuration. This includes the final checkpoint of an epoch closed by `Config` of phase final | A majority of the old voter set **and** a majority of the incoming set | A majority of the voters of the descriptor for `epoch`, which is the old set. Incoming voters sign nothing for this epoch, and rule F1 does not count them |

If either quorum is missing there is no checkpoint. Reads are answered as 3.5.4 says and writes stay `unconfirmed`.

A voter signs only if all of these hold:

| # | Condition |
|---|---|
| V1 | It is a `voter` in the descriptor for `epoch`. It is not sealed for that epoch (rule C4), unless this is a final statement for the closing entry of its seal. If `epoch` succeeds another epoch, it holds what rule C5 requires |
| V2 | The request comes from the leader of the voter's current term, and `term` is that term |
| V3 | It holds the entry at `index` and its hash is `entry_hash` |
| V4 | `index` is not below the commit index the voter itself knows |
| V5 | It has not signed a checkpoint for this range with an earlier or equal `issued_at` and a higher `(epoch, index)` (INV-RL10) |
| V6 | `issued_at` is within the clock tolerance of its own clock |
| V7 | It has applied the log through `index`, and the state root it computed there equals `state_root` |
| V8 | It has verified the serving index that `serving_head` names (`0.1.3.3.10` section 9.2) and the detached index that `detached_head` names (2.4): each is signed by the placement signer and its counter is not lower than the last this voter verified |
| V9 | If `journal_digest` is present: the digest the voter computes over the journal it holds at the moment of signing, by `0.1.3.3.3` section 2.5.2, equals it; and the voter has signed no statement with the same `(epoch, index, issued_at)` and a different `journal_digest`. If the digest is absent the voter attests nothing about the journal |
| V10 | `final` is true exactly when the entry at `index` is a closing entry (rule C1). When it is true: the voter holds no `Unfence` above that entry, and `valid_until` equals that entry's log time plus the range's freshness period (rule C3) |

A voter that withholds its signature says which condition failed. It still acknowledges if V2 holds.

**Personal mode.** The lease holder signs, under a lease it holds a certificate for (5.2). `index` is the last entry it has on stable media. Conditions V5 to V10 apply to it.

| Mode | Who signs | When one is issued |
|---|---|---|
| Cluster | A majority of the `voter`s named in the descriptor for `epoch`, by the procedure above | At least every 256 entries or 1 second of activity (proposed); for each batch of writes whose clients are waiting to confirm them (INV-F4); always at every closing entry (the final checkpoint, rule C3), at `Unfence`, and at `Config` of phase joint or abort; and on demand when a read arrives and no unexpired checkpoint exists |
| Personal | The lease holder's device key | Same triggers, when the device is running |

- **Validity.** `valid_until - issued_at` is the freshness period. It is a value of the range's policy: by default 30 seconds in cluster mode and 5 minutes in personal mode (proposed), never under 5 seconds (the energy floor of `0.1.3.3.8` section 5.1) and never over the anchor bound of 5 minutes (a ceiling, proposed). A new checkpoint may repeat the same `index` with a later `issued_at` **only when no entry above it has committed**; that is how a range with no writes proves it is still current. A final checkpoint is the exception to all of this: its `valid_until` is fixed by rule C3 and no repetition moves it.
- **The journal digest.** The leader puts its own computed digest in the statement. A voter whose digest differs withholds its signature (V9). If a round fails to reach its signature quorum for that reason, the leader forms the statement again without the digest, so that reads and write confirmations do not wait for journals to agree. Of two checkpoints at one `(epoch, index)` that pass F1, the one with the later `issued_at` is the newer statement about the journal. If a verifier is shown two with the same `issued_at` and different digests, the journal is **unattested** at that position: no rule that needs the digest is satisfied by either.
- **Idle ranges stay idle.** A range nobody reads or writes issues no checkpoints and sends no messages. The first read after a quiet period costs one confirmation round among the voters, and its result is reused for the whole validity period.
- Because entries are hash-linked, one checkpoint covers every entry up to its index.
- Object versions carry the author's own signature in their manifest independently of the log. A reader verifying that one object is authentic does not need the log. A reader deciding whether it is **current** needs a checkpoint (3.5).

**Closing entries, the final checkpoint and the seal.** These rules apply in both modes. In personal mode "the leader" and "a majority of voters" both read "the lease holder".

| # | Rule |
|---|---|
| C1 | **The closing entries.** The entries that close an epoch are `Barrier`, `Split`, `Merge`, `Config` of phase final (4.1) and `EpochClose` (4.1.1). This is the only list. `Config` of phase joint or abort does not close an epoch |
| C2 | **Nothing after a closing entry.** When a closing entry is at index *c* in epoch *N*, no entry of epoch *N* at an index above *c* is valid, with one exception: an `Unfence` that satisfies C6, at index *c + 1*, above a `Barrier`. A replica rejects any other entry there (4.2, `Rejected`). Term markers are not entries; they take no index and this rule does not concern them. The succeeding epoch's `log_start` is *c + 1* in every case. This is INV-RL4 |
| C3 | **The final checkpoint.** A leader whose commit index is the index *c* of a closing entry forms a checkpoint at *c* with `final = true`, and forms no other kind of checkpoint for that epoch. It keeps trying, on each request that needs a checkpoint and on each new term, until it holds one signed by a majority of the epoch's voters. `issued_at` is chosen as for any checkpoint. `valid_until` is the closing entry's log time plus the range's freshness period: it is fixed by the log and not by when the checkpoint is formed, and the 5-second floor does not apply to it. A final checkpoint formed late is therefore already expired for rule F3; it is still the evidence of the seal. After a leader change a new leader may form another final statement for the same closing entry. It can differ from the earlier one only in `issued_at`, `term`, `journal_digest`, `serving_head` and `detached_head`, and it cannot be valid for longer. A voter that already holds a majority-signed final checkpoint for the closing entry answers with it, and the leader adopts it and stops |
| C4 | **The seal.** A replica that has signed a final statement for the closing entry at *c* is **sealed** for epoch *N* at *c*. A sealed replica signs nothing for epoch *N* except another final statement for the same closing entry (C3), and returns no checkpoint of epoch *N* except inside a `Moved` notice (INV-F2). The seal does not stop Raft: a sealed replica still votes and still stores term markers. The seal is cleared only by C7 |
| C5 | **Acting in the next epoch.** A replica stores an entry of, issues a receipt for, or signs a checkpoint of the epoch that succeeds *N* only when it holds three things: the descriptor of that epoch, the succession certificate (INV-M6), and a final checkpoint of epoch *N*, at the closing entry the certificate names, signed by a majority of epoch *N*'s voters. For a merge it holds this for each epoch that is succeeded. If one is missing the replica answers `WrongEpoch` and asks for the missing item. Every signer in the new epoch therefore already holds a complete final checkpoint of the old one, and a final round for epoch *N* never has to be completed after the next epoch has begun |
| C6 | **A valid `Unfence`.** An `Unfence` is valid only if all of these hold: the entry directly below it, at index *c*, is a `Barrier` of the same epoch; the `Unfence` names *c* and the hash of that entry; it carries the signature of the `placement_signer` named in the descriptor of epoch *N* over `(range_id, N, c, that hash)`; and the replica holds no descriptor and succession certificate for an epoch that succeeds *N* at that `Barrier`. A replica checks this from its own log before it stores or votes for the entry. An `Unfence` lifts a `Barrier` only; no entry lifts a `Split`, a `Merge`, a `Config` of phase final or an `EpochClose` |
| C7 | **What `Unfence` does.** An entry at index *c + 2* or above is valid when the entry at *c + 1* is a valid `Unfence`, until the next closing entry. A leader that has stored an `Unfence` forms no further final statement at *c*. A replica clears its seal at *c* when it knows the `Unfence` is committed (section 4, CR6); from then on it signs ordinary checkpoints of epoch *N* at indexes of *c + 1* and above. A final checkpoint at *c* that was already signed remains a true statement about position *c*. It expires by C3, and it is not evidence for a succession (C5 needs the closing entry the certificate names) |
| C8 | **One decision for one `Barrier`.** For one `Barrier`, identified by `(range_id, N, c, entry hash)`, the placement signer of epoch *N* signs either an `Unfence` or what makes the successor actionable (the descriptor of the succeeding epoch, or its part of the succession certificate, as 2.1.1 and section 8 define), never both. It puts its choice on stable media before it releases either signature. Two such signatures for one `Barrier` are transferable proof of the signer's fault. A replica applies the same rule in both directions: one that has stored an `Unfence` for a `Barrier` never acts on a succession that closes at that `Barrier`, and one that holds such a succession rejects the `Unfence` (C6). Because a conforming signer issues only one of the two, the order in which messages reach a replica cannot produce two outcomes. A replica that sees both stops signing for the range in both epochs and reports the proof |

**What the attestation is worth, and under which assumption.**

| Assumption about the range's voters (or the lease holder) | What a **Current** answer guarantees |
|---|---|
| They follow the protocol and may crash, restart, be slow or be partitioned. This is the cluster-mode trust scope of section 4 | The state is at most one freshness period plus the clock tolerance behind the committed head. A leader confirmed in its term after `issued_at` holds every committed entry (INV-R1), and it signs only at its commit index |
| A majority of voters, or the lease holder, signs dishonestly | They can sign a fresh checkpoint over an old index. The answer is then not behind the committed head by a bounded time. What still holds: it is not below the index in the range's witnessed leaf that the client last verified (rule F5), which can be as old as the range's last epoch change or head refresh (3.5.1), and during the anchor grace as old as the client's last F4 pass; it is not below the highest position the client has itself verified (F2) or any position token the caller holds (INV-RC1); and if any party holds a checkpoint by the same key with an earlier `issued_at` and a higher position, the two are transferable proof of the fault (INV-RL10) |

The entry for DR-0039 item 4 (section 15) cites both rows.

**INV-RL1** `entry[i].prev_hash = hash(entry[i-1])` for every `i` above `log_start`.
**INV-RL2** For one range and index there is at most one entry that any checkpoint covers. Two checkpoints covering different entries at the same index are transferable proof of equivocation by every key that signed both.
**INV-RL3** An entry is **committed** when the mode's rule says so (sections 4 and 5). State is produced only from committed entries, in index order, and application is deterministic.
**INV-RL4** An entry at epoch *N* is valid only if its `index` is at or after epoch *N*'s `log_start` and it is not above a closing entry of epoch *N* (C1). The one exception is an `Unfence` that satisfies C6, at the index directly above the `Barrier` it names; entries above a valid `Unfence` are valid until the next closing entry (C7). Every replica checks this from the log itself; it does not depend on a replica learning of the closing entry at any particular time.
**INV-RL9** A replica signs a checkpoint only under conditions V1 to V10 (in personal mode: only as the holder of a certified lease, with V5 to V10). A replica sealed for an epoch signs nothing for that epoch except a final statement for the same closing entry, until a committed `Unfence` clears the seal (C7).
**INV-RL10** No key signs two checkpoints for one range such that the one with the later `issued_at` has the lower `(epoch, index)`. Two such checkpoints are transferable proof of regression by every key that signed both.

*Rationale, history and discussion: companion, section 3.2.1.*

### REPLACE 3.2.2 Checkpoint rounds under load

#### 3.2.2 Checkpoint rounds under load

Many ranges read inside one freshness period each need a signing round. These rules bound the cost. They are protocol; the values (a batching window of 5 milliseconds, 1,024 statements per message, 4,096 waiting ranges, all proposed) are budgets in `0.1.3.3.8` section 3.7.2, which states the same rules as CS1 to CS6.

| # | Rule |
|---|---|
| R1 | **Single flight.** At most one round is in flight per range. A read that arrives meanwhile waits for it, up to its own deadline, and shares the result. A read that asks for a linearizable answer (section 4) does not share a round whose `index` was fixed before the read reached the leader. It waits for the next round, and that round serves every linearizable read that reached the leader before its `index` was fixed |
| R2 | **Expiry triggers nothing.** A checkpoint is formed because a read or a write confirmation needs one, or a trigger of the table in 3.2.1 fires. It is never formed because the last one expired |
| R3 | **Several ranges in one message.** A leader with rounds due for several ranges that share a voter node may send that node one message carrying all of them |
| R4 | **One signature for a batch.** The voter first checks V1 to V10 for every statement of the message separately. It then builds a hash tree whose leaves are exactly the statements that passed, in the order they have in the message, and signs the root once, in the domain `hn/checkpoint-batch/v1`. A statement that failed is not a leaf of the tree; there is no path for it, and the answer names it with the condition that failed. Each checkpoint that passed carries the signature and its path. Wherever this document speaks of a signature on a checkpoint (F1, INV-RL2, INV-RL9, INV-RL10), a batch signature with a valid path is one |
| R5 | **Bounded queue, honest overload.** A node holds a bounded number of ranges waiting for a round. A read that cannot be given a round is answered with the newest checkpoint held and its true age (**Stale by a known age**), or with `Busy` and a `retry_after`. It is never answered with an unsigned, extended or re-dated checkpoint |

### REPLACE 3.2.3 Attestations made from a checkpoint

#### 3.2.3 Attestations made from a checkpoint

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

The verifier recomputes the entry hash, walks `chain` to `checkpoint.entry_hash`, and checks the checkpoint by rule F1 against the descriptor of that epoch. An attestation is made from the first checkpoint at or after the entry, so `chain` is at most one checkpoint interval long (256 entries, proposed). It is encoded in the canonical deterministic encoding with the fields in the order shown; the byte widths are fixed together with the entry and checkpoint encodings (section 17.1, OI-1).

**What it proves and what it does not.** A commit attestation proves one thing: a majority of the voters named in that epoch's descriptor (in personal mode, the lease holder) signed a checkpoint whose chain includes this entry at this index with this log time. It is a statement about the past under F1 alone. F2 to F5 are not evaluated: the checkpoint may be expired, and nothing shows that its epoch is the anchored one or that its branch is the one the range kept. It is therefore **not** the check of INV-F4, and a client never reports a write as successful on a commit attestation. A verifier that must also exclude a forked or superseded branch adds its own evidence: the leaf of rules F4 and F5 for that epoch, or a history proof for a head at or above the entry (3.5.1).

**Attached-state attestation.** When a capsule is exported with attached state (inbound stubs, decisions), the keys that sign checkpoints for the range and epoch sign, to the same threshold, the attestation of `0.1.3.3.1` section 8.1.1 in the domain `hn/attached-attest/v1`. A signer signs only if it holds the range's state and journal at the stated checkpoint index and its own computation of the attached sets agrees. The checkpoint it names must carry `journal_digest` (3.2.1, V9). In personal mode the lease holder signs. It is a second signature and not a proof, because `journal_digest` proves equality of sets and not membership (6.3.4).

### REPLACE 3.3 Idempotency

### 3.3 Idempotency

A retried request must not apply twice, and a delayed duplicate must not undo a later change.

**State, per range.** It is part of range state, is under `state_root` (3.2) and moves with the range (INV-M4). It is a function of the committed log alone: every change to it, removals included, is made by applying an entry (rules D4 to D6).

| Item | Content |
|---|---|
| Dedup table | `idem` to `(result, issued_at, ops_hash)` for requests applied in this range. `ops_hash` is the `hash(ops)` the author signed |
| Marks | For each `author_key`, the highest `client_seq` applied. For each enrolled device key of a personal range, also a **fold mark**: the highest device-log index folded and the hash of that entry |
| Inherited tables | One per predecessor range after a split or merge (2.3.2), labelled with the predecessor's `range_id`, read-only |

**Time base.** Every rule below uses **log time** *T*: the physical part of the `hlc` of the entry being decided. Log time never decreases along the log. A replica refuses to store, vote for or issue a receipt for an entry whose log time is ahead of its own clock by more than the clock tolerance, so an orderer cannot run log time into the future. Because the rules use log time and not each replica's clock, every replica reaches the same decision for the same entry. A term marker (section 4) is not an entry: it has no log time and none of these rules applies to it.

**Order of evaluation.** For an entry with log time *T*: first the trimming of D5 and D6 at *T*, then D1, D2, D3, D4 in that order. The orderer evaluates a request against the state as it will stand at the entry's position, trimmed to the log time it assigns. Every replica repeats the evaluation when it verifies the entry and rejects an entry whose outcome differs.

| # | Rule | Result on failure |
|---|---|---|
| D1 | **Window.** `T - W <= issued_at <= T + tolerance`, where *W* is the dedup window (proposed 10 minutes) and the tolerance is the clock tolerance (proposed 5 seconds) | `Expired` if too old; `NotYetValid` if too far in the future |
| D2 | **Duplicate.** If `idem` is in the dedup table and the request's `hash(ops)` equals the stored `ops_hash`, the original result is returned and nothing is appended. If the hash differs, the key was reused for a different request; it is refused and nothing changes | `IdempotencyMismatch` on a different hash |
| D3 | **Stale.** If `client_seq` is at or below the mark for `author_key` and `idem` is not in the table, the request is refused | `Stale` |
| D4 | Otherwise the request is applied, the result is recorded under `idem`, and the mark is raised | - |
| D5 | **Trimming the table.** Trimming is part of applying an entry and happens at no other time. When a replica applies an entry of the range with log time *T*, of either class, it first removes every record of the dedup table and of the inherited tables for which `T > issued_at + W + tolerance`. A replica never removes a record for any other reason: not by its own clock, not under memory pressure, not during compaction or snapshotting. The table at index *i* is therefore the same on every replica (INV-RL3). From the removal on, D1 refuses the same signed request for ever, because log time does not go back | - |
| D6 | **Marks last as long as the key.** The mark of a key is kept while the key is valid in its key history. It is removed only in the same step as D5, when the entry being applied has a log time more than `W + tolerance` after the log time at which this range's own state recorded the key as revoked or expired. It is never removed for inactivity and never by a replica's own clock. **Open:** which committed record of the range carries a key's revocation or expiry is for `0.1.3.3.6` to name. Until that record is named and is under `state_root`, no mark is removed (section 17.1) | - |
| D7 | **Retry across a split or merge.** A request with `retry_of` is looked up in the inherited table of that predecessor. Found: the original result is returned. Not found, and D1 passes: it is applied as new. Inherited tables are trimmed by D5 | - |
| D8 | **Device-log entries.** An entry folded from a device log (5.2) is exempt from D1, because a device may be offline for longer than any window. Its replay protection is the fold mark of its device key: an entry at or below the mark is skipped, and the next entry must chain to the hash in the mark (INV-P2). **A fold mark is never trimmed** while the range exists. The number of fold marks is the number of devices | - |

**Outcome lookup.** A client that does not know whether a request was applied asks `CommitStatus(author_key, client_seq)` (wire form `COMMIT_STATUS`, `0.1.3.3.7` section 16.9 rule 4). It is a read of this state at the index of the checkpoint returned with it, appends nothing, and carries the freshness outcome of 3.5 like any read.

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

The unanchored rule of 3.5.1 is worded for both modes. In cluster mode it means exactly the following.

**Cluster mode has no local write.** Every write of a cluster range, however long the range has been unanchored, is an entry committed by the commit rule of section 4 (CR1 to CR3): stored by a majority of the voters in force and committed by the leader. The words "only local writes are accepted" introduce no unreplicated write, no single-replica write and no smaller quorum in cluster mode.

| Unanchored for | What a cluster range commits |
|---|---|
| Up to 1 hour (`UNANCHORED_WIDEN_LIMIT`, proposed) | Every valid entry |
| More than 1 hour, up to 24 hours (`UNANCHORED_WRITE_LIMIT`, proposed) | Every valid entry except those on the "refused while unanchored" list of `0.1.3.3.6` DR-0035 item 5 and placement changes other than a repair replacement |
| More than 24 hours | Only these: (a) the entries on the "always accepted while unanchored" list of `0.1.3.3.6` DR-0035 item 5: revocations, refusals, consent withdrawals and the other narrowing records listed there; (b) the entries of a repair replacement that meets U1 to U4: its `Config` entries of phase joint, final and abort (4.1), and the `EpochClose` of the one standby takeover U1 permits |

In every row each entry needs the section 4 majority. Term markers are not entries and not writes; elections, term markers and checkpoint rounds continue in every row, and reads are answered with the outcomes of 3.5.4. A request the row does not allow is refused, nothing is stored, and the refusal names the unanchored rule (4.2, `Rejected`). When a core replica again holds a history proof (3.5.1) the first row applies.

**Personal mode.** What "local writes" are in personal mode, and what happens to them when the range is anchored again, is for section 5 to state. This part does not define it. It is recorded as open in section 17.1.

### REPLACE 3.5.3 Client rule

#### 3.5.3 Client rule

The client keeps, per range: the highest `(epoch, index)` it has verified; the time it last passed rule F4 for the range; the leaf it verified at that pass (its epoch, `placement_hash`, index and entry hash); and the newest witnessed log checkpoint it has verified. "The leaf" below is the range's leaf in its zone's placement anchor (3.5.1), shown by the first-contact proof of `0.1.3.3.5` section 4.7.1.

| Check | Rule |
|---|---|
| F1 Signatures | The checkpoint is signed by a majority of the voters named in a descriptor whose hash equals `placement_hash`, and that descriptor is signed by the range's placement signer under INV-G5. In personal mode: it is signed by the device that holds a lease the client has a certificate for (5.2), and that device key is not revoked (5.7) |
| F2 Monotonic | `(epoch, index)` is not lower than the highest the client has verified for this range, or for a predecessor of it by lineage (2.3.6) |
| F3 Unexpired | `issued_at - tolerance <= now <= valid_until + tolerance`, with the stated clock tolerance (proposed 5 seconds). `now` is the later of the client's own clock and the time of the newest witnessed log checkpoint the client has verified, so setting a client's clock back cannot make an expired checkpoint pass |
| F4 Anchored placement | The leaf, proven against a witnessed log checkpoint no older than the anchor bound (proposed 5 minutes), commits to **exactly the `epoch` and `placement_hash` of this checkpoint**. A leaf for any other epoch, earlier or later, fails F4. The client always uses the newest witnessed log checkpoint it has verified: once it has verified, from any source, a witnessed leaf of this range for a later epoch, or a terminal leaf, F4 fails for every earlier epoch, whatever older proof is stapled to the response, even one still inside the anchor bound. A terminal leaf means the range was split or merged, and the client follows the bundle. There is no chaining from an earlier anchored epoch to a later descriptor |
| F5 Anchored floor | The checkpoint's `index` is not below the index in the leaf; and if the two are equal, `entry_hash` equals the entry hash in the leaf |

**When F4 and F5 are required.**

- The client has no verified position for the range (first contact).
- The client last passed F4 for this range longer ago than the anchor bound. A client in continuous contact therefore re-checks the anchor once per anchor bound; the proof is stapled, so this costs bytes and no round trip.
- After any `Moved`, `WrongEpoch`, `SplitBundle` or `MergeBundle`: that is, whenever the epoch or the `range_id` the client is talking to changes.

Otherwise F1 to F3 suffice. A client's own memory is never the only defence on first contact.

**When no recent witnessed checkpoint can be obtained: the anchor grace.** When F4 and F5 are required and the client cannot evaluate them on a witnessed log checkpoint inside the anchor bound, it may stand on its last F4 pass if all of these hold:

| # | Condition |
|---|---|
| G1 | It has passed F4 and F5 for this `range_id` and this `epoch` before |
| G2 | Since that pass it has received no `Moved`, `WrongEpoch`, `SplitBundle` or `MergeBundle` for the range |
| G3 | It cannot obtain a witnessed log checkpoint inside the anchor bound from any replica it can reach or from the map directly |
| G4 | Not more than the anchor grace (proposed 1 hour) has passed since that F4 pass |
| G5 | It has verified no witnessed leaf of the range for a later epoch and no terminal leaf |

In the grace the client checks F1, F2 and F3 as always. F5 is not waived: it is checked against the leaf the client verified at its last F4 pass. F4 is satisfied by that leaf, which names this epoch and `placement_hash`. The outcome is then **Current carrying the mark `anchor_grace`** and the time of the last F4 pass (3.5.4); it is never reported as an unmarked **Current**. If any of G1 to G5 fails the outcome is **Unverifiable**. The grace never applies to first contact or to a new epoch or range.

*Rationale, history and discussion: companion, section 3.5.3.*

### REPLACE 3.5.4 The contract: three outcomes

#### 3.5.4 The contract: three outcomes

| Outcome | Condition | What the reader may rely on |
|---|---|---|
| **Current** | F1, F2, F3 hold, and F4 and F5 where required | Under the first assumption of 3.2.1: the data reflects every write committed to the range up to at most one freshness period plus the clock tolerance before now, under the placement that was the latest witnessed one at most one anchor bound before now. Under the second assumption: the data is not below the index of the leaf the client last verified, not below the highest position the client has verified, and not below any position token the caller holds |
| **Current**, mark `anchor_grace` | F1, F2, F3 hold; F4 and F5 are required and cannot be evaluated on a witnessed checkpoint inside the anchor bound; G1 to G5 of 3.5.3 hold | Under the first assumption: the same bound on committed writes. The placement is the one that was the latest witnessed when the client last passed F4, which is up to the anchor bound plus the anchor grace ago; a placement change witnessed since then is not known to the client. Under the second assumption: not below the leaf verified at that pass and not below the client's own highest verified position. The answer carries the mark and the time of the last F4 pass. It is **Current** for INV-F1 and INV-F3; a caller may refuse marked answers |
| **Stale by a known age** | F1 and F2 hold; F4 and F5 hold where required, or the anchor grace applies; F3 fails because the checkpoint has expired | The data was current at `issued_at` in the same sense, with the mark `anchor_grace` if the grace was used. The age `now - issued_at` is reported. Returned only to a caller that asked to accept stale data; never used to grant anything |
| **Unverifiable** | Anything else: no checkpoint, F1 or F2 fails, F4 or F5 is required and neither it nor the grace can be shown, or F3 fails and the caller did not ask for stale data | Nothing about currency. The object may still be authentic. It is never presented as current, and nothing may be granted on it |

There are three outcomes. The mark does not make a fourth: it tells the caller which of the two placement bounds of **Current** applies.

A caller that did not ask for stale data and reaches a replica whose checkpoint has expired is told **Unverifiable** with the reason `expired`, and the client library tries another replica before it reports that to the application.

Stated bound: in cluster mode, with voters that follow the protocol, a **Current** answer is at most `freshness period + clock tolerance` behind the range's committed state (35 seconds as proposed). Without the mark, its placement is the latest witnessed one as of at most `anchor bound` ago (5 minutes as proposed). With the mark `anchor_grace`, its placement is the one witnessed at the client's last F4 pass, at most `anchor bound + anchor grace` ago (1 hour 5 minutes as proposed). Against a dishonest majority the bound is the floor of rule F5: the index in the leaf the client last verified, which is as old as the range's last epoch change or head refresh (3.5.1) and, in the grace, as old as the client's last F4 pass; never below the client's own highest verified position (F2). All of these are parameters of the range's policy and are returned with the answer. A position token (6.2) tightens the first bound to zero for the caller's own writes under either assumption. A read at the checkpoint index is not a read of the leader's commit head at the time of the request; a caller that needs that asks for a linearizable read (section 4).

What this does not do: a reader cut off from the witnessed log cannot learn of a placement change witnessed after its last F4 pass. For at most the anchor grace it receives **Current** with the mark `anchor_grace`, which says exactly that. A reader with no earlier F4 pass for the range and epoch, or one whose grace has run out, receives **Unverifiable**. This is by design.

*Rationale, history and discussion: companion, section 3.5.4.*

### REPLACE 3.5.5 Former hosts

#### 3.5.5 Former hosts

A host that was replaced at epoch *N+1* and follows the protocol cannot produce a **Current** answer for long. Replicas that follow the protocol stop signing for epoch *N* when they seal it (C4, INV-RL9). The final checkpoint's `valid_until` is the closing entry's log time plus one freshness period and cannot be moved (C3), and every earlier checkpoint expires sooner. So the newest checkpoint of epoch *N* fails F3 within one freshness period plus the clock tolerance of the closing entry. A first-contact client that reaches only the former host is told **Unverifiable**.

If a whole former quorum colludes and keeps signing for epoch *N*, its checkpoints pass F1 and F3. What stops it is F4, and F4 stops it only for a client that evaluates F4. The exposure, with *L* the time at which the leaf for epoch *N+1* is witnessed:

| Client | What the colluding former quorum can obtain |
|---|---|
| First contact, or redirected (`Moved`, `WrongEpoch`, a bundle) | F4 is required at once. Before *L* the leaf still names epoch *N* and F4 passes; the placement anchor is updated within one log cadence when the shard has room (3.5.1). After *L*, F4 fails as soon as the client verifies a witnessed checkpoint that shows the new leaf. A client shown only an older witnessed checkpoint, still inside the anchor bound, passes F4 until *L* plus the anchor bound and no later |
| In continuous contact with epoch *N*, not redirected | F1 to F3 suffice between F4 checks, so the former quorum's checkpoints are accepted as **Current** until the client's next F4 check, at most one anchor bound after its last pass. By the row above, its last unmarked pass can be no later than *L* plus the anchor bound |
| The same client, also kept from every witnessed checkpoint inside the anchor bound | The anchor grace applies (3.5.3): answers are **Current** with the mark `anchor_grace` for at most the anchor grace after its last F4 pass, so until at most *L* plus the anchor bound plus the anchor grace (1 hour 5 minutes as proposed). After that, **Unverifiable** |

A client that has verified a witnessed leaf for epoch *N+1* from any source is outside every row: F4 fails for epoch *N* (3.5.3). Under the second assumption of 3.2.1 this is the bound, and it is the placement bound 3.5.4 states. Any checkpoint the former quorum signs for epoch *N* after its members signed the final checkpoint is a signature INV-RL9 forbids, and together with the final checkpoint it is evidence against each key that signed both.

### REPLACE 3.5.8 States of a checkpoint and of an anchor, with failures

#### 3.5.8 States of a checkpoint and of an anchor, with failures

| Object | State | Entered when | If this step fails or its message is lost |
|---|---|---|---|
| Checkpoint | `Formed` | The leader (or lease holder) fixes `index` and `issued_at` | Nothing exists; a later request forms a new one |
| Checkpoint | `Confirmed and signed` | The leader holds, in its term, the acknowledgements and the signatures the table of 3.2.1 requires, the signatures given under V1 to V10 | Either quorum missing: no checkpoint. Reads from this range are **Stale** or **Unverifiable** and writes stay `unconfirmed`. A leader that lost its term gets no signatures (V2). Signatures withheld only for V9: the leader forms the statement again without `journal_digest` |
| Checkpoint | `Served` | A replica returns it with a response | A lost response is retried; the same checkpoint may be served again while unexpired |
| Checkpoint | `Expired` | `now > valid_until + tolerance` | The replica requests or forms a new one. A replica that cannot (a former host, a reader that is behind) yields **Stale** or **Unverifiable** |
| Checkpoint | `Final` | A checkpoint with `final = true` at a closing entry (C1) is signed by a majority of the epoch's voters | Round interrupted: the next leader forms another final statement for the same closing entry (C3); its `valid_until` is the same. A signer is sealed (C4) and signs nothing else for the epoch until a committed `Unfence` clears the seal (C7). No replica acts in the next epoch without a completed final checkpoint (C5) |
| Placement anchor | `Due` | A descriptor for a new epoch satisfies INV-G12, or the writer chooses to refresh a head | - |
| Placement anchor | `Submitted` | The zone's anchor writer folds the leaf change into its next update of the zone's entry | Writer silent: the standby key or the reset key writes (`0.1.3.3.5` section 4.7.1). The range's data and its history anchors are unaffected; only the new epoch waits to be **Current** |
| Placement anchor | `Included` | The map shard applies the update | Over the shard's cap: it waits for a later checkpoint, and a newer update for the same entry replaces it. A wrong leaf is caught by the replicas' own check (rule W4 there) and is the writer's provable fault |
| Placement anchor | `Witnessed` | The shard's map root is in a witness co-signed checkpoint of the transparency log | No witness quorum: no new witnessed root. Clients that already passed F4 continue for the anchor grace with the mark `anchor_grace` (3.5.3); first-contact clients and clients facing a new epoch get **Unverifiable** |
| Placement anchor | `Provable to a client` | A replica staples the first-contact proof against a witnessed checkpoint inside the anchor bound | A replica with no recent proof: the client asks another replica or the map directly |
| History anchor | `Submitted` | A core replica sends the root of its batch of heads to two aggregators | An aggregator drops it: the other carries it. Both unreachable, or the head log unreachable: the range is unanchored and the unanchored rule applies from 1 hour (3.5.1, 3.5.1.1) |
| History anchor | `Proven` | The replica holds the history proof and shares it with the range's other replicas | The range is anchored through that index (3.5.1) |

### REPLACE 4. Cluster mode

## 4. Cluster mode

Used for organizations and hosted accounts. The replicas named `voter` in the descriptor run Raft over the commit log.

- **Trust scope.** Cluster mode tolerates crashed, slow and partitioned machines **inside one operator's trust domain**. It is not a defence against that operator. A dishonest majority cannot forge owner state (INV-RL8), and its withholding or forking is exposed by anchoring (3.5); it is not prevented by consensus. Ranges whose replicas are run by parties that do not trust each other get their protection from signatures, anchors and audit, not from Raft.
- **Raft records and the commit log.** Raft replicates a sequence of **records**. A record's place in that sequence is its **slot**. Slots are private to the Raft group of one range on one set of hosts; they appear in no entry, no checkpoint and no proof. A record is either one entry of the commit log (3.1) or one **term marker**. A term marker carries its term and nothing else. It is not an entry: it has no `index`, no `hlc` and no operations, it is not in the hash chain, it changes no range state, and INV-RL4 and the rules of 3.3 do not concern it. It is replicated, kept on stable media and committed like any record. Entries take their `index` values in slot order with no gaps; term markers take none. An entry is committed when its record is committed, and a replica's **commit index** is the index of its highest committed entry.
- **Commit rule.** Rules CR1 to CR6 below. They are Raft's rules; they uphold INV-R1 and INV-RL3.

| # | Rule |
|---|---|
| CR1 | **Configuration in force.** At a replica the voters are those of the descriptor of the epoch it acts in. From the moment a replica stores a `Config` of phase joint until it leaves the joint configuration (4.1), the configuration is joint: the old voter set and the incoming set. "A majority" then means a majority of each of the two sets, for every vote, every commitment and every confirmation round |
| CR2 | **Who advances commitment, and when.** Only the leader advances the commit position. It advances it to a slot only when the record at that slot carries the leader's current term, and a majority (CR1) of voters have verified that record and have it and every record below it on stable media. Verifying an entry means INV-RL6, INV-RL4, INV-RL11, the rules of 3.3, and that the entry's `term` equals the record's term |
| CR3 | **Records of earlier terms.** The leader never advances the commit position by counting the replicas that hold a record of an earlier term, however many hold it. Such a record becomes committed only when a record of the leader's current term at a higher slot is committed under CR2; every record at a lower slot is committed with it |
| CR4 | **Term marker.** On election a leader appends a term marker of its term before anything else. That gives it a current-term record to commit under CR2 whatever its log holds, including a log that ends in a closing entry, after which no entry is valid (INV-RL4) |
| CR5 | **Before the marker is committed.** Until its term marker is committed a leader answers no read, forms no checkpoint, acknowledges no write and appends no closing entry. Requests wait or are answered `Busy` |
| CR6 | **Followers.** A follower treats a record as committed only when the leader of its current term has told it a commit position at or above the record's slot, or, for an entry, when it holds a checkpoint that covers the entry and passes F1 |

  When CR2 cannot be met the leader does not advance: nothing is acknowledged, the client's write stays `unconfirmed` (INV-F4), and the entry is committed later or is replaced by a later leader, in which case the client's retry is decided by 3.3.
- **Library.** A Raft core with our own storage and transport, so the simulator drives both. The choice between raft-rs and openraft is a T1 decision under DR-0011. The library chosen must allow records that are not entries (term markers) and the configuration rules of CR1 and 4.1.
- **Many ranges per node.** A server hosts many ranges. Heartbeats between two nodes are coalesced into one message regardless of how many ranges they share.
- **Quiescence.** A range with no requests stops heartbeating entirely and costs nothing until the next request wakes it. At 10^10 or more ranges, almost all idle at any moment, this is a requirement and not an optimization. The protocol is section 4.3.
- **Reads.** There is no leader lease, and no read is served on the passage of time alone. Every read is answered as 3.5.2 says: the data returned is the state at the `index` of the checkpoint attached to the response, with its proof. Its currency is the bound of 3.5.4, at most one freshness period plus the clock tolerance behind the committed head; it is not the leader's commit index at the time of the request. An unexpired checkpoint is reused and triggers no round (3.2.2). A caller that needs the state as of its request asks for a **linearizable read**. The leader then fixes `index` at its commit index after the request has reached it, runs a confirmation round for a checkpoint at that index (3.2.1, R1), applies the log through it and answers at that checkpoint. If the round does not complete the read fails with `Busy` or times out; it is never answered from an older checkpoint. Followers serve reads at a client-supplied minimum index (section 6.2).

*Rationale, history and discussion: companion, section 4.*

### REPLACE 4.1 Membership change

### 4.1 Membership change

Membership is part of the descriptor, so every membership change is an epoch change. It is made in two committed phases through a joint configuration. `Config` entries have a `phase`: joint, final or abort.

1. **Learners.** New nodes join as `learner`: they receive a snapshot and tail the log, and do not vote.
2. **Phase one: `Config` of phase joint.** When the learners have caught up, the leader appends `Config { phase: joint, incoming, successor }`. It names the incoming voter set and the successor by core hash (2.1.1), and carries the orderer's signature and the `placement_signer`'s signature over `(range_id, epoch N, incoming, successor)`. A replica rejects it without that signature. It is not a closing entry: epoch *N* stays open, ordinary entries continue, and the descriptor of epoch *N* still applies.
3. **When a learner becomes a joint voter.** A replica uses the joint configuration from the moment it has stored the joint entry (CR1). An incoming node named in it is a **joint voter** from the moment it has stored it: it votes in elections and is counted in the incoming majority for commitment and for acknowledgements (3.2.1). It is authorized by the placement signer's signature in the entry. It is not a `voter` of the descriptor of epoch *N*: it signs no checkpoint of epoch *N* and rule F1 does not count it. If the joint entry is removed from a replica's log before it is committed, because a later leader's log replaces it, that replica returns to the configuration before it.
4. **Phase two: `Config` of phase final.** When the joint entry is committed, the leader appends `Config { phase: final, successor }`. It is the closing entry of epoch *N* (rule C1) and names the same successor. It is committed under the joint configuration: a majority of the old set and a majority of the incoming set (CR2). The leader then forms the final checkpoint of epoch *N* (rule C3). The round needs acknowledgements from both majorities and signatures from a majority of the old set (3.2.1).
5. **Leaving the joint configuration.** A replica leaves the joint configuration when it holds the final checkpoint of epoch *N* signed by a majority of epoch *N*'s voters, and not before. From then on its configuration is the incoming set. An outgoing node that holds it stops voting; it answers any later Raft message for the range with that checkpoint, so that a replica still in the joint configuration obtains it and leaves too. Every signature epoch *N* needs is therefore given while the outgoing voters are still members under V2.
6. **The new epoch.** The `placement_signer` signs the descriptor for epoch *N+1*, naming exactly the incoming set and the successor of the committed final entry. A replica acts in epoch *N+1* only when it holds that descriptor, the succession certificate (INV-M6) and the final checkpoint of epoch *N* (rule C5). `log_start` of epoch *N+1* is the index after the final `Config`.
7. Removed nodes follow section 8 from the barrier step onward. A membership change that replaces a majority of the voters at once is a move and uses the whole of section 8.

**Abort.** While the joint entry is in the log and no `Config` of phase final follows it, the leader may append `Config { phase: abort }`. It names the joint entry's index and hash and carries the `placement_signer`'s signed withdrawal of that joint entry. It is not a closing entry. It is committed under the joint configuration, by both majorities. A replica returns to the voters of the descriptor of epoch *N* when it knows the abort entry is committed (CR6), and not before; the incoming nodes are learners again. After a joint entry the first of final and abort in the log decides. A final after an abort is invalid because no joint configuration is in force, and an abort after a final is invalid by INV-RL4. Once the final `Config` is committed there is no abort.

**Crash and recovery.** Terms, votes and records are on stable media, so a replica that restarts resumes with the configuration its log gives it.

| Failure | State left | Recovery |
|---|---|---|
| Leader crashes after appending the joint entry, before it commits | Some replicas hold it and use the joint configuration; others use the old one | Ordinary election; a candidate that holds the entry needs both majorities. If the new leader's log has the entry, it commits it by its term marker (CR3, CR4) and continues at step 4. If not, the entry is replaced, its holders return to the old configuration (step 3), and the change is started again |
| Leader crashes in the joint phase, joint entry committed, no final | Joint configuration in force everywhere it is stored | A leader is elected by both majorities and appends the final or the abort |
| Leader crashes after appending the final entry, before it commits | The entry is on some logs | The new leader, elected by both majorities, either holds it and commits it by its term marker, or does not hold it; then the epoch is still open in the joint phase and the leader appends a final entry again |
| Leader crashes after the final entry commits, before the final checkpoint is complete | No replica has left the joint configuration (step 5). Some voters may be sealed (C4) | The new leader, elected by both majorities, forms another final statement for the same closing entry (C3). Sealed voters sign it |
| The final checkpoint is complete; the descriptor of epoch *N+1* has not arrived | Epoch *N* is closed. Replicas that hold the checkpoint use the incoming set | No entry is valid in either epoch. Leaders elected in the incoming set append only term markers. Reads are answered **Stale** or **Unverifiable** once the final checkpoint expires. When the descriptor and the succession certificate arrive, step 6 proceeds. If the placement signer cannot be reached the range stays closed until it, or its standby under `0.1.3.3.5` section 4.6, signs |
| An incoming node is lost during the joint phase | Joint configuration in force | A change that replaces fewer than half of an odd number of voters and keeps the count leaves the continuing voters a majority of both sets, so nothing blocks; the change is completed or aborted. If a majority of the incoming set is lost, nothing can commit, the abort included; that is a range that has lost a required majority and is recovered as one. Entering the joint phase only when the learners have caught up keeps this window short |

**INV-R1** At most one leader can commit records in a given term, and a committed record is present in the log of every future leader (standard Raft safety, to be checked by model and simulation). Model M1 must include the joint configuration as specified here: entering when the joint entry is stored, leaving on the final checkpoint or on a committed abort, and term markers (section 17.1, OI-17).
**INV-R2** A node that is not a `voter` in the descriptor for the current epoch never counts toward a majority, with one exception: a joint voter (step 3) counts toward the majority of the incoming set, and only that, while the joint configuration is in force. It never counts toward the signatures of a checkpoint of that epoch.

An epoch change made by a membership change is anchored like any other (3.5.1). Until the leaf for epoch *N+1* is provable, clients for which F4 is required get **Unverifiable**; that includes every client that was redirected to the new epoch.

### REPLACE 4.1.1 Epoch changes that keep the hosts, and activation entries

#### 4.1.1 Epoch changes that keep the hosts, and activation entries

**Change of signer.** Starting or ending a placement delegation, a standby takeover, and the installation of a new authority's signer after an ownership transfer each change the epoch and no host. The closing entry is `EpochClose { successor, evidence }`; it is a closing entry under rule C1. The orderer appends it and the voters commit it only with the evidence `0.1.3.3.5` section 4.6 rule 3 requires for the case: the authority's signed delegation or revoke; for a standby takeover, the delegation in force and the voters' own observation of the delegate's silence; for a transfer, the `TransferCommit` (`0.1.3.3.12` OL-40). When it is committed the leader forms the final checkpoint of epoch *N* (rule C3) and the voters that sign it are sealed (C4), exactly as for any closing entry. The descriptor of the new epoch is signed as INV-G5 says. The same replicas continue, in the same Raft group. No data is copied, the journal is not sealed, and its state stays in place; `log_start` is the index after the `EpochClose`. A replica issues a receipt or signs a checkpoint for epoch *N+1* only when it holds the descriptor, the succession certificate and the final checkpoint of epoch *N* signed by a majority of its voters (rule C5). A journal operation addressed to epoch *N* after that is answered `WrongEpoch` and is sent again.

**Activation.** A new behavior or format is enabled for a range by an `Activate { feature, format }` entry (`0.1.3.3.13` OP-20). It is valid only against the descriptor of its epoch: every `voter` and `follower` named there must have attested the capability in its signed node certificate. Activations are range state under `state_root`; they move with the range and are inherited by the successors of a split or merge. A node refuses to serve a range whose activations its binary cannot read, and reports it. The rules for a member that does not attest, and for rollback, are in that document.

### REPLACE 4.3 Quiescence and waking

### 4.3 Quiescence and waking

`0.1.3.3.8` (INV-E4, section 5.1) allows a range with no requests to send no per-range message at all, and relies on a failed leader of such a range being replaced when the next request arrives and not by a heartbeat timeout. This is the protocol. It changes no safety rule of Raft: terms, votes and records are on stable media and are handled exactly as in section 4. It concerns liveness only, and model M1 must include it (section 17.1, OI-17).

**States of a range at a voter.**

| State | Per-range messages it sends | Leaves when |
|---|---|---|
| `Active` | Raft heartbeats, coalesced per node pair. Election timers run, so a failed leader is replaced by ordinary Raft timeout | Rule Q1 completes. There is no other way into `Quiescent` |
| `Quiescent` | None. Its election timer for the range is stopped | A request, a wake message or a vote request arrives |

| # | Rule |
|---|---|
| Q1 | **Entering.** When the leader has seen no request that needs the orderer and no uncommitted record for the quiesce period (proposed 10 seconds), it sends `Quiesce { term, commit_index }`. A voter that has applied through `commit_index` in that term stops its election timer for the range and answers. The leader stops heartbeating only when **every** voter of the configuration in force has answered; a range with a voter that is behind or silent stays `Active`. A range with a joint configuration in force (4.1) does not quiesce. A quiescent range holds no confirmed leadership: the first request after waking that needs a checkpoint takes a confirmation round (3.2.1). A read that finds an unexpired checkpoint is answered from it and wakes nothing |
| Q2 | **Waking, leader present.** Any request that needs the orderer (a write, a read that needs a checkpoint, a closing entry) wakes the range. A replica that is not the leader forwards the request to the leader it last knew. The leader answers with a heartbeat in its term, and the confirmation round for the checkpoint (3.2.1) doubles as the wake. Stub-journal operations do not need the orderer and do not wake the range |
| Q3 | **Waking, leader gone: the request-driven election.** If the forwarded request gets no answer within one election timeout, the replica that holds the request runs a pre-vote and then an ordinary Raft election. Pre-vote keeps a replica that is merely partitioned from raising the term of a healthy range. The new leader commits its term marker before it serves (section 4, CR4 and CR5) |
| Q4 | **Back-off.** A replica that does not win retries with a randomized delay that doubles from one election timeout to at most 32, and only while a request is waiting. With no request waiting it does nothing. An idle range whose leader has died therefore causes no traffic until someone asks for it |
| Q5 | **A range that is read and not written.** It follows Q1 like any other range; there is no second path to quiescence. A read that needs a checkpoint round is a request, so while such reads arrive less than one quiesce period apart the range stays `Active` and heartbeats. When none has arrived for the quiesce period, Q1 runs, and the range is `Quiescent` only once every voter has answered. A leader crash while `Active` is found by the ordinary election timeout. A leader crash while `Quiescent` is found by the next request that needs a round: it times out and Q3 applies, at the cost of one election in the latency of that read |
| Q6 | **Node-level liveness.** Host failure is not detected per range. Two server-profile nodes that are core replicas of at least one shared range exchange one coalesced liveness message per probe period (proposed 60 seconds, at most 128 bytes, `0.1.3.3.8` budget B-BG-08) when they exchanged nothing else in that period. A node that misses a prober's probes for the range policy's failure period is **nominated** as failed by that prober, for every range the two share. One prober's report replaces nothing. It asks each remaining core replica of the range for a signed statement that the node missed that replica's own probes or audits (4.3, `0.1.3.3.8`) for the failure period; a replica signs only from its own observation. The evidence of condition U3 (3.5.1) is the signed statements of a majority of the remaining core replicas, and the closing entry of the repair is valid only with them attached. A replica rejects a closing entry for a repair that lacks them. Probes and nominations are not Raft messages and cause no election. Phones send none; a home node's absence is judged by its audits |

| Failure | Outcome |
|---|---|
| `Quiesce` or its answer is lost | The leader keeps heartbeating. Nothing else changes |
| A voter restarts while the range is `Quiescent` | It reads its term, vote and records from stable media and stays `Quiescent` |
| The leader crashes while `Quiescent` | Nothing happens until a request arrives; then Q3 |
| The leader crashes while `Active` | Ordinary Raft election on timeout |
| Two replicas hold requests and both start an election | Ordinary Raft: at most one wins a term (INV-R1); the other backs off by Q4 and forwards |
| The former leader returns after another was elected | It learns the higher term from the first message it receives and steps down |
| A node is nominated and fewer than a majority of the remaining core replicas sign that it failed | It is nominated and not replaced. No closing entry for its repair is valid under U3. The nomination lapses when the node answers a probe |

*Rationale, history and discussion: companion, section 4.3.*

## Changes needed elsewhere

- Section 2.1.1 and INV-M6: acting in a succeeding epoch also requires the predecessor's majority-signed final checkpoint (rule C5), and the succession certificate must name the closing entry by index and hash.
- Sections 2.3 and 8: the closing set is rule C1; a successor's `log_start` is the closing entry's index plus 1; term markers have no index and are not copied; a successor on other hosts starts a new Raft record sequence. Not checked against those sections, which are not in this part.
- Section 8 and `0.1.3.3.5` section 4.6: rule C8, that the placement signer of epoch N signs for one `Barrier` either an `Unfence` or the successor and never both, with the choice on stable media first; `Unfence` is signed by that key; what follows a proof that both were signed.
- Section 3.1.1 (in this part, not replaced): the table's `Config` row stands; a cross-reference to the three phases of 4.1 and to rule C1 should be added, and the abort's signed withdrawal listed as a placement-signer signature.
- Section 4.2 (in this part, not replaced): the `Committed` row should cite CR1 to CR3, and the `Rejected` row should add the unanchored rule (3.5.1.1) as a reason.
- Section 5 (personal mode): entry `term` is the lease number; conditions V5 to V10 and rules C1 to C8 apply to the lease holder; it must define "local writes" for the 24-hour clause of the unanchored rule.
- Section 6.2: reads no longer rest on a leader lease; define the request flag and follower behaviour for a linearizable read, and the `anchor_grace` mark on outcomes.
- Section 6.3.4 and `0.1.3.3.3` section 2.5.2: `journal_digest` is optional in a checkpoint; consumers accept only a checkpoint that carries it; say how journals converge so that V9 can pass, and whether the final checkpoint of a move must carry the digest.
- Section 15, entry for DR-0039 item 4: it cites the two rows of the 3.2.1 table, whose second row is reworded.
- Section 17.1: OI-1 (the entry encoding gains `term`); OI-17 (model M1 scope gains term markers, the joint configuration with its entry and exit rules, the final checkpoint and `Unfence`); two new open items: the record that carries a key's revocation or expiry for rule D6, and personal-mode "local writes".
- DR-0011 library evaluation: the chosen Raft core must support records that are not entries, entering the joint configuration on store, and leaving it on the final checkpoint or a committed abort.
- `0.1.3.3.1` sections 3.5.3 and 8.1.1: a commit attestation is F1 inclusion evidence only; the attached-state attestation needs a checkpoint that carries `journal_digest`.
- `0.1.3.3.6`: name the committed range record of a key's revocation or expiry (D6); check DR-0035 item 5 against the table of 3.5.1.1.
- `0.1.3.3.7`: wire form for the linearizable-read request and for the `anchor_grace` mark; section 9.3 if it assumes lease reads.
- `0.1.3.3.8`: section 3.7.2 CS1 to CS6 must restate R1 and R4 as changed; section 5.1 and INV-E4 must allow heartbeats of a read-only range until Q1 completes; any read-latency budget that assumed a lease read must be redone.
- `0.1.3.3.5` section 4.7.1: the client-side rule that a verified leaf for a later epoch fails F4 for an earlier one, if that document restates F4.
- Companion sections 3.2.1, 3.3, 3.5.3, 3.5.4, 4, 4.1 and 4.3: rationale for the changes above.

## Not resolved

None. Two points raised by the answers are recorded as open in the replacement text and cannot be closed from this part: the record that triggers mark removal in rule D6 (owned by `0.1.3.3.6`), and the meaning of "local writes" in personal mode (owned by section 5). The configuration rules of 4.1 and the term marker are stated as protocol and are assigned to model M1 for checking, as INV-R1 already was.