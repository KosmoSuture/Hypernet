## 1. An atomic step for several entities of one range

I would add one log-envelope construct. I would not change a version into a transaction object.

**D36b (atomic group).** A request can ask one range to add an atomic group. An atomic group contains:

1. a finite list of two or more member versions;
2. one member for each of two or more different entities;
3. the conditions of D36c;
4. the signatures that the members require; and
5. a digest of the canonical group body, excluding the signatures.

The home range of every member entity must be this range. Members are ordered by entity address. The range evaluates every condition and every member against the state immediately before the group. A member does not see another member of its group. Each member must be valid by D24 and the other rules that apply to that version. If every condition is true and every member is valid, the range adds one atomic-group entry at one position. Otherwise it adds nothing.

A group member is a record for every rule of this document. The atomic-group envelope is not an entity record and has no causes or height. Each member has the causes and height that D43 requires. No member cites another member of its group. A later record identifies a member by the range, group position, and member ordinal.

Every signature required for any member signs the atomic-group digest, the signer identity, and the member or members for which the signature is supplied. Thus each signer authorizes the complete group, including its conditions and every member. One signature can satisfy the requirements of several members for the same identity.

An atomic-group request is one item of the input of D36a. The range commits the complete group before it adds any automatic record. It then performs steps 1 and 2 of D36a. It does not add an automatic record between members.

This chooses “all members valid in the state before the group.” Sequential member validity would be more expressive, but would introduce intra-group causes, ordering-dependent signatures, and circular construction problems. It is not necessary for transfers or ordinary multi-row updates.

**D36c (condition of a group).** A condition is a finite, canonically encoded, deterministic expression over:

1. the state immediately before the group;
2. named versions and payloads in that state; and
3. the headers and payloads proposed by the group.

The permitted primitive conditions include:

- the current version of an entity is version \(n\), with a stated record digest;
- no version has ever been committed for an address;
- a stated deterministic predicate of an entity type is true.

Every named pre-state record used by a condition is in the same range as the group. The result must be exactly “true” or “false”; evaluation terminates and uses no time, node-local state, network result, or record written after the group. Specification 0.1.3.3.1 must give canonical scalar values and arithmetic. The type or security specification must give the permitted predicates.

**D44a (group at a cut).** Each member of an atomic group has the position of its group entry. A member is at or before a cut if and only if its complete group is at or before the cut. No cut contains only part of a group. The smallest closed cut of one member contains the complete group. A proof of one member contains the complete group entry and its signatures.

**Replacement text for D45.** If an atomic group is at or before a closed cut, all its members take part in the visible state and history. If it is not at or before the cut, none does. There is no visible state between its members.

D6a must say that “before the record,” for a group member, means immediately before the group. D36a must say “one log entry at one position”; an entry is one ordinary record or one atomic group.

The invariant changes are small:

- **INV-DM1:** “committed link” includes a link version that is a group member.
- **INV-DM2:** a committed version can be an ordinary record or a group member.
- **INV-DM5:** only the one home range can commit a group member for an entity.
- **INV-DM6:** each group is finite, and each member has a finite cause set. Group membership itself is not a cause edge.
- **INV-DM3 and INV-DM4:** no logical change is needed. Groups contain versions, not disposition records, and a cut cannot split a group. Their proofs must nevertheless include the new case.

### Are version conditions enough?

They prevent lost updates, but they do not establish a content invariant. A compare-and-set on “version 7” cannot itself prove that a proposed stock value is nonnegative, that money is conserved, or that an arbitrary name is unique.

No special counter type is necessary. The model needs deterministic predicates over typed content and the complete proposed group. A counter type may later be an optimization.

A unique name can use an address canonically derived from the normalized name and the condition “no version has ever been committed at this address.” If names are not mapped to addresses, uniqueness needs a predicate over a complete range-local index or set.

Example, before the group:

```text
account/A, version 7,  balance = 100
account/B, version 12, balance = 30
```

Atomic group:

```text
conditions:
  current(account/A) = version 7 with digest DA7
  current(account/B) = version 12 with digest DB12
  proposed(A).balance = old(A).balance - 25
  proposed(B).balance = old(B).balance + 25
  proposed(A).balance >= 0

member 1:
  account/A, version 8, state active, balance 75
  cause: account/A version 7
  height: height(A7) + 1

member 2:
  account/B, version 13, state active, balance 55
  cause: account/B version 12
  height: height(B12) + 1

signatures:
  keeper of A signs the group digest for member 1
  keeper of B signs the group digest for member 2
```

Both balances change at the group position, or neither changes.

This breaks D36a’s one-record-per-position assumption, proof granularity, and any storage code that assumes that a position identifies exactly one record. A proof of one member now discloses the other members. APIs must also report group success or failure, not individual success.

