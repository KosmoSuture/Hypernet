The initial state is an empty log that holds a finite genesis set. A root record is exempt from D24, from signatures, and from having a cause. Two rules still demand something a root record cannot have, so the closed cut and the named version are not yet well-defined.

**1. BLOCKING — D44 closed cut, section 2 "cause", D43, D18.**
A root record has no log position and no range commits it. The closed-cut test still requires every cause to be "at or before its positions." The glossary still defines a cause as a record that was committed before the citing record.

Concrete case. Root record T is the type of object O. The first version of O is position 1 of range H and cites T, as D43 requires. T is not at or before the positions of any cut. No cut that contains O is closed. Every ordinary cause chain ends at a root record, so the same failure meets every ordinary record. Specification 0.1.3.3.4 cannot satisfy REQ-DM3 from this predicate. The held-cut argument in D36a has the same gap: its proof that the held cut is closed uses that predicate.

The new sentence that each root record is at or before each cut places T in the cut as a member. It answers the draft-19 complaint that a root record had no place. It does not answer the cause check. The sentence "the genesis set does not change the test" follows only from "a root record has no cause." It does not cover a root record that is a cause. D43 already calls T a cause and waives its proof, which disagrees with the glossary.

Smallest fix. Define one membership predicate in D44: a root record is at or before every cut, and any other record is at or before a cut when its log position is at or before the cut's position for its range. Use that predicate in the closed test. In section 2, state that a cited root record is a cause and is before every record a range commits.

**2. MAJOR — D6a, with D18, D14a, D24, and D33 item 5.**
D18 says that D6a does not apply to a root record, that the record needs no proof, and that the home range adds later versions. D6a builds the named version from versions the home range added, from a handoff, or from a version the range "holds with its proof."

Concrete case. H is the home range of root type T. H did not add T, and there is no handoff. Case 1 yields nothing. Case 2 needs a handoff. Case 3, read strictly, drops T because T has no proof. The named version is none. A later version of T needs the keeper of that named version (D24, D6a), so the later version D18 tells H to add cannot be checked. The same lookup is required when a link names T as a participant (D14a, D43) and when a disposition stores the number of the named version (D33 item 5, D36a items 5 and 6). D14a allows that participant.

A reading that treats "no proof is necessary" as passing case 3 removes the deadlock. The text allows both readings.

Smallest fix. State that a root record the range holds is eligible in D6a case 3 with no proof, and that if the home range has added no version and there is no handoff, the named version is the root record. Limit "D6a does not apply to it" to the root record's own causes.

**3. MINOR — D36a, the held cut of an empty log.**
Before the first item the log has no last record, and the root records have no positions, so "the largest position" over the other ranges is the largest element of an empty set. The initial held cut has no value. The cut that gives every range position 0 is the intended one, and it is closed once finding 1 is in place.

Smallest fix. State that an empty log has position 0, and that a range of which this range holds no log record contributes position 0.

**4. MINOR — D18 and section 14, what the genesis set must already be.**
D18 makes a root record valid by membership and says the model does not test the set. A set that repeats an address, or a root record whose state is "proposed," falsifies D1 or D5 in the initial state. D5 says the first version of an object is "active," and D22 treats a root type by the object-address rule, while neither D18 nor section 14 requires the record to be an object in state "active" with a D7 identity record.

How the keeper named in the header comes to exist is outside the validity of the root record. D18 is explicit that no version of that identity is required for it, and that is consistent. The first signed step (D24, D30) still needs an identity that already has keys. Section 14 does not require the genesis set to contain one. Specifications 0.1.3.3.1 and 0.1.3.3.6 can supply an identity root record and keys that are valid with no earlier version. That obligation can be met; it is not stated.

Smallest fix. Require a finite set of object records with distinct addresses, state "active," and identity records that obey D7 and D8, and require each keeper named there to be a member of the set whose keys 0.1.3.3.6 accepts with no earlier version.

## Section 16

OpenAI finding 1 is NOT fully answered. Membership at every cut, the D24 exemption, and the missing signature are in place. Findings 1 and 2 are the remainder.

The other rows are answered:

- OpenAI finding 2 and the first part of xAI finding 1. A taken record brings every record at or before its smallest closed cut, so the case-3 test is a function of the held records.
- xAI finding 1, second part. For each hard-limit participant for which D39 item 2 is false, the home range cites the end version if the participant is ended at the held cut, and the current disposition if that value is "released" or "ended," and nothing else. One set, one height.
- OpenAI finding 3. The genesis set is finite, and the three sources of held records are named.
- xAI finding 2. One chosen closed cut per record, then the component-wise maximum, gives one position.
- The wording check on the bound of three. The reason now says "no more than."
- The rank limits and the proof cost. Left open, as section 16 says, and open questions 8, 9, and 16 do not make an invariant false.

The case-2 rule does not break D32. A disposition of "accepted" is later than the reserved record that the first active version cites, so at M the current disposition is still that reserved record, and item 2 of D39 holds at M when it holds at the later cut.

## (a) through (f)

(a) The range state "empty log, genesis set, zero items" is constructible. A root record is not required to have a signature, a cause of its own, or a log position. The closed test and the glossary still require a position and a commit of any record it is a cause of (finding 1). The named-version lookup does not clearly return it (finding 2). The keeper's existence is outside this document; the missing constraint on the genesis set is finding 4.

