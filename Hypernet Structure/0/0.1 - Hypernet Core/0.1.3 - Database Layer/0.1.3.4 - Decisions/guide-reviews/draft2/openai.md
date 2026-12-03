## 1. Accuracy

### BLOCKING — The guide misstates who authorizes a link

Section 6.1 says:

> “Who must sign to make the link active is a different gate. The link type gives it: only the keeper of the anchor, or the keeper of each participant, or the keepers of named roles.”

The activation diagram similarly says:

> “activate (signers sign…)”

This collapses two separate rules in Part B:

- D25 determines the fixed list of eligible signers.
- D27 determines how many of those signers must sign an active version.

A type can list every participant’s keeper as a signer but require only one signature. For the “named roles” rule, D25 also adds the link’s first keeper; the guide omits that signer. Ending is different again: under D28 the default is any one signer, not “signers” generally.

This bites whenever the founder evaluates whether named parties actually consented. The guide currently implies stronger consent than the model guarantees.

Smallest sound fix: explain the two steps separately and change the diagrams:

1. The consent rule fixes the signer list when the link is created.
2. The signature rule says how many members of that list must sign each active version.
3. The end rule separately controls ending.
4. For named roles, the list also contains the link’s first keeper.

### MAJOR — The disposition diagrams omit the “participant is not ended” condition

The hard-limit diagram says:

> “not_known --> reserved : link is proposed, policy permits, count is below the limit”

The no-hard-limit diagram says:

> “not_known --> accepted : link is active and policy permits”

Part B D36 requires in both cases that the participant is not ended. It also requires this for `refused --> accepted`.

This bites when a link names an ended participant: the diagrams permit reservation or acceptance where D36 requires refusal or no transition.

Smallest sound fix: add “participant is not ended” to all three transition labels.

### MAJOR — The explanation of temporary disagreement lacks the required cut distinction

Section 5.3 says:

> “Thus a link can have an active version and not be in force, for a time, until its home range adds the version ‘ended’. For that time, two honest computers can give different answers.”

Under D39, the link stops being active at the cut where the relevant disposition, participant end, or replacement makes a condition false. The later `ended` version is not what first makes the logical answer change. Different answers are supported when readers use different closed cuts; the model does not say that two evaluations of the same caller and same cut may disagree merely because the `ended` version has not yet been written.

Smallest sound fix: say that readers at different closed cuts can disagree, while at a given cut D39 determines the answer even before the home range records the resulting `ended` version.

### MAJOR — Section 8 asserts privacy behavior that Part B does not define

Section 8.2 says:

> “A computer that holds your data can see that the data exists, its size, and when it changes. A reader who got a copy keeps that copy after you erase the original.”

Part B supports the listed graph-shape and metadata leaks in section 15, item 9. It does not define host visibility of content, size or change timing, nor the behavior of copies already disclosed to readers. Those may be realistic limitations, but they are not results of this formal model.

The sentence also says:

> “Section 12 gives the list.”

Section 12 does not list size, timing or retained reader copies.

Smallest sound fix: distinguish what Part B establishes—the specific graph-shape and metadata leaks—from additional privacy assumptions that the storage and security specifications must resolve.

### MINOR — The handoff diagram assigns “home range” at the wrong moment

The last step of the section 7.2 diagram says:

> “Holds the handoff and its causes. Now it is the home range.”

D42 says the new range becomes the home range immediately after the old range commits the handoff. It cannot add records until it holds the handoff and causes. During that interval it is already the home range but is not yet able to write.

Smallest sound fix: after the handoff, label the new range “home range, but not yet permitted to write”; after receipt, label it “permitted to write.”

### MINOR — The model-coverage description is imprecise

Section 2 says:

> “They do not contain later versions of a link…”

Part B says the models do not contain link versions “after the first active version.” The models may therefore include proposed and first-active versions.

Smallest sound fix: use Part B’s exact boundary: “no link versions after the first active version.”

Assessment limit: I could not check the sections that summarize the Object Model, Architecture Overview, storage, replication, resolution, security, Librarian, research reports, milestone specification or founder-decision document because those documents were not provided. I also could not verify STE compliance or repository contents.

## 2. Honesty of status

Section 2 accurately reports Part B’s review status: draft 17 is a proposal, unaccepted and unreviewed; draft 16 received two “sound after changes” results with the same three findings; no single draft has two “sound” results; and all six invariants remain merely “stated.” The guide also plainly says that it and the data model are unreviewed in their current drafts.

### BLOCKING — The acceptance diagram omits Part B’s mandatory model-checker gate

Section 11 shows:

> “No, from the two reviews, for the same draft” → “The panel accepts”

The only model-checking path is marked:

> “for some drafts only”

Part B section 1 instead says:

> “A model checker must check the state tables of sections 5 and 7 … before a person approves this document.”

Two no-finding AI reviews are therefore not sufficient under Part B’s own approval condition. Section 13’s request for broader future model examination does not repair the acceptance diagram.

This gives the founder more confidence than the stated approval rules support.

Smallest sound fix: put a mandatory same-draft model-checking gate between review and acceptance, and make failure return the draft to the author.

### MAJOR — The guide claims more model runs than Part B records

Section 11 says:

> “They ran on the rules of drafts 6, 7, 10, 11 and 12.”

Part B only states that the third model found the draft 11 defects and found no violation under draft 12’s rules. It does not record runs against drafts 6, 7 and 10.

