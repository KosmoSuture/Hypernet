The model is not sound. Five rules are unsatisfiable or admit two writers or a cycle. Do not build the protocol on draft 3 as it stands.

Section 15, rows that are **not** answered:

- **"Proposed" to "active".** Versions are immutable now. Which version is current is still undefined, and D5 conflicts with D37.
- **Cycles / finite rank.** The arithmetic holds only for a participant link that already has a stored rank. A bare address is unchecked.
- **Change of owner.** Signers are fixed, and key loss is handed to 0.1.3.3.6. D24 assumes the keeper changes, and no record defines that change.
- **A hard limit bounds the links.** The counter still goes over the limit (finding 4).
- **Causes and closed cuts.** The table and INV-DM6 are real. The first disposition's causes cannot be satisfied, and a 6.4 item 5 end has no row.
- **Offline number.** A random component needs no allocator. D22 still gives the offline device no home range that may commit the version.
- **Viewer view.** "Can be hidden" is specified. "Can see", and what a redacted link contains, are not.

Answered, and not repeated below: naming an ended entity (D35); pinning a type version (D17, D19; law is open question 4); release of a failed proposal, with the unreachable-home bound left as open question 2; one handoff after a single birth, on a closed cut; complete address components (D2, D20); proofs demoted to REQ-DM1 and REQ-DM2; D46 stating its losses; D30 existing (whether it is enough is open question 1); D34 for who sees "refused".

## Findings

**1. BLOCKING. An entity has no birth home, so two ranges can both commit it.**
D22: "Each entity has exactly one keeper and exactly one home range at each position. Only the home range adds a version." Nothing chooses that range. D20: "A range that receives a first version with an address that exists rejects it (D1)." "Exists" is local to the log in front of that range.
Case: Range A and range B are partitioned. Each receives a first version for `Anchor/~n`. The address is absent in both logs, so each commits. No handoff exists. Both ranges have added records. INV-DM5 is false. If the payloads differ, D1 is false. The D20 note ("a device that is not connected can make a link") has the same hole: a device that is not already the one home range has no log that may add the version (D22).
Fix: The home range of a new link is the home range of its anchor, and only that range may commit the first version. Define the object's birth range the same way, by address. Any other range rejects a first version.

**2. BLOCKING. INV-DM1 does not hold. A bare address can close a cycle.**
D13 and D14 decrease the rank only for a participant the role occurrence already classifies as a link and for which the range holds an identity record. D11 attaches a digest and a rank only "if the participant is a link". D16 allows a role occurrence to name an address with no entity. Rank is not part of that occurrence.
Case: L1's address is `A/~1`, its rank is 1, and one role names `A/~2` with an address only. `A/~2` does not exist, so D14 does not run. L1 is committed. L2 is then created at `A/~2`, rank 2, naming L1 with L1's digest and rank. D14 passes for L2. The entity at `A/~2` is now L2, so L1's participant is L2, and L2's participant is L1. Self-naming is the one-link form: the writer already knows `A/~r` and puts that address in L's own role map with no rank. After commit, L participates in L. D13's "larger than the rank that it gives" is vacuously true when no rank is given.
Payload erasure does not create this. The hole is the missing edge at acceptance.
Fix: Reject a role occurrence whose address is the link's own address. A link-shaped address is valid only with the digest and rank of a first version that is already committed, checked by D14. Require 0.1.3.3.1 to make link addresses and object addresses disjoint, so a D16 dangling object address can never later be a link.

**3. BLOCKING. The identity digest does not pick out one participant relation.**
D7: "Each item of D6 is one leaf, and each role occurrence is one leaf." D6 item 3 is already the role map, which contains those role occurrences. The tree therefore commits two copies. D7 also says each leaf contains a random value "that only the holders of the entity know", and that a host therefore cannot test a guess. D14 requires the accepting range to hold the identity record, and that record is the first version in the home log, so the home range holds every leaf.
Case: The role-map leaf names participant link P with rank 1. A separate role-occurrence leaf names a different address. The root matches the record, so D14's digest check passes. The rank check has two possible subject sets. One of them is an edge with no rank. A holder can also show the contradictory leaf with a Merkle proof; D7 says that showing one leaf is the point of the tree.
Fix: One partition only: one leaf per role occurrence, and the role map is that list. No second copy. State the salt length as a requirement on 0.1.3.3.1. Limit the secrecy sentence to a party who is shown a subset of the leaves.

