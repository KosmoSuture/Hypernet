REVISION-1 FINDINGS

Blocking findings

- RESOLVED — B-D7/D8 — Root-record keeper representation. Quote: “For a root record, the leaf of item 4 contains the keeper address.” D18 repeats that the header and identity record contain an address, not an exact reference.

- RESOLVED — B-D30 — Circular signature body. Quote: “The input body contains no signature.” D30 also says: “No signature covers the bytes of a signature.”

- RESOLVED — B-D36a — Revalidation of imported transitions. Quote: “An imported committed record is trusted for its origin-side transition validity.” The importing range now performs only the listed import tests.

- RESOLVED — B-D36/INV-DM9 — Sequence-relative caches were not maintained. Quote: “After each record that raises the entity-local sequence… the range computes the sequence-relative caches… again.” New byte-counter defects remain below.

- RESOLVED — B-D42 — Unauthenticated ready record. Quote: “A request for a ‘ready’ record carries a handoff intent that the keeper of the entity signs.”

- RESOLVED — B-D51/INV-DM8 — Content-commitment verification contradicted the no-content-read rule. Quote: “The sole permitted access to the bytes of a content part is the test of the content commitment.”

- PARTLY — B-D55 — Sequence exhaustion locked every terminal action. Quote: “An entity whose ordinary records are at their bound can still end, erase, release a legal hold, change its keeper by recovery, and move.” This is initially true. It stops being true after repeatable terminal records consume the shared reserve.

- PARTLY — B-D59 — Records could escape the cumulative budget. Quote: “Each record of an entity has a cost, and each cost has a hard bound.” Proof storage remains uncounted. Terminal policy bytes can exceed the policy-account bound. Repeatable terminal records can remove all cleanup capacity.

- RESOLVED — B-D69 — Missing-content reads had no result and policy exceptions depended on the answering range. Quote: “The mark ‘unavailable’.” Quote: “It is not the range policy of the range that answers.” The overlay-policy timing defect is new and listed below.

- RESOLVED — B-D71 — The two-signer erasure input lacked one canonical signed body. Quote: “Each of the two signatures covers the same input body.” The pair is ordered by address.

Major findings

- RESOLVED — M-D25 — An ordinary link kept its first signer forever. Quote: “For a link that is not a ‘replaces’ link, the list for a record has exactly one identity: the keeper of the link for that record.”

- RESOLVED — M-D31 — A proposed link could not change keeper. Quote: “proposed | proposed | change of keeper.”

- RESOLVED — M-D30 — An ended keeper identity could not authorize erasure. Quote: “The waiver also applies to one signed input: an erasure request that the keeper signs.”

- RESOLVED — M-D71 — A second signature of the same request could replay it. Quote: “The input digest is the digest of the input body.” Different signatures over that body now consume the same digest.

- RESOLVED — M-D42 — Ready, handoff and version-condition references were not exact or fully signed. Quote: “The record names the entity by its exact reference.” Quote: a handoff signature covers “All the items of the record other than its signature.”

- PARTLY — M-D43 — Height had no bound. Quote: “A range rejects a record when 1 plus the largest height… is larger than the largest height.” The new rule creates a permanent lock at the maximum height. Its numeric requirement does not bound cross-entity causal chains.

- PARTLY — M-D60 — Restriction had two independently writable values instead of the requested one value. Quote: “The effective restriction… is the stricter of the two values.” This is deterministic and prevents keeper downgrade, but it is not the requested replacement rule.

- RESOLVED — M-D62 — A legal hold did not remain bound to the policy that imposed it. Quote: “The legal-hold record binds one policy: the policy of its role proof.”

- PARTLY — M-D66 — A bounded monolithic state package could make an entity unmovable. Quote: “The package is a sequence of chunks.” Per-chunk transfer is fixed. Package admission, failure recovery, canonical chunking and total bounds are not fixed.

- NOT RESOLVED — M-D36a/D40/D50/D68 — Prefix-proof growth. Quote: “Draft 38 does not scale across ranges.” Deferral is explicit, but the defect remains.

Minor findings

- RESOLVED — m-D51 — Invalid optional content incorrectly rejected the proof. Quote: “It discards a content part that fails the test. That result does not cause the rejection of the proof.”

- RESOLVED — m-D63 — Release-and-erase appeared in the wrong transition table. Quote: “The row of the release-and-erase record is in this table, and not in the table of D63.”

