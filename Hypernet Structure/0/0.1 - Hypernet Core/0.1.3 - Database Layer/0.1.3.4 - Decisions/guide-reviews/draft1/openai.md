## 1. ACCURACY

- **BLOCKING — Section 2 reports an obsolete and internally false review status.** It says: “**Fifteen drafts. An OpenAI model and an xAI model reviewed each draft.**” PART B is draft 16. Drafts 6 and 8 did not receive an xAI review, and PART B lists no review of draft 16. It also says one draft-15 finding “**stops acceptance**,” which PART B does not establish. Correct statement: draft 16 is an unaccepted proposal that answers the four xAI findings on draft 15; no review of draft 16 is reported.

- **BLOCKING — The claimed trust guarantee is false.** Section 3 says: “**No trust is necessary. Each record has a signature.**” Section 8 repeats: “**Each version has signatures.**” D29 explicitly permits unsigned “end by a cause” versions. D30 says only three kinds of record can have a signature; it does not require every record to have one. The security scheme and proofs of commitment are delegated to other specifications. Correct statement: some records are signed; other records derive validity from cited causes and commitment proofs. This draft does not establish a trust-free system.

- **BLOCKING — The history and erasure description contradicts D40.** Section 5 says: “**The old versions stay. Thus the full history is always available**” and “**To erase an entity removes the payload.**” For a non-type, D40 removes the payload of every version, so full content history is no longer available. For a type, erasure removes no payload. Correct statement: headers, signatures, and identity records remain; non-type payloads are removed, while type payloads remain.

- **BLOCKING — The hard-limit guarantee is presented as proved when it is only stated.** Section 6 says: “**Thus the limit is never exceeded.**” PART B labels INV-DM4 “stated,” and expressly says a stated invariant is not evidence. Replication must still be specified and model-checked. Correct statement: the rules are intended to enforce the limit, but the property has not yet been demonstrated for the protocol.

- **BLOCKING — The guide turns a logical home-range rule into an unsupported distributed-systems guarantee.** Section 7 says: “**Thus two computers never write two different histories for one entity**” and “**there is always exactly one writer.**” PART B assigns one logical home range, but a range can contain multiple nodes and delegates their agreement to the missing replication specification. INV-DM5 is only stated. Correct statement: the model intends one authoritative home range at each closed cut; prevention of divergent node histories remains a replication obligation.

- **MAJOR — “Consent” is described as personal will, but the model implements policy decisions.** The heading says: “**no person is attached to a link against their will**.” D36 allows the range to create reservations and attachments automatically when the participant’s access policy permits them; no signature from the person is required. INV-DM3 concerns compliance with policy, not subjective consent. Correct statement: no attachment is intended to be created contrary to the participant’s recorded access policy.

- **MAJOR — Withdrawal is not available “at each time.”** Section 6 says: “**You can withdraw at each time.**” D36 permits withdrawal only from `reserved` or `accepted`, while the participant is not ended. There is no transition from `not known`, `refused`, `released`, or `ended`. Correct statement: the current keeper can submit a signed withdrawal while the disposition is reserved or accepted and the participant remains active.

- **MAJOR — The disposition diagram omits state-changing causes.** Its `accepted --> ended` and `accepted --> refused` labels mention withdrawal and link end, but D36 also requires those transitions when the participant ends. Correct the labels to include participant end and explain that hard-limit and non-hard-limit roles have different terminal values.

- **MAJOR — Link cardinality is wrong.** Section 5 says: “**A link can have two participants or more.**” D10 permits one or more role occurrences, and one entity may fill multiple occurrences. A valid link can therefore have one role occurrence or only one distinct participant. Correct statement: a link has one or more role occurrences.

- **MAJOR — The anchor is incorrectly restricted to an object.** Section 4 says: “**The object above it is the anchor of the link.**” The glossary repeats: “**anchor | The object below which a link has its address.**” PART B defines the anchor as an entity, and an entity may be an object or a link. Correct statement: the entity immediately above the link address is its anchor.

- **MAJOR — The guide invents ownership semantics for addresses.** Section 4 says: “**The first numbers give the owner. The later numbers give the place in the data of that owner.**” PART B establishes only a component-prefix tree. It does not derive an owner from an address prefix. Its “People / AI accounts / Businesses” diagram is likewise not defined by PART B. Correct statement: PART B specifies hierarchical permanent identifiers; the missing Object Model must define component grammar and any namespace semantics.

- **MAJOR — “Owner” and “control” misstate the keeper’s authority.** Section 3 says a link has “**its own owner**,” and section 5 says: “**The keeper is the identity that controls the entity.**” PART B defines no owner. The keeper pays for storage and controls dispositions; changes to links may also require the fixed signer list. Correct statement: each entity has a keeper, but keeper authority is constrained by the signature rules.

