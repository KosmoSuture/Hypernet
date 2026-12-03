## 3. The commit log

### 3.1 Entry

Entries are in the canonical deterministic encoding.

| Field | Meaning |
|---|---|
| `range_id`, `epoch`, `index` | Position. `index` is dense, starts at 1 for a range's first epoch, never restarts at an epoch change, and continues across a split or a merge (2.3) |
| `prev_hash` | Hash of the previous entry. The hash of an entry is `H("hn/log-entry/v1", prev_hash, header_hash, hash(ops))`, where `header_hash` covers every other field and `hash(ops)` is the Merkle root over the entry's operations in order, the value `author_sig` covers. This form lets a commit attestation (3.2.3) prove one operation and one position without the rest of the entry |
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

### 3.1.1 Who signs what

| Class | Operations | Must carry | Verified by |
|---|---|---|---|
| **Owner state** | `PutVersion`, `SetLifecycle`, `LinkPending`, `LinkActive`, `LinkFailed`, `LinkRemove`, `LinkDecision` (consent, refusal, withdrawal), `PolicySet`, `KeyWrapSet`, `KeyWrapDestroy`, `Lease`, `ForkResolve`; the control records of `0.1.3.3.12` section 1.2 (holds and their releases, the erasure steps, `TransferCommit`) | `author_sig` by the owner or by a delegate whose capability chain ends at the owner. `PutVersion` additionally carries the signed manifest | Every replica, before it votes for, stores or acknowledges the entry |
| **Host and authority** | `Allocate`, `Config`, `Barrier`, `EpochClose`, `Unfence`, `Split`, `Merge`, `InboundDetach`, `InboundAttach`, `JournalCompact` (6.3.6), `ColdManifest` (`0.1.3.3.3` section 11.2), `Activate` (4.1.1) | Signature of the orderer, plus the authority's or `placement_signer`'s signature where the operation changes placement or bounds | Every replica |

`LinkActive` and `LinkFailed` record the outcome of the stub step. They are requested by the link writer's client or by a checker running under a capability the owner issued for exactly that purpose, and are signed by that key. That capability is the one with the single verb `link-settle`, defined in `0.1.3.3.6` sections 4.2 and 6.2: it permits these two operations only, and only with the target's signed evidence attached. A host cannot move a link to `active` by itself.

The signature does not cover the log index, which the orderer assigns. It covers the range, the signing key, that key's own sequence number and the operations, so an entry cannot be replayed into another range, replayed twice (3.3), or altered by the orderer.

`ForkResolve` is signed by the key section 5.6 names: in personal mode the owner's fork-resolution key, in cluster mode the range authority's principal key. A `Lease` entry carries or is completed by a lease certificate (5.2), without which no replica treats it as a lease.

**Commit checks that other documents define.** A replica applies each of these before it stores, votes for or acknowledges the entry concerned. The rule is the owner's; this table only says that it is a commit check, so that INV-RL6 covers it.

| Entry | Check | Defined in |
|---|---|---|
| `PutVersion`, `KeyWrapSet` | The policy tag is a legal pair of visibility and class; each key envelope's recipient type is allowed for the tag; no ciphertext repeats the key and nonce of a stored one with a different hash | `0.1.3.3.6` INV-7, INV-40, INV-37, section 5.1.1 |
| Any entry that relies on a class O host | The enrolment record is signed by the owner's principal and is in force | `0.1.3.3.6` INV-32 |
| Any entry whose authority runs through a key event | The event is accepted under INV-33 of `0.1.3.3.6`: it is in the key transparency log, one per number. A witness receipt chosen by the principal is not enough | `0.1.3.3.6` section 4.2 |
| `LinkDecision` of kind consent, for a link type with a target-side cap | The count against the cap is made here, in the target's ordered log | `0.1.3.3.2` INV-L23 |
| `TransferCommit` | Valid only at the ownership epoch its offer names; committing raises that epoch | `0.1.3.3.12` section 2.1 |
| Erasure steps E5 and E6 | Rejected if a hold that covers any part of the scope is at an earlier position in the same log. Across ranges, committed only with hold state for the scope at most 5 minutes old | `0.1.3.3.12` OL-48, DR-0056 item 5 |
| `Activate` | Every `voter` and `follower` in the descriptor of the entry's epoch has attested the capability | `0.1.3.3.13` OP-20 |

**Policy epoch and commit epoch.** Each range keeps a policy epoch: a counter in range state that every entry which removes or narrows access raises. When a version commits, the replica records beside it the policy epoch in force at that log position, the version's commit epoch. Both are assigned by the log and are under `state_root` (3.2). What authorization does with them is `0.1.3.3.6` section 6.4 and INV-13.

**INV-RL6** A replica never stores, votes for or acknowledges an owner-state entry whose `author_sig` or capability chain does not verify, or which fails a commit check of the table above. An entry that fails is rejected, and the orderer that proposed it has produced evidence against itself.
**INV-RL7** No host, orderer, relay or gateway holds a key that can produce a valid `author_sig` for an owner. A deployment in which a hosted account's signing key is stored on the host is non-conforming (objection G-O2).
**INV-RL8** The state of a range is a function of entries that each verify independently. A compromised orderer or a compromised majority can withhold, delay, reorder within the limits of 3.3, or fork the log. It cannot forge an object version, a link, a grant or a consent. Withholding and forking are what anchoring (3.5) and equivocation proofs (INV-RL2) are for.

