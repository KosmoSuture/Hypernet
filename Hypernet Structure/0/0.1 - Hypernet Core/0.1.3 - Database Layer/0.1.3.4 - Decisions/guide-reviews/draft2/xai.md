The guide’s status table matches draft 17. The guide is still not something a founder can rely on. Two blocking problems: it freezes the wrong story about who signs, and section 13 turns two different “do not start” opinions into one agreed ladder.

## 1. Accuracy

**BLOCKING.** Section 6.1 says who signs in the present tense, as if the rule always meant the keepers now:

> “Who must sign to make the link active is a different gate. The link type gives it: only the keeper of the anchor, or the keeper of each participant, or the keepers of named roles.”

Draft 17 copies identities into the signer list once, at the first version, and that list does not change (D25, D31). A later change of keeper does not change who must sign. The new keeper of a participant controls that participant’s dispositions only. Cancel is different again: the current keeper signs, and no other signature is required (D24).

This bites at the first transfer of responsibility. The founder will expect the new owner to sign later changes. Draft 17 still requires the old identities on the frozen list (D27, D31).

The smallest fix is one sentence after the three rules: the type copies named identities at creation; that list stays; a new keeper does not join it; cancel is the current keeper alone.

**MAJOR.** The case with no hard limit shows an ended participant returning to “accepted”:

> `accepted --> refused : you withdraw, or the link ended, or your object ended`
> `refused --> accepted : link is active and policy permits (after a withdrawal: only if you sign "accept again")`

The same diagram’s edge into “accepted” from “not known” also omits that the participant must not be ended. D36 allows `refused` to `accepted` only when the participant is not ended. After the participant has ended, the answer stays “refused”. A hard-limit answer stops at “released” or “ended”, and D36 allows no change from either.

This bites when a founder treats “end the object” as reversible by policy. It is not.

The smallest fix is to delete the return into “accepted” for an ended participant, and to put “participant is not ended” on every edge into “reserved” or “accepted”. The replacement picture is in section 3 below.

**MAJOR.** Section 6 equates the reservation check with the invariant:

> “The home range counts the reservations before it permits a new one. The design intends that the limit is not exceeded. This is invariant INV-DM4.”

The glossary repeats the stronger claim: “a maximum number of links of one type for one participant, which the design intends to enforce.”

INV-DM4 is narrower. It counts links that are active at a closed cut (D39), and the ceiling is the largest hard limit among the type versions those links use, per role name, not one maximum for the type. The check that runs before a new reservation is D37, not INV-DM4. Section 6.1 already says the invariant permits the larger limit. That sentence is the one that matches draft 17.

This bites when a founder hears “the limit cannot be exceeded” and later finds two versions of one type, limits 1 and 3, with three links in force. INV-DM4, as written, permits that.

The smallest fix is to keep the section 6.1 sentence and replace the section 6 bullet and the glossary line with: D37 counts reservations and acceptances against the limit on that role in the type version the new link names; INV-DM4, status “stated”, bounds only links in force by the largest such limit.

**MAJOR.** Section 5.3 defines “in force” in a way draft 17 does not:

> “its version is active, each necessary answer is in force, the link is not replaced, and, if its type says so, no participant has ended.”

D39 item 2 is satisfied while the disposition is still the “reserved” record that the first active version cited. Acceptance is a later record (D36, `reserved` to `accepted`). Between those two records the link is already active under D39.

This bites in the gap after the link’s home has activated and before the participant’s home has written “accepted”. A builder who waits for “accepted” will disagree with the model.

The smallest fix is to replace “each necessary answer is in force” with the D39 item 2 sentence, including the cited reservation.

**MAJOR.** Section 5.1:

> “The keeper cannot do each thing alone.”

D24 lets the current keeper cancel with no other signature. D25’s rule “anchor only” puts only the link’s first keeper on the signer list, so that keeper activates alone. D28, when the type gives no end rule, needs one signer from the list, not every signer.

This bites when a founder adds extra signatures to cancel, or refuses an “anchor only” link because the named people have not signed. Section 6.1 already says those people need not sign. The section 5.1 sentence still forbids a case the model allows.

The smallest fix is to delete the sentence. State that cancel is the current keeper alone, and that “anchor only” has no other signer.

**MAJOR.** Section 8.2:

> “Each reader sees only what the access policies permit. The answer to a query is defined on what that reader can see.”

D46 is the policy check. D47 adds another gate: a link enters the viewer view only when every participant in a “covering” role is already in the view. A role marked “can be hidden” can be omitted, and the link is then marked “redacted”. One or more roles of every link type is covering (D17).

This bites when the link’s policy allows the reader and a covering participant’s policy does not. The reader does not see the link. The guide’s sentence says they do.

The smallest fix is the D47 rule in those two sentences, plus the word “redacted”.

