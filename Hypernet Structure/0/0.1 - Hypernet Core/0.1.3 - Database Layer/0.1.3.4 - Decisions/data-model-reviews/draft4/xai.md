Section 16: three rows are **NOT** answered.

- **Finite past.** D43 gives every record at least one cause and a strictly smaller height. No row has an empty cause list. Infinite descent then forbids every record, so a non-empty log has no finite past.
- **Two ranges could commit one entity.** D21 and D22 bind only the first version. A later version, a disposition, and a handoff have no such rule.
- **Disposition order after a move.** D34 tells each later disposition to cite the one before it. D43’s row “The first record in a new home range” cites only the handoff, and it does not say “also”. A record that is both the next disposition and the first record in the new range is not required to cite both, so the sequence can fork.

The other fourteen rows are answered by the clauses section 16 names.

## Findings

**1. BLOCKING — D29 case 2 contradicts D24 and D39.**  
D24 lets a link move from “proposed” to “active” only when every hard-limit role’s current disposition is “reserved”. D39 item 2 then treats that same cited “reserved” record as enough for the link to be active. D29 case 2 says the home range adds “ended”, with no signature, when a hard-limit role’s effective disposition “is not `accepted`”. “Reserved” is not “accepted”. The note under D39 (“a necessary disposition ends”) is narrower than that sentence.  
Concrete case: limit 1, one participant. The participant records “reserved”. The signers activate and cite that record. This is the only moment D24 allows. Case 2 already holds, so the home range can append unsigned “ended” before the participant can take the D36 step “reserved” → “accepted” (that step needs the active version). A literal closure ends every hard-limit link in that window. The same pair also voids D17 item 8 for a hard-limit participant: when that participant ends, D38 turns “accepted” into “ended”, case 2 fires, and the type’s “does not end when a participant ends” has no effect.  
The count does not let the link stay active above the limit. The failure is the opposite: the success state is an end trigger.  
Smallest fix: fire case 2 only when D39 item 2 is false for that participant (effective disposition is neither “accepted” nor the cited “reserved” record). State that this rule, and D38, override D17 item 8 for a hard-limit role.

**2. BLOCKING — D43 has no first record.**  
Every cause row cites something: a type version, a previous version, a handoff, or a disposition. INV-DM6 then says height is a whole number, 0 or larger, and strictly decreases along causes.  
Concrete case: object O’s first version must cite a version of its type T (D43, D18). D19 makes a link type an entity, so T’s first version must cite a version of T’s type. Nothing is allowed to stop. No height assignment exists, and no range can add a record.  
Smallest fix: one row for a root record, cause list empty, height 0. Name the root types in 0.1.3.3.1. Add one sentence: a record cites the union of the causes of every row it matches (this also repairs the move fork in section 16).

**3. BLOCKING — After the first version there is not always one writer.**  
D21 and D22 say which range commits the first version, and that every other range rejects it. D24 says “A range commits only a valid version” for every later version. D42 lets the old range add one handoff, then add nothing, and lets the new range add a record only after it holds that handoff. The handoff has no signer. INV-DM5 states one home range and does not follow from those rules.  
Concrete case A: ranges A and C both hold version n. Each appends a version numbered n+1 citing version n. Both rows of D24 and D43 allow it. Two current versions, D6 is not a function, INV-DM5 is false.  
Concrete case B: A appends a handoff that names B. Nobody signs it. A is forbidden to append again. B never appends. No range may write, so the entity cannot be ended or repaired.  
Smallest fix: only the current home range appends. A handoff is signed by the current keeper under D30. The old range remains the only writer until the new range commits one record that cites the handoff and the previous head; the old range may instead commit a signed abort. D43 uses the union rule from finding 2.

