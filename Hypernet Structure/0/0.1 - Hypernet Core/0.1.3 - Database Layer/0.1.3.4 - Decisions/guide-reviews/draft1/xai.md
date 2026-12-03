The guide is not reliable. Its status section describes the wrong draft, and its account of consent and of signatures does not match the data model it is explaining.

## 1. Accuracy

**BLOCKING. Section 2 describes a different document from PART B.**

Section 2 says: "Fifteen drafts. An OpenAI model and an xAI model reviewed each draft. … For draft 15, the OpenAI review gave "sound" with no finding, and the xAI review gave "sound after changes" with four findings, of which one stops acceptance."

PART B is draft 16, status "proposal, draft 16, not accepted". It records reviews only through draft 15, and it says draft 16 is the author's answers to all four of the xAI findings on draft 15. It does not say that one of those four stops acceptance, and it records no review result for draft 16. Drafts 6 and 8 had no xAI review: the xAI tool gave no answer in the permitted time. The correct status is: the text in front of the founder is an unreviewed sixteenth draft that claims to answer the four draft-15 findings; it is not accepted; no draft has "sound" from both reviewers. Smallest fix: replace that cell with those three sentences, and add a draft-16 row to the section 11 table.

**BLOCKING. The consent diagram is the wrong machine.** Section 6 calls this the most important rule.

Quoted labels:

- "not_known --> refused : your policy does not permit"
- "refused --> accepted : you accept again (role with no hard limit)"
- "reserved --> accepted : the link became active"
- "The home of your object keeps a record of your answer"
- "You can withdraw at each time."

In D36 and D36a the participant's home writes many cards by itself, with no signature. `refused` is the else branch: the two positive rows are false. That includes "your rules say no". It also includes a proposed link in a role with no hard limit, a hard limit that is already full, an ended participant, and an object address that has no object yet. If that `refused` card is not a signed withdrawal, then when the link later becomes active and the policy permits, D36a item 5 moves it to `accepted` with no new signature. "Accept again" is required only when the previous card was a withdrawal. `reserved` becomes `accepted` only if the first active version cites that same reserved card and the participant has not ended. A withdrawal is legal only from `reserved` or `accepted`, and only while the participant has not ended. The diagram also omits "the participant ends" on `accepted --> ended` and `accepted --> refused` (D36). Smallest fix: replace the diagram with the D36 rows and say which arrows the home takes alone and which need the keeper's signature.

**BLOCKING. "No trust is necessary" is stated as a signature property that the model does not have.**

Section 3: "No trust is necessary. Each record has a signature. A reader can examine a record and know who wrote it."

Section 8.2: "Each version has signatures. A computer that holds data cannot change it without detection."

D30: only three kinds of record can have a signature. D24 and D29: an end-by-a-cause version has no signature. D33: a disposition the keeper did not ask for has no signature. A ready record (D42) and an erase record (D40) are not in the signature table. The correct statement: signed records are ordinary versions that the state table says must be signed, a disposition the keeper asked for, and a handoff. Unsigned records are tied to earlier records by causes. Detecting a change to those depends on the replication proof in specification 0.1.3.3.4, which this pack does not contain and which the guide itself says must be written again. Smallest fix: replace the two quotations with that split.

**MAJOR. "End by a cause" is the wrong three cases.**

Section 5.3: "End by a cause occurs in three cases only: a participant ended, a necessary approval ended, or a new link replaced this link."

D29's three cases are narrower. A participant ending ends the link only when the link type says so (case 1). Case 2 is: for a participant in a hard-limit role, item 2 of D39 has become false, whether or not the type says the link ends when a participant ends. Case 3 is: a link of the standard type "replaces" is active under the whole of D39 at a closed cut, naming this link as "old". A version that merely has state "active" is not enough. The old link stays ended even if the replaces link ends later. The activate arrow, "the necessary signers sign", is also short: D24 requires those signatures and, for every hard-limit participant, a cited `reserved` card. Smallest fix: replace the sentence with the three D29 cases and add the reserved-card condition to the activate arrow.

**MAJOR. Erase and history.**

Section 5.1: "Thus the full history is always available." Then: "To erase an entity removes the payload."

