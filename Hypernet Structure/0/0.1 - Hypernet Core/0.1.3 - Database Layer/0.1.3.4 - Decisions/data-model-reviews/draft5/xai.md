Section 16 is not fully answered. Two of its fixes contradict the tables they were meant to close, and two more break a neighboring definition. The rest of the model holds.

**NOT answered**
- "No first record was possible." Root records are defined, and the new union rule makes them impossible to add.
- "One row of the disposition table." The new exclusivity sentence is false of the table as written.

**Answered, and the fix breaks a neighbor**
- D29 case 2 no longer ends a link whose cited reservation still satisfies D39 item 2. The new predicate is true of every proposed hard-limit link, which D24 cannot end.
- An erase record no longer rewrites a committed version. It removes the only copies of the current keeper and the access policy.

**Answered, and the neighbor still holds**
- One signer list for a "replaces" link (D25, D32).
- "Reserved" to "accepted" keeps the participant version, so INV-DM3 holds of the version the record gives.
- Hard-limit counts are per role name and cited type version. I found no run in which the D39-active count exceeds INV-DM4.
- D47a defines the history view for every cut that still has access policies.
- An entity with no version at the cut is absent (D6).
- After the first version there is one writer: the old range until a signed handoff, then the new range (D22a, D42). A "ready" record grants no writer.
- The first keeper may also be a signer (D8).
- A disposition requires the role map to name that participant (D35).
- Version 1's payload keeper is the first keeper (D9).
- A signature-rule number larger than the signer list falls back to every signer (D27).
- A record that matches several cause rows cites every such row (D43). That rule is what makes root records unsatisfiable.

## Findings

**1. BLOCKING — D18, D7 item 2, D8, D43 (root record).**
A root type's first version is a root record and is the first version of an object: a link type has no role occurrences, so it is an object. D43 says that when more than one row applies, the record cites the causes of each row. The root row has no causes. The row "First version of an object" requires the version of the type named by the type reference. D18 says a root type has no type reference, so that cause does not exist. The home range therefore cannot add the root record. Every later first version cites a type version, so no record of any kind can be added. D7 item 2 and D8 also place the type reference in a leaf of the identity digest, which a root type does not have.

Smallest fix: a root record matches only the root row. In D7 and D8, a root type's identity record has no type-reference item and no leaf for it.

**2. BLOCKING — D29 against D24 and D39 item 2.**
Let L be proposed, with one hard-limit role whose current disposition is "reserved" (the state D24 demands before activation). L has no version "active", so nothing has cited that reservation. The disposition is not "accepted". D39 item 2 is therefore false. D29 case 2 requires the home range to add a version "ended" with no signature, citing that reservation. D24 allows "end by a cause" only from "active", and a version is valid only when it matches one row of D24. The required version is not valid.

If the range adds it anyway, D24 then forbids every later version, so L never activates. The same clash hits D29 case 1 when a participant ends while L is still proposed: the type says L ends, D29 requires a signature-free end, and D24 does not permit it. After L is already ended, item 2 is still false whenever the hard-limit disposition is not "accepted", and a literal reading of D29 asks for another ended version, which D24 forbids.

The healthy case is fine: once the first "active" version cites the still-current reservation, item 2 is true and case 2 does not fire. I found no hard-limit link that stays neither D39-active nor ended with no permitted actor. The keeper can cancel a proposal. From "active", D24 already permits the signature-free end.

Smallest fix: both D29 cases apply only when the current version's state is "active".

**3. BLOCKING — D36, the exclusivity claim.**
The table says that for each current value and each event, one row applies or none does. That is false in two reachable states.

- Disposition "reserved". The range holds the version "active" that cites this reservation, so "reserved" to "accepted" applies. The keeper withdraws, or the participant ends, or the range also holds a later version "ended", so "reserved" to "released" applies. "Holds the version active" stays true after a later version exists, because the earlier version remains in the log. If the range writes "accepted" on a withdraw, D39 item 2 stays true and the withdraw does not take the link out of D39-active.
- Disposition "not known". The link is active, the participant is not ended, it fills no hard-limit role, and the policy permits, so "not known" to "accepted" applies. Some other D37 count for that same participant is at its limit. The refused row says "a count of D37", not "a count for a role of this link", so "not known" to "refused" also applies.

