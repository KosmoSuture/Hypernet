## 1. ACCURACY

**No BLOCKING, MAJOR, or MINOR findings.** I found no contradiction or unsupported claim requiring a change. The draft-12 edits do not introduce a new error.

In particular:

- **Section 5.2 — rank and absent participants.** The account matches D11–D16 and D14a: a participant link’s identity digest and rank are recorded; the accepting range must hold the committed identity record, check both values, require a strictly greater rank, and repeat the check when receiving the link later. An absent participant is permitted only at an object address, under “any object”, in a role without a hard limit; “refused” is then the only permitted disposition.
- **Section 5.4 — replacement and supersession.** The guide correctly distinguishes an “active” version of a “replaces” link from that link being in force. Supersession uses a closed cut at which the replacement is in force, including an earlier cut contained in the current cut. The end-by-cause test uses the smallest closed cut of the replacement’s first “active” version. The examples correctly show that a later end of L2 outside that fixed cut does not alter the test, while an end inside it can prevent the replacement from being in force. Supersession persists in subsequent containing cuts, including after the replacement ends.
- **Sections 5.4 and 6 — attachment.** “Accepted” is an attachment only while the effective disposition remains “accepted”; the participant’s end changes that effective disposition under D38. A reservation is written while the link is “proposed” and can remain after activation. The single policy decision for a reservation and its resulting acceptance is stated correctly, including the absence of a second policy decision.
- **Section 5.5 — genesis.** The description correctly states that the genesis set is finite, supplied by the object model, untested by the data model, composed of unsigned and causeless root records outside every log, and held by every range from its start. The trust and key consequences are accurately presented as unresolved requirements, not guarantees.
- **Section 7.2 — handoff.** A “ready” record gives no write right. The address-list description matches D42: inherited addresses plus first link versions committed during the old range’s present tenure, each address once, in D2 order, with one required byte form and an explicit hash-collision requirement. The explanation of reconstructing the list from handoff proofs is supported by D36a, D42, and D43.
- **Sections 7.4 and 8.2 — input, height, cuts, proofs, and held cuts.** Request rejection, automatic-record ordering, height calculation, position 0, finite range naming, closed cuts, the REQ-DM3 counterexample, proof contents, and the closed held cut all agree with PART B.

I could not check the passages summarising the other specifications, research reports, founder-decision document, or earlier guide-review files beyond the records supplied here.

## 2. HONESTY OF STATUS

The guide states the data-model review record correctly. Draft 23 is the first draft receiving **“sound” from both reviewers, with no findings**, while remaining **“proposal, not accepted.”** The guide also preserves the important limitations: the reviewed text excluded the status text, no model checker examined the changed rules, and the reviews did not establish replication, hash, access-decision, cost, security, privacy, or availability properties.

The supplied draft-11 guide-review result is also represented accurately. The three data-model comparisons are distinguished from the xAI editorial reading, whose blocking editorial findings are disclosed rather than hidden. Draft 12 is accurately labelled unreviewed.

Nothing materially overstates or understates the evidence. **A founder can rely on the guide as an explanation of the proposed model and the present evidence status—not as evidence that the design is accepted, implemented, proved, affordable, secure, or ready for code.**

OVERALL: SOUND