(b) For one input order, the held positions are one set: own log tip, and for every other range the greatest position of a log record this range holds. The same input from the same start adds the same records, because steps 1 and 2 are ordered by the address order and by the table order. Closedness of that set waits on finding 1. The empty log waits on finding 3. With those two sentences, the author's prefix argument holds: holding a record includes its smallest closed cut, hence the whole earlier log, so the component-wise maximum of those cuts is closed.

(c) The next automatic end is a function of the range state. Case 2 cannot come out empty. While the version is active, a hard-limit participant has a single disposition sequence that passed through the reserved record the active version cites. If item 2 of D39 is false, either the participant is ended, or the current value is "released" or "ended," or both. The rule cites exactly those records. Case 3 cites each first active version of a "replaces" link that is at or before the held cut and active at its own smallest closed cut. A smaller cause set stays valid for a receiver, and a home range that obeys D36a adds only this one set. Two ranges with the same state add the same record.

(d) The bound of three automatic records for one sequence still holds when one item brings a finite proof. The proof is held before the automatic phase, and that phase takes no further item and adds no first version. In one sequence the automatic graph is a short path into a terminal value: for a hard limit, "reserved," then "accepted," then "released" or "ended," or a single "refused"; for no hard limit, "refused," then "accepted," then "refused" once the link or the participant is ended. A return from "refused" after a withdrawal needs a keeper input. Each link is ended at most once. The candidate pairs are finite because the genesis set, the log, and the proof are finite.

(e) Limit 3 states the cost as a limit. A range that takes a foreign record holds the earlier records of that closed cut in clear text. Encryption is left to 0.1.3.3.6 and to open questions 8 and 9. D46 and D47 define the caller's view from the caller, the policy, and the records at or before the cut. They agree with limit 3.

(f) The replaced paragraph is correct. Choose one closed cut for each record of a finite set. The component-wise maximum is one cut, because a finite set of positions has a maximum. A record belongs to one range, so it lies on the chosen cut that attains the maximum for that range, and that cut is closed, so its causes lie on it and therefore on the maximum. The smallest closed cut is the component-wise minimum, and the minimum argument in D44 is correct. Both constructions stay finite because each chosen cut names a finite number of ranges.

## Checklist

The rows of D24 and D36 have a defined next state. Root records sit beside the table by D18, and objects do not use "end by a cause." INV-DM2 follows from D35. INV-DM3 follows from one policy decision, reused on "reserved" to "accepted." INV-DM4 holds because a reservation is added only when the global count is below that link's own limit, so at most t counted links have limit at most t, and the active ones are a subset of the links whose limit is at most the largest among them. A required end by D29 is the D24 row "end by a cause," and D36a steps 1 and 2 add it.

D39 item 2 and D38 make a hard-limit link inactive at the cut where the effective disposition fails, including the cut where the participant has ended and the disposition record is still "accepted." Case 2 then ends the version from the held cut. A proposed link stays proposed until activate or cancel. Open question 11, signers who can no longer sign, leaves an active link active; it does not make the state undefined.

D25 builds one signer list from the named versions. D27 and D28 accept a threshold of at least one, and a missing rule means every signer, or one signer, respectively. D32 replaces that list with the replacement rule. A "replaces" link with no replacement rule is invalid.

INV-DM1 holds for committed links. Rank is at least 1 and drops at every link participant, and D11 forbids a link as its own participant. The length is at most the largest rank.

The D43 table gives every non-root record at least one cause. The first ordinary object can cite a root type. INV-DM6 holds by finite cause lists and a descending height once a root record is allowed to be a cause. After finding 1, a closed cut shows only states the tables allow. I found no closed cut that the model calls impossible.

D21 and D22 name one first writer. A root record has the home range of its address and has no committing writer, which D18 and D22 state. INV-DM5 is one handoff chain at a closed cut. A child link is a record of the child; after the handoff only the new home range of the anchor commits one.

D47, given a D46 decision that is one result, builds one view in rank order. Participants have a lower rank, so each rank is decided before the ranks above it. D47a is the same shape for versions.

Draft 20's new defects are findings 1, 2, and 3. The full-prefix proof is the rule the author chose, and it matches limit 3.

Sound, each in one line:

- Case 2 and case 3 of an automatic end are one function of the held cut.
- One input order produces one held cut and the same log.
- One sequence takes at most three automatic records between two items.
- Limit 3 matches D46 and D47.
- The component-wise cut in D44 exists and the smallest closed cut is unique.
- D24, D36, and INV-DM2 through INV-DM5 agree.
- A hard-limit link is inactive when item 2 of D39 fails, and case 2 can end it.
- Signer lists and thresholds have one reading.
- Link ranks are well-founded.
- Cause heights are well-founded once a root record may be a cause.
- One home range at a closed cut.
- One viewer view for one caller and one closed cut, if D46's decision is one result.

I could not assess the three machine-checked models, which stop before the draft-18 rules, or the genesis set that 0.1.3.3.1 will actually publish. I did not treat a proof that disagrees with a log the range already holds; section 14 already gives two logs to the replication specification, and that obligation can be met.

OVERALL: SOUND_AFTER_CHANGES