**4. BLOCKING — D40 changes a committed version, so a cut is not a state.**  
D4: “A version does not change after a range commits it.” D40: erase “remove[s] the payloads of its versions” and leaves the identity record, the digests, and the states. A cut is only positions (D44). Erase is not a record that a later position can order.  
Concrete case: version 1 is committed at position 5 with payload P. Erase removes P. The cut “this range at position 5” now has a different version 1 than the version 1 that was committed. History at that cut (D45) is two different sets. D30’s signature covers the payload digest; the payload it signed is gone, and D4’s immutability is already false.  
Smallest fix: erase is a new record. At a cut after that record, the visible state omits payloads. The committed version, including its payload, stays in history. D4 stays true. If a payload must be destroyed, define history after that record as the digest plus the state, and say so in D4 and D45.

**5. MAJOR — D25, D27, and D32 do not define one signer list.**  
D25 builds one immutable list from the link’s own consent rule. D32 says a “replaces” link’s signers “are the signers that the replacement rule of the type of the old link names.” D27 then says how many of “the signers” must sign any “active” version, and if the type gives no rule, each signer must sign. Nothing ties that number to the length of the list.  
Concrete case A: the old type’s replacement rule names Alice and Bob. The “replaces” type’s consent rule is “anchor only”, so D25’s list is only Carol, the anchor’s keeper. One identity record cannot hold both lists (D7, D25).  
Concrete case B: the signature rule says 2, and the consent rule is “anchor only” (one signer). No version of state “active” can be signed. Activate and every later change are impossible.  
Smallest fix: for a “replaces” link, D32 is the only definition of the signer list, and D26’s existence and cause rules apply to those identities. At the first version, the signature rule’s number is at most the size of that list, and at least 1 when a later “active” version must be possible.

**6. MAJOR — D8 makes the usual signer list impossible to digest.**  
D8: items 1 to 5 of D7 are one leaf each, and “No value is in two leaves.” D7 item 3 is the rank and the signer list. D7 item 4 is the first keeper. D25 “anchor only” sets the signer list to that same first keeper. “named roles” always includes the first keeper too.  
Concrete case: an anchor-only link. Leaf 3 contains keeper K and leaf 4 is K. The identity digest cannot be built under D8, so the link cannot be proposed. The random value inside each leaf does not remove K from both leaves.  
Smallest fix: replace that sentence with “each item of D7 and each role occurrence is encoded in one leaf only; the same identity may appear both as the first keeper and inside the signer list.”

**7. MAJOR — D36 is not a function, and it does not keep INV-DM2.**  
Two rows match one state, and the refused row does not look at the role map.  
Concrete case A: a role with no hard limit, current disposition “accepted”, keeper withdraws. “accepted” → “ended” matches, and “accepted” → “refused” matches. From “refused” the participant may later return to “accepted”. From “ended” no change is permitted.  
Concrete case B: the participant has ended, the link is “active”, the role has no hard limit, and the policy permits. “not known” → “accepted” matches, and “not known” → “refused” matches because “the participant is ended”.  
Concrete case C: P’s range records “refused” for a link whose role map does not name P. D35 only requires some committed version of that address. INV-DM2 is then false.  
Smallest fix: one target for withdrawal (use “ended” for a hard-limit role and “refused” for the other, and delete the other row). Add “the participant has not ended” to both “accepted” rows. Add to D35: the cited version’s role map names this participant and the identity digest matches.