D40: erase is allowed only after a version "ended". For an entity that is not a type, the erase record removes the payload of every version. For a type, it removes no payload, because other records use those rules for the life of the log. The identity record, headers, and signatures stay in both cases (D15, D40). Smallest fix: say those two outcomes, and delete "always".

**MAJOR. A link is not required to have two participants.**

Section 5.2: "A link can have two participants or more."

D10: the role map has one or more role occurrences. One entity can fill more than one of them. Smallest fix: "one or more roles."

**MAJOR. The anchor is not "the object above it."**

Section 4: "The object above it is the anchor of the link." Glossary: "anchor | The object below which a link has its address."

PART B's term table: the anchor is the entity below which a link has its address. An entity is an object or a link. D20 builds the link address from the anchor's address plus one `~` component, with no rule that the anchor is an object. Smallest fix: use "entity" in both places.

**MAJOR. The address prefix is not the owner.**

Section 4: "The first numbers give the owner. The later numbers give the place in the data of that owner." The picture labels the roots "1 People", "2 AI accounts", "3 Businesses".

D2 says an address is a list of components that form a tree. The keeper is a separate field (D7, D9) and can change without a new address (D31). PART B does not define that taxonomy. Specification 0.1.3.3.1 was not in the pack. Smallest fix: delete the owner sentence and the People/AI/Businesses labels until 0.1.3.3.1 is quoted.

**MAJOR. A range is not "near addresses."**

Section 7.1: "A range is a group of addresses that are near each other in the tree, for example all the data of one account."

PART B's term table: a range is a set of entities that one group of nodes stores and replicates, and it has one log. Smallest fix: use that sentence. I could not check whether 0.1.3.3.4 adds contiguity.

**MAJOR. The move does not guarantee a writer.**

Section 7.2: "This makes sure that there is always exactly one writer." Section 7.1: "two computers never write two different histories for one entity."

D42 and INV-DM5, whose status is "stated", say that a closed cut has one home range. After the old range commits the handoff, it adds nothing. The new range adds nothing until it holds the handoff and its causes with their proofs. In that gap there is one home range and it cannot write. INV-DM5 is not evidence: PART B says a property marked "stated" is not evidence. Smallest fix: "one home range at a closed cut; after the handoff, no writer until the new range holds the proofs."

**MAJOR. The glossary defines an attachment as the link.**

"attachment | A link that a participant accepted."

PART B: an attachment is an effective disposition whose value is "accepted" (term table and D38). The link is a separate entity and can exist with no attachment. Section 6's prose is closer to PART B than the glossary is. Smallest fix: copy the PART B definition.

**MINOR. Section 11 overclaims a rule that its own table breaks.**

"A reviewer of a different vendor examines each draft." The table correctly shows drafts 6 and 8 as "No answer in the permitted time", matching PART B. Smallest fix: "each draft that received two reviews".

**MINOR. "Nothing comes after ended" is true of versions only.**

D24: no version follows "ended". D40 and D42: an erase record and a handoff can still follow. Smallest fix: say that in the same paragraph.

The review-verdict table for drafts 1 through 15 matches PART B's verdicts. The version header in section 5.1 matches D4. "Propose" signed by the keeper of the anchor matches D24. The success path of ready-then-handoff matches D42. The closed-cut sentence in section 8.2 matches D44. "No specification exists" for the query language matches PART B section 1. The guide's own header, "draft 1; not reviewed by a different vendor", is a fair label for the guide.

I could not check the documents the guide summarizes and I do not treat those summaries as confirmed or as false: architecture overview 0.1.3.3.0 (including the "full list" in section 8.2), object model 0.1.3.3.1, link model 0.1.3.3.2, storage 0.1.3.3.3, replication 0.1.3.3.4, resolution 0.1.3.3.5, security 0.1.3.3.6, milestone tests in 0.1.3.3.9 section 5, Librarian 0.1.3.3.10, founder decisions 0.1.3.5, the ten research reports, the review files on disk, and the model-check program. I could not check the claim that thirteen older specifications describe a link as a record inside an object, nor that the author is an Anthropic model.

## 2. Honesty of status

Section 2's bottom line is right: no code exists, the plan is not accepted, and this is not the last check before code. The cell above that line is not right. It is the blocking status error in section 1. A founder who reads the guide and then opens 0.1.3.3.14 is looking at draft 16 while being told that the latest text is draft 15 and that one finding still stops acceptance.