INPUT-TO-NEXT-STATE GAPS

- RESOLVED — G1, version accounting — Quote: “the counters of D59 rise.”

- RESOLVED — G2, signed-input accounting — Quote: “The common effect of D71” includes that “the counters of D59 rise.”

- RESOLVED — G3, ready-record state — Quote: “The intent digest is consumed in this range. The admission account… rises.”

- PARTLY — G4, handoff state — Quote: “The range is no longer the home range.” The destination does not become operational until all chunks pass D66. This creates a home-range gap.

- RESOLVED — G5, proof format and optional content — Quote: imported records must have “the format version of D67”; invalid content parts are discarded.

- PARTLY — G6, imported handoff result — Quote: D36a gives “With ‘yes’” and “With ‘no’” results. The “no” result strands the entity and contradicts origin trust.

- RESOLVED — G7, list and chunk input — Kind 19 now gives an explicit test and next state.

- RESOLVED — G8, unmatched or malformed input — Kind 20 rejects “each item to which no row above applies.”

THE SIX DEPARTURES

1. Two restriction values; stricter wins.

Single-range first program: ACCEPTABLE.

Worldwide aim: ACCEPTABLE.

The rule is deterministic. A keeper cannot lift a policy restriction. D60 should say explicitly that a policy-value change is authorized by the policy applicable to that record and does not transfer authority to a later range policy automatically.

2. Prefix-proof growth deferred.

Single-range first program: ACCEPTABLE only if every cross-range proof, reference, import and handoff is explicitly excluded from the first-program profile.

Worldwide aim: NOT ACCEPTABLE.

Exact change: replace full-prefix proofs with signed range checkpoints. Use a log commitment for inclusion and a state commitment for current facts. Define freshness, signer authority, omission proofs, overlay-cut semantics and storage charging.

3. Three counted quotas instead of a sequence interval.

Single-range first program: ACCEPTABLE in principle. The counts can reserve sequence capacity.

Worldwide aim: NOT ACCEPTABLE as written.

Exact change: call these three quotas, not two. Define disjoint ordinary, policy and terminal sequence capacity. Add separate finalization capacity that repeatable epoch, recovery and handoff records cannot consume. Reserve both record count and bytes.

4. Proof bytes uncounted.

Single-range first program: ACCEPTABLE only because it has no cross-range proofs.

Worldwide aim: NOT ACCEPTABLE.

Exact change: either make proofs transient and reconstructible from checkpoints, or charge every retained proof byte to an importer/range account with a cumulative bound and eviction rule.

5. Input-body digest as the consumed value.

Single-range first program: ACCEPTABLE.

Worldwide aim: ACCEPTABLE.

It is preferable to a digest containing signatures. Canonical encoding and domain separation are required. Strong unforgeability is useful but not necessary for this replay rule.

6. Chunked state package.

Single-range first program: OUT OF SCOPE, and therefore acceptable only as excluded material.

Worldwide aim: NOT ACCEPTABLE as written.

Exact change: define canonical chunk boundaries, a maximum package size, a maximum chunk count, exact places `0..n-1`, duplicate handling and atomic handoff acceptance. The old range must remain authoritative until the new range signs acceptance of the complete verified package.

AUTHOR’S 13 NOTES

1. Budget form — REPLACE.

Use three explicitly named capacity classes. Add a protected finalization reserve. Preserve record and byte capacity for all active-hold releases, one all-version erasure and one end. Cross-range profiles must also reserve one handoff.

2. Proof bytes — REPLACE.

For the single-range profile, state “no proof is created or retained.” For the worldwide model, use checkpoint proofs and charge retained proof bytes to a bounded importer account.

3. Policy and admission accounts — REPLACE.

Cumulative accounts with no renewal create permanent denial of service. Add authority-signed account epochs or bounded rolling accounts. Define who can raise capacity. Define compaction and reset conditions.

4. Terminal reserve can be used up — REPLACE.

Repeatable epoch, recovery, erasure and handoff records must not consume protected finalization capacity. Enforce the invariant after every accepted record, in records and bytes.

5. Recovery — PARTLY ACCEPT.

Accept the new-keeper signature, recovery mark and the fact that loss is not testable. Treat a threshold as standing recovery authority.

