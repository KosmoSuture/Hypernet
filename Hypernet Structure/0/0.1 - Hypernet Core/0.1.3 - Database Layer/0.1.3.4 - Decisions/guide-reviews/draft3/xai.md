The middle of the data model was cut off in the message. I will read that section, then check the guide against the full draft 17.

The guide is not something a founder can rely on yet. The status chapter is careful, and most of draft 2’s corrections match draft 17. The rules for when a link is actually in force do not.

I could not read the middle of PART B (the rest of D43 through the REQ-DM1 row). I therefore could not check D44–D48, the viewer rule, section 11’s compact-form conditions, REQ-DM1, or INV-DM6. I also could not check the older specifications, the review folders, the model-check log, the research reports, or document 0.1.3.5.

## 1. Accuracy

**BLOCKING.** Section 5.3: “In the same way, a withdrawal of a participant does not make a version ‘active’ invalid (D24). The link is then not in force, and its home range ends it by a cause.”

The first sentence is right. The second is right only when that participant fills a role with a hard limit (D39 item 2, D29 case 2). If the participant fills no such role, the withdrawal removes the attachment and the link can stay in force. The home does not end it.

**BLOCKING.** Section 6: “A refusal does not delete the link and does not end it.”

A refusal never deletes the link. On a hard-limit role, a withdrawal that makes D39 item 2 false does end it: the home of the link adds “ended” with no signature (D29 case 2). Until that version is written, the version stays “active” and the link is not in force.

**BLOCKING.** Section 6: “‘Reserved’: a place is kept, and the link is not active.”

“Reserved” means a place is held. The link must be “proposed” when the place is taken (D36). After the first “active” version cites that reservation, the answer can still be “reserved” and the link can be in force (D39 item 2). Section 5.3 already says this. The bullet cancels it.

**BLOCKING.** Section 5.3, condition 2 of “in force”: “for each participant in a role with a hard limit, the answer is ‘accepted’, or it is the ‘reserved’ record that the first active version cites.”

The test uses the effective answer (D38, D39). If the participant has ended, a stored “accepted” counts as “ended” or “refused”, and a stored “reserved” counts as “released”. Neither passes. That is true even when the link type does not end the link with the participant, and before the home writes the next answer.

**MAJOR.** Section 5.2: the link type “says which identities are signers and how many of them must sign.”

The type gives a consent rule. The identities are computed once, at the first version (D25). The type also gives a separate end rule (D28). Only a replacement rule names identities directly (D32).

**MAJOR.** Section 7.1 diagram: “a handoff moves the right to write.”

The handoff makes the new range the home, and the old range stops (D42). The new range may add records only after it holds the handoff and its causes, with proofs. Section 7.2 has this right. The earlier picture does not.

**MAJOR.** Section 6: “‘Refused’ is the answer for each case in which the other answers do not apply.”

“Refused” is the first answer when “reserved” and “accepted” are not permitted (D36, from “not known” only). A hard-limit reservation does not become “refused” because a later policy is stricter. There is no path from “reserved” to “refused”.

**MAJOR.** Section 5.1: “A change of keeper is a new version. The current keeper and the new keeper sign it.”

Both do sign (D31). For a link, the signature rule also applies. Those two signatures are not the whole rule.

**MAJOR.** Section 5.3: “The record names one version of that entity. That version can be older than the last version at the home of the entity.”

The second sentence can be true. The version is not chosen. D6a computes exactly one named version, or none. A rule that uses a keeper is met only if that version is not “ended”, except the handoff of an ended entity (D42).

**MAJOR.** Section 8.2: “A cut is closed when each record before those positions has each of its causes before those positions also. Only a closed cut is a valid ‘as of’.”

Section 12.1 says the definition of the smallest closed cut (D44) is not complete. I could not read D44. Section 8.2 states a finished rule. “Before” also leaves out the record at the cut position. D6 includes a record at or before the cut, and the picture in 8.2 includes that boundary record.

**MINOR.**
- Section 5.1 puts D8’s hash and random length on the security specification. Section 14 of PART B assigns both to the object model, 0.1.3.3.1.
- Section 5.2: “The first answer for that address is ‘refused’.” With no record, the answer is “not known” (D34). The only permitted first record is “refused”.
- Section 7.2 shows the old range sending the handoff and its causes. D42 says the new range must hold them. It does not name the sender.
- Section 6’s D37 count omits a filter: count only links whose cited type version gives that role a hard limit.

