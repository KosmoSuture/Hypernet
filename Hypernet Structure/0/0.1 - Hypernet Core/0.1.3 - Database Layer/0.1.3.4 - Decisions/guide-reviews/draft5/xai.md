The review needs the rest of the data model and the two draft-17 reviews. I will read only that omitted portion, then answer the five questions from the text.

The first read was blocked. I will try again for the omitted middle of the data model and the two reviews.

The four-cut example in section 8.2 matches the one-direction rule. The draft-4 reversal is closed. I could not check the data model from the middle of D14a onward, or the OpenAI review, except where this guide or the xAI review quotes them. I could not check the parts that only summarize the architecture, storage, replication, resolution, or Librarian documents.

## 1. Accuracy

**MAJOR.** Section 5.3 states D6a as two cases and drops the second home-range case.

> "In most cases, the named version is the newest version that the log holds with a proof. One case is different. The log of the home range of the entity uses the versions that it added after it last became the home range."

D6a is three cases, in order. If the writer is the home range and has added a version in this tenure, use that version. If it is the home range and has added none, use the version the handoff cites. Only otherwise use the newest version held with a proof. After a handoff, before the new home writes, a record there still has a named version. The guide can be read as "none" in that gap.

**MINOR.** The glossary and the opening of section 8.2 go beyond D44.

> "closed cut | One snapshot across the logs of all ranges, with one position for each range"
>
> "A closed cut is one snapshot across the logs of all ranges. A cut gives one number for each log."

The xAI review: no position exists before the first record, and the set of ranges is not stated. Section 8.2 and section 12.1 say this later. The opening still states it as the rule. The worked example is right. A record in the cut must have each cited receipt in the cut. The receipt may be in the cut without the later record. Cuts 1–3 are closed. Cut 4 is not, because B2 cites A2 and A2 is outside. Using A1 to stay clear of "before the first record" is fair, and the guide says so.

**MINOR.** Section 6, on the pictures:

> "the last version of the link that the home of your object holds has the state 'active'"

D6a case 3 is the newest version that range holds with its proof. "Holds" is wider. Section 5.3 has the proof requirement. This sentence drops it.

**MINOR.** Section 12.1 joins three rows and shortens the repairs.

> "Three of these rows are one mechanism: the end of a replaced link, the rank, and the smallest closed cut."
>
> "Each range has a position 0. D44 names the ranges of a cut."

The xAI review separates them. An undefined cut makes the D29 case-3 test not a single test. Equal ranks are a different hole: D14 never checks the inequality, so the length bound in INV-DM1 is false on runs the propose row accepts. The review's cut repair is narrower than "names the ranges": every range has a position 0; a cut names every range that already has a record; the smallest closed cut uses 0 where closure adds nothing. The guide is right that these repairs are not adopted and were not reviewed together.

Not scored, because the pages were not available to check: the propose label "the keeper of the anchor signs"; the section numbers in section 11; D22, D24, D32, D36, D40, and D42 except where the xAI review quotes them; the OpenAI finding counts.

## 2. Honesty of status

Section 2 matches what draft 17 says about itself. The model is a proposal, not accepted. Its status text reports reviews through draft 16 and says draft 17 answers draft 16. It does not record the reviews of draft 17. "Stated" means written, and the model says that is not evidence. The model-check limits match the model: no later active version, no erase, no "replaces" link, no other vendor.

The xAI review ends "sound after changes", with the rank and cut findings the guide calls major and the replacement-end text it calls blocking. Section 2 is fair that no draft has "sound" from both reviewers and that no draft answers the draft-17 findings.

**MINOR.** A reader who stops at "sound after changes" in the section 2 table, or at "the xAI review called this part sound" in section 6.1, can think the rest is small. Sections 11 and 12.1 correct that. The part called sound is acyclicity only (D11 and D14). The inequality is not that part.

## 3. Clarity