**MAJOR.** Section 2 says "Research is complete (ten reports)." Section 10 says each of those reports is "partly supported", and then states: "A computer can prove that an answer is correct" and "The system can update an answer when the data changes, with no full new computation." PART B section 15 leaves the cost of causes and of a closed cut open, and leaves open which queries read links rather than attachments. Until REQ-DM2 exists, PART B section 13 forbids any document to claim a proof of a complete answer for a caller who cannot see every entity. I could not read the reports. From this pack, those two sentences are stronger than the evidence the guide itself names. Smallest fix: in the status table, "ten reports, each marked partly supported; no specification."

**MAJOR.** Section 6: "Thus the limit is never exceeded." INV-DM4 is "stated", which PART B says is not evidence. The checker PART B describes was run on the rules of drafts 11 and 12, with one participant, two links, and two moves, and it does not contain versions after the first active version, erase, or "replaces" links. Draft 16's first change is the replaces rule. The section 11 picture shows that checker as the gate in front of acceptance. Smallest fix: "the model states this limit; the checker has not been run on draft 16, and it does not cover replaces, erase, or a second active version."

**MAJOR.** Section 2 says some of the thirty-seven decisions "stop all other decisions." Section 12 does the data model, the rewritten specifications, and the query language before "Founder decisions that stop the plan." Section 13's five items "stop the plan", which is a weaker phrase. I could not read 0.1.3.5, so I cannot say which phrase is the real list. Inside the guide, the stronger phrase and the flowchart cannot both be followed. Smallest fix: one phrase, and the flowchart box first if they stop all other decisions.

**MAJOR.** Section 8.2's list of what a host can see (existence, size, time of change, and a copy kept after erase) is narrower than PART B section 15 item 9: the link address shows the anchor, a disposition has no sealed form, a hard limit needs the link type in the clear, the order required by REQ-DM1 shows how many links of each type a participant has, and the causes show which ranges are connected. The overview that the guide says holds the full list was not in the pack. Smallest fix: put item 9 in section 8.2.

## 3. Clarity

These three will lose a reader who does not know databases. The replacement text is also the accuracy fix.

**The word "semiring" in section 10.** Better explanation: one piece of research asked whether a single method of counting could answer several kinds of question from one query: yes or no, a count, a shortest path, and which records the answer came from. The reports say this works for some queries only. Each report is partly supported. There is no specification. This is not a rule of the database.

**"Closed cut", "causes", and "viewer view" in section 8.2.** The glossary defines a closed cut using "cause", and it never defines "cause". Better explanation:

A record points at earlier records. Those are its causes. A snapshot is usable when every cause of every record in it is also in it. If one cause is missing, you do not guess the missing page.

```mermaid
flowchart LR
    A["Start record"] --> B["Later record"]
    B --> C["The record you asked for"]
    C --> D["Usable snapshot: A, B, and C are all here"]
```

Two usable snapshots can still show different things to two people. Each record has a rule about who may see it. A link stays out of your picture when a main person or object in it is hidden from you. A side role can be blacked out while the link remains, and the link is then marked redacted.

**The disposition diagram in section 6.** Better explanation: someone can name you in a link without your signature. Your home then files a card for that pair. The card is an attachment only when its effective value is accepted. You can sign a withdrawal while the card says reserved or accepted and your object has not ended. No one else can sign that for you.

```mermaid
stateDiagram-v2
    [*] --> not_known
    not_known --> reserved: proposal, your rules allow, this role has a maximum, count not full
    not_known --> accepted: link active, your rules allow, this role has no maximum
    not_known --> refused: every other case
    refused --> accepted: link later active, rules allow, no maximum, and you did not sign the refusal
    reserved --> accepted: the activation names this exact hold
    reserved --> released: you withdraw, the link ends, or you end
    accepted --> ended: a maximum applies, and you withdraw, you end, or the link ends
    accepted --> refused: no maximum, and you withdraw, you end, or the link ends
```

A signed refusal stays until you sign "accept again", and only for a role with no maximum. A hard-limit refusal has no way out.

## 4. What is missing

