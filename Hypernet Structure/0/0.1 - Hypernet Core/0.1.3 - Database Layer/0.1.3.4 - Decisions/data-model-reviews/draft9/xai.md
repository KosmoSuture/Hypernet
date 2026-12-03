Note: this review was made by a direct run of the Grok tool with a limit of one hour, outside the swarm program. It took 21 minutes. It is not in the audit log of the swarm.

The four draft-8 answers in section 16 hold, and they do not break the neighbouring rules. The model is fit to hand to protocol, storage, language, and a formal model after the two local text fixes below.

## Section 16

All four rows are answered.

1. **Answered.** A withdrawal is purpose `"withdraw"`, a valid signature, and value `"released"`, `"ended"`, or `"refused"`. An accept-again record has purpose `"accept again"` and value `"accepted"`, and D36 states it is not a withdrawal. D30 covers the purpose, so one signature cannot be read as the other purpose. Accept-again exists only from `"refused"` on a role with no hard limit, so it does not reopen a hard-limit slot. INV-DM3 still applies to the participant version named in the record.

2. **Answered.** D30 has one row each for a version, a disposition, and a handoff. A version signature covers the identity digest and the header (number, state, keeper, access policy, payload digest). A disposition signature covers D33 items 1–5 and the purpose. Causes of a version stay outside the signature. The signer list and the role map still sit in the identity digest, and a hard-limit activation has only one reserved record it can cite.

3. **Answered.** The cause is the first version of the participant link. That version has a position and a height and contains the identity record. D14 can check the digest and the rank from it. Erase removes the payload and keeps the identity record. Every cause now has a position, so D44 can build a closed cut for any finite set, and the height argument of INV-DM6 applies.

4. **Answered.** D42 and D43 both cite only non-empty sequences, and the two sentences match. An entity with no dispositions can move: the handoff cites the ready record and the current version. The first record the new range adds for the entity cites the handoff. A cut is a prefix of each log, so any later record on the new range still pulls the handoff into a closed cut. INV-DM5 holds. The entity keeps exactly one writer.

## Findings

### 1. MAJOR — D36 contradicts itself when a withdrawal races another row, and D43 does not fix the signed causes

D36 says that for one current disposition and one state of the link and of the participant, at most one row applies, and that two rows with the same `"from"` are never both true. The same paragraph says that if a withdrawal and another row apply together, the range adds the withdrawal. D43 says a later disposition cites the version that caused the change, “if there is one.” Draft 9 puts those causes under the keeper’s signature (D30).

Concrete case. The disposition is `"reserved"`. The first active version cites that record, so `reserved → accepted` applies. The participant is not ended. The keeper submits a withdrawal, so `reserved → released` also applies. Both conditions are true. Second case. The disposition is `"accepted"`, the link’s end version is already committed, and the keeper signs a withdrawal whose only cause is the previous disposition. One reading requires the end version as a cause, so the signature is invalid. The other reading gives a withdrawal no version cause, so the signature is valid. The two readings commit different records.

Smallest fix. State that a withdrawal is an extra input, and that when it overlaps another row the only permitted record is the withdrawal. In the cause table, a withdrawal cites the previous disposition only. A record the keeper did not ask for cites the version that allowed the row (link end, participant end, or first active version) and has no purpose. When both are possible, the version is not a cause.

### 2. MINOR — D30 signs a handoff field that D42 does not list

D30 says a handoff signature covers the entity, the old home range, the new home range, the causes, and the digest of the link-address list. D42 lists the new home range, the causes, the digest, and the keeper’s signature. The old home range appears in the ready record, which is a cause, and also as its own signed field in D30.

A model taken from D42 alone omits a signed field. A model that adds the field to satisfy D30 is no longer the record D42 describes.

Smallest fix. In D42, list the old home range as a field of the handoff beside the new home range.

## What is sound

- **INV-DM1.** Participant-link rank is a strictly smaller natural number, so every participant chain is finite and acyclic. Its maximum length is the largest rank from 0.1.3.3.1.
- **D24.** Each version change has one row. Nothing follows `"ended"`. Objects start `"active"`. Links start `"proposed"`. Cancel, signed end, and end-by-cause are separated by the previous state and by whether a signature is required.
- **INV-DM4 with D37–D39.** A hard-limit link is active at a cut only while its current disposition is one D37 counts. Reservations for one participant are a single step of one log, and a closed cut is a prefix of that log, so a stale activation cannot share the slot with a later reservation.
- **D29 and D28.** When a hard-limit disposition or a cascading participant end makes D39 fail, the home range may commit an unsigned `"ended"` version that copies the previous header and payload. Signers may also end the link under D28.
- **D25–D28 and D31–D32.** Signer lists are non-empty and fixed. A threshold larger than the list means every signer. A keeper change adds both keepers on top of D27. A missing replacement rule makes a `"replaces"` link invalid. No required signature set is empty or impossible from the lists as written.
- **INV-DM6 and D44.** Every non-root record has a finite cause list and a greater height. Roots have height 0 and no causes. Chains stop. Any finite set of records has a closed cut.
- **D42 and INV-DM5.** A ready record grants no write. One handoff names one new range. With no handoff, the old range remains the writer. After a handoff, the old range adds no further record for the entity.
- **D46 and D47.** The view is built from rank 0 upward. Participants of a link have smaller rank, so membership is a function of the caller, the closed cut, and the access decision. Redaction and effective dispositions are fixed once membership is fixed. Links of equal rank do not depend on each other.
- **Draft 9’s four local edits** match the neighbours they cite: D14, D30, D33, D34, INV-DM5, and INV-DM6.

## What I could not assess

- The program under `model-check/`. It is not in the material, and this document says that program omits signatures, causes, cuts, and moves.
- Whether 0.1.3.3.6 makes a genesis key valid for the first root record. The cause table can introduce that record. Section 14 assigns keys to that specification, and the requirement can be met there.
- Fairness if a home range never commits a permitted D29 version. The state stays defined: version state `"active"`, D39 inactive. Fairness belongs to the protocol.
- Which sentences draft 4 added. That text is not here. I reviewed draft 9 and the four edits in section 16.
- The open questions in section 15. None of them makes INV-DM1 through INV-DM6 false.

OVERALL: SOUND_AFTER_CHANGES