This expands the apparent testing history. The repository may contain that evidence, but it was not provided.

Smallest sound fix: either cite the specific run records or limit the statement to the draft 11 and 12 runs established by Part B.

I could not assess the claimed 2026-11-29 readiness opinions in section 13, the country/vendor count, the absence of human review, or the milestone acceptance tests because their source reviews and specifications were not provided.

## 3. Clarity

### MAJOR — Links, attachments and dispositions remain too abstract

A nontechnical reader is likely to miss that making a statement and accepting it as attached are separate events, potentially decided at different homes.

A clearer explanation is:

> A link is a statement that continues to exist even if every named party rejects it. Each named participant’s home separately records whether that statement counts as attached to that participant. A refusal removes the attachment, not the statement.

```mermaid
flowchart LR
    L["Link: Anna wrote Report<br/>(independent statement)"]
    A["Anna's home<br/>accepted"]
    R["Report's home<br/>refused"]
    L --> A
    L --> R
    A --> AA["Shown as attached to Anna"]
    R --> RR["Not shown as attached to Report"]
```

### MAJOR — “Closed cut” is not explained as a cross-log snapshot

The existing pipeline makes a cut look like another processing stage. It is actually a coordinated boundary across every range log.

A clearer explanation is:

> A cut chooses how far to read in each range’s log. It is closed only when every record included by those choices also includes all the earlier records it depends on.

```mermaid
flowchart TB
    A1["Range A: record 1"] --> A2["Range A: record 2"]
    B1["Range B: cause 1"] --> B2["Range B: cause 2"]
    B2 -. "record A2 depends on this" .-> A2
    C["Closed cut includes A2<br/>only if it also reaches B2"]
```

### MAJOR — The handoff explanation hides the no-writer interval

“Home range” and “can currently write” are treated as the same thing, although D42 separates them.

A clearer timeline is:

```mermaid
sequenceDiagram
    participant O as Old range
    participant N as New range
    N->>N: Record ready
    O->>O: Commit handoff
    Note over O,N: New is now home; old cannot write; new cannot write yet
    O-->>N: Deliver handoff, causes and proofs
    Note over N: New may now add records
```

This makes the temporary loss of write availability explicit.

## 4. What is missing

### BLOCKING — The founder is not told that Part B contains an ungrounded cryptographic guarantee

D8 says that a party missing some identity leaves:

> “can not test a guess of a hidden leaf against the digest.”

But Part B does not define the hash function or random-value length; section 14 delegates them elsewhere. The guide does not disclose that this confidentiality claim depends on choices that have not been specified or reviewed.

Smallest sound fix: present D8 as a requirement to be established by the object/security specifications, not as an existing guarantee.

### MAJOR — The signer list is permanent even when keepers change

D25 says the signer list “does not change.” D31 says changing a participant’s keeper does not update that list, while the new keeper does control that participant’s dispositions.

The founder must understand this split: an old identity can remain authorized to sign link versions after it stops being the participant’s keeper, while the new keeper controls acceptance and withdrawal.

Smallest sound fix: add this explicitly to section 6.1 and identify it as a governance/security decision.

### MAJOR — Policy changes are not retroactive

Under D36, an accepted disposition does not become refused merely because a later access-policy version would reject it. It changes only through withdrawal, participant end or link end. Conversely, a previously refused no-hard-limit disposition may later become accepted.

The guide’s general references to “your policy” do not tell the founder that existing attachments are not continuously recomputed from the latest policy.

Smallest sound fix: state that each disposition records the policy version used and that changing policy does not automatically revoke an existing acceptance.

### MAJOR — Some links can name an address where no object exists

Section 5.2 says:

> “A participant can be an object or a different link.”

D14a and D16 permit a narrow additional case: an `any object` role with no hard limit can name an object address at which no object exists. D48 then places an address-only node in the graph.

This affects abuse, storage and later creation of an object at that address.

Smallest sound fix: explain the exception and its restrictions.

## 5. Readiness for code

### BLOCKING — The project is not ready for product code, record formats or architecture-fixing implementation

The material supports only disposable experiments directed at open questions. The required conditions, in order, are:

1. Resolve the ten formal-model questions, especially replacement liveness, reservation timeout, abuse cost, erasure, rank and query semantics.
2. Correct the authorization, handoff, disposition and evidence errors in this guide, and revise the formal model where unresolved guarantees such as D8 require it.
3. Run the mandatory model checker on the same candidate draft. It must cover sections 5 and 7 and include post-activation link versions, replacement and erase—not merely the current reduced models.
4. Obtain the project’s required same-draft reviews on that candidate. Review results from different drafts cannot be combined.
5. Rewrite the object, link, storage, replication, resolution, security and API specifications against that exact model. Define record formats, cryptography, access-policy decisions, commitment proofs, closed-cut computation and failure behavior.
6. Specify REQ-DM1 and REQ-DM2, the query algebra/language and which queries operate on links, attachments, visible state or history.
7. Check INV-DM2 through INV-DM6 against the actual replication protocol, including moves, failures, retries and unavailable ranges.
8. Obtain independent human review in distributed systems, database correctness, security, privacy and applicable erasure law.
9. Have the founder accept and sign the resulting M0 plan. Only then should implementation of durable formats or product behavior begin.

OVERALL: SOUND_AFTER_CHANGES