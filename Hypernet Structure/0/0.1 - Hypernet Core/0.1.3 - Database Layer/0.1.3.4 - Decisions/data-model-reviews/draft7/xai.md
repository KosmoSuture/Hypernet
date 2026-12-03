The two blockers are local definition holes. Rows 2–6 of section 16 are answered. Row 1 is not.

**1. BLOCKING.** D14a requires a cause that D43 does not list.
D14a: "In each other case, the participant must exist, and the first version of the link cites the current version of the participant as a cause."
D43's row "First version of a link" cites the type, the identity record of each participant link, the current version of each D26 participant, the anchor's current version, and the anchor's last handoff if there is one.
Concrete case: consent rule "anchor only", so D26 cites nobody. Role R permits only type T, or R has a hard limit. Participant P is an object. The first version of link L is committed with only the D43 causes. A closed cut includes that version and omits P's version. The cut is closed under D43. At that cut P is absent, which D14a forbids, and P's type is not in the cut.
Smallest fix: add to that D43 row the current version of every participant that D14a requires to exist.

**2. BLOCKING.** Section 16's answer to the absent-participant type bug does not work with D17.
D14a allows an address with no entity "only if the role permits each type of object and the role has no hard limit," and says an object created there later still obeys the role.
D17 item 3 gives "the types of entity that can fill it". D18 fixes the type version for the life of the link.
Concrete case: the role lists every object type that exists when the type version is written. A new object type is created later and an object of that type is created at the empty address. The role never permitted that type. The other reading, that "each" means every object type that will ever exist, cannot be written as a D17 list, so the D14a exception never applies.
Smallest fix: in D17, let a role permit either a list of types or the marker "any object". Allow a missing participant only for "any object", no hard limit, and an object address (D3).

**3. MAJOR.** "The keeper of the participant withdraws" is not a defined guard.
D36 uses it for reserved to released, accepted to ended, and accepted to refused, and uses "did not withdraw" for reserved to accepted. D33 gives the disposition record no signature and no other keeper act. D31 says the keeper controls dispositions. Section 14 does not assign this act to the security or replication spec.
Concrete case: a reserved record, the link still proposed, the participant not ended. One reading lets the home range write released at any time. Another reading has no checkable event that makes the guard true. The mutual-exclusion claim in D36 ("the conditions of two rows with the same from value are not true at the same time") cannot be checked while that guard has no meaning.
Smallest fix: a withdrawal is a disposition record signed by the current keeper; that signature is what makes the guard true. Link-ended and participant-ended stay as they are.

**4. MINOR.** The identity-digest leaves contradict each other.
D8: "Each of the items 1 to 5 of D7 is in one leaf only."
D7 item 2: a root type "has no such item and no leaf for it (D8)". Item 3 exists only "for a link".
Concrete case: a formal encoding of a root object's identity digest either includes a leaf for item 2, or omits it. D7 and D8 pick opposite sides. Object digests have the same split on item 3.
Smallest fix: D8 should list the leaves that exist: items 1, 4, and 5 always; item 2 except for a root type; item 3 except for an object; one leaf per role occurrence for a link.

Sound:
- Section 16 row 2: an end by a cause copies keeper, access policy, and payload digest, and keeps the same payload, which covers every header field in D4.
- Section 16 row 3: reserved to accepted follows the first active version, the same test as D39 item 2.
- Section 16 row 4: an absent participant's disposition can record "none", and only "refused" may do so.
- Section 16 row 5: an end rule selects one signer or more; if the type gives no rule, one signer of the list is enough.
- Section 16 row 6: a "replaces" first version cites the old link's type version and each D32 signer identity, and the general first-link causes still apply.
- INV-DM1: participant rank strictly decreases, so a cycle and a chain longer than the largest rank are both excluded.
- D24, D36, D38, D39, and D29: no closed cut was found where a D39-active link exceeds INV-DM4, and no state was found that is neither active nor ended with no defined action, once "withdraws" is defined.
- D25–D32: signer lists are non-empty, cited identities exist, and an over-large threshold falls back to every signer.
- D42, D21, D22, and INV-DM5: a ready record grants no writer; one handoff names one new range; the old range stops.
- D46 and D47: given the access decision, the viewer view is a function of caller and closed cut, by rank order.
- INV-DM6 and D44: height decreases to a root, so the causal past is finite, apart from the missing D14a cause above.

Could not assess: the text of drafts 1–6, so nothing about which defects draft 4 introduced; the external specifications named in section 14; whether loss of keys in 0.1.3.3.6 can restore a required signer; the concrete languages of access policy and of the end rule.

OVERALL: SOUND_AFTER_CHANGES