**MAJOR.** The named version. A record cannot use "whatever is latest." The version is computed. If the writer is not the home, use the newest version that writer's log holds with a proof. That can be older than the home's version, and a later version does not undo the record. If the writer is the home, use the last version it added since it last became the home. Versions from an earlier stay do not count. If this stay has no version yet, use the version the handoff cites. "None" is only what remains after that step.

**MAJOR.** "In force" beside a version that says "active". Anna's home had reserved a place. The link then got a version "active" that cites her reservation, so the link can be in force while her recorded answer is still "reserved". She withdraws. Her attachment is gone at once. If her role has a hard limit, the link is out of force at once, while its newest version still says "active", even if nobody has written "ended". If her role has no hard limit, the statement can stay in force with no attachment. "Ended" is a later record. The model sets no time for it. Two readers differ when their closed cuts contain different records.

**MAJOR.** Signing and refusing are different gates.

| Gate | What it decides | Who |
|---|---|---|
| Consent rule | The list of signers, written once | Keepers at the first version |
| Signature rule | How many of that frozen list must sign "active" | The type's number, or all if it is missing or too large |
| End rule | Who must sign "ended" | The type, or any one signer if it gives no rule |
| Disposition | Whether the link is attached to one participant | That participant's home, mostly from rules |

Bob can remain the signer after Carol becomes keeper. Carol can withdraw. She cannot take his place on the list. With "anchor only", the people the link names need not sign. "Active" does not mean they agreed.

## 4. What is missing

**MAJOR.** Where ranks can be equal, the xAI review does not say the viewer view is "not complete". It says D47 is not a function: one closed cut does not determine one redacted view. It says D32's induction does not cover that run, so "replaced" can be undefined. Two careful readers of the same cut can disagree on what a person may see, and on which link won.

**MAJOR.** An erase removes the payload and leaves the header. The header includes the digest of that payload (D4). Section 12.2 lists keeper, policy, and state, and not the digest. A party who can guess the deleted content can test the guess. D8's random leaf is a different record. The guide never says the erased body stays recognizable.

**MAJOR.** Draft 15 is the only draft either reviewer called "sound", and only one reviewer did. Draft 17 still has seven findings, three blocking, and its own status text does not admit those reviews. "Draft 17" is not "closer to done than draft 15".

**MINOR.** The xAI review records a sound core the guide never collects: one home range at one closed cut; no circle; a non-empty signer list and a threshold of at least one; a hard-limit count the stated steps do not push past the largest limit; finite causes. The defects are severe. They are not the whole model.

The guide already gives the points that should dominate a decision: no failure model, no rule for stolen or dead signers, no clock on the write gap, refusals with no limit, an erase that keeps the identity record, no acceptance numbers, no bootstrap, and no import.

## 5. Readiness for code

**BLOCKING.** No. This material does not justify database code, record formats, or a layout. "Sound after changes" is not acceptance.

1. One later draft repairs, in the same text, disposition order, a cut with position 0 and a defined set of ranges, the rank test at commit, an end-by-replacement that cannot stick, a signer list for every legal "replaces" link, and one rule when several end-causes apply.
2. Both reviews say "sound", with no finding, on that same text. "Sound after changes" restarts the step.
3. A checker that is not the author runs versions after the first "active" version, erase, replacement, moves, a return to a former home, and the write gap. Sections 5 and 7 do not cover the blocking defects.
4. The founder decides what code would freeze: who pays for dispositions; whether naming someone else's object is unbounded; what an erase must destroy, including digests; whether a former signer can be removed; what "sealed" means before FD-6 is answerable; what a forked or silent home may do.
5. The object model, security, replication, resolution, and storage documents are rewritten on this model and reviewed. Hashes, keys, policy language, offline personal mode, finding the current home, and computing a cut are not written.
6. People who know distributed systems, security, privacy, and law examine the plan before anyone accepts it.
7. The plan gains numeric acceptance limits, a way to know true root records, and either an import rule or an explicit decision that old data will not be imported.
8. The founder signs after that. Formats come after the signature. A disposable experiment must not choose the hash, the signature, the policy language, or the record layout.

OVERALL: SOUND_AFTER_CHANGES