Smallest fix: make the conditions disjoint. "Reserved" to "accepted" requires that the current version is active, cites this record, the participant is not ended, and the keeper is not withdrawing. Withdraw, participant-end, and a current version "ended" match only the release row. Scope the refused row's count to a hard limit on a role this participant fills in this link, and do not use it when the accept row matches.

**4. MAJOR — D40 against D6, D9, D42, D46, D47a.**
Version 1's keeper is Alice. Version 2 names Bob as keeper and denies Carol. Version 3 is "ended". The home range then commits an erase record. D9 stores the keeper and the access policy only in the payload. D40, at a cut that contains the erase, removes every payload from the visible state and from history; history keeps the digest and the state. The identity record still names Alice, not Bob. D6 says the keeper and the access policy at that cut are those of the current version, and the cut no longer contains them. D47a items 1 and 3 admit a version only when that version's access policy permits the caller, so the history view is not a function of caller and cut once an erase is in the cut. D42 still requires the current keeper's signature on a handoff, and the cut does not determine who that is.

D47 itself, the viewer view of the visible state, does not read erased entities: erase happens only after "ended", and D45 keeps only active objects and D39-active links. The gap is D46 as a predicate on an erased entity, D47a, and any later record that needs the keeper.

Smallest fix: erasure removes the payload body only. Each version keeps, as metadata that history still contains, its state, payload digest, signatures, keeper, and access policy.

**5. MINOR — INV-DM5's quantifiers.**
D22a and D42 do give one writer of version, disposition, erase, and handoff records. A "ready" record is outside the D22a list and does not by itself make INV-DM5 false. Three quantifiers are still loose. The invariant says "each cut", while a cut that is not closed can contain the new range's first record and omit the handoff that record cites; at that cut the old range is still the home range and the new range has already added a D22a record. It says "each entity", while an absent link has no home range (D21 fixes the home range only at the first version; D6 gives the absent entity no state). It says "after the last handoff" when a cut may contain no handoff.

Smallest fix: at each closed cut, each entity that has a version at or before the cut has one home range, the range named by the last handoff in the cut, otherwise the first home range. Only that range has a D22a record for it after that handoff, or at any position when there is no handoff.

## What is sound

- INV-DM1. Rank is a positive integer and strictly decreases along a participant link (D11, D13, D14), so there is no cycle and every such chain is finite.
- INV-DM2. D35 admits a disposition only for a committed link version whose role map names that participant.
- INV-DM3. A new "reserved" or "accepted" record uses a participant version whose policy permits it, and "reserved" to "accepted" copies that same version.
- INV-DM4. Reservations for one participant are one step in one log, a new reservation is admitted only when the pooled count is below the new link's own limit, and every D39-active hard-limit link is in that pooled set. I found no closed cut where the active count exceeds the largest cited limit.
- INV-DM6. Height is a whole number and decreases along causes, so every cause chain is finite.
- D24's object and link transitions, including cancel, ordinary end, and end-by-cause from "active".
- D25–D32. A link has one signer list; D26 makes consent-rule signers exist; D27's fallback is satisfiable; "superseded" is well-founded by induction downward on rank.
- D42 with D22a. No handoff leaves the old range as the only writer; a handoff moves the writer to the range named in the signed record.
- D47. Participants have strictly smaller rank, so the rank-ordered viewer view is a function of caller and closed cut. Covering roles and hidden roles have a determined effect.
- D44. For records that can actually be added, finite descending height gives a closed cut containing any finite set.
- D39's separation of version-state "active" from "active at a cut". A cited reservation keeps a hard-limit link active until that disposition ends; the slot is then freed only by a later disposition record, and the keeper can write that record.

## What I could not assess

- The texts of 0.1.3.3.1 through 0.1.3.3.7, the cited research reports, and drafts 1–4. Section 16 was judged only against this document.
- Whether 0.1.3.3.1 in fact names root types, and the numeric value of the largest rank. Acyclicity does not need that number; the uniform bound in INV-DM1 does.
- Whether 0.1.3.3.6 can recover keys so that an end rule remains satisfiable after every signer loses their keys. A hard-limit link can still be ended with no signature once D39 item 2 is false and the current state is "active". A link with no hard-limit role has no such path.
- Message order, byte layouts, and the hash function. This document defers them. The contradictions above are inside the logical rules, so no protocol can satisfy both sides.

Open questions in section 15 do not, by themselves, falsify an invariant. Question 5 leaves the uniform rank bound unnamed; the descending-rank argument still rules out cycles.

OVERALL: SOUND_AFTER_CHANGES