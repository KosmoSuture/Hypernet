The guide is complete in the message. The data model and the two reviews were cut off, so I will read that remainder before judging accuracy.

I could not check the data model from the middle of D35 onward, so dispositions D36 through D39, erasure, handoff, cuts, views, the open questions, and section 14 are unchecked against the source. I also could not read the OpenAI review of draft 17, or the xAI review before the end of its second finding. Findings below use the data model through D34, D24 through D32, and the xAI text from finding 3 to its verdict. Parts that only summarize the architecture, storage, replication, resolution, security, Librarian, or the run log are unchecked.

## 1. Accuracy

**BLOCKING.** Section 8.2 contradicts itself on what makes a cut closed. It says: "A cut is closed when each record in the cut has each of its receipts in the cut also." It then says: "The dashed arrow is a receipt. It is in the cut from its start to its end. A cut with record 2 of range A and without record 2 of range B is not closed." In that picture, B’s record 2 is the record that cites A’s record 2. Causal closure forbids a cut that contains the citing record and omits the receipt. It allows a cut that contains the receipt and omits the later record. The same section’s two-reader picture depends on that: reader A has "ready" and not the handoff that cites it, and that cut is still closed. The correct statement is: a cut that contains record 2 of range B and omits record 2 of range A is not closed; a cut that contains A’s record and omits B’s record can be closed.

**MAJOR.** Section 3 says: "The rule for a device that is not connected ("personal mode") is not written. The replication specification must give it." D21 already states a rule: in personal mode a device of the keeper is part of the home range, and a disconnected device makes a link by the rules of specification 0.1.3.3.4. What that specification must still supply is how the devices of one range agree. Section 12.3 describes that narrower gap. Section 3 does not.

**MAJOR.** The glossary says: "home range | The one logical range that can add records for an entity." Section 7.2 says that after the handoff the new range is the home range and still cannot add a record. D22a makes the home range the only writer. It does not say the home range can write at every moment. The correct glossary line is: the one range that stores the entity and is the only range that may add its records; after a handoff it may be unable to write until it holds the handoff and its causes.

**MAJOR.** The table in section 5.3 names the current version with the words "active version". The next paragraphs use "active version" for a version whose state is "active". D6’s current version can be proposed, active, or ended. The correct three words are: current version, attachment, and in force.

**MINOR.** Section 6.1 says: "The signature rule says how many signers of the list must sign each active version. If the type gives no rule, each signer must sign." D27 adds: if the number in the rule is larger than the list, each signer must sign.

**MINOR.** Section 6.1 says: "each link in such a chain has a smaller rank than the link that names it." D13 says that. D24’s propose row does not test it. The same paragraph and section 12.1 say the commit test is missing. The first sentence still reads as a fact.

## 2. Honesty of status

Section 2 matches the data model’s own status text. Reviews in that text stop at draft 16. Draft 15 is "sound" from OpenAI only. Drafts 6 and 8 have no xAI review. Invariants are "stated". The models omit later link versions, erase, and "replaces" links. The xAI review of draft 17 ends "SOUND_AFTER_CHANGES", with findings 3 and 4 major, which matches the rank row and the cut row. Section 2 does not hide the blocking findings or claim that the plan is accepted.

**MAJOR.** The section 13 picture still draws one path: data-model checks, then rewritten specifications, then outside examiners, then the founder’s signature. The text under it says the OpenAI review of draft 3 puts the examiners before the model check, and the xAI review puts founder decisions before the specifications are rewritten. The picture is one order. The two reviews did not give that order.

**MINOR.** The milestone table says that at M4 two computers copy a range "with no loss when a computer stops." Section 12.4 says failure and attack have no answer. Those rows are goals. They read as expected results.

## 3. Clarity

**MAJOR.** "Active", "in force", and "attachment" will be read as one idea. Use this instead.

| Question | Answer |
|---|---|
| What is written in the link’s newest version inside this snapshot? | The current version. Its state may be proposed, active, or ended. |
| Has this person’s home accepted the link? | An attachment. Only the effective answer "accepted" counts. A refusal leaves the link in place. |
| Does the link count for limits and replacement inside this snapshot? | In force. The version state is active, every hard-limit participant still has the required answer, the link is not replaced, and, if the type says so, no participant has ended. |

