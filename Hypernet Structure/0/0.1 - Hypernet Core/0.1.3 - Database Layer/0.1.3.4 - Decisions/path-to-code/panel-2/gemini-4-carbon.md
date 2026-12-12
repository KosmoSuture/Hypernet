### 1. AN ATOMIC STEP FOR SEVERAL ENTITIES OF ONE RANGE

#### Architectural Design & Choices
**Form in the log:** Use **member records at consecutive positions**, not one wrapper record. Every rule in Draft 23 (D6a, D34, D42, D43, D44) identifies a version or disposition by its own record and log position. A wrapper record would break D36a ("one record for each position") and force compound cause-pointers `(position, sub_index)` across the entire model. Instead, add a **group mark** `(group_digest, index, count)` to each member record. A single-record request has `count = 1`.
**Validity order:** **Sequential**—each member is valid in the state produced by the earlier members of the group. Simultaneous validity prevents proposing a new object and a link to it (or proposing and activating an anchor-only link) in one atomic step.
**Automatic records:** Added *after* the last member of the group, before the next input item. Thus intermediate states never trigger D29 or D36a dispositions prematurely.
**Cuts:** We define a **valid cut** (refining closed cut): a closed cut that does not split a group (if it contains member `k < count`, it contains member `count`). Because members are consecutive in one log, a cut only splits a group if the cut's position for that range lands strictly between the first and last member. The smallest valid cut of a set of records simply advances any split range position to the `count`-th member of that group. Because later members in the same group only cite causes already held by the range before the group or earlier in the same group, advancing to the end of the group introduces no unheld external causes! Closure is preserved.
**Is a version condition enough?** **Yes.** Optimistic Concurrency Control (OCC) via version conditions (`entity E is at version N` or `absent`) is strictly sufficient, *provided* all signers co-sign the `group_digest`. Here is why:
- *Unique name:* Deterministic address from the name (0.1.3.3.5), condition `absent` (`version = 0`). First writer wins; second fails the condition.
- *Stock count >= 0 & Account transfer:* In this model, payloads are opaque bytes to the range (D9) and the keeper signs the exact new payload digest (D4, D30). To transfer 50 units, the client reads Account A (`v3`, balance 100) and Account B (`v8`, balance 20), computes new payloads (balance 50 and 70), signs both versions bound to the same `group_digest` with conditions `(A at 3, B at 8)`. If a concurrent write changes A to `v4`, the group is rejected. No negative stock can be written unless the keeper of the stock entity signs a negative payload, and no stale read can overwrite a concurrent deduction. A counter CRDT or server-side payload predicate is unnecessary for correctness on one range.

#### Rule Text for Draft 24

**D36a (change item 2 and request processing).**
> 2. a request. A request asks the range to add a **group** of one or more records that one or more parties made. Each member of the group is a version that is not "ended" by a cause, an erase record, a "ready" record, or a handoff record, for an entity of which this range is the home range (or becomes the first home range by that member, D21, D22). A request also gives a finite set of **conditions** (D36b).
>
> Each record in a log has a group mark: the **group digest**, the **member index** (from 1 to `count`), and the **member count** (`count >= 1`). For an automatic record or a keeper input, `count` is 1, `index` is 1, and the group digest is a zero value of fixed length. For a request, the group digest is the digest of the ordered list of the digests of the member records (without causes and height) and the conditions of D36b.
>
> When the range takes a request, it tests the conditions of D36b at its held cut. If all conditions are true, the range tests the members in order from 1 to `count`, each on the temporary state that contains the earlier members of the group in the log. If the conditions and every member are valid, the range commits all `count` members at consecutive positions of its log. If any condition is false or any member is not valid, the range rejects the request and adds no record. The range runs steps 1, 2 and 3 (automatic records) only after all members of the group are in the log.

**D36b (conditions of a request).**
> A condition of a request names an address of which the range is the home range (or the range that D22 gives for an absent object address) and gives either:
> 1. `absent`: no version of the entity is in the log of the range in its present time as home range, and no handoff record made it the home range; or
> 2. `version v`: the named version of the entity (D6a, cases 1 and 2) has the number `v`.
>
> Each condition `version v` is cited as a cause by the first member of the group (that named version). A condition `absent` adds no cause.