Replace the immutable recovery rule with a signed rotation rule. For the worldwide model, permit recovery of an ended entity solely to change custody or keeper. It must not reactivate the entity or add content.

6. Handoff intent — REPLACE.

A ready record must not permanently consume admission capacity merely because it contains an old intent. Make readiness provisional and cancellable. Require destination verification against a signed source checkpoint, or do not commit readiness until the source confirms the current epoch and expiry.

7. Failed state package — REPLACE.

The current “no” result is unsafe. The source must remain home until the destination signs a package-acceptance record. A failed package must leave the source authoritative and permit retry.

8. Order of two signers — ACCEPT.

Address order is total and produces one body.

9. Height — REPLACE.

The current requirement is insufficient. Either remove the finite height rejection, or bound the total records of the range and require `maximum_height >= maximum_range_records`. Checkpoints may reset causal-depth representation in the worldwide design.

10. Ended bound policy — REPLACE.

A hold must name a successor release authority or a deterministic fallback. At minimum, after policy termination, a threshold of the current home policy’s legal role may release it. A real-time expiry rule would require a committed time source.

11. Read — PARTLY ACCEPT.

Accept “restricted” before “unavailable.” It avoids a storage-presence leak.

Replace the policy-role test. Overlay exceptions must use the policy authority applicable at the overlay cut, or the exact policy bound to the overlay decision. They must not use a stale policy version from the data cut.

12. End rule and ended keeper — REPLACE.

For a non-`replaces` link, allow the keeper’s signature under the end rule even when the keeper identity version is ended. Keep the stricter rule for fixed signer lists of `replaces` links.

13. Legal-hold count — REPLACE.

Count active legal holds, not cumulative legal-hold records. A release decrements the count. Record growth remains bounded by the policy account and the entity quotas.

NEW REVISION-2 DEFECTS

BLOCKING — N-B1 — D59 byte counters are not reconstructible after erasure.

D59 counts “the open part, and, for a version, the content part.” D63 later removes the content part. INV-DM9 nevertheless says counters are recomputed from records.

Exact change: put the committed content-part length and canonical total record cost in the signed open part. Validate the declared length at admission. Erasure must not remove these lengths. Compute all byte counters from those permanent values.

BLOCKING — N-B2 — D43 can make an entity permanently un-endable and un-erasable.

Quote: “a record at the largest height is the cause of no record.” Every later version, erasure, release or handoff must cite the named version. At maximum height, none can exist.

Exact change: remove height rejection, or add a hard bound on total range records and make the maximum height at least that bound. Do not approve a finite height without a global causal-chain bound.

BLOCKING — N-B3 — Repeatable terminal operations consume cleanup capacity.

Quote: “A keeper can use it up with terminal records that repeat.” Two policy-role holders can also consume it with repeated erasures. The entity then “can not end, erase or move.”

Exact change: split operational-terminal capacity from protected finalization capacity. Reject every operation that would leave insufficient record and byte capacity for active-hold releases, one all-version erasure and one end.

BLOCKING — N-B4 — Policy actors can shift terminal cost onto a target.

A holder can cause legal-hold, release and erasure records at an entity. These consume its sequence and terminal records. Two role holders can remove its future ability to end or move.

Exact change: policy terminal records must use a policy-funded operational account. They must not consume the entity’s protected finalization reserve.

BLOCKING — N-B5 — Policy and admission accounts permit permanent range-wide denial of service.

Quote: “no rule raises a bound.” Any authorized policy holder can exhaust the policy account. Any keeper can generate distinct handoff nonces and exhaust a destination’s admission account.

Exact change: use per-principal reservations, expiry/cancellation and renewable account epochs. A ready record must release its reservation on cancellation, completion or authoritative expiry.

BLOCKING — N-B6 — D42, D66 and INV-DM5 disagree about the home range.

After the source commits the handoff, it adds no later record. INV-DM5 makes the destination the home range. D42 forbids the destination from adding records until all chunks pass D66. Before that test, no operational home exists.

Exact change: use three phases: ready, source handoff proposal, destination acceptance. Home-range authority changes only at destination acceptance. The source remains authoritative before it.

BLOCKING — N-B7 — Failed package validation contradicts origin trust and strands the entity.

D36a trusts the origin transition. D66 says a mismatch means “the handoff record is not valid” and leaves “no home range that can act.”

