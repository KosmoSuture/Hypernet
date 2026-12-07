The five draft-21 edits hold together. I am checking one neighbouring rule that still treats a root record as an ordinary cause, and then I will write the verdict.

Draft 21 fixes the draft-20 root-record failures. Three local gaps remain. None of them needs a new mechanism.

## Findings

### 1. MAJOR — D21, D42, D1

A handoff is valid if the keeper signs it and the causes exist. Nothing requires the digest to be the digest of the link addresses actually committed below the anchor.

Concrete case. Anchor E is on range H. H has committed a first version of link L below E. The keeper submits a handoff to range N whose digest is the digest of the empty list, and N is given that empty list. D36a tells N to take the list because the digest matches. D42 then lets N commit a new link that reuses L's address, because that address is not in the list N holds. Both records are permitted. D1 fails. The proof of the handoff already contains L, because L is earlier in H's log (D36a, item 1).

Smallest fix. In D42, the handoff is valid only if its digest is the digest of exactly the set of link addresses of first versions below the anchor that are at or before the handoff in the old home range's log. The new home range accepts the list only when the list is that set.

### 2. MINOR — D14a and D17 item 3

A root type as a participant has two permission rules.

Concrete case. A role has the mark "any object". The first version of a link names a root type in that role. D17 says the mark permits each object. D14a says the role permits a root type only if the list of the role contains that root type's address. The mark is not a list of addresses. Acceptance of this first version has two answers, so the next record of the range is not a function of state and input for this request.

Smallest fix. Add one sentence to D14a: the address rule applies to a role that gives a list of types; the mark "any object" permits a root type, because a root type is an object. The opposite sentence is also sound if the mark is meant to exclude root types. The document must pick one.

### 3. MINOR — D42 and D43, first move of a root type

D43 lets a cause that is a root record be held with no proof. D42 still says the new home range adds a record only after it holds the handoff's causes "with the proofs".

Concrete case. Root type T has no later version. Range N writes a ready record that cites the root record. Range H is the first home range and writes the handoff, citing that same root record. D43 allows H to do this. After the handoff, H adds no further record for T. Under a strict reading of "with the proofs", N never starts, because the root record has no proof. INV-DM5 says N is the home range. No range can add the next record.

D43 is the general rule for every add, and its exception should govern. One sentence in D42 removes the fork: the new range needs the proofs that D43 requires, and a root-record cause needs none.

## Section 16

Every row is answered. No fix breaks a neighbour, except the D42 wording in finding 3, which the root-record cause now reaches.

- Closed cut versus a root record: answered. D44 case 1, the glossary entry for cause, and the held-cut argument agree.
- Named version can be a root record: answered. D6a case 3 and the root-type paragraph, with D18 limited to validating the root record itself.
- Access decision and signature test are total: answered. The input lists and section 14 match.
- Range identity is part of the state: answered. The claim is about two nodes of one range.
- Empty log position: answered. Position 0, and the held cut before the first item is all zeros.
- Genesis set: answered. Four conditions, delegated. See (e) below. Delegation is enough.
- The two section-16 follow-ups from draft 19: answered by those rows.
- Rank limits of a replacement: left open on purpose (section 15, item 16). It does not make an invariant false.

## The five attacks

(a) D44 is one definition of "at or before a cut", and the closed test uses it. A root record is at or before every cut and has no cause, so the genesis set does not make a cut fail. A non-root cause still has to sit at or before the cut's position, so a cut is not closed when a cross-range cause is missing. "Committed before" remains only as one disjunct of "cause" (glossary, and the type reference in D18). Position is defined for log records; a root record has none, and no remaining rule asks a root record for a position. The smallest-closed-cut argument and the held-cut argument both treat case 1 separately and still follow.

(b) A held root record is a legal named version, with no proof. "No rule uses a named version to make a root record valid" applies only to the root record itself.

- Later version of a root type. Cases 1 and 2 are empty when this range has added nothing and there is no handoff. Case 3 returns the root record. The new version cites it. D43 does not ask for a proof.
- Root type as a participant or as a type reference. The same lookup. The cause needs no proof. The keeper in that header is the signer D25 uses.
- Disposition item 5. The participant exists, so the stored number is the named version's number, which is 1 when only the root record exists. Item 6 uses "none" only when the participant does not exist.
- Ready record. The new range is not the home range, so case 3 applies, and it cites the root record.
- First handoff. The old range cites that named version. This is the case in finding 3.

The sentence "if the home range added no version and there is no handoff, cases 1 and 2 give no version" stops case 1 from treating the root record as a version this range added.

(c) The input lists are complete for the way this model uses them. The access decision takes the named version, the link, the cited version of the link, the value, the purpose, and the records the range holds. Role map, type, and keeper are in those records. The signature test takes the covered items (D30), the signer, the keys valid from the held records, and the held records. The test runs when the home range commits the record, so "keys valid from the records held now" is D30's "valid when the home range committed". A received record is taken on its proof, not by running the signature test again, so the test does not need a past cut as a further input. No-record keys of a genesis keeper are the empty-history case of that same key function; see (e). Both functions can return yes or no for every input value. 0.1.3.3.6 can meet this.