## 2. Honesty of status

Section 2 matches what PART B says about drafts 1–16, about every invariant being only “stated”, about the three models, and about “not accepted”. PART B does not record a review of draft 17. The guide’s “sound after changes” counts for draft 17 are outside PART B. I could not check that folder. Those sentences do not raise the verdict to “sound”.

Sections 11 and 12 do not hide the blocking findings, the author-written models, the single country, or the lack of a human expert.

A reader still gets too much confidence in three places. Sections 5.3 and 6 state the in-force rules as the rules, and they disagree with PART B and with each other. Section 8.2 states a finished closed cut while section 12.1 says D44 is incomplete. Section 4 says “The Hypernet uses the first parts for kinds of account (people, AI accounts, businesses).” PART B does not say that. I could not check the object model.

## 3. Clarity

**The three yeses.** “Active”, “in force”, and “attachment” are three facts.

| Word | Meaning |
|---|---|
| Active version | The latest version’s state is “active”. |
| In force | At one closed cut, all four tests pass. |
| Attachment | This participant’s effective answer is “accepted”. |

A link can have an active version and not be in force. It can be in force with no attachment on you. Your “no” always removes your attachment. It takes the statement out of force only when your role has a hard limit.

**A closed cut.** Each range is a notebook. A cut is one page number per notebook. It is closed when every page inside those numbers has its cited earlier pages inside them too. A newer page outside the numbers is not part of that reader’s world. Two readers can both be right and still name different homes, or disagree on whether a link is in force. Neither notebook promises to be caught up.

**A move.** “Home” and “allowed to write” come apart.

```mermaid
sequenceDiagram
    participant Old as Old range
    participant New as New range
    New->>New: ready (not the home, cannot write)
    Old->>Old: handoff, keeper signs
    Note over Old,New: New is the home. Old has stopped. New still cannot write.
    Note over New: New may write only once it holds the handoff and its causes, with proofs
```

There is no deadline for the wait.

## 4. What is missing

**MAJOR.** For a role with no hard limit, the machine writes “refused” while the link is still only proposed (D36). That “refused” is not a person’s decision. After the link is active it can become “accepted” if the policy permits, with no signature, unless the “refused” was a withdrawal.

**MAJOR.** If the participant fills any hard-limit role in that link, the whole participant uses the hard-limit machine (D36). Another role of the same link with no hard limit does not get a second answer. The pictures say “the role”.

**MAJOR.** A range can be home, stop being home, and become home again. Versions it wrote the first time are not the named version for the new tenure (D6a). The only checked model includes a return move. The guide never says this.

**MAJOR.** Supersession sticks. After a “replaces” link has been in force, the old link stays superseded when the “replaces” link ends (D32, D29). Section 5.3’s “not replaced” does not say this.

**MAJOR.** The required machine check is sections 5 and 7 only (PART B, section 1). Replacement and signers are section 6. The smallest closed cut is section 9. A pass of the required check would not examine the defects in 12.1 that sit there.

**MINOR.** A disposition signature does not cover the causes (D30). Role occurrences have an ordinal (D10). The same role name can occur more than once. The glossary omits the ordinal.

## 5. Readiness for code

No. Not for product code, record formats, hashes, signatures, policy, or storage layout.

1. A new data-model draft must close the blocking defects in 12.1, including one order for keeper inputs, an end path for every superseded link, a signer list for every valid “replaces” link, a complete smallest closed cut, and a commit check of rank.
2. That same draft must receive “sound”, with no findings, from both reviewers.
3. Someone other than the author must check the state tables in sections 5, 6, 7, 8, and 9, including a second active version, erase, replacement, a return move, and both answer machines.
4. The founder must decide the questions that change the model: who pays, what caps abuse, what a law can erase, the rank bound, which graph leaks to close, and FD-1, FD-3, FD-4, FD-6, and FD-7. FD-6 has no meaning until a specification defines “sealed” on this model.
5. The object model, security, replication, resolution, and storage specifications must be rewritten on this model and held to the same review bar. Replication must make many copies one writer, compute a closed cut, define personal mode, and say how a reader finds the current home.
6. The six invariants must be shown on that protocol, by someone other than the author.
7. People who know distributed systems, security, and privacy law must examine the plan.
8. The founder signs the plan. Only then may anyone freeze a format. Throwaway trials of an open question may happen earlier. They are discarded. They are not the start of the database.

OVERALL: NOT_SOUND