**MAJOR.** Section 12:

> “Nothing limits the number of such links, and nothing says who pays.”

The first half matches open question 3. The second half does not match the term table in draft 17: the keeper is “the one identity that pays for the storage of an entity and controls its dispositions.” The same draft still asks who pays for the disposition records (section 15, item 3). The guide states one of those two sentences and drops the conflict.

This bites when the founder budgets, or writes a decision, on the belief that the model is silent. A one-line definition already assigns payment, and an open question takes it back.

The smallest fix is to quote both and say they are not reconciled.

**MAJOR.** Section 7.2:

> “The resolution specification must make the current home range possible to find.”

Draft 17 assigns the first home range of an object, derived from the address, to specification 0.1.3.3.5 (D22, section 14). It assigns the move protocol and the computation of a closed cut to replication, 0.1.3.3.4. At a closed cut, the handoff chain gives the one home range (INV-DM5, D42). I could not read 0.1.3.3.4 or 0.1.3.3.5. Inside draft 17, “where is it now” is not assigned to resolution.

This bites when the rewrite of the old specs puts the lookup in the wrong document and the other document never supplies it.

The smallest fix is to name replication for the current home at a closed cut, and resolution for the first home only.

**MAJOR.** Section 11:

> “They ran on the rules of drafts 6, 7, 10, 11 and 12.”

Draft 17 records a run on the rules of draft 11 (the third model found the two defects) and draft 12 (no violation). It does not record runs on drafts 6, 7, or 10. I could not read the folder `model-check/`.

This bites when a founder counts five drafts as checked. The specification itself supports two.

The smallest fix is to state only draft 11 and draft 12 until that folder is quoted.

**MINOR.** Section 4 lists this as a rule of the data model:

> “An address does not name a computer.”

Section 3 of draft 17 does not say that. D22 says the first home range of an object is computed from the address by specification 0.1.3.3.5. A move does not change the address (D42). The “full rules” pointer to section 3 also misses the link address, which is D20 in section 4.

The smallest fix is those two sentences, and a pointer to sections 3, 4.4, and 8.

**MINOR.** The life-of-a-link diagram labels the end transition “end (signers sign)”. D28, when the type gives no end rule, accepts one signer from the list.

The smallest fix is “one or more signers, as the end rule says; if it says nothing, one signer.”

**MINOR.** Section 5.1:

> “The access policy says who can read the entity.”

The same header field is what D36 and INV-DM3 consult before a reservation or an acceptance.

The smallest fix is to add that the participant’s access policy is also the gate for those two disposition values.

**MINOR.** Section 12’s “Other” cell says “two links of the same type on the same participants.” Open question 7 says the same link type and the same role map. The role map is role name, ordinal, and participant (D10).

The smallest fix is the phrase “same role map”.

**MINOR.** Section 5.3:

> “until its home range adds the version ‘ended’. For that time, two honest computers can give different answers.”

The split between “version active” and “not active under D39” is real. Draft 17 does not force the home range to be reachable, and it gives no time bound (section 15, items 1 and 2; the caution under D39).

The smallest fix is to add that if that home never writes, the disagreement stays.

What I could not check against the named documents, because they were not in the material: the thirteen older specifications and the claim that they store a link inside an object; the architecture overview; storage; replication 0.1.3.3.4; resolution 0.1.3.3.5 and the three maps in section 8.1; the Librarian specification 0.1.3.3.10; the object-model claim that the first address parts already mean people, AI accounts, and businesses; research reports 0.1.3.1.7 through 0.1.3.1.16 and the result “partly supported”; the milestone tests in 0.1.3.3.9 section 5; founder-decision document 0.1.3.5 (the count 37, and FD-1, FD-3, FD-4, FD-6, FD-7); the review files and the model-check folder; the sentence that no person with the relevant knowledge has examined the plan; “three vendors, all from one country.”

Section 2’s review history, the six “stated” invariants, the limits of the three models, and the ten open questions match what draft 17 says about itself. I did not re-prove the three text repairs in section 16 of draft 17. The cited sentences in D44, D29 case 3, and D36a are present.

## 2. Honesty of status

Section 2 states the status correctly, given what draft 17 says about its own reviews. Draft 17 is a proposal, not accepted. Drafts 6 and 8 had an OpenAI review only. Draft 15 was “sound” from OpenAI only. Draft 16 was “sound after changes” from both, on the same three defects. Draft 17 is unreviewed. No draft is “sound” from both. Invariants are “stated”. The models omit later link versions, erase, and replacement. That is the part of draft 1’s failure that draft 2 repaired. The caution in section 1 matches the status “stated”.

A founder still gets more confidence than the evidence supports.

**BLOCKING.** Section 13 says the two reviews on 2026-11-29 gave one set of conditions, and the flowchart is that set:

> “The OpenAI review said: not ready for code that fixes the architecture or the formats of records. It permits small experiments that answer an open question, if nobody treats them as the product. The xAI review said: do not start; a first program for the format of records would fix decisions that are open. The two gave the same conditions, and the picture below gives them.”

Those two summaries are not the same conditions. The picture has no branch for a disposable experiment, and it has no step for the gate draft 17 sets in its own section 1: a model checker must check the state tables of sections 5 and 7 before a person approves the data model. I could not read the review files. The contradiction is inside the guide.

This bites when a founder treats the ladder as a joint verdict and starts the long rewrite it orders.

The smallest fix is to delete “the two gave the same conditions.” State the two opinions as two opinions. Put the section 5 and 7 model check, on models that include replacement, erase, and later versions, before any acceptance of the data model.

**MAJOR.** The extra model-check drafts in section 11, already quoted above, make the computer evidence look wider than draft 17 records.

**MINOR.** Section 7.2:

> “Thus the moves of one entity make one chain. At one closed cut, the chain gives one home range.”

That is the argument for INV-DM5. Draft 17 still marks INV-DM5 “stated” and says a stated property is not evidence. There is no replication protocol to test it against.

The smallest fix is to attach “INV-DM5, status stated, not shown for a protocol.”

## 3. Clarity

These three will lose a reader who does not already know the field.

**MAJOR.** Sections 3 and 4 use arrows for two different relations. In section 3, an arrow is a role: the link names that entity. In section 4, an arrow is the address tree: the link’s name sits under its anchor. The anchor is often not a participant (D23). A link can name another link without living under that link’s address.

Use one picture that keeps the two relations apart:

```mermaid
flowchart TB
  subgraph tree [Where the name sits]
    Anna["Object Anna, address 1.1.5.42"]
    Wrote["Link wrote, address 1.1.5.42.~9f3a"]
    Anna --> Wrote
  end
  subgraph says [What the link says]
    W["Link wrote"]
    A["Anna"]
    R["Report, a different object"]
    W -- "role author" --> A
    W -- "role work" --> R
  end
```

Anna is the anchor of “wrote” and is also named as author. The report is named and is not the anchor. A later link can name “wrote” as a participant while its own address sits under some other anchor. The address of that later link is not `1.1.5.42.~9f3a.~something` unless “wrote” itself is the anchor.

**MAJOR.** Section 6 asks a new reader to hold five answers and two machines. “Refused”, “released”, and “ended” all mean “this participant is not attached,” for different reasons, and one of them comes back. The case 2 return is also the false edge in the accuracy finding above.

Replace both diagrams with this, and the four sentences under it:

```mermaid
stateDiagram-v2
  [*] --> not_known
  not_known --> reserved : hard limit, link still proposed, policy permits, count under the limit, participant has not ended
  not_known --> accepted : no hard limit, link active, policy permits, participant has not ended
  not_known --> refused : anything else
  reserved --> accepted : link is active and cites this reservation, participant has not ended
  reserved --> released : withdrawal, or the link ended, or the participant ended
  accepted --> ended : hard limit, and withdrawal, or the link ended, or the participant ended
  accepted --> refused : no hard limit, and withdrawal, or the link ended, or the participant ended
  refused --> accepted : no hard limit, link active, policy permits, participant has not ended
```

“Reserved” means a seat is held and the link is not yet active. “Accepted” means attached. “Refused” means not attached. On a hard limit, “refused” never changes. “Released” and “ended” mean the seat was given up. They never change. If the participant has ended, the answer does not become “accepted” again. A withdrawal and “accept again” need the keeper’s signature. The home writes the other rows from the rules. A refusal does not delete the link.

**MAJOR.** “Closed cut” arrives as a box in a pipeline. The pipeline does not show why two readers disagree, which is the point of sections 5.3, 7.2, and 8.2.

A closed cut is one snapshot. If the snapshot contains a record, it also contains every record that one cites. It can omit what happened later. Reader A can hold the “ready” record and not the handoff. Reader B can hold both. Both snapshots are valid. They name different homes.

```mermaid
flowchart TB
  subgraph A [Reader A snapshot]
    R1["ready"]
  end
  subgraph B [Reader B snapshot]
    R2["ready"]
    H["handoff, which cites ready"]
  end
```

“Cause” means a record this record cites. A root record cites none (D43). The snapshot does not mean the latest event has arrived.

## 4. What is missing

**BLOCKING.** The signer list is copied once and does not follow the keeper. That is the accuracy finding above. It is absent everywhere else in the guide, including the glossary entries for “keeper” and “link”. A founder who remembers only “the keeper controls the entity” will govern the system wrongly. The same gap covers keeper transfer: the current keeper and the new keeper both sign that version, and the old signer list still applies (D31).