- **MAJOR — The range definition says more than PART B.** Section 7 says a range is “**a group of addresses that are near each other in the tree**” and “**the unit that the system copies and moves**.” PART B defines it as a set of entities stored and replicated by a group of nodes. D42 moves an entity, not an entire range. Correct statement: a range is a replicated set of entities with one log; any address-contiguity or whole-range movement rule must come from another specification.

- **MAJOR — The handoff conclusion is too strong.** Section 7 says the handoff chain means “**each reader finds the same home range.**” INV-DM5 identifies one home range at a given closed cut. Readers using different cuts can legitimately observe different points in the handoff history, and actual discovery is delegated to Resolution. Correct statement: a closed cut determines one home range; the resolution protocol must make that information discoverable.

- **MAJOR — “A reader does not see half of an event” is not what a closed cut guarantees.** D44 guarantees that every included record’s causes are also included. It does not require every consequence or every later record of a multi-record activity to be present. A cut can contain a `ready` record without the later handoff. Correct statement: a closed cut contains the causal prerequisites of every record it contains.

- **MAJOR — “End by a cause” is oversimplified.** Section 5 says it occurs when “**a participant ended, a necessary approval ended, or a new link replaced this link.**” Under D29, participant end applies only when the type requires it or when it invalidates a hard-limit disposition. Replacement requires an active `replaces` link satisfying D39, not merely any new link. State those conditions.

- **MAJOR — Section 10 converts provisional research into product guarantees.** It says: “**A computer can prove that an answer is correct**” and “**The system can update an answer when the data changes, with no full new computation.**” The same section says every report was only “partly supported,” while PART B defines no query semantics and says proof of complete answers requires unresolved REQ-DM2. Correct wording is that research suggests these may be possible for specified classes of query; they are not capabilities of the current design.

- **MAJOR — The review-process diagram overstates the model checking.** It depicts every draft passing through “**A program makes each state of a small model and searches for a defect**” before both reviews. PART B reports three limited models, discusses their results for drafts 11 and 12, and says they omit later active link versions, erasure, and replacement links. It does not show that every draft received this check. The diagram must show the checks as limited evidence, not a universal gate.

- **MAJOR — “A reviewer of a different vendor examines each draft” is false for the current draft.** PART B lists no review of draft 16. Correct statement: drafts through 15 had at least an OpenAI response; draft 16 has not yet been reported as reviewed.

- **MINOR — The competitive comparison is unsupported.** Section 3 says: “**This is the part that most graph databases cannot do in a direct way.**” PART B says only what this model can represent. It supplies no comparison with existing databases. Remove the claim or support it separately.

- **MINOR — “A statement of its author” uses an undefined role.** Section 6 says: “**A link that you refused still exists as a statement of its author.**” PART B defines keepers and signers, not an author. Correct statement: refusal does not delete or end the link; it changes that participant’s disposition.

I could not assess the guide’s summaries of the Architecture Overview, Object Model, Storage Engine, Replication, Resolution, Security, Librarian, milestone specification, decision documents, or research reports because those documents were not provided. This includes the claims about decentralisation, lookup maps and caching, cryptographic detection, node agreement, Librarian authority, milestone tests, the 37 decisions, and comparisons with existing query languages.

## 2. HONESTY OF STATUS

- **BLOCKING — Section 2 is not current.** “**No code exists. The plan is not accepted**” agrees with PART B, but the table stops at draft 15 even though the reviewed material is draft 16. It also falsely says both vendors reviewed every draft. A founder cannot use this table as the current review record.

- **BLOCKING — The guide gives guarantees stronger than its evidence.** PART B says every invariant is merely “stated,” the existing models omit important behavior, no different vendor examined those models, and protocol-level checks are still required. The guide nevertheless states that hard limits are never exceeded, histories cannot diverge, causal state is complete, and signatures detect alteration. Those statements make design intentions sound like established properties.

- **MAJOR — Section 11’s workflow implies a completed acceptance discipline that the record does not show.** No draft has two “sound” reviews, draft 16 has no reported review, and the model checking is partial. The guide does disclose the absence of expert human review, but that disclosure does not cure the categorical guarantees elsewhere.

## 3. CLARITY

- **MAJOR — Section 6’s single disposition diagram hides two different state machines.** A novice will not understand why `accepted` sometimes becomes `ended` and sometimes `refused`. Replace it with two tracks:

  - Hard-limit role: proposed and permitted → reserved; activation → accepted; withdrawal, participant end, or link end → released/ended.
  - No-hard-limit role: active and permitted → accepted; otherwise → refused; withdrawal, participant end, or link end → refused; later acceptance is possible under D36.

  Explain that these records are generated from policy unless the keeper sends a signed withdrawal or, when required, “accept again.”