**8. MAJOR — The hard-limit count is not the limit INV-DM4 states.**  
D36: a type “gives a hard limit for a role name”. D37: the count is “the number of different links of that type” whose current disposition is “reserved” or “accepted”. Role name is not part of the count. INV-DM4 counts active links that name the participant “in a role with that limit”, and it does not say the limit is the one in the type version stored in the link’s identity record (D18).  
Concrete case A: role A limit 2, role B limit 2, same type. P is “reserved” on two links in role A. The type-wide count is 2, so a reservation for role B is refused while role B’s own number is 0.  
Concrete case B: type version 1 has no hard limit on role R. Two links are “accepted” through “not known” → “accepted” and are active. Type version 2 sets role R’s hard limit to 1. D18 leaves both links active. Read against the current type, INV-DM4 says 2 is not larger than 1, which is false, and no disposition changed.  
D37 also counts a current “accepted” or “reserved” after D38 has already dropped the link out of D39, so a dead link keeps the slot until another disposition record is written. That does not exceed the limit.  
Smallest fix: count, for one participant and one role name, links of that type whose cited type version gives that role a hard limit and whose current disposition is “reserved” or “accepted”. INV-DM4 uses that same count and that same cited limit. Compare the new reservation with the limit of the role being filled.

**9. MAJOR — The first payload can appoint a keeper who never signs.**  
D7 puts the first keeper in the identity record. D9 puts the keeper in the payload, and D6 says the keeper at a cut is the current version’s keeper. No rule says those two are the same person on version 1. D31 requires the current keeper and the new keeper to sign a change, and that rule starts at a later “active” version. D24’s first-version rows require only the first keeper, or the anchor’s keeper.  
Concrete case: version 1’s identity record says Alice, Alice signs, and the payload says Bob. Bob does not sign. D6 makes Bob the keeper. Bob can end the entity (D24 “end”, current keeper signs). For an anchor-only link the signer list is Alice (D25), so Alice must sign activation while Bob can cancel.  
Smallest fix: on version 1 the payload keeper is the first keeper in the identity record. Any other keeper is a later version that satisfies D31, and the D24 “change” row cites D31.

**10. MAJOR — The history viewer view is not a function.**  
D47 defines the view for the visible state in rank order. The history sentence is only: “A view for a query on history is built in the same way from all versions, with the access policy of each version.”  
Concrete case: at one cut, link L version 2 allows Carol and version 3 does not; covering participant P version 1 allows Carol and version 4 does not. Rank order does not say which version of P must already be in the view before L version 2 qualifies, or whether an old version is shown when the current policy refuses Carol. Two builders can emit different views for the same caller and the same cut. D45 says a query may read history, and that its meaning is defined on this view.  
The visible-state half of D47 is a function; see below.  
Smallest fix: define history by recursion on rank and version number. A version V is an element when V’s own policy allows the caller and each covering participant has a version that this same definition has already included and that is a cause of V, or is that participant’s current version at the cut, whichever one rule you choose. Write that rule in D47.

## Sound

- INV-DM1 holds: a participant link carries a rank (D11), the new rank is strictly smaller (D13, D14), and an object address cannot later be a link address (D3).
- One sequence has one current version: the greatest version number at or before the cut (D4, D6).
- The first version has one home range (D21, D22), given a deterministic resolution function.
- The same link cannot be accepted twice over a hard limit: one disposition sequence (D33), and “released” and “ended” have no exit (D36).
- D26 keeps a missing participant out of the signer list for “each participant” and “named roles”.
- D38 removes the old contradiction of an ended participant staying “accepted” as an attachment.
- For the visible state, D47 is a function of caller and closed cut: objects at rank 0, then links by strict rank, and a covering participant has a smaller rank (D13), so same-rank links do not depend on each other.
- D32’s “superseded” is well-founded by induction on rank, once “active” means D39.
- A closed cut of a non-empty well-founded cause tree contains the transitive causes (D44); the missing piece is the root in finding 2, not the cut definition.

## Not assessed

- The text of 0.1.3.3.1 through 0.1.3.3.7, including the hash, the largest rank, personal-mode agreement, the resolution function, key loss, and the access decision.
- Drafts 1–3 and the six reviews, beyond the sentences in section 16.
- The research reports cited for cost, shape leakage, and trust.
- Whether any model checker has been run. Every invariant here is marked “stated”.
- Message flows, byte layouts, and a policy language, as the brief excludes them. The gaps above are inside this model; they are not those documents.

OVERALL: NOT_SOUND