Exact change: distinguish transport failure from origin invalidity. A package mismatch rejects destination acceptance, not the committed source record. The source remains home and may retry or cancel.

BLOCKING — N-B8 — A legal hold can become permanently unreleasable and content permanently unerasable.

If the bound policy ends or has no legal holder, no policy actor can release. The fallback “expiry” is entity-local sequence, not time. An idle entity never reaches it. A quota-exhausted entity may be unable to reach it.

Exact change: give every hold a deterministic successor or fallback release authority. Use committed range time if legal expiry is intended to mean time.

BLOCKING — N-B9 — D69 applies overlay restrictions using policy authority from the data cut.

Quote: policy holders are taken from “the last version at C.” A restriction or moderation record can be added after C under a different policy version. A former holder at C can then bypass the later restriction.

Exact change: determine policy-role exceptions at O. Prefer the exact policy and policy version bound to the effective overlay record.

MAJOR — N-M1 — Recovery is immediate standing takeover authority.

D72 does not require loss, delay or refusal. The threshold can take an active entity from its keeper at any time. This is deterministic, but its name is misleading.

Exact change: rename it “recovery authority” and state that it is co-ownership, or add a committed challenge-and-delay protocol. A delay requires a committed time/checkpoint source.

MAJOR — N-M2 — The immutable recovery list can rot permanently.

If enough recovery identities end or lose keys, recovery can never work. No rule rotates the list.

Exact change: add recovery-rule rotation. Require the current keeper plus the old recovery threshold, or another explicitly selected authorization rule. Raise the authority epoch.

MAJOR — N-M3 — State-package chunking lacks a canonical total form.

“The package has no limit of its own.” The text does not give a maximum chunk count or canonical partition. The same package bytes can have different chunk trees.

Exact change: define canonical chunk boundaries, maximum package bytes, maximum chunks and exact tree padding. Include these parameters in the signed commitment.

MAJOR — N-M4 — Cumulative legal-hold count permanently disables later lawful holds.

A released hold still counts forever. One legal-role holder can consume the entire lifetime allowance.

Exact change: bound active holds. Use policy and record quotas to bound historical churn.

MAJOR — N-M5 — “Not charged to the entity” contradicts target capacity consumption.

Policy records consume the target’s entity-local sequence, policy counter and sometimes terminal reserve. D59 nevertheless says they “are not charged to the entity.”

Exact change: distinguish payer, storage account and sequence consumption. State each separately. Do not claim that target capacity is unaffected.

MAJOR — N-M6 — Terminal byte protection covers releases inconsistently.

D59 item 4 reserves only record count. A keeper-signed release is a non-policy terminal record and consumes terminal bytes. Sufficient record slots can remain while insufficient bytes remain.

Exact change: reserve maximum bytes as well as records for every outstanding release and the remaining cleanup path.

MINOR — N-m1 — Empty recovery encoding is ambiguous.

D7 says every identity record gives a recovery rule. D8 creates a leaf only when the rule is nonempty.

Exact change: state that an omitted leaf canonically means the empty recovery rule, or always include an explicitly encoded empty-rule leaf.

REPLAY RULING

Signed-input replay is fixed. The consumed value is body-based and canonical.

Ready-record replay is not fixed economically. Fresh nonces allow unlimited distinct ready records until the permanent admission account is exhausted.

A used handoff intent cannot produce a second handoff for the same entity because the chain checks prior use. A stale unused intent can still consume destination admission capacity.

FIRST-PROGRAM RULING

No. This is not yet a sufficient basis for revising all six first-program specifications.

Cross-range transport may remain out of scope. State that profile explicitly. Exclude proof import, ready records, handoff records and state-package chunks from the first-program state machine and acceptance plan.

Fix these single-range blockers first:

1. Make D59 byte counters reconstructible after erasure.
2. Remove the maximum-height lock.
3. Protect end, release and erasure capacity from repeatable terminal records.
4. Prevent policy records from consuming protected finalization capacity.
5. Replace permanent cumulative policy-account exhaustion.
6. Give every legal hold a total release path.
7. Evaluate overlay policy exceptions at the overlay cut.
8. Count active legal holds, not lifetime hold records.
9. Define quota terminology and byte reservation exactly.
10. Run a bounded state-machine model after those changes.

The cross-range checkpoint proof and atomic handoff protocol can follow later. They must be completed before the worldwide aim.

OVERALL: NOT_SOUND