A link can be active and not in force. It can be in force while one named person has refused it, if that person’s role has no hard limit. It can be in force on a cited "reserved" answer, before anyone writes "accepted".

**BLOCKING for a first reading, same error as section 1.** The cut picture teaches the receipt backwards. A better picture:

```mermaid
flowchart LR
    subgraph cutA ["Reader A, closed"]
        A2["A record 2: ready"]
    end
    subgraph cutB ["Reader B, closed"]
        A2b["A record 2: ready"]
        B2["B record 2: handoff"]
        B2 -->|cites| A2b
    end
```

Each log is a notebook. A cut is one page number per notebook. A later page can name an earlier page as a receipt. If you include the later page, you must include the receipt. You may include the receipt and stop before the later page. That is why both readers are valid and why they can name different home ranges. There is no page number for "before the first page", and the model does not say which notebooks a cut must include. Those two gaps are still open.

**MAJOR.** Section 6.1’s two gates need one story. Anna’s home keeps Anna’s answers. The link keeps a list of signers written once, at the first version. If Bob was Anna’s keeper then and Carol is her keeper now, Bob can remain a signer and Carol does not join the list. Carol can accept, refuse, or withdraw for Anna. Carol cannot, by becoming keeper, strike Bob from the list. With the consent rule "anchor only", the link can be active though Anna never signed it. Anna can still refuse the attachment. The sentence remains.

## 4. What is missing

**MAJOR.** The rank hole is not only an undecided maximum depth. The xAI review says D24 admits a chain of equal ranks, so the length bound in INV-DM1 is false, and two covering links of equal rank leave the viewer view with no order. D32 defines "replaced" by induction from the largest rank downward. Equal ranks leave that definition uncovered. The guide does not say that replacement and the viewer view depend on the missing test.

**MAJOR.** The xAI review ties the incomplete cut to the end of a replaced link. The smallest closed cut is not a function. Used as the test in D29 case 3, it can pull in a later end of a participant and reject a replacement that D32 would accept. Section 12.1 lists "no party can end it" and "the smallest closed cut is not complete" as separate rows. They are one mechanism. The review’s local repairs are: reject a first version in D14 unless its rank is greater than each participant link, give every range a position 0, and name which ranges a cut includes. The guide does not state those repairs or the coupling.

**MINOR.** D11 and D14 still prevent a link from naming itself or an uncommitted link. The xAI review calls that part sound. A circle is not the open defect. An unbounded chain of equal ranks is.

## 5. Readiness for code

**BLOCKING.** No. This material is not a basis for database code, record formats, hashes, signatures, policy, or storage layout. Conditions, in order:

1. One new data-model draft must close every draft-17 finding, including honest ranges that can add different records (D36a), the end and the signers of a "replaces" link, which cause an end cites, the rank test at commit, and a complete smallest closed cut. The rank, cut, and replacement fixes have to be checked together.
2. Both reviews must say "sound", with no findings, on that same draft. No draft has that result.
3. A person other than the author must run a model check on that draft. The check the model itself requires covers only the state tables of sections 5 and 7. It does not cover signers, replacement, causes, or cuts, and the existing models omit later versions, erase, and replacement.
4. The founder must decide the choices that change records: who pays for disposition records, erasure against a duty to delete identity records and type rules, whether a former signer can be removed, what "sealed" protects, which graph leaks must be closed, and the numbers that mean "good enough".
5. The object model, replication, security, storage, and resolution specifications must be written again on this model and reviewed. Until then there is no hash, no keys, no policy language, no agreement for a disconnected device, and no rule for finding the current home range.
6. People who know databases, distributed systems, security, privacy, and law must examine the plan before anyone accepts it.
7. The founder signs the plan. Only then may anyone freeze formats. A second, independent program must read those formats the same way. Import of real data and any public computer come after that, as in M3 and M7.

Throwaway experiments on an open question may be written and then discarded. They must not choose a format that later code keeps.

OVERALL: NOT_SOUND