**D30 (update table, row 1, and add group rule).**
> For a record in a request with `count > 1` or with one or more conditions of D36b, each required signature on each member also covers the **group digest** (D36a).

**D43 (update causes and height).**
> A member `k > 1` of a group also cites member `k - 1` of the same group as a cause. Thus the height of member `k` is at least 1 larger than the height of member `k - 1`, and member `count` has every member of the group in its past. The first member of a group cites the named version of each `version v` condition of D36b.

**D44 (update cuts and proofs).**
> A closed cut C is **atomic** when, for each range and each record at the position that C gives for that range, the `index` in its group mark is equal to its `count`. Only an atomic closed cut is a valid "as of". Where this document says "closed cut" in D29, D32, D36a, D39, D45, D46, D47, D47a, INV-DM4 and INV-DM5, the meaning is "atomic closed cut".
>
> The held cut of a range is an atomic closed cut, because D36a adds all members of a group before any other step, and in item 1 of D36a, a proof of a record is the proof at the **smallest atomic closed cut** of the record.
> *(Reason that the smallest atomic closed cut exists and is unique: if a closed cut splits a group at position `p` with `index < count`, advancing that range's position to `p + (count - index)` includes only the remaining members of that group. By D36a, each cause of those members is either earlier in the same log or was already held before position `p - index + 1` and cited or held via causes at or before the cut. Wait: to guarantee closure without extra unheld causes from other ranges, member 1 of a group must also cite every external cause that members `2..count` cite, OR a proof always proves `member count`. Rule: **In D36a item 1, a record of a different range is sent only at or via the smallest atomic closed cut of the last member (`index = count`) of its group.** Because `member count` cites `member count - 1` down to `1`, the intersection of atomic closed cuts containing a set of records is closed and atomic!)*

**D45 (visible state).**
> Unchanged in wording once "closed cut" means "atomic closed cut": no atomic closed cut contains a part of a group.

**Invariants:**
- **INV-DM1, DM2, DM3, DM6:** Unchanged in truth; INV-DM6 holds because `k` cites `k-1` (finite DAG).
- **INV-DM4, INV-DM5:** Replace "closed cut" with "atomic closed cut" (so a multi-step invariant inside a group is judged at group boundaries).

**What this breaks:** Nothing in conceptual semantics, because `count = 1` with empty conditions is isomorphic to Draft 23. It changes the record header/envelope (adds `group_digest`, `index`, `count`) and D30 signature input.

#### Example: Transfer of 50 units between two accounts (`AccA`, `AccB`) and a `Transfer` link on Range `R1`
Assume `AccA` (keeper `K_A`, current `v3` at pos 10, payload `"bal:100"`), `AccB` (keeper `K_B`, current `v8` at pos 15, payload `"bal:20"`), and link type `XferType` (`v1` at root, consent `"anchor only"`, hard limit none, roles `from`, `to`).
Request to `R1` has Conditions: `[version(AccA, 3), version(AccB, 8)]`, `count = 3`, `group_digest = H(d1, d2, d3, conds)`. Both `K_A` and `K_B` sign their respective versions covering `group_digest`:
1. **Pos 21 (`index=1, count=3, group_digest=G`):** Version 4 of `AccA`, state `"active"`, keeper `K_A`, payload `"bal:50"`, signed by `K_A` (covers `G`). Causes: `AccA@v3` (pos 10), `AccB@v8` (pos 15, from condition). Height: `max(h(10), h(15)) + 1`.
2. **Pos 22 (`index=2, count=3, group_digest=G`):** Version 9 of `AccB`, state `"active"`, keeper `K_B`, payload `"bal:70"`, signed by `K_B` (covers `G`). Causes: `AccB@v8` (pos 15), Pos 21. Height: `h(21) + 1`.
3. **Pos 23 (`index=3, count=3, group_digest=G`):** Version 1 of link `AccA~9f2a`, type `XferType@v1`, state `"proposed"`, roles `(from: AccA, to: AccB)`, payload `{"amt": 50}`, signed by `K_A` (covers `G`). Causes: `XferType@v1`, `AccA@v4` (pos 21), `AccB@v9` (pos 22). Height: `h(22) + 1`.
*(Optional Member 4 at Pos 24 if immediate active link is desired: Version 2 of `AccA~9f2a`, state `"active"`, signed by `K_A`, cites Pos 23. Then D36a automatic step adds disposition `"accepted"` at Pos 25 and Pos 26.)*

---

### 2. THE SAME FOR TWO RANGES

To add two-phase commit (2PC: prepare, commit, abort, recovery) across two or more ranges later **without changing the byte format of records or breaking D4, D6, D44, D45**, Draft 24 needs three small hooks now:

1. **A state `"prepared"` in D5 and a resolution record kind in the log:**
   If a version is written straight as `"active"`, D6 and D45 make it immediately visible at that log position, and D4 forbids mutating its state later. Therefore:
   - **D5:** Add `"prepared"` to the states of a version (`"prepared"`, `"proposed"`, `"active"`, `"ended"`). In Draft 24, no row of D24 permits `"prepared"` yet (ranges reject it until the multi-range spec is enabled), *except* its byte enum tag is reserved in 0.1.3.3.1.
   - **Reserve two log record tags** (for 0.1.3.3.1): `commit_tx(tx_id)` and `abort_tx(tx_id)`, and an optional `tx_id` field on the group mark of D36a (`none` for single-range groups).
2. **D6 and D45 visibility rule for `"prepared"` (must be stated now so readers/views are forward-compatible):**
   > **D6 (addition):** A version with the state `"prepared"` has an associated `tx_id`. At an atomic closed cut C, a `"prepared"` version is **effective** as its target state (given in its header) if and only if C contains a `commit_tx(tx_id)` record in this log. Otherwise (before commit or after `abort_tx(tx_id)`), the `"prepared"` version is ignored by D6, and the current version of the entity at C is the last effective version before it. *(Note: protocol 0.1.3.3.4 will lock the entity on its home range between `"prepared"` and `commit_tx`/`abort_tx` so no conflicting version can be added in between.)*
3. **Do not forbid holding unapplied cross-range coordinator proofs in D36a:**
   D36a item 1 already lets a range take a record of another range (such as a coordinator's `commit_tx` or a peer's `"prepared"` record) with its proof, triggering automatic resolution records deterministically.

**What this breaks:** Only the 2-bit state enum if someone packed `"proposed" | "active" | "ended"` without a 4th value, and adds an optional `tx_id` (1 byte `0x00` when absent) to the group mark.

---

### 3. WHAT A SIGNATURE COVERS (D30)

**Yes, this is a serious fault.**
In Draft 23, D30 says a version signature covers only *"the identity digest of the entity and the header of the version"*. The header has `(number, state, keeper, access_policy, payload_digest)`. It **omits causes**. What can a malicious or compromised home range do without authorization?
1. **Stale/Wrong Reservation Binding (D24 `activate`):** A signer signs Version 2 (`"active"`) of a link with a hard limit, intending to bind reservation `R_2` (made under a new policy or after a release/re-propose). The home range substitutes an old or different reservation cause, or activates against a participant version the signer did not inspect.
2. **Change-of-Keeper Key/State Confusion (D31, D43):** A change of keeper cites the named version of the new keeper. Omitting that cause lets the range cite an ancient version of the new keeper.
3. **Causal Reordering / Context Stripping:** A signer signs `v5` of an entity only *after* seeing event `X` (e.g., an external link or payment proof). Because causes are unsigned, the range can commit `v5` at an earlier causal point before `X`, violating causal intent, or in a single-range group (Question 1) split it from its companion writes if `group_digest` were not signed.
4. **Disposition Input Replay/Context:** D30 for a disposition covers `record_before` digest, which prevents replay on the same sequence, so disposition is mostly safe, except `"accept again"` does not bind which link version caused it if the link payload changed! Covering the cited link version digest fixes that.

**Why the signer CANNOT sign `height` or automatic causes, and CAN sign explicit version causes:**
A signer outside the range does not always know the exact `height` if the home range has an intermediate handoff record, nor every disposition sequence head. Wait—let's check D43! Every cause of a *signed* version is known to the signer before submission *except* possibly "the last handoff record of the anchor / entity" if a move just happened—actually, the keeper *signed* the handoff record (D42)! Let's verify every row of D43 for signed versions:
- `v1 object`: type version (in identity record). Known.
- `v1 link`: type version, participant `v1`s, participant named versions (which determine D25 signers!), anchor version, anchor handoff. All known to the proposer/keeper; if any changed, the signer *wants* rejection!
- `later version (v > 1)`: version `v - 1` of the same entity. Known! (Even better: signing the **digest of version `v - 1`** chains the entire version history cryptographically, which Draft 23 shockingly omits—in Draft 23, if `v2` and `v4` have the same payload and keeper, `v3` isn't even bound into `v4`'s signature except by version number!)
- `activate`: the `"reserved"` records. Known to signers when activating.

**Exact Rule Change for D30:**
> | Record | The signature covers |
> |---|---|
> | A version | The identity digest of the entity, the header of the version, the digest of the version before it (if `number > 1`), the **required semantic causes** (each cited `"reserved"` record in `activate`, each cited participant version in `v1`, and the cited new keeper version in D31), and the **group digest** (D36a). It does not cover the height or a cited handoff record |
> | A disposition record | Items 1, 2, 3 and 5 of D33, the purpose (D33, item 6), the digest of the record before it in the sequence, and the digest of the cited version of the link (if any). It does not cover the height or a cited handoff record |

*(Why exclude `height` and `handoff`? Because a handoff does not alter entity semantics, and `height` depends on the transitive heights of other logs; D43 already uniquely fixes `height = 1 + max(causes)` so the range has zero freedom once causes are fixed.)*
**What this breaks:** Changes the canonical signing preimage in 0.1.3.3.6 / D30.

---

### 4. TIME

**Yes: a range-committed monotonic timestamp record ("clock item" in D36a) is the exact right smallest change, and it CANNOT wait.**
*Reason it cannot wait:* Without time in the log, a range's state has no clock (D36a explicitly forbids reading wall-clock time in access policies, views, and automatic transitions). Not only can a reservation ("proposed" link holding a hard-limit slot, D39 Caution) lock up a scarce inventory item forever if a client crashes, and a `"ready"` record (D42) or `"prepared"` record (Q2) wait forever, **relational workloads require expiring leases, TTLs, and `created_at` / `valid_until` enforcement**. If added later, D29 ("end by a cause") and D36 ("reserved to released") would have no cause record to cite!

#### Exact Rule for Draft 24
- **D36a (new item 4 of input, and state):**
  > 4. a **time mark** `t` (a whole number, e.g., Unix milliseconds, agreed by the consensus of the range in 0.1.3.3.4). If `t` is strictly larger than the last committed time record of the range, the range commits a **time record** with value `t`, citing the previous time record of the range (if any) as its cause. If `t` is not larger, the range rejects the item. The **range time** at a cut is the value of the last time record of that range at or before the cut, or 0 if there is none.
- **Expirations (optional fields in D4 / D17 / D42):**
  > A `"proposed"` version of a link can give an `expires_at` time in its header.
  > - **D29 case 4 (and D24):** A `"proposed"` or `"active"` link whose header gives `expires_at <= t` ends automatically in D36a step 1 when the home range holds a time record `t >= expires_at`, citing that time record as the cause.
  > - **D36 (`reserved` to `released`):** Add condition: *"or the `"proposed"` version of the link gives `expires_at` and the range holds a time record (of its own log) with `t >= expires_at`"* (citing that time record in D36a).
  > - **D36b (condition):** Allow a request condition `time_before(t_max)` and `time_at_least(t_min)` tested against the range's last time record.
- **What stays deterministic:** Everything! Two replicas of a range receive the exact same ordered input stream (including item 4 time marks from consensus), commit the exact same time records at the exact same positions, and run D36a, D36, and D46 purely as deterministic functions of the log/held cut. No node ever reads its local OS clock during validation or query evaluation.
- **What this breaks:** Adds one new record kind (`time record`), an optional `expires_at` header field in D4, and D29/D36 expiration causes.

---

### 5. ANYTHING ELSE BEFORE FIXING THE BYTE FORMAT

- **D1 / D4 / Section 14 (Format version & cryptographic agility):** Every record header and every digest/signature must start with a 1-byte `format_version` and `alg_id` (hash/signature suite); otherwise upgrading a broken hash or adding a header field breaks every stored digest and causal pointer in history.
- **D4 / D8 / D40 (Salted payload digest for GDPR erasure):** In D4, change "digest of the payload" to `H(payload_salt || payload)` where `payload_salt` (e.g., 32 random bytes) is stored *with the erasable payload*, not in the immutable header; erasing (D40) deletes both payload and salt, solving Open Question 15.4 (dictionary-guessing erased payloads) with zero loss of integrity while unerased!
- **D17, item 3 (Open Question 15.14 — `"any link"`):** Add the mark `"any link"` and `"any entity"` alongside `"any object"` in D17 item 3 now; otherwise `"replaces"` (D32) and generic metadata links (Section 12) cannot target link types created in the future without rewriting type byte schemas.
- **D36a, item 1 & Open Question 15.8 (Proofs must NOT require full log prefixes in wire/storage format):** D36a item 1 currently forces a range receiving *one* cross-range record to receive and hold *every earlier record of every log in its smallest closed cut* (which quickly becomes the entire database!). Change D36a item 1 so a range holds **authenticated state/cut commitments (Merkle log roots from 0.1.3.3.4) plus the causal past (INV-DM6)**—Wait: let's check if D29 case 3 needs the whole cut. D29 case 3 tests D39 at `M`, which only reads the participants and dispositions of `R` at `M`, NOT unrelated entities in those logs! Requiring Merkle inclusion/latest-version proofs at cut `M` instead of copying entire foreign logs saves the architecture from $O(\text{total DB size})$ replication blowup, though this primarily affects proof representation and D36a's definition of "holds". (I am ~90% sure this must be fixed in D36a now before 0.1.3.3.3/4 bake in full-log transfer.)
- **D7 / D20 (Deterministic link addresses for unique constraints):** D20 mandates a *random* number in a link address `anchor~random`. Allow `anchor~deterministic_tag` (when permitted by the link type, e.g., hash of role map) so D21's existing uniqueness check natively enforces Open Question 15.7 ("at most one link for one role map" / unique edges) at zero extra index cost.

---

### 6. WHAT NOT TO CHANGE

1. **Do NOT replace links-as-entities with lightweight unaddressed property-graph edges.** Others will argue 130 bytes and versioned links are too heavy for a relational replacement. Wrong: Section 11 already separates logical model from compact storage co-location, and links-as-entities with ranks (INV-DM1) give n-ary relations (rows!), provenance, and per-relationship ACLs uniformly.
2. **Do NOT add server-evaluated payload schemas, SQL types, or arithmetic predicates into the core log model (D9).** Keep payloads opaque to the range log; schema validation can live in type-checking libraries or a deterministic WASM/schema layer in a higher spec later, while OCC version conditions (D36b) + keeper signatures already guarantee serializable integrity on one range.
3. **Do NOT make cross-range 2PC mandatory for link attachment (Section 7).** The asynchronous `proposed -> reserved -> active -> accepted` state machine (D24, D36) is a major strength for federated/personal devices (D21 Note) where ranges are offline or distrustful. Multi-range 2PC (Q2) should be an *opt-in* mechanism for tightly coupled ranges, not a replacement for Section 7.
4. **Do NOT allow mutable `type_reference` or mutable `role_map` on existing entities (Open Question 15.12).** Keeping identity records immutable (D7) makes type-safety (D14a) and well-founded rank induction (INV-DM1, D32) static and local; schema migration can be handled via atomic groups (Q1: end old entity + create new entity + `"replaces"` link in one atomic step).
5. **Do NOT add CRDTs or multi-master fork-merge logs per range.** One linear log per range (Section 1, Limit 1) with atomic groups (D36a/b) is vastly simpler to verify with a model checker and directly matches relational serializability.