**BLOCKING.** PART B section 15's ten open questions are not in the guide. The ones that change the product are: who pays for, and what bounds, links that name a person who never agreed (item 3); a law that requires deleting an identity record or a type body, which D15 and D18 keep for the life of the log (item 4); the largest rank, which is the maximum depth of "a statement about a statement" (item 5); what a host can already see of the graph (item 9); how long a hold can sit when the link's home cannot be reached (item 2); and what happens if a home range never writes a valid version (item 1). The guide's five founder decisions do not include these. I could not check 0.1.3.5, so I cannot say they are duplicated there. Smallest fix: a section that lists section 15 in the same plain words as section 13.

**MAJOR.** Two gates are easy to mix, and the guide only teaches one. Attachment is the card. Separately, D25 decides who must sign for the link's version to become active: the link's own first keeper ("anchor only"), the keeper of every participant, or the keepers of named roles. An "anchor only" link can be active with no signature from the people it names. Their only lever is the card, and the statement remains. That is the abuse case in open question 3.

**MAJOR.** "Active" means two different things. D5 is the version state. D39 is "in force at a cut": the version state is active, every hard-limit participant has the right effective disposition, the link is not superseded, and if the type says so then no participant has ended. A version can stay a valid active record after a withdrawal; D24 says the later withdrawal does not make it invalid, and D29 case 2 then ends it. D6a also says a record may cite an older version than the one the home range has now, and a newer version does not make that record invalid. The guide's single state diagram does not say this. Bite: two computers, both honest, disagree for a while about whether the link is in force.

**MAJOR.** A link type is itself stored data with versions (D17, D18, D19). A later version of the type does not change links already created. Two "employer" links can be under two different maxima. INV-DM4 then allows up to the larger of those maxima. Soft limits have no enforcement rule; D39 says a query may report a link above a soft limit. The guide's "the limit is never exceeded" does not say this.

**MAJOR.** When an anchor ends, links under it do not end (D41). No new link can be placed under an ended anchor. Ending a person does not end the statements hung under that person's address.

**MAJOR.** Ranks forbid cycles. INV-DM1: a link's rank is lower at every hop, so a statement cannot eventually be about itself, and the chain cannot be longer than the maximum rank. That maximum is open question 5. A link can name a link only if that link is already committed (D14). An object address that does not exist yet can be named only for an "any object" role with no hard limit (D14a, D16).

**MINOR.** D38's effective disposition can change when the participant ends, before the home writes the next card. A reader of the last card and a reader of the effective value disagree until that card is written. The guide never uses the word.

## 5. Readiness for code

No. Do not start implementation. A prototype of the record layout would freeze choices that are still open: rank width, what erase deletes, whether a disposition has a sealed form, and the cause list on every record.

Conditions, in this order:

1. Read 0.1.3.5 and settle every decision that really does stop other decisions. The guide says some do. I could not read that document, so the five questions in section 13 are not verified as that set.
2. Decide the section 15 questions that change records, consent, payment for unsolicited links, erasure, rank, and host-visible structure. If one is deferred, write the deferral into the data model as a limit, not as a silent gap.
3. Extend the checker to the tables of sections 5, 7, and 8, including replaces, erase, a version after the first active version, and more than one participant. Run it on the draft that would be approved. Have a different vendor examine the checker. PART B says no different vendor has. Keep any invariant the checker did not cover marked "stated", and do not let code rely on it.
4. Have both reviewers review that draft. Accept it only under the guide's own rule that the author does not accept the author's own work. Draft 16 has not had that review. PART B also says a person approves only after the checker has checked sections 5 and 7.
5. On that accepted model, write the pieces PART B section 14 says the records need: address grammar, component order, root types, maximum rank, hash, and random lengths (0.1.3.3.1); keys and the access decision (0.1.3.3.6); how a range's computers agree, how a committed record is proved, and personal mode (0.1.3.3.4), with a checker for INV-DM2 through INV-DM6 on that protocol; and the rule from address to first home range (0.1.3.3.5). The guide is right that the older specifications are on the old link model.
6. Specify what a query means before any code that follows links or returns answers. PART B section 12 says the model can represent six kinds of fact and gives none of them a meaning in a query. Completeness proofs wait on REQ-DM2.

An independent audit can stay at M7, as the guide schedules it, before real data on a public computer. It is not a substitute for steps 3 and 4 before code.

OVERALL: NOT_SOUND