(d) The next record is a function of the state and the next input item. The state is the range identity, the log, the held records and D42 lists, and the count of items taken. An empty log is position 0. Before the first item the held cut is position 0 on every range, it contains only root records, and it is closed. Steps 1 and 2 of D36a pick one automatic record by a total order, and each field of that record has one value. Two nodes of one range, same state, same input order, add the same records. The input order is a requirement on 0.1.3.3.4, and a single consensus order meets it. The only gap is finding 2, which leaves one request (a root type in an "any object" role) with two answers.

(e) This is a stated requirement on another document, and it is enough. It is not a hole in this document. The genesis set is root types only. The keeper a root record names need not be in that set and need not have a version. No rule here requires either. D24's first signed step is that keeper signing a later version of the root type, or signing the first version of another object. D43 does not cite a version of the keeper. D30 accepts a key that 0.1.3.3.6 treats as valid with no earlier record of that identity. Section 14 already requires those keys. A pure function of signer identity and held records can return them when the held records contain no key history. Every correct node has the same function, so (d) still holds. D31 and D32, which do cite a version of an identity, are not on this first step.

## The nine checks

1. Section 16: no row is unanswered. Finding 3 is the only neighbour the edits disturb.
2. D24 and D36: every state the tables name has a meaning. Ended and released have no exit, on purpose. Objects do not end by D29. A hard-limit reservation is one sequence, so the cited "reserved" record is unique. INV-DM2, INV-DM3, and INV-DM4 hold. INV-DM4 uses the largest hard limit among the versions the active links name, which matches a later version that raises a limit. A required automatic end or release is one of D36a items 2 to 6, or step 1 of D29.
3. D39 with D38 and D29: a link stops being active at the cut where a hard-limit disposition or a required participant ends, and the count of active links does not include it. The home range then adds the ended version from the records it holds. A proposed link that was refused can still be cancelled by its keeper. No reachable state is active past a hard limit, and none is stuck with no party and no automatic record.
4. D25 to D32: each consent rule builds one non-empty signer list from cited versions. A root-type participant contributes the keeper named in the root record, whose keys come from 0.1.3.3.6. D27 and D28 each ask for one signature or more from that list. D31 adds the new keeper, who must have a non-ended named version. A keeper with no version can sign the first record and cannot be the target of D31; that is determined, and it does not block the first step.
5. INV-DM1: a participant link carries a rank, the rank drops at each step, and it starts at 1 or more. No cycle, and the chain is at most the largest rank. An object address cannot later be a link address.
6. D43, D44, INV-DM6: every non-root record has a row, a finite cause list, and one height. The first object and the first link can cite a root record and can be added. The empty cut is closed and contains the genesis set. A closed cut does not show two home ranges, a version after "ended", or a disposition after "released" or "ended". REQ-DM3 is not proved here; a protocol that adds a record only after a finite closed cut of its prefix exists can meet it. The infinite cross-range example in D44 is correctly excluded from INV-DM6 and correctly left to 0.1.3.3.4.
7. One writer, except finding 1. The first home range of an object is the range 0.1.3.3.5 gives for its address. The first home range of a link is the anchor's home range at the first version. After a handoff, only the new range adds a record of D22a. A ready record gives no write right. Root records have no writer; later versions of a root type have the home range D22 names. INV-DM5 holds, including at the empty cut, where every root type is present and its home range is that first range.
8. D46 and D47: given the D46 requirement, there is one viewer view for one caller and one closed cut. Rank strictly decreases along participants, so the sweep from rank 0 decides each link after its participants. Root types are objects of rank 0 and are current at every cut, so a covering root-type participant is decided before the link. 0.1.3.3.6 can make the view decision a pure function of caller, policy, and records at or before the cut.
9. Draft 21 itself does not reopen the closed-cut test, the named-version cases, the state tuple, or position 0. The new interaction is finding 3: a root record is now a normal cause of a handoff, and D42 was not updated. Finding 1 and finding 2 are in the current text and are not created by the five edits.

## What is sound

- D44 case 1 makes every ordinary cut well-defined, and a root cause no longer blocks closure.
- D6a returns exactly one named version for a root type, including for a later version, a participant, a disposition number, a ready record, and a handoff.
- The access and signature requirements can be met by 0.1.3.3.6 without a second source of truth.
- The range state, including identity and position 0, determines the next record once those two functions and the input order are fixed.
- The first signed step does not need the keeper to be a genesis entity or to have a version.
- INV-DM1 through INV-DM6 hold on the records the tables permit, apart from D1 under finding 1.
- The viewer view is one function of caller and closed cut once D46 is met.

## What I could not assess

I did not run a model checker; the document already requires that check before approval. I did not judge the open questions in section 15, because none of them makes an invariant false. I did not judge byte layouts, the hash function, or the policy language. I could not confirm that a future 0.1.3.3.6 will in fact define the two total functions; I can confirm that this document's requirements on it can be met.

OVERALL: SOUND_AFTER_CHANGES