### 3.2 Checkpoints

The range does not sign every entry. It signs **checkpoints**. One structure serves two purposes: it covers the log up to an index, and it states how fresh that position is.

```
Checkpoint = {
  range_id, epoch, index,
  entry_hash,          // hash(entry[index]); covers all earlier entries by the hash chain
  term,                // cluster mode: the Raft term of the leader that formed it. Personal mode: the lease number
  state_root,          // root of the range's owner state after applying entry[index] (see below). The journal is not under it
  journal_digest,      // the journal digest of 0.1.3.3.3 section 2.5.2 (6.3.4)
  placement_hash,      // hash of the signed descriptor for `epoch`
  serving_head,        // hash of the newest serving index for the range, if any (0.1.3.3.10 section 9.2)
  detached_head,       // hash of the newest detached index, if any (2.4)
  hlc,
  issued_at, valid_until,
  final,               // true only for the last checkpoint of an epoch: the barrier, split or merge at `index`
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

The journal has no order relative to the log, so it is not under `state_root`; `journal_digest` commits to it. Node-local records (`0.1.3.3.3` lists them) are under neither.

*Rationale, history and discussion: companion, section 3.2.*

#### 3.2.1 What a signature on a checkpoint states

A signature on a checkpoint is the statement: **"As of `issued_at`, `index` is the highest committed position of this range that I know of, I hold the entry there, and I have signed nothing for this range that this contradicts."**

**Cluster mode, how one is formed.**

1. Only the leader forms a checkpoint, and only after it has committed at least one entry of its own term. `index` is the leader's commit index.
2. The leader chooses `issued_at` and then runs a leadership confirmation round in its current term: a majority of voters answer in that term. This is Raft's read-index round. The voters' answers carry their signatures on the checkpoint, so confirmation and signing are one round.
3. A voter signs only if all of these hold:

   | # | Condition |
   |---|---|
   | V1 | It is a `voter` in the descriptor for `epoch`, and it has not signed the final checkpoint of that epoch, unless this is that final checkpoint |
   | V2 | The request comes from the leader of the voter's current term, and `term` is that term |
   | V3 | It holds the entry at `index` and its hash is `entry_hash` |
   | V4 | `index` is not below the commit index the voter itself knows |
   | V5 | It has not signed a checkpoint for this range with an earlier or equal `issued_at` and a higher `(epoch, index)` (INV-RL10) |
   | V6 | `issued_at` is within the clock tolerance of its own clock |
   | V7 | It has applied the log through `index`, and the state root it computed there equals `state_root` |
   | V8 | It has verified the serving index that `serving_head` names (`0.1.3.3.10` section 9.2) and the detached index that `detached_head` names (2.4): each is signed by the placement signer and its counter is not lower than the last this voter verified |

**Personal mode.** The lease holder signs, under a lease it holds a certificate for (5.2). `index` is the last entry it has on stable media. Conditions V5 to V8 apply to it.

| Mode | Who signs | When one is issued |
|---|---|---|
| Cluster | A majority of the `voter`s named in the descriptor for `epoch`, by the procedure above | At least every 256 entries or 1 second of activity (proposed); for each batch of writes whose clients are waiting to confirm them (INV-F4); always at `Barrier`, `Unfence`, `Split`, `Merge`, `Config`; and on demand when a read arrives and no unexpired checkpoint exists |
| Personal | The lease holder's device key | Same triggers, when the device is running |

- **Validity.** `valid_until - issued_at` is the freshness period. It is a value of the range's policy: by default 30 seconds in cluster mode and 5 minutes in personal mode (proposed), never under 5 seconds (the energy floor of `0.1.3.3.8` section 5.1) and never over the anchor bound of 5 minutes (a ceiling, proposed). A new checkpoint may repeat the same `index` with a later `issued_at` **only when no entry above it has committed**; that is how a range with no writes proves it is still current.
- **Idle ranges stay idle.** A range nobody reads or writes issues no checkpoints and sends no messages. The first read after a quiet period costs one confirmation round among the voters, and its result is reused for the whole validity period.
- Because entries are hash-linked, one checkpoint covers every entry up to its index.
- Object versions carry the author's own signature in their manifest independently of the log. A reader verifying that one object is authentic does not need the log. A reader deciding whether it is **current** needs a checkpoint (3.5).
- **The final checkpoint.** A replica signs exactly one checkpoint with `final = true` for an epoch, at the index of the `Barrier`, `Split` or `Merge` entry, and signs nothing for that epoch afterwards. Signing it is what seals the commit log of that epoch at that replica.

**What the attestation is worth, and under which assumption.**

| Assumption about the range's voters (or the lease holder) | What a **Current** answer guarantees |
|---|---|
| They follow the protocol and may crash, restart, be slow or be partitioned. This is the cluster-mode trust scope of section 4 | The state is at most one freshness period plus the clock tolerance behind the committed head. A leader confirmed in its term after `issued_at` holds every committed entry (INV-R1), and it signs only at its commit index |
| A majority of voters, or the lease holder, signs dishonestly | They can sign a fresh checkpoint over an old index. The answer is then not behind the committed head by a bounded time. What still holds: it is not below the index in the range's witnessed leaf (rule F5), which can be as old as the range's last epoch change or head refresh (3.5.1); it is not below any position token the caller holds (INV-RC1); and if any party holds a checkpoint by the same key with an earlier `issued_at` and a higher position, the two are transferable proof of the fault (INV-RL10) |

The entry for DR-0039 item 4 (section 15) cites both rows.

**INV-RL1** `entry[i].prev_hash = hash(entry[i-1])` for every `i` above `log_start`.
**INV-RL2** For one range and index there is at most one entry that any checkpoint covers. Two checkpoints covering different entries at the same index are transferable proof of equivocation by every key that signed both.
**INV-RL3** An entry is **committed** when the mode's rule says so (sections 4 and 5). State is produced only from committed entries, in index order, and application is deterministic.
**INV-RL4** An entry at epoch *N* is valid only if its `index` is at or after epoch *N*'s `log_start` and before any `Barrier`, `Split` or `Merge` entry of epoch *N* that has not been lifted by `Unfence`. Every replica checks this from the log itself; it does not depend on a replica learning of the barrier at any particular time.
**INV-RL9** A replica signs a checkpoint only under conditions V1 to V8 (in personal mode: only as the holder of a certified lease, with V5 to V8). The final checkpoint of an epoch is the last checkpoint it signs for that epoch.
**INV-RL10** No key signs two checkpoints for one range such that the one with the later `issued_at` has the lower `(epoch, index)`. Two such checkpoints are transferable proof of regression by every key that signed both.

*Rationale, history and discussion: companion, section 3.2.1.*

#### 3.2.2 Checkpoint rounds under load

Many ranges read inside one freshness period each need a signing round. These rules bound the cost. They are protocol; the values (a batching window of 5 milliseconds, 1,024 statements per message, 4,096 waiting ranges, all proposed) are budgets in `0.1.3.3.8` section 3.7.2, which states the same rules as CS1 to CS6.

| # | Rule |
|---|---|
| R1 | **Single flight.** At most one round is in flight per range. A read that arrives meanwhile waits for it, up to its own deadline, and shares the result |
| R2 | **Expiry triggers nothing.** A checkpoint is formed because a read or a write confirmation needs one, or a trigger of the table in 3.2.1 fires. It is never formed because the last one expired |
| R3 | **Several ranges in one message.** A leader with rounds due for several ranges that share a voter node may send that node one message carrying all of them |
| R4 | **One signature for a batch.** A voter may sign once over the root of a hash tree whose leaves are the checkpoint statements of one message, in the domain `hn/checkpoint-batch/v1`. Each checkpoint then carries that signature and its path. The voter checks V1 to V8 for every statement separately and leaves out any that fails. Wherever this document speaks of a signature on a checkpoint (F1, INV-RL2, INV-RL9, INV-RL10), a batch signature with a valid path is one |
| R5 | **Bounded queue, honest overload.** A node holds a bounded number of ranges waiting for a round. A read that cannot be given a round is answered with the newest checkpoint held and its true age (**Stale by a known age**), or with `Busy` and a `retry_after`. It is never answered with an unsigned, extended or re-dated checkpoint |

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

The verifier recomputes the entry hash, walks `chain` to `checkpoint.entry_hash`, and checks the checkpoint by rule F1 against the descriptor of that epoch. An attestation is made from the first checkpoint at or after the entry, so `chain` is at most one checkpoint interval long (256 entries, proposed). It is the same evidence a client verifies under INV-F4. It is encoded in the canonical deterministic encoding with the fields in the order shown; the byte widths are fixed together with the entry and checkpoint encodings (section 17.1, OI-1).

**Attached-state attestation.** When a capsule is exported with attached state (inbound stubs, decisions), the keys that sign checkpoints for the range and epoch sign, to the same threshold, the attestation of `0.1.3.3.1` section 8.1.1 in the domain `hn/attached-attest/v1`. A signer signs only if it holds the range's state and journal at the stated checkpoint index and its own computation of the attached sets agrees. In personal mode the lease holder signs. It is a second signature and not a proof, because `journal_digest` proves equality of sets and not membership (6.3.4).

### 3.3 Idempotency

A retried request must not apply twice, and a delayed duplicate must not undo a later change.

**State, per range.** It is part of range state and moves with the range (INV-M4).

| Item | Content |
|---|---|
| Dedup table | `idem` to `(result, issued_at, ops_hash)` for requests applied in this range. `ops_hash` is the `hash(ops)` the author signed |
| Marks | For each `author_key`, the highest `client_seq` applied. For each enrolled device key of a personal range, also a **fold mark**: the highest device-log index folded and the hash of that entry |
| Inherited tables | One per predecessor range after a split or merge (2.3.2), labelled with the predecessor's `range_id`, read-only |

**Time base.** Every rule below uses **log time** *T*: the physical part of the `hlc` of the entry being decided. Log time never decreases along the log. A replica refuses to store, vote for or issue a receipt for an entry whose log time is ahead of its own clock by more than the clock tolerance, so an orderer cannot run log time into the future. Because the rules use log time and not each replica's clock, every replica reaches the same decision for the same entry.

| # | Rule | Result on failure |
|---|---|---|
| D1 | **Window.** `T - W <= issued_at <= T + tolerance`, where *W* is the dedup window (proposed 10 minutes) and the tolerance is the clock tolerance (proposed 5 seconds) | `Expired` if too old; `NotYetValid` if too far in the future |
| D2 | **Duplicate.** If `idem` is in the dedup table and the request's `hash(ops)` equals the stored `ops_hash`, the original result is returned and nothing is appended. If the hash differs, the key was reused for a different request; it is refused and nothing changes | `IdempotencyMismatch` on a different hash |
| D3 | **Stale.** If `client_seq` is at or below the mark for `author_key` and `idem` is not in the table, the request is refused | `Stale` |
| D4 | Otherwise the request is applied, the result is recorded under `idem`, and the mark is raised | - |
| D5 | **Trimming the table.** An entry may be removed only when `T > issued_at + W + tolerance`. From then on D1 refuses the same signed request for ever, because log time does not go back | - |
| D6 | **Marks last as long as the key.** The mark of a key is kept while the key is valid in its key history. It is removed only when the key is revoked or expired there and `W + tolerance` of log time has passed since. It is never removed for inactivity | - |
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

### 3.4 Truncation and snapshots

A range snapshot is the range's state at a log index: the set of capsule segments, stub records, tombstones and decision records, named by a root hash. Once a snapshot at index *i* is durable on every core replica, log entries before *i* may move to the cold tier. Version headers in `hist` (see `0.1.3.3.3`) preserve per-object history independently, so truncating the range log loses no object history.

- **Holds.** Truncation, compaction and the move to the cold tier never remove a hold or a control record, and never remove data a hold covers (`0.1.3.3.12` OL-47).
- **What the log keeps about an erased object.** A log entry cannot be edited, because its hash is in the chain. When an erasure reaches the step that destroys an object's records (`0.1.3.3.3` section 7.4), the range takes a snapshot past the object's entries and truncates, within the period the residual schedule of `0.1.3.3.12` section 10.1 sets. Each truncated or cold entry that carried an operation on the erased object is replaced by a **redaction stub** `(index, entry hash, erased)`. Its author, author key, times, operations and signature are destroyed. What remains is an index and a hash over content that included a signature, which cannot confirm a guess without the whole entry. The chain still verifies, because the next entry's `prev_hash` is that hash. An entry that also carried operations on other objects is redacted whole; their history is in their own version headers. Whether an index and a hash are an acceptable residual is the legal question `0.1.3.3.3` declares as its item O-6.

### 3.5 Freshness protocol

This section defines what a reader can be told and how.

*Rationale, history and discussion: companion, section 3.5.*

#### 3.5.1 Anchors

Anchoring is owned by `0.1.3.3.5` sections 4.7, 4.7.1 and 4.7.2. This section now states only what the replication protocols rely on, and refers to the owner for the rest.

**The value a range commits.**

```
AnchorCommit = H( "hn/anchor/v1" , range_id, epoch, index, entry_hash, placement_hash, blind )
```

`blind` is the blinding value of the zone's anchor binding (`0.1.3.3.5` section 4.7.1; `0.1.3.3.6` calls it the salt). There is one per zone binding, not one per range. Without it the commitment reveals nothing; with it a reader recomputes the commitment from the checkpoint and descriptor it was given.

| Anchor | What it is | Who writes it | What this document uses it for |
|---|---|---|---|
| **Placement anchor** (`0.1.3.3.5` section 4.7.1) | One witnessed map entry per zone, holding the root of a map with one leaf per range of the zone. A leaf's value is `AnchorCommit` for the checkpoint the leaf was last set from. A range that was split or merged away has a terminal value that commits to its bundle | The zone's anchor writer: the authority's node or its placement delegate, with a standby key and a reset key. It changes a leaf to a new epoch only on a descriptor that satisfies INV-G12, presented with its succession certificate (rule W1 there) | Rules F4 and F5 (3.5.3) |
| **History anchor** (`0.1.3.3.5` section 4.7.2) | Range heads, each the `AnchorCommit` of the newest checkpoint, batched by hosts and aggregators into leaves of the witnessed head log | Every core replica, once per history-anchor interval, for a range with commits not yet anchored. No signer takes part | The *anchored* status of a write, the unanchored rule below, and fork evidence |

- **Anchored and unanchored.** A range is **anchored through index *i*** when one of its core replicas holds a history proof for a head at or above *i*. It has been **unanchored for *d*** when its oldest committed entry above the anchored index was committed *d* ago. This is rule H6 of `0.1.3.3.5` section 4.7.2, and this document uses no other definition. Hosts submit history anchors, so a range does not become unanchored because its placement signer, its authority or its owner's device is offline (INV-CP22 there). It becomes unanchored only when its hosts cannot reach an aggregator or the head log.
- **A new epoch, or a new range, cannot be reported as Current to any client for which rule F4 is required until its leaf commits to it under a witnessed checkpoint.** No leaf for an earlier epoch authorizes a later one (3.5.3). The writer updates a leaf at every epoch change, within one log cadence when its map shard has room (rules A3 and A5 there). A split or merge is one update (2.3.1 step 7).
- **The floor of rule F5** is the index in the leaf. It is set at each epoch change and raised by a head refresh, which a writer makes only while the shard has room and which is never required for safety (rule W2 there). The floor can therefore be as old as the range's last epoch change.
- **Stapling.** Every replica staples, when the client asks, the first-contact proof of `0.1.3.3.5` section 4.7.1: the binding, the entry with its map path, the zone tree path and the anchored tuple (checks C1 to C5 there). Checking an anchor costs bytes and no extra round trip.
- An idle range and an idle zone cost nothing. The last leaf stays provable against every later witnessed checkpoint.

**Shared parameters.** All are proposals to be measured. The table gives the names this document uses and where each value is owned.

| Parameter | Proposed value | Owner |
|---|---|---|
| Checkpoint validity (the freshness period) | Per range: default 30 seconds in cluster mode and 5 minutes in personal mode; floor 5 seconds; ceiling 5 minutes | This document (3.2); the floor is `0.1.3.3.8` section 5.1 |
| Clock tolerance | 5 seconds | This document |
| Anchor bound (`FRESHNESS_BOUND`; called the freshness bound in `0.1.3.3.5`, `0.1.3.3.7` and `0.1.3.3.10`) | 5 minutes | `0.1.3.3.5` section 1.1 |
| History-anchor interval (`HISTORY_ANCHOR_INTERVAL`) | 60 seconds, for a range with unanchored commits | `0.1.3.3.5` section 1.1 |
| Placement-anchor update | At every epoch change, within one log cadence (10 seconds) when the shard has room | `0.1.3.3.5` sections 1.1 and 4.7.1 |
| Unanchored limits (`UNANCHORED_WIDEN_LIMIT`, `UNANCHORED_WRITE_LIMIT`) | 1 hour and 24 hours | Shared with `0.1.3.3.5` section 7.9 and `0.1.3.3.6` DR-0035 item 5 |
| Stale use of an unexpired placement record or of data reported as stale (`MAX_STALE`) | At most 24 hours | `0.1.3.3.5` section 6.1 |
| Anchor grace, for a client in continuous contact with a range when no witnessed checkpoint inside the anchor bound can be obtained | 1 hour (3.5.3) | This document |
| Reader lag bound (`max_lag_ms`) and maximum tree depth | 15,000 milliseconds and depth 6 (section 7) | `0.1.3.3.10` section 4.1; the tree budgets are `0.1.3.3.8` section 3.6 |

**The unanchored rule.** *A revocation, a consent withdrawal and a refusal are never refused or delayed because a range is unanchored: they narrow access and are always accepted, with no time limit. After 1 hour without an anchor a range refuses only writes that widen access or authority: grants (including a new consent), delegations, ownership changes and placement changes other than a repair replacement (defined below). Every other write continues as committed, unanchored for at most 24 hours, after which only local writes are accepted.* Which key events and records count as narrowing, and which as adding or widening, is settled by the two lists of `0.1.3.3.6` DR-0035 item 5 ("always accepted while unanchored" and "refused while unanchored"). This document adopts those lists and does not restate them.

**Repair replacement while unanchored.** A range must be able to replace a dead host while the witnessed log is unreachable (objection B-R13, open question 20). A placement change is a **repair replacement**, and is permitted however long the range has been unanchored, when all of these hold:

| # | Condition |
|---|---|
| U1 | The authority and the policy are unchanged. The placement signer is unchanged, **or** it is replaced by the steward named as `successor_key` in a standby delegation that was committed in the range log at or below the latest anchored index, under case (c) of `0.1.3.3.5` section 4.6 rule 3. No other change of signer is permitted while unanchored, and at most one such takeover in one unanchored period |
| U2 | Every replica added is of a host class the policy already permits, and takes the role of a replica that is removed |
| U3 | Each removed replica is shown failed: a majority of the remaining core replicas have signed that it missed its audits or its liveness probes (4.3) for the policy's failure period |
| U4 | Counting from the latest anchored epoch, fewer than half of that epoch's voters have been replaced. The voters of the anchored epoch therefore still form a majority of every unanchored epoch |

The change is a succession like any other (2.1.1; `0.1.3.3.5` section 7.10): the surviving voters commit the closing entry with the failure statements of U3 attached, and the replacement activates on the succession certificate. It does **not** make the new epoch **Current** for a client that needs rule F4: that client is told **Unverifiable** until the leaf is witnessed. When the log returns the writer takes the leaf to the newest epoch in one update, however many repairs were made. The repair keeps the data replicated; it does not keep verified service going through a witnessed-log outage. Whether service should continue across such an epoch, on the signatures of the anchored epoch's voters, is section 17.1 item OI-3.

*Rationale, history and discussion: companion, section 3.5.1.*

#### 3.5.2 What a read response carries

Every read of mutable state returns, with the data: the newest unexpired checkpoint the replica holds; the proof that the returned object version is the current one at that checkpoint's index (the path from the object's record to the range state root, or the log suffix); and, on request, the descriptor for the checkpoint's epoch and the stapled anchor proof.

**The proof form.** A proof for one record is the record's key, its value, and the sibling hashes on the path from its leaf to `state_root` in the checkpoint. It discloses that key and value and nothing else: no other key and no other value. `0.1.3.3.7` section 9.3 relies on this to prove the reserved record `public_root` to an anonymous reader without showing the keys of objects that are not public. It is a requirement on the state tree that `0.1.3.3.3` defines: interior nodes must be provable by hashes alone, or the reserved records must sit in a subtree of their own under the root. That document does not yet say which (section 16.1).

#### 3.5.3 Client rule

The client keeps, per range: the highest `(epoch, index)` it has verified; the time it last passed rule F4 for the range; and the newest witnessed log checkpoint it has verified. "The leaf" below is the range's leaf in its zone's placement anchor (3.5.1), shown by the first-contact proof of `0.1.3.3.5` section 4.7.1.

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

**When no recent witnessed checkpoint can be obtained.** A client that has passed F4 for this range and epoch before, and cannot obtain a witnessed log checkpoint inside the anchor bound, may continue on F1 to F3 for the anchor grace (proposed 1 hour) measured from its last F4 pass. After that the outcome is **Unverifiable**. The grace never applies to first contact or to a new epoch or range.

*Rationale, history and discussion: companion, section 3.5.3.*

#### 3.5.4 The contract: three outcomes

| Outcome | Condition | What the reader may rely on |
|---|---|---|
| **Current** | F1, F2, F3 hold, and F4 and F5 where required | Under the first assumption of 3.2.1: the data reflects every write committed to the range up to at most one freshness period plus the clock tolerance before now, under the placement that was the latest witnessed one at most one anchor bound before now. Under the second assumption: the data is not below the latest anchored index and not below any position token the caller holds |
| **Stale by a known age** | F1 and F2 hold, F4 and F5 hold where required, F3 fails because the checkpoint has expired | The data was current at `issued_at` in the same sense. The age `now - issued_at` is reported. Returned only to a caller that asked to accept stale data; never used to grant anything |
| **Unverifiable** | Anything else: no checkpoint, F1 or F2 fails, F4 or F5 is required and cannot be shown, or F3 fails and the caller did not ask for stale data | Nothing about currency. The object may still be authentic. It is never presented as current, and nothing may be granted on it |

A caller that did not ask for stale data and reaches a replica whose checkpoint has expired is told **Unverifiable** with the reason `expired`, and the client library tries another replica before it reports that to the application.

Stated bound: in cluster mode, with voters that follow the protocol, a **Current** answer is at most `freshness period + clock tolerance` behind the range's committed state (35 seconds as proposed), and its placement is the latest witnessed one as of at most `anchor bound` ago (5 minutes as proposed; up to the anchor grace, 1 hour, for a client that is cut off from the witnessed log and was already in contact). Against a dishonest majority the bound is the anchored floor of rule F5, the index in the range's leaf, which is as old as the range's last epoch change or head refresh (3.5.1). All of these are parameters of the range's policy and are returned with the answer. A position token (6.2) tightens the first bound to zero for the caller's own writes under either assumption.

What this does not do: it does not make a reader who is entirely cut off from the witnessed log able to tell current from stale. That reader gets **Unverifiable** or **Stale**, by design.

*Rationale, history and discussion: companion, section 3.5.4.*

#### 3.5.5 Former hosts

A host that was replaced at epoch *N+1* cannot produce a **Current** answer: honest replicas stop signing for epoch *N* when they seal it (INV-RL9), so its newest checkpoint expires within one freshness period; and if a whole former quorum colludes to keep signing for epoch *N*, F4 fails because the anchor shows *N+1*. A first-contact client that reaches only the former host is told **Unverifiable**.

#### 3.5.6 Personal mode

The lease holder signs checkpoints. When the owner's device is off, backups hold a checkpoint that ages. Readers of a personal range served by backups therefore receive **Stale by a known age** once the freshness period passes, with the age stated.

*Rationale, history and discussion: companion, section 3.5.6.*

#### 3.5.7 CDN and caches

The static read path is owned by `0.1.3.3.7` section 9.3. Freshness is carried once per range:

- immutable version files and tree nodes, named by content hash and cacheable for ever;
- the range's **public head tree**, whose root `public_root` is a reserved record under `state_root` (3.2);
- one **range freshness file** per range, `{ checkpoint, public_root, root_proof }`, where `checkpoint` is the ordinary range checkpoint of 3.2 and `root_proof` is a proof in the form of 3.5.2.

A client evaluates the checkpoint in the freshness file by the same rules F1 to F5. The file is cacheable only until `checkpoint.valid_until`, and a CDN that keeps serving an expired one yields **Stale by a known age**, never **Current** (DR-0025). Nothing is signed for the static path that the range would not sign for an ordinary read.

**INV-F1** No conforming client reports data as current unless the outcome of 3.5.3 is **Current**.
**INV-F2** A conforming replica never returns a checkpoint for an epoch it has sealed, except inside a `Moved` notice.
**INV-F3** A decision to **grant** something (an authorization decision, a consent check) is made only on one of three inputs: (a) **Current** state; (b) state at or after a position token the caller holds; or (c) while the range is `Restricted`, the restricted permission set of section 5.6, which is the grants in state at the last common position minus every revocation, refusal and withdrawal on either branch that the deciding replica holds. Input (c) is valid although the read outcome is not **Current**, because it can only narrow. Independently of (a) to (c), **negative information is always applied**: a revocation, refusal or withdrawal that a replica or client holds is applied to every decision it makes, whatever the freshness outcome of the state it arrived with.
**INV-F4** A conforming client reports a write as successful only after it has verified a checkpoint whose `index` is at or beyond the write's index, together with the hash path from the write's entry to that checkpoint's `entry_hash`, under F1 to F3 and, where 3.5.3 requires them, F4 and F5. Until then the write is `unconfirmed` and the client retries it with the same idempotency key. An acknowledgement that does not carry such a checkpoint is not success, whoever sent it. In personal mode the same rule yields the levels of 5.1.

*Rationale, history and discussion: companion, section 3.5.7.*

#### 3.5.8 States of a checkpoint and of an anchor, with failures

| Object | State | Entered when | If this step fails or its message is lost |
|---|---|---|---|
| Checkpoint | `Formed` | The leader (or lease holder) fixes `index` and `issued_at` | Nothing exists; a later request forms a new one |
| Checkpoint | `Confirmed and signed` | A majority of voters answer in the leader's term under V1 to V8 | No majority: no checkpoint. Reads from this range are **Stale** or **Unverifiable** and writes stay `unconfirmed`. A leader that lost its term gets no signatures (V2) |
| Checkpoint | `Served` | A replica returns it with a response | A lost response is retried; the same checkpoint may be served again while unexpired |
| Checkpoint | `Expired` | `now > valid_until + tolerance` | The replica requests or forms a new one. A replica that cannot (a former host, a reader that is behind) yields **Stale** or **Unverifiable** |
| Checkpoint | `Final` | The `final` checkpoint of an epoch is signed | No later checkpoint of that epoch is signed by a conforming replica (INV-RL9) |
| Placement anchor | `Due` | A descriptor for a new epoch satisfies INV-G12, or the writer chooses to refresh a head | - |
| Placement anchor | `Submitted` | The zone's anchor writer folds the leaf change into its next update of the zone's entry | Writer silent: the standby key or the reset key writes (`0.1.3.3.5` section 4.7.1). The range's data and its history anchors are unaffected; only the new epoch waits to be **Current** |
| Placement anchor | `Included` | The map shard applies the update | Over the shard's cap: it waits for a later checkpoint, and a newer update for the same entry replaces it. A wrong leaf is caught by the replicas' own check (rule W4 there) and is the writer's provable fault |
| Placement anchor | `Witnessed` | The shard's map root is in a witness co-signed checkpoint of the transparency log | No witness quorum: no new witnessed root. Clients that already passed F4 continue for the anchor grace; first-contact clients and clients facing a new epoch get **Unverifiable** |
| Placement anchor | `Provable to a client` | A replica staples the first-contact proof against a witnessed checkpoint inside the anchor bound | A replica with no recent proof: the client asks another replica or the map directly |
| History anchor | `Submitted` | A core replica sends the root of its batch of heads to two aggregators | An aggregator drops it: the other carries it. Both unreachable, or the head log unreachable: the range is unanchored and the unanchored rule applies from 1 hour |
| History anchor | `Proven` | The replica holds the history proof and shares it with the range's other replicas | The range is anchored through that index (3.5.1) |

## 4. Cluster mode

Used for organizations and hosted accounts. The replicas named `voter` in the descriptor run Raft over the commit log.

- **Trust scope.** Cluster mode tolerates crashed, slow and partitioned machines **inside one operator's trust domain**. It is not a defence against that operator. A dishonest majority cannot forge owner state (INV-RL8), and its withholding or forking is exposed by anchoring (3.5); it is not prevented by consensus. Ranges whose replicas are run by parties that do not trust each other get their protection from signatures, anchors and audit, not from Raft.
- **Commit rule.** An entry is committed when a majority of voters have verified it (INV-RL6) and have it on stable media.
- **Library.** A Raft core with our own storage and transport, so the simulator drives both. The choice between raft-rs and openraft is a T1 decision under DR-0011.
- **Many ranges per node.** A server hosts many ranges. Heartbeats between two nodes are coalesced into one message regardless of how many ranges they share.
- **Quiescence.** A range with no requests stops heartbeating entirely. Its leader lease lapses and the range costs nothing until the next request wakes it. At 10^10 or more ranges, almost all idle at any moment, this is a requirement and not an optimization. The protocol is section 4.3.
- **Reads.** A leader holding a valid lease serves linearizable reads locally. Followers serve reads at a client-supplied minimum index (section 6.2).

*Rationale, history and discussion: companion, section 4.*

### 4.1 Membership change

Membership is part of the descriptor, so every membership change is an epoch change.

1. New nodes join as `learner`: they receive a snapshot and tail the log, and do not vote.
2. When caught up, the leader appends a `Config` entry moving to the new voter set through a joint configuration (both old and new majorities must agree during the transition). The `Config` entry is the closing entry of epoch *N* and names the successor by core hash (2.1.1).
3. The `placement_signer` signs the descriptor for epoch *N+1* naming the new set. A replica acts in epoch *N+1* only when it holds that descriptor and the succession certificate (INV-M6).
4. Removed nodes follow section 8 from the barrier step onward. A membership change that replaces a majority of the voters at once is a move and uses the whole of section 8.

**INV-R1** At most one leader can commit entries in a given term, and a committed entry is present in the log of every future leader (standard Raft safety, to be checked by model and simulation).
**INV-R2** A node that is not in the descriptor for the current epoch never counts toward a majority.

An epoch change made by a membership change is anchored like any other (3.5.1). Until the leaf for epoch *N+1* is provable, clients for which F4 is required get **Unverifiable**; that includes every client that was redirected to the new epoch.

#### 4.1.1 Epoch changes that keep the hosts, and activation entries

**Change of signer.** Starting or ending a placement delegation, a standby takeover, and the installation of a new authority's signer after an ownership transfer each change the epoch and no host. The closing entry is `EpochClose { successor, evidence }`. The orderer appends it and the voters commit it only with the evidence `0.1.3.3.5` section 4.6 rule 3 requires for the case: the authority's signed delegation or revoke; for a standby takeover, the delegation in force and the voters' own observation of the delegate's silence; for a transfer, the `TransferCommit` (`0.1.3.3.12` OL-40). The descriptor of the new epoch is signed as INV-G5 says. The same replicas continue. No data is copied, the journal is not sealed, and its state stays in place; `log_start` is the index after the `EpochClose`. A replica issues a receipt or signs a checkpoint for epoch *N+1* only when it holds the descriptor and the succession certificate. A journal operation addressed to epoch *N* after that is answered `WrongEpoch` and is sent again.

**Activation.** A new behavior or format is enabled for a range by an `Activate { feature, format }` entry (`0.1.3.3.13` OP-20). It is valid only against the descriptor of its epoch: every `voter` and `follower` named there must have attested the capability in its signed node certificate. Activations are range state under `state_root`; they move with the range and are inherited by the successors of a split or merge. A node refuses to serve a range whose activations its binary cannot read, and reports it. The rules for a member that does not attest, and for rollback, are in that document.

### 4.2 Life of an entry in cluster mode, with failures

| State | Entered when | Crash or message loss here |
|---|---|---|
| `Submitted` | The client sends the signed request with its `idem` | Request or response lost: the client retries with the same key. Rule D2 returns the original result, or the request is processed once |
| `Proposed` | The leader has checked INV-RL6 and rules D1 to D4 and appended the entry to its own log | Leader crashes: the entry survives the election or it does not. The client has no acknowledgement and retries; D2 answers if it survived |
| `Stored` | A voter has verified the entry (INV-RL6, INV-RL11) and has it on stable media | Voter crashes: it recovers from its log. A torn write is detected by the hash chain and fetched again |
| `Committed` | A majority of voters have it stored and the leader has advanced its commit index | Leader crashes before answering: the entry is in the log of every later leader (INV-R1). The retry returns the original result |
| `Applied` | The replica has applied it, in index order | Replica crashes: it re-applies from the log. Application is deterministic |
| `Confirmed to the client` | The client holds a checkpoint that covers the entry and passes INV-F4 | No signing majority: the write stays `unconfirmed` at the client although it may be committed. The client retries and D2 answers |
| `Anchored` | A core replica holds a history proof for a head at or above its index (3.5.1) | Anchoring delayed: the unanchored rule (3.5.1). The entry stays committed |
| `Rejected` | INV-RL6, INV-RL4, INV-RL11 or a rule of 3.3 fails | Nothing is stored. The refusal names the rule. An entry that fails INV-RL6 is evidence against the orderer that proposed it |

### 4.3 Quiescence and waking

`0.1.3.3.8` (INV-E4, section 5.1) allows a range with no requests to send no per-range message at all, and relies on a failed leader being replaced when the next request arrives and not by a heartbeat timeout. This is the protocol. It changes no safety rule of Raft: terms, votes and logs are on stable media and are handled exactly as in section 4. It concerns liveness only, and model M1 must include it (section 17.1, OI-17).

**States of a range at a voter.**

| State | Per-range messages it sends | Leaves when |
|---|---|---|
| `Active` | Raft heartbeats, coalesced per node pair | The leader has seen no request and no uncommitted entry for the quiesce period (proposed 10 seconds) |
| `Quiescent` | None. Its election timer for the range is stopped | A request, a wake message or a vote request arrives |

| # | Rule |
|---|---|
| Q1 | **Entering.** The leader sends `Quiesce { term, commit_index }`. A voter that has applied through `commit_index` in that term stops its election timer for the range and answers. The leader stops heartbeating only when **every** voter has answered; a range with a voter that is behind or silent stays `Active`. The leader's read lease lapses, so the first read after waking needs a round |
| Q2 | **Waking, leader present.** Any request that needs the orderer (a write, a read that needs a checkpoint, a closing entry) wakes the range. A replica that is not the leader forwards the request to the leader it last knew. The leader answers with a heartbeat in its term, and the confirmation round for the checkpoint (3.2.1) doubles as the wake. Stub-journal operations do not need the orderer and do not wake the range |
| Q3 | **Waking, leader gone: the request-driven election.** If the forwarded request gets no answer within one election timeout, the replica that holds the request runs a pre-vote and then an ordinary Raft election. Pre-vote keeps a replica that is merely partitioned from raising the term of a healthy range. The new leader commits an entry of its own term before it serves (3.2.1 step 1) |
| Q4 | **Back-off.** A replica that does not win retries with a randomized delay that doubles from one election timeout to at most 32, and only while a request is waiting. With no request waiting it does nothing. An idle range whose leader has died therefore causes no traffic until someone asks for it |
| Q5 | **A range that is read and not written** forms a checkpoint only on demand (3.2.1) and has no heartbeat between rounds. A leader crash is discovered by the next round: the request times out and Q3 applies. The cost is one election in the latency of the first read after the crash |
| Q6 | **Node-level liveness.** Host failure is not detected per range. Two server-profile nodes that are core replicas of at least one shared range exchange one coalesced liveness message per probe period (proposed 60 seconds, at most 128 bytes, `0.1.3.3.8` budget B-BG-08) when they exchanged nothing else in that period. A node that misses probes for the range policy's failure period is reported failed for every range it shares with the prober. That report is the evidence of condition U3 (3.5.1) and starts a repair. It is not a Raft message and causes no election. Phones send none; a home node's absence is judged by its audits |

| Failure | Outcome |
|---|---|
| `Quiesce` or its answer is lost | The leader keeps heartbeating. Nothing else changes |
| A voter restarts while the range is `Quiescent` | It reads its term, vote and log from stable media and stays `Quiescent` |
| The leader crashes while `Quiescent` | Nothing happens until a request arrives; then Q3 |
| Two replicas hold requests and both start an election | Ordinary Raft: at most one wins a term (INV-R1); the other backs off by Q4 and forwards |
| The former leader returns after another was elected | It learns the higher term from the first message it receives and steps down |

*Rationale, history and discussion: companion, section 4.3.*