## 2. The same for two ranges

Draft 24 should reserve the representation, but should not specify distributed commit yet.

**D36d (transaction envelope, reserved).** Each atomic-group envelope has fields for:

- transaction identifier;
- transaction state: `local-committed`, `prepared`, `committed`, or `aborted`;
- coordinator range;
- ordered participant-range list;
- digest of the complete transaction manifest; and
- reference to a commit or abort decision.

The first implementation accepts only `local-committed`.

A prepared group is durable history but its members are not effective versions: they do not participate in D6, D6a, D39, D45, conditions, or causes of ordinary records. An aborted group never becomes effective.

A later distributed-transaction specification can define a commit-decision record that cites every prepared group. At a closed cut containing that decision, closure also contains every preparation. D45 can then make all prepared members effective together, regardless of range. A cut containing only some preparations exposes none of them. Recovery follows the durable decision; the protocol must ensure that at most one of commit and abort is valid.

The manifest digest is important: signers must authorize the whole cross-range transaction, not merely their local fragment.

Without reserved transaction fields or an extensible envelope, adding this later would change every group encoding. Merely adding “prepare records” is insufficient if D6 continues to treat every written version as immediately current.

## 3. What a signature covers

Yes, D30 has a fault. A home range can attach a different permitted cause set to the same signed header. That can change the asserted causal past, the smallest closed cut, the evidence used for validity, and the proof that another range must accept. The signer did not authorize those facts.

Replace the version row of D30 with:

> **A version:** The signature covers a domain separator, the genesis or database identifier, the identity digest, the complete header, the canonical cause set, and the height. For a group member, it instead covers the atomic-group digest and the member authorization stated in D36b.

The disposition row should also include its causes and height. The handoff row already covers them.

A signer can know these values. A party-made request must contain its exact causes and height before submission. The range either commits those signed values or rejects the request. A concurrent change can make the request stale, but does not authorize the range to rewrite it. Automatic records need no party signature.

This breaks every existing signature and verification implementation, which is why it must change before bytes are fixed.

## 4. Time

A committed time item is the right small primitive, but a node must not create it from its local clock during deterministic replay.

**D36e (range time).** A range-time record gives a monotonically nondecreasing instant and cites the preceding range-time record, if one exists. It is accepted only as an ordered input authorized by the replication specification. The current range time is the value of the last such record in the log, or “not set.” A rule can read only this value. After adding a range-time record, the range performs the automatic-record steps of D36a.

Two nodes with the same state and input therefore produce the same result. Wall-clock accuracy, authorization of time advances, and continued production of advances are protocol requirements. Without continued advances, an expiry gives no liveness guarantee.

Reservations may later contain an expiry and automatically release when a time record reaches it. Local wall time, query time, and unattended timers must not affect validity.

## 5. Anything else that is format-critical

- **D4:** Every record and group needs a format-version, record-kind tag, and length-delimited extension area; otherwise any new record kind requires rewriting old records.
- **D30:** Signed bytes need a domain separator, genesis/database identifier, and algorithm identifiers to prevent cross-database replay and permit cryptographic migration.
- **D43:** A cause reference must identify a group member, not merely a log position: range, position, member ordinal, and record digest.
- **D8/D30/D42/D43:** Canonical encodings must cover field presence, integer form, ordering, and unknown critical extensions.
- **D36c:** Numeric types, overflow behavior, text normalization, and predicate version identifiers must be fixed before signed conditions are stored.
- **Section 14:** The record-format specification must define how old readers handle unknown record kinds and critical extensions, and how format upgrades preserve old signed bytes.

## 6. What not to change

- Do not replace per-range logs with one global log. It would obtain atomicity by abandoning the range design.
- Do not hide partial updates only in the query layer. History, proofs, causes, and concurrent conditions would still observe them.
- Do not use wall-clock timestamps as transaction order or atomicity evidence. They provide neither.
- Do not add a special counter or balance entity to solve this defect. Compare-and-set plus deterministic content predicates is sufficient on one range.
- Do not allow arbitrary nonterminating application code as a condition. Conditions must be total, deterministic, versioned, and canonically encoded.
- Do not implement cross-range two-phase commit in draft 24. Reserve its durable states and identifiers; recovery and coordinator failure need a separate protocol and model checking.
- Do not make prepared versions ordinary current versions with a “hidden” flag. Current-version selection, causes, and cuts must explicitly exclude them until the commit decision.
- Do not weaken closed cuts. Making a cut stop between group members would recreate the defect.
- Do not redesign links, attachments, ranks, or handoff to obtain transactions. They are independent of the missing atomic log step.