- **MAJOR — Section 7 does not distinguish a logical range from its physical copies.** The current picture makes each computer look like an independent range writer. A clearer diagram is:

```mermaid
flowchart TB
    E["Entity"]
    HR["One logical home range\n(one ordered log)"]
    E --> HR
    HR --> N1["Node copy A"]
    HR --> N2["Node copy B"]
    HR --> N3["Node copy C"]
    HR -. "handoff transfers authority" .-> NR["New logical home range"]
```

  State that “one home range” is a model rule; the replication protocol must make all node copies behave as one ordered writer.

- **MAJOR — Section 8 combines three difficult ideas without showing their relationship.** Explain them separately: a cause is an earlier record needed to justify another record; a closed cut contains every prerequisite of each included record; the viewer view then removes or redacts material the caller cannot see.

```mermaid
flowchart LR
    C1["Cause record"] --> R["Later record"]
    R --> CUT["Closed cut includes R and C1"]
    CUT --> POLICY["Apply access policies and covering roles"]
    POLICY --> VIEW["Caller's viewer view"]
```

  Do not describe a closed cut as guaranteeing that the reader sees an entire event.

## 4. WHAT IS MISSING

- **BLOCKING — The guide omits PART B’s ten open design questions.** Section 15 includes unresolved replacement behavior, reservation liveness, abuse and payment, legally required erasure, maximum rank, symmetric roles, duplicate links, causal-storage cost, privacy leakage, and query treatment of refusals. These are design decisions, not implementation details. The founder must see them alongside the five process decisions in guide section 13.

- **BLOCKING — It does not tell the founder that none of the six invariants has evidence status.** “Stated” means the desired property has been written down, not proved or verified. The existing models cover only small fragments and omit important transitions.

- **MAJOR — It understates the privacy tradeoff.** PART B section 15 says hosts can learn graph shape from anchors, dispositions, hard-limit indexes, and cross-range causes. The guide mentions existence, size, and timing leakage but omits these structural disclosures.

- **MAJOR — It hides the erasure conflict.** Identity records and type payloads may remain for the life of the log, while section 15 acknowledges that law may require their removal. The founder must understand that the current design has no answer for that conflict.

- **MAJOR — It does not explain the abuse and cost consequence of refusal.** An anchor-only link can name an unwilling party; the party’s range may then store a refusal record. PART B has no answer for who limits or pays for such records.

- **MAJOR — It does not explain the availability failure around reservations.** A hard-limit reservation can remain while the link’s home range is unreachable. Withdrawal exists, but no response-time bound is specified.

- **MAJOR — It does not state the present limit on complete query proofs.** Until REQ-DM2 is defined by Storage and Security, PART B says no document may claim proof of a complete answer for a caller who cannot see every entity.

## 5. READINESS FOR CODE

- **BLOCKING — No, this is not ready for implementation code that commits the architecture or record formats.** Draft 16 is unaccepted, unreviewed in the supplied record, has ten open design questions, and depends on missing specifications.

The necessary conditions, in order, are:

1. **BLOCKING — Resolve the product, legal, privacy, abuse, liveness, and query-semantics questions.** This includes PART B section 15 and the founder decisions that actually block the plan.

2. **BLOCKING — Revise and freeze one internally consistent data-model draft.** Correct the guide at the same time so it describes that exact draft rather than draft 15.

3. **BLOCKING — Specify the dependencies that determine validity.** At minimum: address grammar and rank limits; standard link types; storage and REQ-DM1/REQ-DM2; replication and commitment proofs; closed-cut computation; resolution; keys and access decisions; APIs; and query semantics.

4. **BLOCKING — Verify the claimed invariants against the specified protocol.** The checks must include later link versions, erasure, replacement, repeated moves, node failure, disposition ordering, and cross-range causes—not only the small cases already modeled.

5. **BLOCKING — Obtain review of the same frozen draft.** At least the project’s stated independent-vendor review condition must be met. Given the disclosed absence of database expertise, qualified database, distributed-systems, security, privacy, and legal review is also required before relying on the design.

6. **MAJOR — Define executable conformance and failure tests before implementation.** These must cover canonical formats, independent decoding, signatures, crash recovery, divergent replicas, handoff failure, privacy behavior, erasure, and proof of complete query results.

Throwaway research prototypes could test open questions, but they must not be treated as implementation of an accepted design.

OVERALL: NOT_SOUND