**4. BLOCKING. The hard-limit rules cannot be kept together.**
D18 limits "the number of links of this type for one participant". Section 6.4 item 2 counts "role occurrences of that type" whose current disposition is "reserved" or "accepted". D10 lets one entity fill two roles of one link. D37 lets the active version cite a "reserved" record that is no longer current. Item 3 then says that when the participant range receives "active", it adds "accepted", with no check against the current disposition or the limit.
Case: The limit is 1. The participant writes "reserved" for link A, then "refused" (D34). The count is 0. The reserved record is still in the log. A's home commits "active", citing that record. Link B reserves, becomes active, and is accepted. The count is 1. A's "active" version then arrives, and item 3 adds "accepted" for A. The count is 2.
The same counter rejects a single legal link: one participant fills two roles, the first reservation sets the count to 1, and the second role cannot be reserved, so D37's causes can never be completed.
A second sequence leaves the attachment undefined. The participant ends (D39). Later the range receives "active" and item 3 writes "accepted" after the end version. D32 then says the current disposition is an attachment. D39 says an attachment is not active at a cut that contains the participant's end. D36 item 3 still sees "accepted".
INV-DM2 and INV-DM3 stay true on these logs. The limit rule does not. Open question 2 (a reservation held only because the link home is unreachable) is a different case and is not this finding.
Fix: Count distinct links, once per participant. Cite the current disposition, and accept only from a current "reserved". If the current value is "refused", "released", or the participant has ended, do not write "accepted"; the link home writes "ended". On the participant's end, map reserved to released and accepted to ended.

**5. BLOCKING. The end rules assign different signer sets to the same version.**
D26: if the type gives no signature rule, "each signer must sign" a version. D29: if the type gives no end rule, "one signer is sufficient" for "ended"; if the type says the link ends when a participant ends, the home range adds "ended" "with no signature". Section 6.4 item 4: for a proposal, "the keeper alone can end it", and the end rule does not apply. Item 5: when a hard-limit accepted disposition ends, the link home "adds the version ended", and it does not say which signatures that version has. D24: a later keeper of a participant "does not become a signer" and does control the disposition. No record type changes the keeper.
Case: Two signers, and the type states neither rule. An "ended" version signed by one of them satisfies D29 and violates D26. Separately, the type says the link ends when a participant ends, and it states no signature rule. D29 requires a version with no signature. D26 requires every signer on that same version. No version meets both, so the link cannot end. Separately, a proposal's reservation never arrives and there are two signers. Item 4 tells the keeper to end it alone. D26 still requires the other signer. Separately, a successor keeper, who is not a signer, ends the hard-limit disposition. Item 5 tells the link home to append "ended". D26 rejects that version unless every original signer signs. Until they do, D36 item 3 says the link is not active and D5 says it is not ended. A new "accepted" before the ended version lands makes it active again.
Fix: One rule owns "ended". Signature rule for ordinary versions; end rule for "ended"; item 4 only when the keeper is the sole required signer, or state that a proposal's end is signature-free and name it as an exception to D26. Make item 5 either signature-free, citing the disposition as a cause, or a request the signers must still sign. Define the keeper-change record, or delete the claim that the keeper changes.

**6. MAJOR. Several active versions, and a first active version has no causes.**
D5 allows "proposed" zero times and "active" more than once. D4 gives each version a number and does not say numbers are unique or ordered. D7 puts the access policy in the payload. D37: an "active" version "cites as causes: the version before it", which a first version does not have.
Case: The only version is "active", or version 2 and version 3 are both "active" with different policies. D45's "can see" depends on that policy. The cut has no rule that picks the payload.
Fix: The first version of a link is "proposed". Version numbers start at 1 and increase by 1. The current version at a cut is the greatest number at or before the cut, and the state and the payload are that version's.

**7. BLOCKING. The first disposition can never be added, as D42 is written.**
D42: a range adds a record only if it holds each cause. A disposition record must cite "the disposition record before it for the same role occurrence". The first "reserved" has no predecessor, so the range does not hold each listed cause. Every hard-limit activation starts with that record (D37, 6.4).
The same table has no row for an "ended" version caused by 6.4 item 5. "Ended because a participant ended" is a different row. A closed cut can contain the item-5 "ended" version and a participant position where the disposition is still "accepted", because that disposition record is not a cause.
Fix: Cite the previous disposition only when one exists. Add a row: an "ended" version caused by a hard-limit disposition cites that disposition record.

