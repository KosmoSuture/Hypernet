The review needs the omitted lines of the data model before I can judge the open questions. I will read only that gap.

Draft 23 is a careful single-writer causal log for signed entities. It is not yet a specification a programmer can implement, and it cannot take the place of a relational server. The two "sound" reviews are not evidence: they are unmechanized, they start at section 1, and the only enumerator described stops at a draft-12 fragment. Treat every invariant as unproved. This week should freeze a one-range kernel and a written consistency contract, and should schedule one amendment — the foreign-record proof — before any second range.

The middle of section 15, from the rest of item 9 through the start of the question on import, format upgrade, recovery, and cost, was not in the text I could read. The four subjects visible at the end of that gap have no document. They stay off the kernel week. A corrupt log is a failed range until a recovery spec exists.

## 1. The first code

Build the range kernel: one process, one range, one append-only log. A person can create an object, a link, and a disposition, and can read them at a log position. The step function is D36a, unchanged. A later replica runs the same function on the same ordered input. The model already states that growth path: same state, same input, same records.

1. **Codec.** Addresses, records, digests, signatures, genesis bytes. This format is permanent.
2. **Genesis loader.** A finite blob of root records, held before the first item, with the Ed25519 keys of the genesis keepers in the blob.
3. **Log.** Append-only file. Position is the ordinal 1, 2, 3, …. Each record has a checksum. A torn tail is dropped on open. Acknowledge a record only after fsync. An erase hides a non-type payload on read and leaves the bytes in the file.
4. **State and step.** State is the range identity, the log, the held set, and the count of items taken. Here the held set is the genesis set plus the log. `step(state, item)` is pure: validate, append or reject, then append the automatic records of D36a steps 1 and 2 until none apply. No clock, no unordered map iteration, and no random draw inside `step`.
5. **Two total functions.** Signature verify, and the access decision. Each returns yes or no on every input. The decision reads the named version and the v1 policy tag.
6. **Derived indexes, rebuildable from the log.** Address to versions. Participant and link to the disposition sequence, in the REQ-DM1 order. Anchor to the list of link addresses. The log is the authority.
7. **Calls.** Submit the request items of D36a: make object, propose link, activate, change, cancel, end, erase, withdrawal, accept-again. Read an entity, a disposition sequence, and the viewer view of one caller at position n.

One-range fact the kernel may use after Theorem A is proved: every prefix of the log is a closed cut, because every cause is genesis or an earlier position. "As of n" is that prefix. "Latest" means the last position.

Leave out, and do not invent bytes for them. A second range, resolution, membership, elections, foreign proofs, and handoff execution. The tags for ready and handoff exist in the codec so the tag space is frozen; `step` rejects those items. Also leave out a query language beyond get-by-address, list-by-anchor, list-by-participant, and the viewer view; encryption; physical deletion; personal-mode devices; compaction that drops a prefix; and any batch that claims to be one atomic commit.

`replaces` stays inside `step` for a link whose type the genesis `replaces` type lists. Replacement of a link type created later is outside this kernel. D17 allows a finite type list or the mark "any object", and "any object" admits no link (section 15, item 14). The extra check in D14a does not remove the type check.

Growth without a rewrite means the same bytes, the same `step`, and disposable indexes. Foreign records are a later item. The state already has a place for them: held records keyed by range and position. If `step` is pure, Raft orders items and calls `step`. That is the distributed system.

## 2. What must be exact before code

Each decision below changes which bytes are valid. Put them in the object spec and the step spec, with golden vectors.

**Address and order.** The canonical address is binary. Each component is a tag plus a length-prefixed payload, with one canonical length. Compare components as unsigned bytes. Compare addresses from the first component; a proper prefix comes first (D2). The `~` mark is one tag byte plus 16 random bytes. An object address starts with a 16-byte range id, so later resolution has a hook and v1 is the constant function "this range". Write a maximum number of components (8 is enough for this grammar). A display string such as `1.1.10.1.keel` is not an input to the hash. A collation or a Unicode normalization would make two encoders disagree and would break D36a.

