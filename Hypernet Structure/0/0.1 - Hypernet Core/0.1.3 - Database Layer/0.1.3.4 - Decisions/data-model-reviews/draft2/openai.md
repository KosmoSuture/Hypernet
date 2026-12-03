## Findings

1. **BLOCKING — The proposed-to-active transition is internally contradictory.**

   - **Definition:** Section 6.2 step 1 records “the first version with the state `proposed`”; step 4 later “makes the link `active`.” D34 says a link is active only when “its first version is `active`.”
   - **Concrete case:** If activation adds a later version, D34 never recognizes it because the first version remains proposed. If activation mutates the first version, its signed payload and digest change. D25(4) also requires an accepted disposition—created before activation—to contain the position “at which the first version became active,” which is not yet known.
   - **Smallest sound fix:** Make proposal and activation separate immutable records. Dispositions cite the proposal. An activation version cites all required accepted dispositions. Define current state from the latest valid state transition, not solely from the first version.

2. **BLOCKING — INV-DM1 does not follow from collision resistance, and D12 does not follow from INV-DM1.**

   - **Definition:** D10–D12 and INV-DM1.
   - **Concrete case:** Solving mutually recursive digest equations is a fixed-point/preimage problem, not necessarily a collision. Collision resistance alone does not establish that such inputs cannot be found. Separately, an acyclic graph can contain an infinite descending chain, so “no cycles” does not imply every entity has the finite rank claimed by D12.
   - **Concrete case for imported or erased data:** D12 requires a receiver to recompute participant-link digests. That cannot be done when the receiver has only a claimed digest or when D41 has removed material required to reconstruct the first version. Ending is harmless because the first-version digest remains stable; erasure and incomplete imports are not defined well enough.
   - **Smallest sound fix:** Make validity depend on a finite, verified dependency witness: require each link participant’s retained first-version commitment envelope, require strictly smaller explicit ranks, impose a maximum rank, and verify the whole chain. State the exact cryptographic assumption if computational cycle resistance is still used.

3. **BLOCKING — D20–D24 do not determine which signatures are valid.**

   - **Definition:** D22 uses “the authority of each participant,” although only “authority rule” is defined. It does not say whether participant authority is snapshotted or dynamically resolved.
   - **Concrete case:** A participant changes owner after a link is created. Under snapshot semantics, the old owner continues signing; under dynamic semantics, previously valid signatures can become invalid or a new owner gains power over an existing link. If the keeper is also a required participant signer, it is undefined whether one signature satisfies both requirements. Key loss has no recovery or rotation rule.
   - **Smallest sound fix:** Put an immutable signer formula in the link’s first version, including referenced participant-authority version numbers, threshold semantics, and duplicate-identity normalization. Define an explicitly authorized rotation/recovery transition without retroactively changing historical validity.

4. **BLOCKING — D42(1) is incompatible with D13 and the activation procedure.**

   - **Definition:** D42 says “no new link can name” an ended entity. D13 permits an unread or nonexistent object reference, and section 6.2 step 5 permits activation without that participant’s disposition when no hard limit applies.
   - **Concrete case:** During a partition, an `anchor only` link names a participant that has already ended. The keeper signs and activates it without reading the participant range. A later refused or ended disposition cannot undo the fact that D42(1) was violated.
   - **Smallest sound fix:** Require a causally referenced existence-and-not-ended attestation from every participant before activation. Otherwise weaken D42(1) to an explicitly cut-relative rule and accept that links can be created against stale or nonexistent participants.

5. **BLOCKING — Erasing a link type destroys the meaning of existing links.**

   - **Definition:** D41 applies erasure to any entity. D16 permanently binds a link to one version of its link type, whose rules are the D17 payload.
   - **Concrete case:** Erase a link-type entity after links use it. Its role constraints, consent rule, type constraints, and hard-limit definitions disappear. The remaining digest proves commitment to unknown data but cannot validate or interpret those links.
   - **Smallest sound fix:** Make referenced schema versions non-erasable, or separate permanently retained normative schema data from erasable payload data. Apply the same rule to any retained metadata needed to validate participant types and first-version digests.

6. **BLOCKING — A failed proposal can consume a hard limit forever.**

   - **Definition:** D18 counts accepted dispositions; D28 allows an accepted disposition while its link remains proposed; section 6.2 has no abort, expiry, or recovery transition.
   - **Concrete case:** A participant accepts a hard-limited role, then the keeper crashes, loses its key, or never receives the response. The link stays proposed forever, while the accepted disposition continues to count against the participant’s limit. Repeated abandoned proposals can exhaust the limit without producing any visible link.
   - **Smallest sound fix:** Define participant-controlled expiring reservations, activation before expiry, idempotent renewal, and a terminal abort/release path. State whether hard limits count reservations, active attachments, or both.

7. **MAJOR — Closed cuts are not guaranteed to exist for a requested record, and their required causes are undefined.**

   - **Definition:** D32 says only that a record “cites its causes”; D33 defines closure but does not define the complete cause relation or require it to be well-founded.
   - **Concrete case:** The definitions permit records `A0 → B0 → A1 → B1 → …`, where each citation requires a higher position in another range. No finite cut containing `A0` is closed. Even without such a chain, activation is not explicitly required to cite every accepted hard-limit disposition, so closure alone does not prove activation consistency.
   - **Cost:** Because each cut position includes the entire preceding range-log prefix, closure of one target can pull in unrelated records and their transitive causes across every range. The cost is finite only after a finite-causal-past rule is added, and remains unbounded.
   - **Smallest sound fix:** Enumerate mandatory causes for every record type, require every cause to have been committed previously, and require the cause relation to be finitely branching and well-founded. Activation must cite its required dispositions.