**8. MAJOR. After a normal end, D14's re-check has no defined result.**
D15: an identity record named by a valid link "is not erased while that link is not ended." After that, erasure is allowed. D38 keeps the identity record "subject to D15 and D19", which is the same limit. D14: "A range that receives a link from a different range does this check again", and the check needs the participant's identity record.
Case: L names P. Both are ended. No non-ended link still names P, so P's identity record is erased. Another range receives L and must run D14. It does not hold P's record. Reject and accept are both unsupported. (A law that demands erasure while L is still live is open question 4, and is not this case.)
Fix: Identity records and named type versions are kept for the life of the log. Payload bytes may be removed. Strike "subject to". A later range checks the digest and the rank stored in the namer's own identity record.

**9. MAJOR. The viewer view is not a defined function of the cut.**
D45 uses "can see" and never defines it. It is not in the section 13 assignments except as whatever 0.1.3.3.6 puts in an access policy. The covering test is recursive: a covering participant may itself be a link.
Case: L's covering participant is link P, and the caller's policy allows L and P. P's covering participant is object O, and the policy refuses O. If "can see" means the policy allows it, L is in the view and P is not, so the view has a covering edge to an entity the view does not contain. If "can see" means "already in the view", L is excluded. Both readings fit the text. Separately, a type may mark every role "can be hidden" (D18 item 4). The covering test is then vacuous, every role is omitted, and the view holds a link with an empty role map, which D8 forbids for a link. D45 also does not say whether a proposed, ended, or superseded link is included, so D44's two query modes (visible state, history) have one view.
Fix: Define "can see" as the access decision of the current policy version at the cut. Put a link in the view only when every covering participant is itself in the view. Allow a redacted view-link to have an empty role list, and say it is a view element. Say whether the view is built from D44's visible state or from history.

**10. MAJOR. A handoff can disagree with the log it sits in.**
D41: the handoff "gives" the last position and "the current dispositions of the entity." D42 gives the handoff itself no causes and no equality check. A closed cut that contains the handoff contains the earlier log on that range as well, because a cut is a position.
Case: The log has an accepted disposition and versions through position 10. The handoff at position 11 names last position 3 and lists the disposition as "refused". The new range "holds the handoff with the proof" and continues from it (D41). The cut contains both the log and the snapshot. Which dispositions and which version prefix the new range appends to is undefined. INV-DM5's "one home range" does not choose between them.
Fix: The handoff cites the last version and each current disposition record, by position. It carries no second copy. The new range reads those records.

## Sound

- D13–D14: on an edge that stores a rank, the rank is a positive integer and it strictly decreases, so that chain is finite and has no cycle. The bound is the maximum from 0.1.3.3.1 (open question 5 asks only what the number is).
- D36 item 4: a "replaces" link has a higher rank than the link it names as old, so "active" has one value by induction from the largest rank.
- INV-DM6: finite causes plus "committed before" give each record a finite past. D43's claim that a finite set sits inside some closed cut is true, because a log prefix is finite and causes are already committed. The one-line appeal to INV-DM6 leaves the prefix out; the claim still holds.
- After a single birth range exists, one handoff and "no further records on the old range" give one writer on a closed cut.
- D17 and D19 pin the type version for as long as the entity has not ended.
- D32, D33, and INV-DM2: the current disposition is the latest record, and that record cites a committed link version.
- D46 and D47 say what they drop. REQ-DM1 and REQ-DM2 are requirements on other documents, not invariants.
- D20: on one home log, a duplicate address is rejected. The length is correctly left to 0.1.3.3.1.
- D2: prefix is by complete components, so the address tree is well defined at this level.

## Could not assess

The other specifications and the cited research reports were not in the material. In particular: whether 0.1.3.3.1 actually sets a finite rank and a salt length; whether 0.1.3.3.6 can define keys, loss of keys, and the policy language D45 needs; whether REQ-DM2 can be built once redaction and the leaks in open question 9 are taken into account. The four draft-2 reviews were not here, only the paraphrases in section 15. Message flows, byte layouts, and a named hash function were out of scope, and nothing above depends on them. D38's phrase "subject to D15 and D19" is ambiguous; finding 8 is the reading under which identity records may disappear after the naming link has ended.

OVERALL: NOT_SOUND