**Rank.** The maximum rank is 255, stored in one byte. Raising it later leaves old links valid; lowering it does not. The API submits the tight rank only: one more than the greatest participant rank, or 1 if every participant is an object. The model still permits a larger rank (section 15, item 16). A log that contains a loose rank is a permanent fork if a later rule forbids it. Add one sentence to D13, before any log exists, that the rank is exactly that minimum.

**Canonical record.** Hand-specified, fixed widths, little-endian. No variable-length integer, because one number then has two encodings. One tag each for version, disposition, erase, ready, and handoff. Causes are a set in the model and a sorted list in the bytes. Sort by height, then range id, then position as u64, then the record digest. A root uses a reserved range id and a genesis index. Done means two encoders, given the same logical record, emit the same bytes.

**Hash.** SHA-256, domain-separated: hash of (domain tag concatenated with the bytes). Auditors know SHA-256, and these digests will be argued over. BLAKE3 is a reasonable alternative; pick one and put it in the vectors. I have not reviewed a cryptanalysis report dated 2026. Every digest comparison in the model assumes collision resistance. Write that assumption next to the function. Salt each identity leaf with 32 random bytes so a hidden leaf cannot be tested from the root (D8). v1 stores every leaf. The salt is there so a later partial proof needs no new tree.

**Coverage.**

- The payload digest covers the payload bytes. The header stores it, and D30 signs the header, so the payload is bound. A later proof can then carry a payload by its digest.
- The identity digest is the Merkle root of the D7 leaves the entity has: one salted leaf per item, and one per role occurrence.
- The link-address list (D42) is a u32 count, then each address once, in address order, under the domain `linklist`.
- The log leaf, which v1 does not yet build into a tree, is the hash of (`logleaf`, position, hash of (`record`, canonical record)). Freeze it now. A later Merkle tree then does not rehash history.

**Signature.** Ed25519, one named strict-verification rule, with vectors. A signature that verifies under one library release and fails under the next will split a range. Cover exactly the fields D30 names. For a version, D30 covers the identity digest and the header, and the header in D4 does not include the causes or the height. A signed version can be moved onto different causes and keep a valid signature. Put the height and the cause-set digest into the header, and amend D4 by one line so this is not a matter of reading. Do not sign extra bytes the spec does not name.

Disposition signatures do not cover causes. D30 says so. Leave it: that signature is the keeper's request to withdraw or to accept again, and the range chooses the causes. Erase and ready are unsigned. `step` accepts them only when the rules say they are valid. A home range that forges an erase is a malicious home range. v1 has one operator. Write that in the contract.

**Keys.** An identity payload is a list of Ed25519 public keys and revoked key ids. A key is valid when it appears in the named version, is not revoked, and that version is not ended. A genesis keeper is valid from the blob, with no earlier record (D18, condition 4).

**Access decision.** Two tags only: `keeper-only` and `public-read`. A malformed policy returns no. The function reads the policy bytes, the keeper, the value, and the purpose. It may ignore the rest of the log. D36a requires a total function of a listed set of inputs; a function that ignores some of them still meets that. A policy language that scans the log is a program inside `step`. Do not build one this week. The default for a new object is `keeper-only`, so a stranger's link does not become `reserved` or `accepted`. The row that stores `refused` remains. See section 4.

**Log framing.** Four fields: u32 length, crc32 of that header, the canonical record, crc32 of the record. The position is the ordinal. A side map from position to byte offset is rebuildable. fsync before acknowledgement. No in-place write.

**The step text a programmer can type.** List every reject: bad height, bad cause set, bad rank, bad signature, policy no, address already under the anchor, a cause the range does not hold, ready, handoff, a second keeper input for the same previous digest. Freeze the D36a order: automatic records run before the next item (section 15, item 15). State the bound in Theorem C. State that v1 rejects an item whose cause is not genesis and not in the log.

**Genesis bytes.** A type-making root, an identity type, a plain object type, one link type with two roles and no hard limit, the `replaces` type whose roles list only the link types in this blob, and one identity with one key, named as keeper of the roots. Publish the hash of the blob. A second genesis is a second database. Test logs do not mix with a later production genesis.

That list blocks a programmer. Query syntax, Raft messages, and encryption do not.

