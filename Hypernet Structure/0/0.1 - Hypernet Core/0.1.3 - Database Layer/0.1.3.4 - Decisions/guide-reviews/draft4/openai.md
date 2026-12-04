## 1. ACCURACY

1. **MAJOR — The closed-cut diagram is explained backwards.**

   Quote: “A cut with record 2 of range A and without record 2 of range B is not closed.”

   The diagram shows B2 citing A2. Therefore the invalid cut is one containing B2 but not A2. A cut containing A2 without B2 may be closed. Reverse the sentence or reverse the dashed arrow.

2. **MAJOR — The hard-limit count omits the link-type dimension.**

   Quote: “the home range counts the links … for that participant and that role name.”

   D37 counts separately for each combination of participant, link type, and role name. Links of other link types do not consume this limit. The sentence should explicitly include “the same link type.”

3. **MAJOR — The guide claims a determinate answer where draft 17 does not yet define one.**

   Quote: “At one closed cut … these conditions give one answer.”

   Part C shows that this is not yet guaranteed: the rank check is absent from the commit conditions, the domain and zero position of cuts are undefined, and replacement evaluation can fail. Correct statement: “The design intends these conditions to give one answer after the rank, cut, and replacement defects are corrected.”

4. **MINOR — The link-change diagram omits an additional condition.**

   Quote: `active --> active : change (the signature rule)`

   For a change of keeper, D31 additionally requires signatures from the current and new keepers. The surrounding prose gives this rule, but the diagram presents the signature rule as the complete condition. Add “and D31 for a keeper change.”

5. **MINOR — Disposition changes do not all come “from the policy.”**

   Quote: “The home range makes each change by itself, from the policy, with two exceptions: a withdrawal, and ‘accept again’…”

   Many automatic changes come from link activation, link end, or participant end, not from policy evaluation. Better: “The home range deterministically records automatic changes from the policy and cited entity state. Withdrawal and accept-again require keeper input.” Determinism itself remains subject to the D36a defect.

6. **MINOR — The first handoff has no earlier handoff to cite.**

   Quote: “Each handoff record cites the handoff record before it.”

   D42–D43 say it does so only “if there is one.” Say: “Each handoff after the first cites the preceding handoff.”

I could not check the summaries derived from the architecture overview, storage, replication, resolution, security, Librarian, research reports, milestone specification, model-run record, founder decisions, or earlier guide reviews. In particular, sections 8.1, 9, 10, parts of 11–14, and the phone/personal-mode claims depend on material not supplied.

## 2. HONESTY OF STATUS

**MINOR — Section 2 is substantially honest and accurate.** It correctly says that draft 17 is unaccepted, that its own status records reviews only through draft 16, and that the later reviews in Part C found seven findings, including three blocking findings. It also distinguishes stated invariants from evidence and says draft 4 itself is unreviewed.

The main confidence problem is not the status table but unqualified operational language elsewhere, especially “these conditions give one answer.” That converts an intended property into an apparent result despite the disclosed rank and cut defects. With the corrections above, the status presentation would be appropriately cautious.

## 3. CLARITY

1. **MAJOR — Named versions will remain opaque to a nontechnical reader.**

   Replace the present explanation with:

   > When one log uses an entity stored by another log, it cannot safely ask for “the latest” version. It uses the newest version for which it already has an authenticated copy, except when it is the entity’s current home, where its own post-handoff history takes priority. That selected historical version is the named version. Later updates do not rewrite the earlier decision.

2. **MAJOR — “Version state,” “in force,” and “attachment” still require too much cross-reading.**

   Use one example table:

   | Fact | Question | Example answer |
   |---|---|---|
   | Version state | What record did the link home last write? | Active |
   | In force | Does the statement count at this cut? | No: Anna withdrew a required reservation |
   | Attachment | Does Anna’s object currently accept it? | No |

   Then say explicitly: “These are independent facts. An active-version link can be out of force, and a link can remain a visible statement after every participant refuses it.”

3. **MAJOR — The closed-cut explanation is both difficult and currently reversed.**

   A simpler rule is:

   > A snapshot may include a record only if it also includes every record used as evidence for it.

   ```mermaid
   flowchart LR
       A2["A2: evidence"] --> B2["B2: uses A2"]
       Good["Valid snapshot: A2 and B2"]
       AlsoGood["Possibly valid: A2 only"]
       Bad["Invalid: B2 without A2"]
   ```

   Add that draft 17 still lacks position zero and a definition of which ranges belong to the snapshot.

## 4. WHAT IS MISSING

1. **MAJOR — Validation is not truth.** The guide should tell the founder directly that valid signatures, dispositions, and cuts establish structural validity and authorization—not that a link is factually true, unique, current, or agreed by its participants.

2. **BLOCKING — Bootstrap trust is unexplained.** Root types, root records, type-making roots, address grammar, hash choices, and the largest rank come from the absent object model. The founder is not told how an installation recognizes authentic roots or safely starts from an empty system.

3. **MAJOR — Migration is only a milestone label.** The old design embeds links inside objects, while the new design makes links entities. “Imported and shown equal” does not define identity preservation, link-address creation, history conversion, policy conversion, rollback, or what “equal” means.

4. **MAJOR — Erasure leaves more metadata than the guide emphasizes.** D40 retains every version’s keeper, access policy, state, header, signatures, and identity record. This is a material privacy and legal consequence, not merely evidence that an entity existed.

## 5. READINESS FOR CODE

**BLOCKING — No. Product code, record formats, and architecture-fixing prototypes should not start.** Only disposable experiments aimed at resolving an open question are defensible.

Conditions, in order:

1. Correct all draft-17 defects: D36a ordering, replacement signers, replacement ending, multiple witnesses, rank enforcement, and complete cut semantics.
2. Obtain two no-finding reviews of the same corrected draft.
3. Decide the open privacy, abuse, availability, replacement, erasure, rank, query, cost, and acceptance questions; define measurable acceptance criteria.
4. Specify roots and bootstrap, address and record formats, hashes, signatures, key loss/change, access-policy evaluation, and standard link types.
5. Specify replication under failure and hostile behavior, including log equivocation, recovery, handoff liveness, proofs, practical cuts, and personal mode.
6. Independently model-check the actual corrected rules and replication protocol, including later link versions, replacement, erase, moves, failures, and sections 5–9—not merely the old small models.
7. Rewrite and jointly review storage, resolution, security, query, API, migration, and Librarian specifications against this model.
8. Have independent database, distributed-systems, security, privacy, and legal specialists examine the result. Only then should the founder accept M0 and authorize durable formats or product code.

OVERALL: SOUND_AFTER_CHANGES