**BLOCKING.** Section 14 asks the founder to decide FD-6, whether a party other than the keeper can open “sealed” data at any time. The guide never says what, in this model, is sealed. The only mechanism of that kind in draft 17 is D8: the identity digest is a hash tree, every leaf includes a random value, the home range holds every leaf, and a party who holds some leaves cannot test a guess of a hidden leaf. Payloads are not given that treatment. Section 8.2 and section 12 already say a host sees existence, size, timing, and the shape of the graph. I could not read 0.1.3.5, so I could not check that FD-6 means D8. As the guide stands, the decision is undefined.

**MAJOR.** D6a is the rule that makes “current” safe to implement, and the guide does not contain it. Across ranges, a record cites a named version. That version can be older than the latest version at the entity’s home. A later version does not make the record invalid. Separately, D24 allows an active version to be committed from a reservation even if a withdrawal has already happened; the version stays valid as a version, and D39 then says the link is not active. A founder who assumes every record uses the latest version will not understand the disagreements the guide does mention.

**MAJOR.** Draft 17 section 11 allows storage to keep a small link in a compact form near its anchor. It must still keep the link’s own version sequence, apply the link’s access policy rather than the anchor’s, and apply REQ-DM1 to dispositions. The guide never states those three conditions. This redesign exists because a link was a record inside an object. A storage rewrite can put it back.

**MAJOR.** Several words the guide uses as if they were settled mechanisms have no rules in this material.

- “Policy permits” needs an access-policy language. Draft 17 does not define one (section 1, D46).
- A signature needs key loss and key change. Those are assigned to 0.1.3.3.6 and are not here (D30).
- A phone that is offline is “personal mode”: a device of the keeper is part of the home range, and agreement is assigned to 0.1.3.3.4, which the guide says must be written again (D21). Section 3’s first aim does not say the offline rule is missing.
- There is one disposition sequence for a participant and a link, even when that participant fills several roles (D33). Hard limits are counted per role name (D37).
- An object is born “active”. A link is born “proposed” (D5). A role may name an object address where no object exists only when the role says “any object” and has no hard limit; the only legal first answer is “refused” (D14a, D16, D36).
- A type is an entity. Its payload is the rule other records use, and an erase record does not remove it (D18a, D40). The guide states the exception and does not state that writing a type writes rules into the log for the life of the log.

**MAJOR.** Section 13 points at specification 0.1.3.3.9 section 5 as the test for the end of each milestone, and it says that specification was written before this data model. The guide does not say those tests cannot be the tests for draft 17 until they are written again. I could not read 0.1.3.3.9.

## 5. Readiness for code

No. From this material only, code that chooses formats, hashes, signatures, policy, or storage layout would freeze decisions that are still open, and it would freeze them from a data model that no two reviews have called sound.

Conditions, in this order:

1. Both reviewers read draft 17, the same text, and both results are “sound”. The three answers in section 16 are the author’s answers. They are not a review. No earlier draft has “sound” from both.
2. The founder accepts, or the model changes, the rules the guide gets wrong or omits: the signer list is frozen; the cited reservation already counts; INV-DM4 is the weak cut condition; ending a participant does not reverse; the keeper definition and open question 3 disagree on who pays. Then decide the open questions that change the bytes or the right to write: largest rank; the five privacy channels in section 15 item 9; erasure of identity records and type payloads when a law requires it; a bound on unwanted links and who pays for the refusal rows; behaviour when a home range never writes the end or the replacement; whether one role map may occur twice; the access-policy language; key loss.
3. A model check of the state tables in sections 5 and 7, by someone other than the author, with later link versions, erase, replacement, more than one participant, and a move away and back. Draft 17 requires that check before anyone approves the document. The models it describes do not qualify.
4. Rewrite, on this data model, the documents section 14 of draft 17 names: object model, link model, storage (including the three compact-form conditions and a measured cost), replication (one writer, personal mode, closed cuts), resolution (first home from the address), security (keys, loss, the access decision). Review them the same way. I could not check the guide’s count of thirteen older specifications. Do not use 0.1.3.3.9 section 5 as the definition of done until it is rewritten on draft 17.
5. People who know distributed systems, security, and privacy review the result before the plan is accepted. The guide puts the independent audit at M7, after public access and scale. That is late for a mistake in the record rules. The guide says no such person has reviewed the plan. I could not check that claim. The absence of that review from this material is enough to refuse an accepted plan.
6. Only then accept the plan. Formats, and a program on one computer, come after acceptance. The guide’s flowchart specifies the query language and rewrites the old specifications before the founder decides the questions that change those specifications, and it model-checks invariants only against a replication protocol that does not exist. That order is backwards. Draft 17’s own approval gate is the state-table check, and it comes before approval of the data model.

OVERALL: NOT_SOUND