## 3. The state of the art

**Storage.** The authority is an append-only log of immutable versions. That agrees with write-ahead logging, and either an LSM tree or a B-tree may index it. The model specifies neither. For this kernel, a B-tree or a sorted file on address and on (participant, link type, link) matches REQ-DM1 and the reads. An LSM tree earns its cost when the write rate is the problem. v1 is not that problem. Copy-on-write page trees give a snapshot root per commit. The model's snapshot is a log position, and it is the better specified of the two. Use the position.

Section 11 allows a compact link near its anchor and still requires the link's own version sequence and its own access policy. That agrees with stores that keep each relationship as its own record, and it rules out packing the edge into the vertex under the vertex's policy. The address-under-anchor rule is logical locality. The log is time-ordered, so the bytes sit beside the anchor only after an index places them there. The figure of about 130 bytes cannot be used. One signature and two SHA-256 digests already come to 128 bytes, before addresses, causes, salts, or a payload. This text contains no measurement.

**Query.** D47, D48, and D49 are views. A declarative language defined as a function of one caller and one closed cut is permitted, and it is the right later surface. GQL (ISO/IEC 39075, published 2024, as I remember the number) or openCypher should target D48: a link is a node, and a role occurrence is an edge. D49 drops roles and hyperedges and is the wrong core. Worst-case optimal joins, including leapfrog triejoin, are the right evaluation for cyclic patterns. They are permitted on a view already redacted for that caller. A trie of the full graph, shared across callers, is wrong under D47, because two callers see different edges. REQ-DM2, a proof of a complete answer for a caller who cannot see every entity, is undefined. Until it exists, an engine must not claim completeness for a redacted view. Factorized execution fits role maps and property maps and sits above the model. Vectorized scans need a derived columnar copy; one authorized version at a time is a poor scan layout. No property index is specified, so a filter on a payload field is a scan. That is behind current relational engines and behind current graph engines. It does not block the kernel.

