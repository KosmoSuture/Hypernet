The review needs the rest of the guide and both source documents. I will read only the omitted part of the request.

The rest of the request did not load. I will try again to read only the omitted lines.

I could not read the formal data model, the OpenAI review of draft 17, or the change record after the first words of row S2. The check below uses the guide and the visible end of the xAI review: the rank finding, the cut finding, the repair for the end of a replaced link, and the list of what that review called sound. Summaries of the architecture overview, storage, replication, resolution, security, the Librarian, the query reports, the founder-decision document, and the milestone specification could not be checked.

## 1. Accuracy

No BLOCKING or MAJOR contradiction appeared in the sections that could be checked. Section 8.2, section 12.1, and section 6.1 point 5 match that review. The closure rule runs in one direction. The example is fenced by three assumptions. Equal ranks are possible because the propose row does not test D13, and then "replaced" and the viewer view need not be one result. The repairs are labeled as proposals that no review has taken together. The sound list matches the review, and the guide records that the OpenAI review does not agree about the signers of a "replaces" link. The draft 5 finding on this picture is closed: the assumptions come first, each arrow runs from a receipt to the later record, and cut 4 is the set that fails.

MINOR. The glossary entry "home range" says: "No other range can add records for that entity." Section 7.2 shows the new range adding a "ready" record while "it is not the home range." The xAI review treats a ready record as a record other than the home range's ordinary write. The accurate statement is: the home range is the one logical writer of the entity's versions; after a handoff it can be unable to write; a range that is not yet the home may add a ready record.

MINOR. Section 12.4 says: "D44 says only 'a cut gives one position for each range.'" Section 8.2 is right to attribute the closure rule to D44, and the xAI review uses D44 as the definition of that relation. The accurate statement is: D44 states the position sentence and the closure rule, and it does not state which ranges a cut names or a position before the first record. Computing a cut is left to the replication specification.

## 2. Honesty of status

Section 2 matches the review counts that are visible. Draft 17 is "sound after changes," with seven findings, three of them blocking. That result is not acceptance. A later draft is not closer because it is later. Each invariant is "stated." The three models omit a later active version, erase, and "replaces," and they were not run on drafts 13 to 17. The data model's own status text could not be read, so the sentence that it reports reviews only through draft 16 is unchecked.

The diagram in section 11 is the one place that asks for more confidence than the evidence supports. Its arrows run from the two checks into "Acceptance point." The words in that box, in section 2, and in section 13 say that those checks leave out sections 6, 8, and 9, failure, and a replication protocol, and that no qualified person has examined the plan. The words govern. The figure of about 130 bytes in section 12.4 is easy to remember; the same row says a measurement must replace it.

## 3. Clarity

MINOR. The named version in section 5.3. The three cases still read like a program.

Use this instead. A record may not use "whatever is newest in the world," because the writer's log and the entity's log are two lists. The rules pick one past version. Picture a library card. If this library is the current home and it has filed a card since it became the home, the named version is that latest card. If it is the home and has filed nothing since then, the named version is the card named on the handoff slip. Otherwise the named version is the newest card this library holds and can prove. Cards from an earlier time, when this library was home before, do not count as the first kind. Sometimes no rule yields a card.

MINOR. The closed cut in section 8.2. The assumptions, two diagrams, and the table are accurate, and they are too many for a first reading.

```mermaid
flowchart TB
    subgraph B ["Notebook B, old home"]
        B1["Page 1: a version"]
        B2["Page 2: handoff. Needs A's ready page"]
    end
    subgraph A ["Notebook A, new home"]
        A2["Page 2: ready. Needs B's page 1"]
    end
    B1 -.-> A2 -.-> B2
```

Each range keeps a notebook. A cut stops at one page in each notebook it includes. It is closed when every receipt for those pages is inside the stop. Reader One stops at A's page 2 and B's page 1. The ready page and the version it needs are both in hand, and the handoff is not. For Reader One, B is still home. Reader Two also has B's page 2. The handoff and both receipts are in hand, so A is home. Both stops are closed. "Smallest closed cut" means the tightest stop that still holds a chosen set of pages. Draft 17 does not define that stop: it has no page number before page 1, and it does not say which notebooks must appear.

MINOR. The four facts about one link. The table in section 5.3 is the right tool. The effective-answer sentence after it will lose the reader. For step 5 of the Anna story, four lines are enough. Newest version in this cut: version 2. State written on that version: active. Does Anna's object still carry the link? No. She withdrew, so there is no attachment. Does the link count? No, because her role has a hard limit and her answer is no longer the reserved answer that version cited. The page stays "active" until the link's own home writes "ended." The rules set no time for that write. If her role had no hard limit, the attachment would be gone and the link could still count.

## 4. What is missing

The defect table is real. Three consequences are left for the founder to assemble.

The cut repair is a product decision. The review's repair is that a cut names every range that has a record. Section 8.1 still says there is no list of all objects, and section 3 still says a phone runs the same program. A cut that names every range is a global directory. Accepting the repair spends the aim of having no central computer.

The blocking order bug is a split a person can see. D36a lets two honest homes add different answers. The same link can be an attachment in one honest log and a refusal in the other, so "in force" splits with no attacker.

The lists are flat. Until one disposition rule produces one next record, a replication specification has nothing definite to copy. Until a link's rank is strictly greater than the rank of each link it names, "what this person may see" is not one answer. Until erase, payment, and the signer-for-life rule are decided, a security specification would invent them.

## 5. Readiness for code

The project is not ready to start database code.

1. Disposable experiments only. No formats, no storage layout, no accepted address grammar, and no code that later code must keep.
2. One new data-model draft that repairs all seven findings together. Judge the cut repair against a phone that does not learn every range. Both reviews of that one draft come back "sound," with no finding. "Sound after changes" does not pass.
3. A model check by someone other than the author, on that draft, covering the state tables and the rules for signers, causes, cuts, a second active version, erase, replacement, handoff, and two homes. The three existing models stop at the first active version and were not run on draft 17.
4. The founder decides, in writing, who pays, what an erase must destroy, whether a former keeper stays a signer, what a caller may rely on when the network breaks, and the five open founder decisions. Those decisions come before the older specifications are rewritten.
5. The object model, security, replication, and resolution are rewritten on this model, including the hash, the keys, the policy language, personal mode, how a reader computes a closed cut, and how a reader finds the current home. Those texts are then reviewed.
6. A written user contract, a failure behavior, a way to know the true roots, and an import rule. A written non-goal is acceptable only for a version that is not yet the Hypernet.
7. An examination by people who know distributed systems, security, privacy, and law. The AI reviews are a separate process.
8. The founder signs the plan. Formats come after that signature, and a second program must read the same test bytes.

OVERALL: SOUND_AFTER_CHANGES
