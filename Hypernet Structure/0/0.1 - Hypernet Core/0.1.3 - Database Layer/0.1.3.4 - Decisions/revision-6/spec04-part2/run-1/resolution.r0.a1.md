## Resolutions

### A-N1 - FIXED
The objection is right: "a majority has it stored" is not Raft's commit rule and is unsafe for an entry of an earlier term. Section 4 now defines commitment by rules CR1 to CR5: only the leader advances the commit index, only by counting an entry of its own term, against every voter set in force. An earlier-term entry is committed only through a later own-term entry. That needs an own-term entry that carries nothing, so `TermStart` is defined (ADD AFTER 3.1.1) and its place after a closing entry is fixed in 3.2.4 rule C2. Blocks: REPLACE 4, REPLACE 4.2, ADD AFTER 3.1.1, ADD AFTER 3.2.3.

### A-N2 - FIXED
The objection is right: the text asked for old and new majorities without giving the new nodes any authority to vote. Section 4.1 now specifies joint consensus in two committed entries, `Config` with `phase = joint` and `phase = final`. It states when a learner becomes a joint voter (when it stores the joint entry, which carries the placement signer's signature), and which voter set and descriptor apply at each log position. It adds a recovery table for a crash at each point, including the interval before the epoch *N+1* descriptor is held. An `abort` phase is added so a joint phase whose incoming nodes fail can end. Block: REPLACE 4.1; INV-R2 is restated there.

### A-N3 - FIXED
The objection is right: INV-RL4 as written rejects the `Unfence` that would lift the `Barrier`. INV-RL4 now exempts an `Unfence` that satisfies rule C6, which is checked in one step against the replica's own log. C6 and C7 make it the only entry that reopens an epoch, and only after a `Barrier`. Blocks: REPLACE 3.2.1 (INV-RL4), ADD AFTER 3.2.3 (3.2.4, C6 to C8).

### A-N4 - FIXED
The objection is right: `Config` and `EpochClose` closed epochs without a final checkpoint. Rule C1 of the new 3.2.4 is the single list of closing entries: `Barrier`, `Split`, `Merge`, `Config` with `phase = final`, and `EpochClose`. Each must receive the final checkpoint (C3), after which the seal (C4) and V1 stop further signing for the epoch. Blocks: ADD AFTER 3.2.3, REPLACE 3.2, REPLACE 3.2.1, REPLACE 4.1, REPLACE 4.1.1, REPLACE 3.5.8.

### A-N5 - FIXED
The objection is right: "may be removed" let replicas hold different dedup tables under one `state_root`. D5 now makes trimming part of applying an owner-state entry at its log time, the same on every replica and at no other moment. D1 is stated to run before D2, so an entry that is due for trimming is never consulted. D6 had the same defect for marks and is fixed the same way. Block: REPLACE 3.3.

### A-N6 - FIXED
The objection is right: no condition made a voter check the `journal_digest` it signs. Condition V9 is added: a voter signs a statement that carries a digest only if its own computed digest equals it. Because the journal has no order relative to the log, voters' journals can differ at the moment of a round. A checkpoint may therefore omit the digest, so reads and write confirmation do not wait for journals to agree, and any use of the digest must require one that carries it. Blocks: REPLACE 3.2, REPLACE 3.2.1.

### A-N7 - FIXED
The objection is right: Q1 and Q5 contradicted each other. Q1 now governs every range. Q5 says a read-only range is `Active` and heartbeats after each round until it quiesces by Q1, and has no heartbeat only while `Quiescent`. Block: REPLACE 4.3.

### A-N8 - FIXED
The objection is right: the leader lease was never defined. It is removed. No read is served on a lease; a linearizable read is served only from a checkpoint whose confirmation round (Raft's read-index round, 3.2.1 step 2) had its index fixed after the request reached the leader. Blocks: REPLACE 4, REPLACE 3.2.2 (R1), REPLACE 4.3 (Q1).

### B-N1 - FIXED
The objection is right on both counts. The closing set is now one list (3.2.4 C1), and `Config` (final) and `EpochClose` seal the epoch with a final checkpoint as the others do. `Unfence` is specified as clearing the seal in the same epoch: it lifts only a `Barrier`, and the seal is cleared when the `Unfence` commits. Later checkpoints of that epoch are then valid and supersede the earlier final one (C6, C7, V1, INV-RL9). Blocks: ADD AFTER 3.2.3, REPLACE 3.2.1, REPLACE 3.5.8.

### B-N2 - FIXED
The objection is right. V9 is added beside V7 as the reviewer asks, and the signature statement of 3.2.1 now says what a signer attests about the journal. Section 3.2 states that two digests at one index are not a fault, because the journal has no order relative to the log, so INV-RL2 does not apply to them. Blocks: REPLACE 3.2, REPLACE 3.2.1.

### B-N3 - FIXED
The objection is right: the text both allowed **Current** under the grace and denied it, and cited F5 while F5 was waived. The grace is kept, with numbered conditions G1 to G4 in 3.5.3 and a marked answer (`anchor_grace`). Section 3.5.4 now states, for each way F4 and F5 can stand, which placement the answer rests on and what the floor is against a dishonest majority. Under the grace the floor is F2, the client's own highest verified position. The closing paragraph now names exactly which cut-off reader gets **Unverifiable**. Blocks: REPLACE 3.5.3, REPLACE 3.5.4.

### B-N4 - FIXED
The objection is right. Section 4 now says every read returns the state proven at the index of the checkpoint attached to the response, and that its currency is the bound of 3.5.4. A read that needs the committed head as of its arrival asks for a linearizable read and gets a new round. Block: REPLACE 4.

### B-N5 - FIXED
The objection is right: R4 did not say the root is built after the checks. R4 now requires the voter to check every statement first and build the tree only over those that passed. A failed statement is not a leaf and is answered with the number of the failed condition. Block: REPLACE 3.2.2.

### B-N6 - TEXT ADDED
The shared rule's wording is kept because two other documents carry it; this part did not say what it means in cluster mode. The added paragraph states that cluster mode has no local write. After the 24-hour limit a cluster range commits only the always-accepted narrowing writes, by the ordinary commit rule, and no entry is ever accepted on fewer than a majority. Reading "local writes" as device-log writes in personal mode is my interpretation and section 5 must confirm it. Block: ADD AFTER 3.5.1.

### B-N7 - FIXED
The objection is right: 3.5.5 claimed more than F4 delivers. It now limits the claim to clients for which F4 is evaluated, and gives the interval in which a colluding former quorum still passes F1 to F3 for a continuous-contact client: up to the anchor bound, or up to the anchor grace if that client cannot reach the witnessed log. It also states a window the old text missed: a witnessed checkpoint that still shows the old leaf is usable for one anchor bound after the new leaf is witnessed. Blocks: REPLACE 3.5.5, REPLACE 3.5.4.

### B-N8 - FIXED
The objection is right: Q6 called one prober's report the evidence of U3. Q6 now says one report is one replica's signed failure statement and only nominates the node. The closing entry of a repair carries the majority of statements that U3 names, and a voter refuses it otherwise. Block: REPLACE 4.3.

### B-N9 - FIXED
The objection is right. Section 3.2.3 now says a commit attestation proves inclusion under an F1 quorum signature of that epoch and nothing more. It lists what it does not prove and no longer equates it with the INV-F4 check. Block: REPLACE 3.2.3.

## Replacement text

Each REPLACE block replaces the text under the named heading up to the next heading of any level; subsections not listed are unchanged. Each ADD AFTER block goes at the end of the named section, before the next heading.

### ADD AFTER 3.1.1 Who signs what

**Host-and-authority operations defined or refined by sections 3.2.4, 4 and 4.1.** They belong to the Host and authority class of the table above and are verified by every replica before it stores or votes for the entry. An entry that carries one of them carries no other operation.

| Operation | Must carry | What it does |
|---|---|---|
| `TermStart` | Signature of the orderer | Nothing to range state. It has no `author`, `idem`, `auth` or `author_sig`. It changes no record under `state_root`, no idempotency state (3.3) and no journal record. A leader appends it so that it has an entry of its own term (section 4, rule CR3). Its `hlc` obeys INV-RL11 |
| `Config` with `phase = joint` | Signature of the orderer, and the placement signer's signature over the incoming voter set and the successor's core hash | Starts the joint phase of a membership change (4.1). It is not a closing entry |
| `Config` with `phase = final` | Signature of the orderer. It names the same successor core hash as the joint entry before it | Ends the joint phase and closes the epoch (3.2.4, 4.1) |
| `Config` with `phase = abort` | Signature of the orderer | Ends the joint phase and restores the voter set of the descriptor in force (4.1). It is not a closing entry |
| `Unfence` | Signature of the orderer, and the signature of the authority or the placement signer over `(range_id, epoch, index of the Barrier, hash of the Barrier entry)` | Lifts that `Barrier` (3.2.4, rules C6 and C7) |

Each log position at a replica also records the Raft term of the leader that appended the entry. The term is Raft bookkeeping. It is not a field of the entry (3.1) and is not under the entry hash.

### REPLACE 3.2 Checkpoints

The range does not sign every entry. It signs **checkpoints**. One structure serves two purposes: it covers the log up to an index, and it states how fresh that position is.

```
Checkpoint = {
  range_id, epoch, index,
  entry_hash,          // hash(entry[index]); covers all earlier entries by the hash chain
  term,                // cluster mode: the Raft term of the leader that formed it. Personal mode: the lease number
  state_root,          // root of the range's owner state after applying entry[index] (see below). The journal is not under it
  journal_digest,      // optional. The journal digest of 0.1.3.3.3 section 2.5.2 (6.3.4), signed under condition V9 (3.2.1).
                       // Absent: the checkpoint states nothing about the journal
  placement_hash,      // hash of the signed descriptor for `epoch`
  serving_head,        // hash of the newest serving index for the range, if any (0.1.3.3.10 section 9.2)
  detached_head,       // hash of the newest detached index, if any (2.4)
  hlc,
  issued_at, valid_until,
  final,               // true only for a checkpoint at a closing entry of the epoch (3.2.4, rule C3)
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

**What `journal_digest` commits.** The journal has no order relative to the log, so it is not under `state_root`; `journal_digest` commits to it. Every signer of a checkpoint that carries a digest has computed that digest over the journal it held when it signed (condition V9, 3.2.1). Because the journal has no order relative to the log, two checkpoints at one index with different journal digests are not a fault, and INV-RL2 does not apply to them. A checkpoint without a digest is valid for every rule of 3.5. A rule that uses the digest (3.2.3, 6.3.4) accepts only a checkpoint that carries one. Node-local records (`0.1.3.3.3` lists them) are under neither `state_root` nor `journal_digest`.

*Rationale, history and discussion: companion, section 3.2.*

### REPLACE 3.2.1 What a signature on a checkpoint states

A signature on a checkpoint is the statement: **"As of `issued_at`, `index` is the highest committed position of this range that I know of, I hold the entry there, and I have signed nothing for this range that this contradicts."** Entries that carry no operation above a closing entry (3.2.4, rule C2) are not counted as positions in this statement. If the checkpoint carries a `journal_digest`, the signature also states: **"When I signed, the journal I held for this range was exactly the set this digest names."** If `final` is true it also states: **"The epoch is closed at `index`, and I am sealed there."**

**Cluster mode, how one is formed.**

1. Only the leader forms a checkpoint, and only after it has committed at least one entry of its own term (section 4, rule CR3). `index` is the leader's commit index. In a closed epoch `index` is the index of the closing entry, whatever `TermStart` entries lie above it (3.2.4, rules C2 and C3).
2. The leader chooses `issued_at` and then runs a leadership confirmation round in its current term: a majority of each voter set that elects a leader at that time answers in that term. That is one set, or two during the joint phase of 4.1. This is Raft's read-index round. The voters' answers carry their signatures on the checkpoint, so confirmation and signing are one round. The signatures that count for rule F1 are those of the voters named in the descriptor for `epoch`.
3. A voter signs only if all of these hold. A voter for which one fails does not sign that statement and answers with the number of the condition.

   | # | Condition |
   |---|---|
   | V1 | It is a `voter` in the descriptor for `epoch`, and it is not sealed for that epoch (3.2.4, rule C4). The one exception: a sealed voter signs the final checkpoint of its seal again under rule C5 |
   | V2 | The request comes from the leader of the voter's current term, and `term` is that term |
   | V3 | It holds the entry at `index` and its hash is `entry_hash` |
   | V4 | `index` is not below the commit index the voter itself knows. Entries above a closing entry that rule C2 permits are not counted |
   | V5 | It has not signed a checkpoint for this range with an earlier or equal `issued_at` and a higher `(epoch, index)` (INV-RL10) |
   | V6 | `issued_at` is within the clock tolerance of its own clock |
   | V7 | It has applied the log through `index`, and the state root it computed there equals `state_root` |
   | V8 | It has verified the serving index that `serving_head` names (`0.1.3.3.10` section 9.2) and the detached index that `detached_head` names (2.4): each is signed by the placement signer and its counter is not lower than the last this voter verified |
   | V9 | If the statement carries a `journal_digest`: the digest the voter computes, when it signs, over the journal it holds for this range equals it. A voter never signs a digest it has not computed |

**When voters' journals differ.** The leader takes `journal_digest` from its own journal when it forms the checkpoint. If a round does not reach a majority because of V9, the leader forms the next checkpoint without a `journal_digest`. Rules F1 to F5 and INV-F4 do not use the digest, so reads and write confirmation do not wait for the voters' journals to agree.

**Personal mode.** The lease holder signs, under a lease it holds a certificate for (5.2). `index` is the last entry it has on stable media. Conditions V5 to V9 apply to it.

| Mode | Who signs | When one is issued |
|---|---|---|
| Cluster | A majority of the `voter`s named in the descriptor for `epoch`, by the procedure above | At least every 256 entries or 1 second of activity (proposed); for each batch of writes whose clients are waiting to confirm them (INV-F4); always at every closing entry (3.2.4), where it is the final checkpoint; always at `Unfence` and at each `Config` entry; on demand when a read arrives and no unexpired checkpoint exists; and for a read that asks for a linearizable answer (section 4) |
| Personal | The lease holder's device key | Same triggers, when the device is running |

- **Validity.** `valid_until - issued_at` is the freshness period. It is a value of the range's policy: by default 30 seconds in cluster mode and 5 minutes in personal mode (proposed), never under 5 seconds (the energy floor of `0.1.3.3.8` section 5.1) and never over the anchor bound of 5 minutes (a ceiling, proposed). A new checkpoint may repeat the same `index` with a later `issued_at` **only when no entry above it has committed**, not counting the entries that rule C2 permits above a closing entry; that is how a range with no writes proves it is still current.
- **Idle ranges stay idle.** A range nobody reads or writes issues no checkpoints and sends no messages. The first read after a quiet period costs one confirmation round among the voters, and its result is reused for the whole validity period.
- Because entries are hash-linked, one checkpoint covers every entry up to its index.
- Object versions carry the author's own signature in their manifest independently of the log. A reader verifying that one object is authentic does not need the log. A reader deciding whether it is **current** needs a checkpoint (3.5).
- **The final checkpoint.** Every closing entry receives a checkpoint with `final = true` at its index. Signing it seals the commit log of that epoch at that replica. Which entries close an epoch, what a sealed replica may still sign, and how `Unfence` clears a seal are in 3.2.4.

**What the attestation is worth, and under which assumption.**

| Assumption about the range's voters (or the lease holder) | What a **Current** answer guarantees |
|---|---|
| They follow the protocol and may crash, restart, be slow or be partitioned. This is the cluster-mode trust scope of section 4 | The state is at most one freshness period plus the clock tolerance behind the committed head. A leader confirmed in its term after `issued_at` holds every committed entry (INV-R1), and it signs only at its commit index |
| A majority of voters, or the lease holder, signs dishonestly | They can sign a fresh checkpoint over an old index. The answer is then not behind the committed head by a bounded time. What still holds: it is not below the floor that 3.5.4 states for the answer (the index in the range's witnessed leaf where rule F5 was evaluated, which can be as old as the range's last epoch change or head refresh (3.5.1); otherwise the client's own highest verified position); it is not below any position token the caller holds (INV-RC1); and if any party holds a checkpoint by the same key with an earlier `issued_at` and a higher position, the two are transferable proof of the fault (INV-RL10) |

The entry for DR-0039 item 4 (section 15) cites both rows.

**INV-RL1** `entry[i].prev_hash = hash(entry[i-1])` for every `i` above `log_start`.
**INV-RL2** For one range and index there is at most one entry that any checkpoint covers. Two checkpoints covering different entries at the same index are transferable proof of equivocation by every key that signed both.
**INV-RL3** An entry is **committed** when the mode's rule says so (sections 4 and 5). State is produced only from committed entries, in index order, and application is deterministic.
**INV-RL4** An entry at epoch *N* is valid only if its `index` is at or after epoch *N*'s `log_start` and no closing entry of epoch *N* (3.2.4, rule C1) that has not been lifted lies before it. There are exactly two exceptions. (a) An `Unfence` that satisfies rule C6 is valid after the `Barrier` it names; it is the only entry that lifts a closing entry, and it lifts only a `Barrier`. (b) A `TermStart` is valid after a closing entry as rule C2 states. Every replica checks this from the log itself when it verifies the entry; it does not depend on a replica learning of the closing entry at any particular time. A replica does not store or vote for an entry that fails, and the orderer that proposed it has produced evidence against itself.
**INV-RL9** A replica signs a checkpoint only under conditions V1 to V9 (in personal mode: only as the holder of a certified lease, with V5 to V9). A replica that has signed the final checkpoint of an epoch is sealed for it. It then signs for that epoch only that same final checkpoint again under rule C5, unless and until a committed `Unfence` lifts the `Barrier` it sealed at (rule C7). For every other closing entry, the final checkpoint is the last position a replica signs for that epoch.
**INV-RL10** No key signs two checkpoints for one range such that the one with the later `issued_at` has the lower `(epoch, index)`. Two such checkpoints are transferable proof of regression by every key that signed both.

*Rationale, history and discussion: companion, section 3.2.1.*

### REPLACE 3.2.2 Checkpoint rounds under load

Many ranges read inside one freshness period each need a signing round. These rules bound the cost. They are protocol; the values (a batching window of 5 milliseconds, 1,024 statements per message, 4,096 waiting ranges, all proposed) are budgets in `0.1.3.3.8` section 3.7.2, which states the same rules as CS1 to CS6.

| # | Rule |
|---|---|
| R1 | **Single flight.** At most one round is in flight per range. A read that arrives meanwhile waits for it, up to its own deadline, and shares the result. The exception is a read that asks for a linearizable answer (section 4): it does not share a round whose `index` was fixed before it reached the leader. It waits for the next round, and all such reads waiting share that one |
| R2 | **Expiry triggers nothing.** A checkpoint is formed because a read or a write confirmation needs one, or a trigger of the table in 3.2.1 fires. It is never formed because the last one expired |
| R3 | **Several ranges in one message.** A leader with rounds due for several ranges that share a voter node may send that node one message carrying all of them |
| R4 | **One signature for a batch, over passing statements only.** A voter first checks V1 to V9 for every checkpoint statement of the message, each separately. It then builds a hash tree, in the domain `hn/checkpoint-batch/v1`, whose leaves are exactly the statements that passed, in message order, and signs the root once. A statement that failed is not a leaf of that tree; the voter answers it with the number of the failed condition. If no statement passed, the voter signs nothing. Each passing checkpoint then carries that signature and its path. A voter that signs a root with a leaf it had not passed has signed that checkpoint, with every consequence of INV-RL2, INV-RL9 and INV-RL10. Wherever this document speaks of a signature on a checkpoint (F1, INV-RL2, INV-RL9, INV-RL10), a batch signature with a valid path is one |
| R5 | **Bounded queue, honest overload.** A node holds a bounded number of ranges waiting for a round. A read that cannot be given a round is answered with the newest checkpoint held and its true age (**Stale by a known age**), or with `Busy` and a `retry_after`. It is never answered with an unsigned, extended or re-dated checkpoint |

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

The verifier recomputes the entry hash, walks `chain` to `checkpoint.entry_hash`, and checks the checkpoint's signatures by rule F1 against the descriptor of that epoch, which it verifies under INV-G5. An attestation is made from the first checkpoint at or after the entry, so `chain` is at most one checkpoint interval long (256 entries, proposed). It is encoded in the canonical deterministic encoding with the fields in the order shown; the byte widths are fixed together with the entry and checkpoint encodings (section 17.1, OI-1).

**What a commit attestation proves, and what it does not.**

| It proves | It does not prove |
|---|---|
| A majority of the voters named in that epoch's descriptor signed a checkpoint that covers this entry, at this `index`, with this `hlc` and this item under `hash(ops)` | That the state is current: F3 is not applied, and the checkpoint may have expired long ago |
| | That the descriptor was the anchored one, or that the position is at or above an anchored floor: F4 and F5 are not applied |
| | That the entry lies on the branch that survived a fork. Under the second assumption of 3.2.1 a dishonest majority can sign a checkpoint over a branch it later abandons |

A commit attestation is therefore not a write confirmation and is not the check of INV-F4. A client that confirms its own write uses a hash path of the same form, but applies F1 to F3 to the checkpoint and, where 3.5.3 requires them, F4 and F5, as INV-F4 says. A consumer that needs more than inclusion under an F1 quorum signature states the further checks in its own rules.

**Attached-state attestation.** When a capsule is exported with attached state (inbound stubs, decisions), the keys that sign checkpoints for the range and epoch sign, to the same threshold, the attestation of `0.1.3.3.1` section 8.1.1 in the domain `hn/attached-attest/v1`. A signer signs only if it holds the range's state and journal at the stated checkpoint index and its own computation of the attached sets agrees. The stated checkpoint must carry a `journal_digest` (3.2). In personal mode the lease holder signs. It is a second signature and not a proof, because `journal_digest` proves equality of sets and not membership (6.3.4).

### ADD AFTER 3.2.3 Attestations made from a checkpoint

#### 3.2.4 Closing an epoch: closing entries, the seal, and `Unfence`

These rules uphold INV-RL4 and INV-RL9. Model M1 must include them together with the commit rule of section 4 (section 17.1).

**C1. One list of closing entries.** An epoch is closed by exactly these entries and by no other. Let *c* be the index of the closing entry.

| Closing entry | Used by | What the same log may hold above *c* | Can it be lifted |
|---|---|---|---|
| `Barrier` | A move (section 8) | Trailing entries; one `Unfence` (C6) | Yes, by `Unfence` only |
| `Split`, `Merge` | 2.3 | Trailing entries | No |
| `Config` with `phase = final` | 4.1 | Entries of epoch *N+1*, from `log_start` = *c* + 1 | No |
| `EpochClose` | 4.1.1 | Entries of epoch *N+1*, from `log_start` = *c* + 1 | No |

`Config` with `phase = joint` or `phase = abort` does not close an epoch.

**C2. What may follow a closing entry.** A leader of a later term must be able to commit a closing entry that an earlier leader left uncommitted, and rule CR3 lets it do so only through an entry of its own term. The only entry allowed for that is `TermStart`.

| After | What a replica stores and votes for above *c* | Status of those entries |
|---|---|---|
| `Barrier`, `Split`, `Merge` | `TermStart` entries of epoch *N*; after a `Barrier`, also one `Unfence` under C6 | A `TermStart` here is a **trailing entry**. It is not a position of the epoch: no checkpoint is formed at one, and step 1, V4 and the validity rule of 3.2.1 do not count it. It becomes ordinary history only if an `Unfence` follows it |
| `Config` (final), `EpochClose` | Entries of epoch *N+1*. A replica that does not yet hold the descriptor for *N+1* and the succession certificate stores, votes for and, as leader, appends only `TermStart` there | A `TermStart` here is an entry of epoch *N+1* at or after its `log_start`. It carries nothing, so it needs no descriptor. Every other entry of *N+1* waits for the descriptor and the certificate |

Any other entry above *c* fails INV-RL4 and is rejected.

**C3. The final checkpoint.** When the closing entry is committed (section 4, rule CR2), the leader forms a checkpoint with `index` = *c* and `final = true`, by the procedure of 3.2.1. Its signers are the voters of the descriptor for epoch *N*. If the round does not reach a majority, no final checkpoint exists yet, the epoch stays closed by INV-RL4, and the leader or its successor runs the round again (C5).

**C4. The seal.** Before a voter releases its signature on a final checkpoint it writes a **seal record** `(range_id, epoch, c, entry_hash)` to stable media. A voter that cannot write it does not sign. A voter that holds a seal record for an epoch is **sealed** for it: it fails V1 for every checkpoint of that epoch, except as C5 allows, until C7 clears the seal. A voter that restarts reads its seal records before it answers any request.

**C5. Signing the final checkpoint again.** A sealed voter signs a checkpoint of its sealed epoch only if all of these hold: `final` is true; `index` and `entry_hash` equal those of its seal record; it does not hold a final checkpoint for that position that already carries a majority of signatures under F1; it has signed no checkpoint for a later epoch of this range; and V2 to V9 hold. This exists so that a round cut short by a leader crash can be completed by the next leader. The leader that completes a final checkpoint sends it to every voter of the epoch, and from then on those voters sign nothing more for it. INV-RL10 is kept, because the position is equal and not lower.

**C6. When an `Unfence` is valid.** A replica checks all of these against its own log, in one step, when it verifies the entry and before it stores or votes for it:

| # | Condition |
|---|---|
| a | The closing entry in force in this epoch is a `Barrier`, at index *b*, and no `Unfence` has lifted it |
| b | Every entry between *b* and the `Unfence` is a trailing entry |
| c | The `Unfence` names *b* and the hash of the entry at *b*, and carries the signatures of 3.1.1 over them |
| d | The replica holds no succession certificate that follows from that `Barrier` |

An `Unfence` that fails any of them is rejected under INV-RL4: the replica does not store or vote for it, and the orderer that proposed it has produced evidence against itself. No entry other than `Unfence` reopens an epoch, and no `Unfence` lifts a `Split`, a `Merge`, a `Config` or an `EpochClose`.

**C7. What an `Unfence` does, and when.**

| Effect | When it takes hold | If it does not |
|---|---|---|
| Entries after it are valid again in epoch *N* (INV-RL4) | By position: from the index after a valid `Unfence` in the log being checked | An `Unfence` that a later leader overwrites before it commits never took effect. The `Barrier` is in force again and every seal is untouched |
| The seal of a voter is cleared | When the `Unfence` is committed at that voter, that is, when its commit index reaches it. The voter then records the seal as lifted on stable media | Until then the voter is sealed and signs only under C5 |

After the seal is cleared, the voter signs checkpoints of epoch *N* at or above the index of the `Unfence` under V1 to V9. The earlier checkpoint with `final = true` at *b* is no longer the last of the epoch: any checkpoint of the epoch at a higher index covers the `Unfence` by the hash chain and supersedes it, and rule F2 orders the two for a client. A later `Barrier` in the same epoch closes it again, with a new final checkpoint and a new seal record.

**C8. `Unfence` and succession exclude each other.** A replica that has stored an `Unfence` for the `Barrier` at *b* does not act on a succession certificate that follows from that `Barrier`. A replica that holds such a certificate rejects the `Unfence` (C6, condition d). Which of the two happens for a given `Barrier` is decided by the keys that sign them, under the rules of section 8 for abandoning a move.

**What a verifier may conclude from `final = true`.** The signers were sealed at `index` when they signed. For `Split`, `Merge`, `Config` (final) and `EpochClose` the epoch has no later position. For a `Barrier` the epoch has no later position unless the log continues with an `Unfence`, which a later checkpoint of the same epoch shows.

### REPLACE 3.3 Idempotency

A retried request must not apply twice, and a delayed duplicate must not undo a later change.

**State, per range.** It is part of range state and moves with the range (INV-M4). Every item below changes only as part of applying a committed entry, so it is the same on every replica at every index (INV-RL3).

| Item | Content |
|---|---|
| Dedup table | `idem` to `(result, issued_at, ops_hash)` for requests applied in this range. `ops_hash` is the `hash(ops)` the author signed |
| Marks | For each `author_key`, the highest `client_seq` applied. For each enrolled device key of a personal range, also a **fold mark**: the highest device-log index folded and the hash of that entry |
| Inherited tables | One per predecessor range after a split or merge (2.3.2), labelled with the predecessor's `range_id`, read-only |

**Time base.** Every rule below uses **log time** *T*: the physical part of the `hlc` of the entry being decided. Log time never decreases along the log. A replica refuses to store, vote for or issue a receipt for an entry whose log time is ahead of its own clock by more than the clock tolerance, so an orderer cannot run log time into the future. Because the rules use log time and not each replica's clock, every replica reaches the same decision for the same entry.

The rules are evaluated in the order D1, D2, D3, D4. In particular D1 is decided before the dedup table is consulted.

| # | Rule | Result on failure |
|---|---|---|
| D1 | **Window.** `T - W <= issued_at <= T + tolerance`, where *W* is the dedup window (proposed 10 minutes) and the tolerance is the clock tolerance (proposed 5 seconds) | `Expired` if too old; `NotYetValid` if too far in the future |
| D2 | **Duplicate.** If `idem` is in the dedup table and the request's `hash(ops)` equals the stored `ops_hash`, the original result is returned and nothing is appended. If the hash differs, the key was reused for a different request; it is refused and nothing changes | `IdempotencyMismatch` on a different hash |
| D3 | **Stale.** If `client_seq` is at or below the mark for `author_key` and `idem` is not in the table, the request is refused | `Stale` |
| D4 | Otherwise the request is applied, the result is recorded under `idem`, and the mark is raised | - |
| D5 | **Trimming the table is part of applying an entry.** When an owner-state entry with log time *T* is applied, and before D2 to D4 take effect for it, every entry of the dedup table and of the inherited tables with `issued_at + W + tolerance < T` is removed, using the values of *W* and the tolerance in range state at that position. An entry is removed at no other moment and for no other reason: not on a replica's own clock, not at a replica's discretion, and not when a request is refused or answered from the table, because such a request appends nothing. A replica that trims differently computes a different `state_root` and fails V7. An entry that is due for trimming but still present is never consulted: a request that would match it has the same `issued_at` and is refused by D1 first. From the trim on, D1 refuses the same signed request for ever, because log time does not go back | - |
| D6 | **Marks last as long as the key.** The mark of a key is kept while the key is valid in its key history. It is removed only as part of applying an owner-state entry at log time *T*, and only when range state at that position records the key as revoked or expired at a time earlier than `T - W - tolerance`. A replica never removes a mark on its own reading of the key history or on its own clock. Where no committed record places the key's revocation or expiry in range state, the mark stays. It is never removed for inactivity | - |
| D7 | **Retry across a split or merge.** A request with `retry_of` is looked up in the inherited table of that predecessor. Found: the original result is returned. Not found, and D1 passes: it is applied as new. Inherited tables are trimmed by D5 | - |
| D8 | **Device-log entries.** An entry folded from a device log (5.2) is exempt from D1, because a device may be offline for longer than any window. Its replay protection is the fold mark of its device key: an entry at or below the mark is skipped, and the next entry must chain to the hash in the mark (INV-P2). **A fold mark is never trimmed** while the range exists. The number of fold marks is the number of devices | - |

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

**The 24-hour clause, by mode.** "After which only local writes are accepted" introduces no new kind of write. What it means depends on the mode.

| Mode | After `UNANCHORED_WRITE_LIMIT` (24 hours, proposed) without an anchor |
|---|---|
| Cluster | Cluster mode has no local write. Every entry is committed by the commit rule of section 4 or not at all, and no entry is accepted, stored as committed or confirmed on fewer than a majority of voters. The range refuses every owner-state request except those on the "always accepted while unanchored" list of `0.1.3.3.6` DR-0035 item 5; those still commit by the commit rule, with no time limit. A refused request is rejected before it is appended (4.2, `Rejected`); the refusal names the unanchored write limit, and nothing is stored. Host-and-authority entries continue as they did before the limit: placement changes stay limited to repair replacement (U1 to U4), as they have been since the 1-hour limit. Checkpoints continue to be formed. When the range is anchored again the limit ends, and a client sends a refused request again, re-signed if rule D1 no longer accepts it |
| Personal | The term means the writes a device makes to its own device log (5.2). Section 5 states what is accepted and what a client is told about them (the levels of 5.1). This clause adds nothing to those rules |

### REPLACE 3.5.3 Client rule

The client keeps, per range: the highest `(epoch, index)` it has verified; the time it last passed rule F4 for the range, with the epoch it passed for; and the newest witnessed log checkpoint it has verified. "The leaf" below is the range's leaf in its zone's placement anchor (3.5.1), shown by the first-contact proof of `0.1.3.3.5` section 4.7.1.

| Check | Rule |
|---|---|
| F1 Signatures | The checkpoint is signed by a majority of the voters named in a descriptor whose hash equals `placement_hash`, and that descriptor is signed by the range's placement signer under INV-G5. In personal mode: it is signed by the device that holds a lease the client has a certificate for (5.2), and that device key is not revoked (5.7) |
| F2 Monotonic | `(epoch, index)` is not lower than the highest the client has verified for this range, or for a predecessor of it by lineage (2.3.6) |
| F3 Unexpired | `issued_at - tolerance <= now <= valid_until + tolerance`, with the stated clock tolerance (proposed 5 seconds). `now` is the later of the client's own clock and the time of the newest witnessed log checkpoint the client has verified, so setting a client's clock back cannot make an expired checkpoint pass |
| F4 Anchored placement | The leaf, proven against a witnessed log checkpoint no older than the anchor bound (proposed 5 minutes), commits to **exactly the `epoch` and `placement_hash` of this checkpoint**. A leaf for any other epoch, earlier or later, fails F4. A terminal leaf means the range was split or merged, and the client follows the bundle. There is no chaining from an earlier anchored epoch to a later descriptor |
| F5 Anchored floor | The checkpoint's `index` is not below the index in the leaf; and if the two are equal, `entry_hash` equals the entry hash in the leaf |

**When F4 and F5 are required.**

- The client has no verified position for the range (first contact).
- The client last passed F4 for this range longer ago than the anchor bound. A client in continuous contact therefore re-checks the anchor once per anchor bound; the proof is stapled, so this costs bytes and no round trip.
- After any `Moved`, `WrongEpoch`, `SplitBundle` or `MergeBundle`: that is, whenever the epoch or the `range_id` the client is talking to changes.

Otherwise F1 to F3 suffice. A client's own memory is never the only defence on first contact.

**When no recent witnessed checkpoint can be obtained: the anchor grace.** When F4 and F5 are required only because the anchor bound has passed since the last pass, the client does not evaluate them, and decides the outcome on F1 to F3, if all of these hold:

| # | Condition |
|---|---|
| G1 | The client has passed F4 and F5 before, for this `range_id` and this `epoch` |
| G2 | It cannot obtain a witnessed log checkpoint inside the anchor bound: not from the replica it is talking to, not from any other replica it can reach, and not from the map directly. One replica's failure to staple a proof does not meet this condition |
| G3 | No more than the anchor grace (proposed 1 hour) has passed since its last F4 pass |
| G4 | The epoch and the `range_id` have not changed since that pass |

An answer decided this way that passes F1 to F3 is **Current, under anchor grace**. The client marks it `anchor_grace` and reports the time of its last F4 pass with it, so that a caller can refuse it. What stands in for F5 during the grace is F2: the client's highest verified position is at or above the index of the leaf it verified at its last pass, and F2 forbids going below it. What the answer guarantees is in 3.5.4.

If any of G1 to G4 fails, F4 and F5 are required and cannot be shown, and the outcome is **Unverifiable**. The grace never applies to first contact or to a new epoch or range. A client that does obtain a witnessed checkpoint evaluates F4 against it; if the leaf shows another epoch, F4 fails and there is no grace.

*Rationale, history and discussion: companion, section 3.5.3.*

### REPLACE 3.5.4 The contract: three outcomes

| Outcome | Condition | What the reader may rely on |
|---|---|---|
| **Current** | F1, F2, F3 hold, and F4 and F5 hold where 3.5.3 requires them. Where 3.5.3 does not require them, or the anchor grace applies (G1 to G4), they are not evaluated for this answer | Under the first assumption of 3.2.1: the data reflects every write committed to the range up to at most one freshness period plus the clock tolerance before now, under the placement the table below names. Under the second assumption: the data is not below the floor the table below names and not below any position token the caller holds |
| **Stale by a known age** | F1 and F2 hold; F4 and F5 hold where required, or the anchor grace applies; F3 fails because the checkpoint has expired | The data was current at `issued_at` in the same sense. The age `now - issued_at` is reported. Returned only to a caller that asked to accept stale data; never used to grant anything |
| **Unverifiable** | Anything else: no checkpoint, F1 or F2 fails, F4 or F5 is required and cannot be shown and the anchor grace does not apply, or F3 fails and the caller did not ask for stale data | Nothing about currency. The object may still be authentic. It is never presented as current, and nothing may be granted on it |

**What a Current answer rests on, by how F4 and F5 stand for it.**

| F4 and F5 for this answer | Placement the answer rests on | Floor against a dishonest majority (second assumption) |
|---|---|---|
| Evaluated and passed in this answer | The placement in a witnessed checkpoint no older than one anchor bound (5 minutes, proposed) | The index in the range's leaf (F5), which can be as old as the range's last epoch change or head refresh (3.5.1) |
| Not required: passed for this range and epoch less than one anchor bound ago | The placement the client verified at that pass, in a witnessed checkpoint that was then no older than one anchor bound. It is therefore the witnessed placement as of at most two anchor bounds before now (10 minutes, proposed) | The client's highest verified position (F2). It is at or above the leaf index of that pass |
| Anchor grace (G1 to G4) | The placement the client verified at its last pass, at most the anchor grace (1 hour, proposed) ago. The answer is marked `anchor_grace` with the time of that pass | The client's highest verified position (F2). F5 is not evaluated and is not claimed |

An answer under anchor grace is **Current** for INV-F1 and INV-F3. Under the first assumption its freshness bound is the same as any other **Current** answer's, because voters that follow the protocol sign nothing but the final checkpoint for an epoch they have sealed (INV-RL9). What the grace gives up is the check that the epoch is still the witnessed one. A caller that will not accept that reads the mark and treats the answer as **Unverifiable**.

A caller that did not ask for stale data and reaches a replica whose checkpoint has expired is told **Unverifiable** with the reason `expired`, and the client library tries another replica before it reports that to the application.

Stated bound: in cluster mode, with voters that follow the protocol, a **Current** answer is at most `freshness period + clock tolerance` behind the range's committed state (35 seconds as proposed), under the placement of the table above. Against a dishonest majority the bound is the floor of the table above: the leaf index where F5 was evaluated in the answer, and otherwise the client's own highest verified position. All of these are parameters of the range's policy and are returned with the answer. A position token (6.2) tightens the first bound to zero for the caller's own writes under either assumption.

What this does not do. A reader that is cut off from the witnessed log and has no earlier F4 pass for this range and epoch, or whose anchor grace has run out, cannot tell current from stale: it gets **Unverifiable**, by design. A reader that is cut off but inside the anchor bound or the anchor grace of an earlier pass gets **Current** as the table states, or **Stale by a known age** if the checkpoint has expired and it asked to accept stale data.

*Rationale, history and discussion: companion, section 3.5.4.*

### REPLACE 3.5.5 Former hosts

A host that was replaced at epoch *N+1* held epoch *N*. What it can make a client accept depends on whether its voters follow the protocol.

**Voters that follow the protocol.** They seal epoch *N* when they sign its final checkpoint and then sign for it only that final checkpoint again, under rule C5, until one with a majority of signatures exists (INV-RL9). Their newest checkpoint that is not final expires within one freshness period. A replica returns the final checkpoint only inside a `Moved` notice (INV-F2). Such a host cannot produce a **Current** answer for epoch *N* after that expiry.

**A whole former quorum that colludes** (the second assumption of 3.2.1) can keep signing unexpired checkpoints for epoch *N*, without `final`. F1 accepts them, because F1 checks a majority of the voters named in the epoch-*N* descriptor. What stops them is F4, and only for a client that evaluates F4:

| Client | Result | For how long the former quorum is accepted |
|---|---|---|
| F4 is evaluated: first contact, a redirect, or the anchor bound has passed and a witnessed checkpoint can be obtained | F4 fails, because the leaf shows *N+1*. **Unverifiable** | Until every witnessed checkpoint that still shows the leaf at epoch *N* is older than the anchor bound: at most one anchor bound (5 minutes, proposed) after the leaf for *N+1* is witnessed. Until the leaf for *N+1* is witnessed, epoch *N* is still the anchored epoch |
| Continuous contact, last F4 pass for epoch *N* less than one anchor bound ago | F4 is not required. F1 to F3 pass. **Current** | Until one anchor bound after that pass |
| Continuous contact, and the client cannot obtain a witnessed checkpoint (G1 to G4), for instance because it reaches only the colluding hosts and not the map | Anchor grace. F1 to F3 pass. **Current**, marked `anchor_grace` | Until the anchor grace (1 hour, proposed) after its last F4 pass |

During those intervals the client has only the second-row guarantees of 3.2.1: the answer is not below the client's highest verified position (F2) and not below any position token it holds; a revocation, refusal or withdrawal the client holds is still applied (INV-F3); and a checkpoint that regresses against one the client holds is transferable proof (INV-RL10). After the interval the client evaluates F4, it fails, and the outcome is **Unverifiable**.

A first-contact client that reaches only a former host whose voters follow the protocol is told **Unverifiable**.

### REPLACE 3.5.8 States of a checkpoint and of an anchor, with failures

| Object | State | Entered when | If this step fails or its message is lost |
|---|---|---|---|
| Checkpoint | `Formed` | The leader (or lease holder) fixes `index` and `issued_at` | Nothing exists; a later request forms a new one |
| Checkpoint | `Confirmed and signed` | A majority of voters answer in the leader's term under V1 to V9 | No majority: no checkpoint. Reads from this range are **Stale** or **Unverifiable** and writes stay `unconfirmed`. A leader that lost its term gets no signatures (V2). A round that fails only on V9 is followed by one without a `journal_digest` (3.2.1) |
| Checkpoint | `Served` | A replica returns it with a response | A lost response is retried; the same checkpoint may be served again while unexpired |
| Checkpoint | `Expired` | `now > valid_until + tolerance` | The replica requests or forms a new one. A replica that cannot (a former host, a reader that is behind) yields **Stale** or **Unverifiable** |
| Checkpoint | `Final` | The checkpoint with `final = true` is signed at a closing entry (3.2.4, rules C1 and C3) | The signers are sealed (C4). A round cut short is completed under C5. A conforming replica signs no other checkpoint of that epoch, unless a committed `Unfence` lifts the `Barrier` it sealed at (C7, INV-RL9) |
| Placement anchor | `Due` | A descriptor for a new epoch satisfies INV-G12, or the writer chooses to refresh a head | - |
| Placement anchor | `Submitted` | The zone's anchor writer folds the leaf change into its next update of the zone's entry | Writer silent: the standby key or the reset key writes (`0.1.3.3.5` section 4.7.1). The range's data and its history anchors are unaffected; only the new epoch waits to be **Current** |
| Placement anchor | `Included` | The map shard applies the update | Over the shard's cap: it waits for a later checkpoint, and a newer update for the same entry replaces it. A wrong leaf is caught by the replicas' own check (rule W4 there) and is the writer's provable fault |
| Placement anchor | `Witnessed` | The shard's map root is in a witness co-signed checkpoint of the transparency log | No witness quorum: no new witnessed root. Clients that already passed F4 continue for the anchor grace under G1 to G4; first-contact clients and clients facing a new epoch get **Unverifiable** |
| Placement anchor | `Provable to a client` | A replica staples the first-contact proof against a witnessed checkpoint inside the anchor bound | A replica with no recent proof: the client asks another replica or the map directly |
| History anchor | `Submitted` | A core replica sends the root of its batch of heads to two aggregators | An aggregator drops it: the other carries it. Both unreachable, or the head log unreachable: the range is unanchored and the unanchored rule applies from 1 hour |
| History anchor | `Proven` | The replica holds the history proof and shares it with the range's other replicas | The range is anchored through that index (3.5.1) |

### REPLACE 4. Cluster mode

Used for organizations and hosted accounts. The replicas named `voter` in the descriptor run Raft over the commit log.

- **Trust scope.** Cluster mode tolerates crashed, slow and partitioned machines **inside one operator's trust domain**. It is not a defence against that operator. A dishonest majority cannot forge owner state (INV-RL8), and its withholding or forking is exposed by anchoring (3.5); it is not prevented by consensus. Ranges whose replicas are run by parties that do not trust each other get their protection from signatures, anchors and audit, not from Raft.
- **Commit rule.** Commitment is decided by the leader, by Raft's rule. The rules below uphold INV-RL3 and INV-R1.

  | # | Rule |
  |---|---|
  | CR1 | **Stored.** An entry is stored at a voter when the voter has verified it (INV-RL6, INV-RL4, INV-RL11) and has it on stable media together with every entry before it |
  | CR2 | **Advancing the commit index.** The leader of term *T* advances its commit index to index *j* only if the entry at *j* was appended in term *T* and is stored by a majority of every voter set in force at *j*. That is one set, or two during the joint phase of a membership change (4.1). Every entry at or below *j* is then committed |
  | CR3 | **Entries of an earlier term.** An entry appended in an earlier term is never committed by counting the voters that store it, however many they are. It is committed only by CR2 applied to an entry of the leader's current term above it. So a leader appends a `TermStart` (3.1.1) as the first entry of its term, before anything else. Where a closing entry is the last entry of the log, 3.2.4 rule C2 says where that `TermStart` goes |
  | CR4 | **Followers.** A voter takes as its commit index the lower of the commit index sent by the leader of its current term and the index of the last entry it has confirmed to match that leader's log. It applies only through that index |
  | CR5 | **When the condition fails.** If CR2's majority is not reached, the entry is not committed: no replica applies it, no checkpoint is formed above the commit index (3.2.1 step 1), and no client is told it succeeded (INV-F4). A leader that sees a higher term steps down. Its uncommitted entries may be overwritten by the next leader, and a voter that held them removes them when the new leader's log differs |

- **Library.** A Raft core with our own storage and transport, so the simulator drives both. The choice between raft-rs and openraft is a T1 decision under DR-0011.
- **Many ranges per node.** A server hosts many ranges. Heartbeats between two nodes are coalesced into one message regardless of how many ranges they share.
- **Quiescence.** A range with no requests stops heartbeating entirely and costs nothing until the next request wakes it. At 10^10 or more ranges, almost all idle at any moment, this is a requirement and not an optimization. The protocol is section 4.3.
- **Reads.** There is no leader lease. No replica serves a read on the strength of time passed since a heartbeat. Every read response carries a checkpoint and returns the state proven at that checkpoint's `index` (3.5.2); the currency of the answer is the bound of 3.5.4 and nothing stronger.

  | Read | Who serves it, and from what | What it guarantees |
  |---|---|---|
  | Default | Any replica that holds an unexpired checkpoint and has applied the log through its `index`. If none is held, the leader forms one (3.2.1) | **Current** as 3.5.4 defines it: at most one freshness period plus the clock tolerance behind the committed head, under the first assumption of 3.2.1 |
  | At a minimum index | Any replica, once it holds a checkpoint at or above the client-supplied index and has applied through it (section 6.2) | The same, and not below the index supplied |
  | Linearizable | The leader forms a new checkpoint by 3.2.1, with `index` fixed after the request reached it (3.2.2, rule R1). The confirmation round of step 2 is Raft's read-index round | Under the first assumption of 3.2.1, the answer reflects every write committed before the request reached the leader. This rests on the confirmation round and on no clock assumption |

  If the round for a linearizable read does not reach a majority within the read's deadline, the read fails with the reason; it is not answered from an older checkpoint.

*Rationale, history and discussion: companion, section 4.*

### REPLACE 4.1 Membership change

Membership is part of the descriptor, so every membership change is an epoch change. It is made by Raft's joint consensus: two committed `Config` entries in epoch *N*, then the descriptor of epoch *N+1*. Model M1 must include this transition (section 17.1).

**The two voter sets.** The **old set** is the `voter`s of the descriptor for epoch *N*. The **incoming set** is the `voter`s of the successor, named in the joint `Config` entry.

**Which set decides, by log position.** A replica uses the configuration given by the latest `Config` entry of the epoch in its own log, from the moment it stores that entry, whether or not the entry is committed. If a leader of a later term removes that entry from its log, the replica goes back to the configuration before it.

| Latest `Config` entry of epoch *N* in the replica's log | Majorities needed to elect that replica leader, to confirm its leadership, and to commit an entry it appends from that position on (CR2) | Who signs checkpoints of epoch *N* (F1) | Descriptor that applies |
|---|---|---|---|
| None, or `phase = abort` | The old set | A majority of the old set | Epoch *N* |
| `phase = joint` | The old set **and** the incoming set, each by its own majority | A majority of the old set | Epoch *N*. The incoming voters are authorized by the joint entry, which carries the placement signer's signature (3.1.1), and not by a descriptor |
| `phase = final` | The incoming set | The final checkpoint of epoch *N*: a majority of the old set | Epoch *N* is closed. Epoch *N+1* applies once the replica holds its descriptor and the succession certificate |

**Steps.**

1. **Learners.** New nodes join as `learner`: they receive a snapshot and tail the log, and do not vote.
2. **Joint phase.** When every incoming voter that is not an old voter is a caught-up learner, the leader appends `Config` with `phase = joint`. It names the incoming set and the successor by core hash (2.1.1). The leader appends it only if it has committed an entry of its own term, the epoch has no closing entry, and no earlier joint `Config` is still open. A node named in the incoming set becomes a **joint voter** when it stores this entry: from then on it votes in the range's elections, and its stored copies count toward the incoming majority. It does not sign checkpoints of epoch *N* (V1). A learner that is not named stays a learner.
3. **Final phase.** When the joint entry is committed, the leader appends `Config` with `phase = final`, naming the same successor core hash. This is the closing entry of epoch *N* (3.2.4, rule C1). A leader that is not in the incoming set does not count itself in the incoming majority, and steps down once the final entry is committed.
4. **Seal.** The leader sends the log through the final `Config` to every old voter and forms the final checkpoint of epoch *N* at its index (3.2.4, rules C3 and C4). An old voter that is not in the incoming set follows the leader's term until it has signed.
5. **The new epoch.** The `placement_signer` signs the descriptor for epoch *N+1* naming the incoming set. A replica acts in epoch *N+1* only when it holds that descriptor and the succession certificate (INV-M6). Until then the only entry it stores, votes for or appends above the final `Config` is `TermStart` (3.2.4, rule C2). It signs no checkpoint of epoch *N+1*, and requests for the range wait or fail by their deadlines.
6. **Removed nodes** follow section 8 from the barrier step onward. A membership change that replaces a majority of the voters at once is a move and uses the whole of section 8.

**Abandoning the joint phase.** After the joint entry is committed and before a final entry is appended, the leader may append `Config` with `phase = abort` in place of the final entry. From the position of the abort entry the old set alone decides (first row of the table), so it commits even when the incoming nodes are lost. The epoch stays *N*, the descriptor stays in force, and the nodes of the incoming set that are not old voters are learners again.

**Crash and recovery.**

| Crash or loss at this point | What the logs hold | Recovery |
|---|---|---|
| The joint entry is stored by the leader only, or by a minority | Some replicas use the joint rule, the rest the old set | A candidate that holds the joint entry needs both majorities; one that does not needs the old majority. Both rules include a majority of the old set, so at most one wins a term. If the winner holds the joint entry it commits it through its `TermStart` (CR3). If not, the entry is overwritten, the replicas that held it go back to the old set, and the change has not started |
| The joint entry is committed, no final entry yet | Every later leader holds the joint entry (INV-R1) | The new leader is elected by both majorities and appends the final entry, or the abort entry, in its own term |
| The final entry is stored but not committed | Some replicas use the incoming set, the rest the joint rule | A candidate that holds the final entry needs the incoming majority; one that does not needs both. Both rules include a majority of the incoming set, so at most one wins a term. A winner that holds the final entry appends a `TermStart` at the next index (C2) and commits both. A winner that does not hold it overwrites it and appends the final entry again in its own term |
| The final entry is committed, the final checkpoint round is incomplete | Some old voters are sealed, with no majority-signed final checkpoint | The next leader forms the final checkpoint again and sealed voters sign it under rule C5 |
| The final entry is committed, the descriptor for *N+1* is not yet held | Epoch *N* is closed. Leaders are elected by the incoming set, which each replica knows from the joint entry | Nothing but `TermStart` is appended. When a leader holds the descriptor and the succession certificate, epoch *N+1* proceeds. If the signer is silent, the rules of `0.1.3.3.5` section 4.6 for a silent signer apply; the log needs no repair |

**INV-R1** At most one leader can commit entries in a given term, and a committed entry is present in the log of every future leader. This is standard Raft safety, including joint consensus, with the commit rule CR1 to CR5; it is to be checked by model and simulation.
**INV-R2** A node counts toward a majority, for a vote or for a stored entry, only if the configuration in force at that log position names it as a voter: the descriptor of the current epoch, or the incoming set of a joint `Config` entry that carries the placement signer's signature. A learner and a node named nowhere never count.

An epoch change made by a membership change is anchored like any other (3.5.1). Until the leaf for epoch *N+1* is provable, clients for which F4 is required get **Unverifiable**; that includes every client that was redirected to the new epoch.

### REPLACE 4.1.1 Epoch changes that keep the hosts, and activation entries

**Change of signer.** Starting or ending a placement delegation, a standby takeover, and the installation of a new authority's signer after an ownership transfer each change the epoch and no host. The closing entry is `EpochClose { successor, evidence }` (3.2.4, rule C1). The orderer appends it and the voters store it only with the evidence `0.1.3.3.5` section 4.6 rule 3 requires for the case: the authority's signed delegation or revoke; for a standby takeover, the delegation in force and the voters' own observation of the delegate's silence; for a transfer, the `TransferCommit` (`0.1.3.3.12` OL-40). It is committed by the commit rule of section 4. When it is committed, the leader forms the final checkpoint of epoch *N* at its index, and the voters seal epoch *N* (3.2.4, rules C3 and C4). Nothing lifts an `EpochClose`.

The descriptor of the new epoch is signed as INV-G5 says. The same replicas continue, in the same log. No data is copied, the journal is not sealed, and its state stays in place; `log_start` is the index after the `EpochClose`. A replica issues a receipt or signs a checkpoint for epoch *N+1* only when it holds the descriptor and the succession certificate. Until it does, the only entry it stores, votes for or appends at or after `log_start` is `TermStart` (3.2.4, rule C2); that is what lets a leader of a later term commit an `EpochClose` its predecessor left uncommitted. A journal operation addressed to epoch *N* after that is answered `WrongEpoch` and is sent again.

**Activation.** A new behavior or format is enabled for a range by an `Activate { feature, format }` entry (`0.1.3.3.13` OP-20). It is valid only against the descriptor of its epoch: every `voter` and `follower` named there must have attested the capability in its signed node certificate. Activations are range state under `state_root`; they move with the range and are inherited by the successors of a split or merge. A node refuses to serve a range whose activations its binary cannot read, and reports it. The rules for a member that does not attest, and for rollback, are in that document.

### REPLACE 4.2 Life of an entry in cluster mode, with failures

| State | Entered when | Crash or message loss here |
|---|---|---|
| `Submitted` | The client sends the signed request with its `idem` | Request or response lost: the client retries with the same key. Rule D2 returns the original result, or the request is processed once |
| `Proposed` | The leader has checked INV-RL6 and rules D1 to D4 and appended the entry to its own log, in its current term | Leader crashes: the entry survives the election or it does not. The client has no acknowledgement and retries; D2 answers if it survived |
| `Stored` | A voter has verified the entry (INV-RL6, INV-RL4, INV-RL11) and has it on stable media with every entry before it (CR1) | Voter crashes: it recovers from its log. A torn write is detected by the hash chain and fetched again |
| `Committed` | The leader has advanced its commit index to or past the entry by rule CR2: an entry of the leader's own term, at or above this one, is stored by a majority of every voter set in force | Leader crashes before answering: a committed entry is in the log of every later leader (INV-R1), and the retry returns the original result. An entry that a majority stored but that was never committed under CR2 may survive or be overwritten; the client holds no confirmation either way, retries, and D2 answers if it survived |
| `Applied` | The replica has applied it, in index order, at or below its commit index (CR4) | Replica crashes: it re-applies from the log. Application is deterministic |
| `Confirmed to the client` | The client holds a checkpoint that covers the entry and passes INV-F4 | No signing majority: the write stays `unconfirmed` at the client although it may be committed. The client retries and D2 answers |
| `Anchored` | A core replica holds a history proof for a head at or above its index (3.5.1) | Anchoring delayed: the unanchored rule (3.5.1). The entry stays committed |
| `Rejected` | INV-RL6, INV-RL4, INV-RL11 or a rule of 3.3 fails | Nothing is stored. The refusal names the rule. An entry that fails INV-RL6 or INV-RL4 is evidence against the orderer that proposed it |

### REPLACE 4.3 Quiescence and waking

`0.1.3.3.8` (INV-E4, section 5.1) allows a range with no requests to send no per-range message at all, and relies on a failed leader of such a range being replaced when the next request arrives and not by a heartbeat timeout. This is the protocol. It changes no safety rule of Raft: terms, votes and logs are on stable media and are handled exactly as in section 4. It concerns liveness only, and model M1 must include it (section 17.1, OI-17).

**States of a range at a voter.**

| State | Per-range messages it sends | Leaves when |
|---|---|---|
| `Active` | Raft heartbeats, coalesced per node pair. Election timers run, and a leader that fails is replaced by an ordinary Raft election | The leader has seen no request and no uncommitted entry for the quiesce period (proposed 10 seconds) and Q1 completes |
| `Quiescent` | None. Its election timer for the range is stopped | A request, a wake message or a vote request arrives |

| # | Rule |
|---|---|
| Q1 | **Entering.** Q1 is the only way a range becomes `Quiescent`, and it governs every range, read-only or not. The leader sends `Quiesce { term, commit_index }`. A voter that has applied through `commit_index` in that term stops its election timer for the range and answers. The leader stops heartbeating only when **every** voter has answered; a range with a voter that is behind or silent stays `Active`. A read that arrives afterwards and finds no unexpired checkpoint needs a round |
| Q2 | **Waking, leader present.** Any request that needs the orderer (a write, a read that needs a checkpoint, a closing entry) wakes the range. A replica that is not the leader forwards the request to the leader it last knew. The leader answers with a heartbeat in its term, and the confirmation round for the checkpoint (3.2.1) doubles as the wake. A read answered from an unexpired checkpoint needs no orderer and does not wake the range. Stub-journal operations do not need the orderer and do not wake the range |
| Q3 | **Waking, leader gone: the request-driven election.** If the forwarded request gets no answer within one election timeout, the replica that holds the request runs a pre-vote and then an ordinary Raft election. Pre-vote keeps a replica that is merely partitioned from raising the term of a healthy range. The new leader commits a `TermStart` of its own term before it serves (section 4, rule CR3; 3.2.1 step 1) |
| Q4 | **Back-off.** A replica that does not win retries with a randomized delay that doubles from one election timeout to at most 32, and only while a request is waiting. With no request waiting it does nothing. An idle range whose leader has died therefore causes no traffic until someone asks for it |
| Q5 | **A range that is read and not written** follows Q1 like any other. A read that needs a round wakes it (Q2). It is then `Active` and heartbeats, coalesced, until the leader has seen no request for the quiesce period and every voter has answered `Quiesce`. It has no heartbeat only while it is `Quiescent`. A range read more often than once per quiesce period therefore stays `Active`; one read less often is `Quiescent` between reads. A leader crash while the range is `Active` is handled by the ordinary Raft election timeout. A leader crash while it is `Quiescent` is discovered by the next round: the request times out and Q3 applies, at the cost of one election in the latency of that read |
| Q6 | **Node-level liveness.** Host failure is not detected per range. Two server-profile nodes that are core replicas of at least one shared range exchange one coalesced liveness message per probe period (proposed 60 seconds, at most 128 bytes, `0.1.3.3.8` budget B-BG-08) when they exchanged nothing else in that period. A node that misses probes for the range policy's failure period is reported failed by the prober, for every range the two share. One report is one core replica's signed failure statement. It **nominates** the node for repair and no more; it is not by itself the evidence of condition U3 (3.5.1). U3 is met for a range only when a majority of the remaining core replicas of that range have each signed such a statement, from their own probes or audits. The closing entry of the repair carries those statements, and a voter does not store or vote for a closing entry of a repair replacement that lacks them. A report is not a Raft message and causes no election. Phones send none; a home node's absence is judged by its audits |

| Failure | Outcome |
|---|---|
| `Quiesce` or its answer is lost | The leader keeps heartbeating. Nothing else changes |
| A voter restarts while the range is `Quiescent` | It reads its term, vote, log and seal records from stable media and stays `Quiescent` |
| The leader crashes while `Quiescent` | Nothing happens until a request arrives; then Q3 |
| The leader crashes while `Active` | Ordinary Raft: a voter's election timer fires and it runs a pre-vote and an election |
| Two replicas hold requests and both start an election | Ordinary Raft: at most one wins a term (INV-R1); the other backs off by Q4 and forwards |
| The former leader returns after another was elected | It learns the higher term from the first message it receives and steps down |
| Fewer than a majority of the remaining core replicas report a node failed | The node is nominated and not replaced. No closing entry for its repair is valid under U3 |

*Rationale, history and discussion: companion, section 4.3.*

## Changes needed elsewhere

- Section 3.1.1, Host and authority row: list `TermStart`; show `Config` with its three phases and `Unfence` with its second signature, as the added block defines them.
- Section 3.5.7: no text change, but INV-F4's hash path is now distinct from the commit attestation of 3.2.3; any cross-reference that equates them must go.
- Section 2.1.1 and wherever INV-M6 is stated: exempt `TermStart` from "acts in epoch *N+1* only with the descriptor and succession certificate". State that the joint `Config` entry fixes the successor's core hash, and that `log_start` of a same-host successor is the index after the closing entry even when `TermStart` entries precede the descriptor.
- Section 2.3 (split and merge) and section 8 (move): adopt the closing-entry list and seal of 3.2.4. State that the successor log starts at *c* + 1 and that trailing `TermStart` entries of the closed log are outside the lineage, and say how a host that holds both the closed log and a successor log keeps them apart. I could not see these sections, so this is not verified against them.
- Section 8: state when a move may be abandoned, that `Unfence` carries the authority's or placement signer's signature over the `Barrier`, and that no successor descriptor is signed for a `Barrier` once an `Unfence` for it is signed (rule C8).
- Section 5 (personal mode): conditions "V5 to V8" become "V5 to V9"; confirm that "local writes" in the unanchored rule means device-log writes, and say what a sealed lease holder may sign.
- Section 6.2 and `0.1.3.3.7`: add the request form for a linearizable read and the `anchor_grace` mark with the time of the last F4 pass; remove any reliance on a leader read lease.
- Section 6.3.4 and `0.1.3.3.3` section 2.5.2: `journal_digest` is optional in a checkpoint and is signed under V9; every use of the digest must require a checkpoint that carries one.
- `0.1.3.3.1` sections 3.5.3 and 8.1.1: a commit attestation proves inclusion under an F1 quorum signature only; the attached-state attestation needs a checkpoint with a `journal_digest`.
- `0.1.3.3.6`: name the committed record that places a signing key's revocation or expiry in range state, which rule D6 now needs before a mark can be removed.
- `0.1.3.3.5` section 7.9 and `0.1.3.3.6` DR-0035 item 5: carry the cluster reading of the 24-hour clause, or refer to it.
- `0.1.3.3.5` section 4.7.1: 3.5.5 now relies on a witnessed checkpoint showing the old leaf being usable for up to one anchor bound after the new leaf is witnessed; confirm or tighten.
- `0.1.3.3.8` section 3.7.2 (CS1 to CS6): mirror the new R1 exception and R4. Section 5.1 and INV-E4: a read-only range heartbeats while `Active` (Q5); budget one `TermStart` per election.
- Section 15, entry for DR-0039 item 4: the second row of the 3.2.1 table now refers to the floor table of 3.5.4.
- Section 17.1: add to the scope of model M1 the commit rule CR1 to CR5 with `TermStart` after a closing entry, the joint membership change with abort, and the seal with C5 and `Unfence`. Add to OI-1 the encodings of `TermStart`, `Config.phase`, the optional `journal_digest` and the seal record.
- Companion sections 3.2, 3.2.1, 3.3, 3.5.3, 3.5.4, 4, 4.1 and 4.3: record the reasons for these changes.

## Not resolved

None.