**Transactions.** Versions and cuts are multi-version by construction. A read at a closed cut is a snapshot. That agrees with MVCC and with causal consistency. No transaction reads a snapshot and writes two entities under one isolation check. Serializable snapshot isolation needs a definition of a transaction and a conflict test. The model has neither. Deterministic execution — one ordered log, one pure transition — is already D36a inside a single range. That is the strongest agreement in the draft with current technique (the Calvin line, and FoundationDB's practice). It stops at the range boundary.

**Replication.** Raft and Multi-Paxos exist to give the nodes of one range one order of input. The model requires that order and names no protocol. When the time comes, specify Raft: the replicated command is the input item, and the transition is `step`. A hybrid logical clock stays out of `step`. D36a forbids time as an input to validity. A cut is a vector of positions. Height is a Lamport clock. Both are sound causal devices. They are not Spanner external consistency, and the design should not claim that they are. CRDTs are the wrong tool for this model. One home range and a total order of its log is a single writer, which is what accounts and stock require.

**Verification.** The identity Merkle tree agrees with authenticated dictionaries. The log has no history tree yet. D36a item 1 asks for evidence that a prefix is complete. The current object for that evidence is an O(log n) Merkle proof of a log prefix, as in a transparency log (RFC 6962 and its successors), plus the small set of records the checker must re-execute. The draft instead puts every record at or before the smallest closed cut into the proof, payloads included, and a range that takes one foreign record then holds every earlier record of every log in that cut (section 15, item 8). A cross-range read becomes a full copy. The held-cut argument is why the author kept the rule. The cost is fatal for more than one range. v1 can freeze the log-leaf hash and postpone the amendment. A second range cannot implement the rule as written and still run.

**Formal methods.** The prose is close to something a checker can take, and nothing has checked draft 23. TLA+ fits `step`, handoff, and split brain. Alloy fits rank, role maps, and address shape at small scope, and it will not express "smallest closed cut" well. The P language fits a future network protocol, not this kernel. Deterministic simulation testing matches the design once `step` is code: the function is pure, so a simulator can reorder inputs, crash, and replay. That is the FoundationDB lesson. The model is ready for it because a decision already excludes the clock. No fault schedule is written. Section 1 says a model checker must run before approval. It has not run on this text.

## 4. Replacing a relational server

An ordinary application needs four things this model does not give: one commit that covers an order row and a stock row, an enforced constraint (the balance stays non-negative, the order id is unique), one latest state, and a failure that returns in bounded time.

**Atomicity.** Each record is one step of one log. Section 14 says no rule makes one step out of two logs. The same holds inside one range. A cut may sit between the stock version and the order version, and D44 makes every closed cut a legal "as of". A reader can see the stock change alone. A batch API that appends several records still exposes the middle positions. Hiding them means a cut inside the batch is not a legal "as of", or the visible state omits those records. Either statement changes D44 or D45. A two-range transaction — prepare records, one commit record, cuts that do not tear the set — is a further change, the shape of Percolator and of Spanner's two-phase commit. It is months of design. It is not a layer on an unchanged model.

**Constraints.** Hard limits and dispositions encode some cardinalities. They do not encode "this payload stays non-negative" or "this field is unique". An object type has no place for a pure predicate of the previous payload and the new one. A home range that rejects a version for a reason D24 does not list has diverged from one that accepts it. Compare-and-swap on a balance, and a unique role map (section 15, item 7), are validity rules. They belong in the model, or in a document the model names as allowed to add validity rules. An API convention will be bypassed.

**Latest.** For one range, latest means the last position. The API can say so with no model change. Across ranges, each node has a held cut, and two nodes can differ. That is causal consistency. It is usable. It is not the single current row a SQL application expects.

**Time.** A reservation counts against the hard-limit slot (D37) until the link's home range answers or the participant's keeper withdraws. Nothing in the log ends the wait. A clock inside `step` breaks the rule that validity ignore the time. A timer outside the log, which submits a withdrawal, sits above the model. If that timer never runs, the slot stays taken. For a single-user kernel this is acceptable. For a public service it is a leak of capacity. It does not by itself force a model change.

**Stranger writes.** With default `keeper-only`, a stranger does not get `reserved` or `accepted`. D36 still stores `refused` when a link names the participant. That is unbounded storage on the participant's range (section 15, item 3; who pays is undecided). A rule that the range may reject the input and store nothing is a model change. I recommend it before any open network. The one-user kernel can wait.

**Above the model, with no change.** A query language on one closed cut. Indexes. Raft on one range. Replicas that replay the log. Latest defined as the last position of this range. Sagas: write one entity, watch the cut, write the compensation if the second write fails. External expiry requests. A client library that reports the first and last position of a batch and warns that the middle is visible.

**Requires a model change.** A commit that covers two entities. An enforced payload predicate. Enforced uniqueness of a role map. A rule that a range may drop a flood of `refused`. The tight rank, if it is to be law. The mark "any link", if `replaces` must cover link types created later. The foreign proof, before a second range.

**Judgment.** I judge the aim of taking the place of Microsoft SQL Server, or of hosting existing order, account, and stock applications unchanged, not reachable with this model. Layers above it do not create a multi-entity atomic commit or an enforced payload constraint. The nearest reachable aim is a signed, replicated, causally consistent graph: one home range per entity, one record per commit, sagas between entities, queries at a named cut, Raft inside a range. Applications written for aggregates and compensations can use it. Applications written for SQL transactions cannot. If the founder does not accept that sentence, design the transaction record before any kernel code. The first application is the wrong time to find this gap.

## 5. The mathematics

Prove these before code.

**Theorem A (one range).** Let G be a finite genesis set that meets the four conditions of D18. Let `step` be D36a with every foreign item rejected. Start from an empty log and held set G. After any sequence of items, every record at position p has every cause in G or at a position less than p, its height equals 1 plus the greatest height of its causes, and the cut that sends this range to p and every other range to 0 is closed.

This is an induction on the log. v1 queries depend on it. I believe it is true. It is unproved.

**Theorem B (determinism).** For fixed G and fixed range identity, `step(state, item)` has at most one result, and the bytes of every appended record are fixed by the state, the item, the address order, and the two total functions. This is the theorem that later justifies Raft. It is false if any address comparison is unspecified, or if the access function is partial.

**Theorem C (the drain stops).** Between two input items, `step` appends at most L + 3S records. L is the number of links homed here whose version is active when the drain starts. S is the number of pairs (participant, link) for which a sequence may exist: the link names the participant, and this range is the participant's home range (or the range of the address, if no object exists). Count potential pairs, not only sequences that already have a record, because items 5 and 6 of D36a can add a first record. The draft's counting argument is the sketch: the drain creates no link, each link gains at most one `ended` version, and each pair gains at most three automatic records. Write it as a variant that decreases. I believe it is true. An off-by-one here is an infinite loop in the first server.

**Theorem D (rank).** Along any chain of "participant link of" among links committed under D13 and D14, the rank strictly decreases, so the chain is finite and no link repeats. The draft's arithmetic is right if the identity digest binds the rank and the participant digest. That binding is a fact about the bytes. Prove the arithmetic in the enumerator. Prove the binding with the golden vectors of the identity tree.

**REQ-DM3 is not a theorem of this model.** The draft gives the counterexample: for each i, the first record of range i cites the second record of range i+1. Each cause-chain is finite, and no finite cut contains the first record of range 1. The statement to prove later, in a protocol, is: a correct range commits a record only when the ranges in its smallest closed cut are finite and already among the records it holds.

**INV-DM5 is not a theorem of the local rules.** It needs one log per range.

**Conjecture E.** If a range can have two logs, both can contain a handoff of the same entity, citing the same previous handoff and naming different new ranges, with each log locally following D24, D42, and D36a.

I believe this is true. It is split brain. A third range needs a proof rule that accepts at most one of those logs. That rule does not exist. One-range code may ignore handoff. Write the conjecture in the amendment note so nobody treats INV-DM5 as shown.

**INV-DM4, as written, has the wrong strength.** D37 compares the count with the limit on the type version the new link names. The invariant then bounds the number of active links by the largest hard limit among the versions in the count. One generous version raises the ceiling for every version of that type. With one type version and one log, the check and the invariant agree, and I believe that case is true. Rewrite the statement before a second version of a link type exists. D37 also counts current dispositions `reserved` or `accepted`, while INV-DM4 counts links that are active under D39. Those counts differ during a proposal, and they differ at a cut that falls between a participant's `ended` version and the automatic disposition record. Name which count a future constraint uses.

**The induction for "superseded" is plausible and unchecked.** Active at rank k calls superseded at rank k, which calls active at a strictly greater rank, through D32, D39, and D29 case 3. "Ended" there is a version state, not the active-bit of D39, so the descent does not call active on a lower-rank participant. I do not see a cycle. I do not trust the prose without a run. Extend the enumerator: maximum rank 3, one `replaces` chain, a participant that ends, a withdrawal, and a superseding link that itself ends. Those bounds will not prove the claim. They will catch a cycle or a bad cause list. The models described here stop at draft 12 and omit later rank, erase, `replaces`, and D36a.

**INV-DM2 and INV-DM3** are low risk for v1. One says a disposition cites a real link that names the participant. The other says the acceptance copies the reservation's decision. Assert both in the enumerator.

**Address uniqueness, for the amendment.** If each epoch's handoff list is exactly the set of first-version link addresses committed under that anchor in that epoch, the digest binds that byte list, and a first version is rejected when its address is already in the list, then no two committed first versions share an address. This becomes false as soon as a proof omits an address the old range committed. Collision resistance does not repair an incomplete list.

**This week.** An exhaustive enumerator, in the style of the program that built the draft-11 and draft-12 models, over the new `step`. Bounds: 1 range, rank at most 3, at most 4 entities, at most 8 positions, every row of D24 and D36, one `replaces`, one erase, one rejected foreign item. Check A, B, C, D, INV-DM2, and the superseded predicate inside those bounds. Separately, a short TLA+ sketch whose job is to exhibit Conjecture E, or to show the axiom that kills it. Alloy is optional, and only for rank order and role-map shape, scope 5. A proof assistant will not pay for itself while the model is still moving. Deterministic simulation is the right method after `step` is code. It does not replace Theorems A–C.

I am sure the REQ-DM3 counterexample works, and I am sure Conjecture E is the case that breaks INV-DM5. I have not executed Theorems A–C, so an edge in D42 or in item 4 of the D36a table may still be open.

## 6. The three largest risks

**Risk 1 — another draft instead of a kernel.** Twenty-three drafts have produced no byte format, no step function a compiler can see, and no checker run on this text. The other specifications are older than the model and still unbound. The SQL aim will keep adding chapters.

This week, freeze the documents in section 7. Allow a model edit only for the header fields the signature must cover and, if the founder agrees, the one-sentence tight rank. Every other open question goes on a list that is not a draft. The founder writes the aim sentence and the "does not" list. If that sentence still says the system replaces SQL Server, do not start the codec. Start the transaction design, and accept that code is more than a week away.

**Risk 2 — the foreign proof, taken literally, forces a rewrite or a system that cannot catch up.** D36a item 1 copies every record of every log in the closed cut. The first distributed version will either do that and fail, or change the rule under existing digests.

This week, do not implement proofs. Freeze the log-leaf hash and the held-set key `(range id, position)`. Write one page: the literal rule will be amended before a second range; v1 rejects foreign items; the amendment must keep Theorems A–C and the address-uniqueness statement. The intended shape is a Merkle proof of a log prefix, plus the records the checker must read, not the payloads of unrelated earlier records. If those records are omitted, the sentence "the held cut is closed" is false and must be restated with it. I am sure the literal rule is unaffordable. I am not sure of the smallest amendment that still lets D29 case 3 and D42 be checked. That question may stay open for the week.

**Risk 3 — the first application assumes a transaction.** Stock and an order line will be the first serious use. A reader will see one without the other. If the API looks like a relational session, a batch commit will be added in a hurry, and the set of legal cuts will change under a live log.

This week, the API leads with the contract. One record is one commit. A cut may fall between any two records. There is no rollback. Work that touches two entities is a saga. Give the stock-and-order walk-through, including the intermediate position and the compensating write. Do not add a batch-commit record this week. The stated aim and the model disagree. A narrower aim, accepted by the founder, is the mitigation. A kernel built under the wider aim will be thrown away.

## 7. The order of work

One author can finish items 1, 2, 3, 5, and 6 in the week. The enumerator is the item that may slip, and only after items 2 and 3 are frozen.

1. **Aim page.** Done means the founder has one sentence for what the first system guarantees, and a "does not" list: no two-entity atomic commit, no SQL, no second range, no timer inside the log.

2. **Object and byte spec (0.1.3.3.1, rewritten to this model).** Done means every field a digest covers is named, golden hex vectors exist for one record of each kind and for one identity root, the genesis blob and its hash are in the spec, and the log-leaf hash is defined.

3. **Step-function spec (the local half of 0.1.3.3.4).** Done means `step` is an algorithm with a complete reject list, foreign items and handoff are rejected, the v1 access and verify functions are tables, and Theorems A–C are stated as claims about this text.

4. **Enumerator record.** Done means the bounds in section 5 were run on that `step`, and the record is either "no violation inside the bounds" or a counterexample that becomes the next draft. The record says what was not checked: two ranges, a forked handoff, and a link type created after `replaces`.

5. **Log and API (the needed pages of 0.1.3.3.3 and 0.1.3.3.7).** Done means framing, checksum, fsync, logical erase, the submit and read calls, the meaning of latest for one range, and the stock-and-order saga are written, so a programmer can implement the kernel from documents 2, 3, and 5 with no further design choice.

6. **Security slice (the needed pages of 0.1.3.3.6).** Done means Ed25519, the key and revocation payload, the two policy tags, default deny, and the two total functions are specified, with vectors for one valid signature and one rejection.

7. **Scheduled amendment (one page, not a protocol).** Done means Conjecture E is stated, the address-uniqueness invariant is stated, and the page says D36a item 1 will be replaced, before any second range, by a Merkle prefix proof whose leaf is the hash frozen in document 2.

Do not spend the week on a link-type catalog, a GQL grammar, encryption, legal deletion, or a cost model. The 130-byte figure stays unused. The remaining questions in section 15 stay on the list, each with an owner, and none of them is a draft 24.