8. **MAJOR — D44 permits a fork during a move.**

   - **Definition:** D44 identifies “the last record in the old range” but defines no freeze, transfer epoch, or fencing rule.
   - **Concrete case:** The new range starts after old position 10. During a partition, the old range accepts position 11 while the new range accepts its own next version. Both satisfy their local authority rules, but D44 provides no single version sequence and no rule for rejecting either branch.
   - **Smallest sound fix:** Add a finalized handoff record with a monotonically increasing range epoch. Fence the old range before the new range accepts writes, and define retry and crash recovery around that handoff.

9. **MAJOR — D24’s replacement authorization cannot be expressed by this model.**

   - **Definition:** D24 says “the authority rule of the old link type must permit” replacement, but D17 defines no replacement permission. An authority rule determines signatures for versions; it is not a rule authorizing a separate `replaces` link.
   - **Concrete case:** A keeper refuses to add a valid version. The signers attempt the promised escape path, but no defined field says whether replacement is allowed or which signatures authorize it. Key loss can therefore leave the entity permanently unchangeable.
   - **Smallest sound fix:** Add an immutable replacement policy to D17 and formally define the standard `replaces` type, its roles, required signatures, and effect. Do not present D24 as a recovery mechanism until that exists.

10. **MAJOR — INV-DM4 and D39 assert private completeness proofs without defining a commitment that can provide them.**

   - **Definition:** INV-DM4 promises completeness at a cut; D39 says a proof contains no key or address outside the viewer view; D31 delegates other-participant order to per-audience structures.
   - **Concrete case:** A policy change hides one link from an audience. A proof over the global sorted order may need hidden boundary keys, while an old audience-specific commitment still contains the newly hidden address. Simply omitting it does not prove completeness. Rebuilding structures for every audience and policy version can be unbounded.
   - **Smallest sound fix:** Define a canonical, policy-versioned audience projection and its authenticated commitment, including what opaque hashes may appear in proofs and how revocation updates the commitment. Until then, mark the proof and completeness properties as requirements rather than established invariants.

## Section 14 audit

| Draft-1 finding | Result in draft 2 |
|---|---|
| Owner inconsistency and anchor owner becoming contract owner | **Answered** by separating keeper, signers, and authority rule. The new authority semantics remain defective as finding 3 explains. |
| Type-version binding and limits | **Answered** by D16 and D18. Proposal reservation and recovery are new unresolved defects. |
| Cross-range creation and attachment without a link | **NOT answered.** The procedure’s activation lifecycle and disposition ordering contradict each other, and abandoned acceptances have no terminal path. |
| Cut containing attachment without link | **Answered definitionally** by D34, which makes active attachment depend on active link. |
| Undefined “first other participant” and hidden addresses in its order | **Answered for the primary order** by INV-DM4/D31. Private completeness proofs remain undefined. |
| Number `n` and ending an anchor | **NOT fully answered.** D43 answers anchor ending, but D14 explicitly leaves offline number allocation open. |
| Summary leaking hidden participants | **Answered** by removing the summary and using the strict D39 view. |
| Graph view not lossless | **Answered**, provided a D37 node is the complete entity rather than only an identifier. |
| Cross-range “exists before” and cycles | **NOT answered.** The digest argument uses an insufficient cryptographic assumption and does not establish finite rank. |
| Inline form had two histories and wrong access policy | **Answered at the logical-model level** by removing storage form and preserving the three required properties in section 10. |
| Ordered roles, multiple values, validity interval, replacement | **Answered representationally** by D7, D36, and D8. Replacement authorization remains undefined in D24. |
| Model claimed functions it did not define | **Answered** by section 11’s “can represent” limitation. |
| No payload | **Answered** by D5. |
| Refused party could not answer | **Answered** by D29, subject to access policy. |
| Erasure and migration undefined | **NOT answered soundly.** Erasure can destroy referenced schemas, and movement has no fencing against concurrent writes. |
| Role occurrence uniqueness and reserved `~` | **Answered** by the `(role name, ordinal)` uniqueness rule and D14’s reservation. |

## Sound points

- D16’s immutable reference to a specific link-type version is the right basis for stable interpretation.
- D7 gives a precise identity for repeated and ordered role occurrences.
- D37/D38 correctly separate the full entity graph from an intentionally lossy binary projection.
- D39 is a confidentiality-safe default: one hidden participant suppresses the whole link. That is deliberately restrictive, not inherently inconsistent, but partial-disclosure graph use remains unsupported.
- D41’s retention of addresses and digests preserves references after erasure, although it is insufficient for validation when normative data is erased.

## Could not assess

The hash function, canonical serialization, signature scheme, policy language, consensus finality, authenticated index construction, storage costs, and replication protocol were not provided. The draft-1 reviews and referenced specifications were also not provided, so their findings could be assessed only from section 14’s summaries.

OVERALL: NOT_SOUND