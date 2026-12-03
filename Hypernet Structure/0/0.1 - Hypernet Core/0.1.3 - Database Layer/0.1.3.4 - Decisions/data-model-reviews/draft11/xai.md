Section 16’s eight rows are answered. Two of the new sentences are false, both in cases a one-move check does not reach. Do not rely on the model until those two are fixed. The fixes are local.

**1. BLOCKING — INV-DM5, D43 (handoff row and “first record in a new home range”), D42**

INV-DM5 says the home is the new range in the handoff with the largest height, and that “each handoff record of an entity cites, through its causes, the handoff record before it,” so height is one order. D43’s handoff row requires the ready record, the current version, and the last record of each non-empty disposition sequence. It does not require the previous handoff. The row “the first record in a new home range” requires a handoff cause only for the first version and the first new disposition record.

Case A. Object E has version 1 at range A and no dispositions. A hands E to B. Call that handoff H1, height 100, citing version 1. B adds no version and no disposition, then hands E to C. C’s ready record cites version 1 and can have height 2. H2 cites that ready record and version 1, so its height can be 3. H2’s causes do not include H1. D44 allows a closed cut that contains H1, H2, and a version that C adds citing H2. The largest height in that cut is H1, so INV-DM5 names B. D42 says that after H2 the home is C and B adds no further record. C’s version is a D22a record in the cut. INV-DM5 is false on a cut the rules allow, and it contradicts D42. Two handoffs can also share a height, so “the” handoff is not unique. A replication spec cannot keep both the D42 rule and the INV-DM5 test.

Case B. E is ended at A and handed to B. B’s first record is an erase. D43’s erase row cites the ended version and does not cite the handoff. A closed cut can contain the erase and the ended version and omit the handoff. INV-DM5 then names the first home, while B added the erase.

Smallest fix: every handoff cites the previous handoff of that entity when one exists. Every first D22a record a new home adds — version, disposition, erase, and the outgoing handoff — cites the handoff that made it the home. Define the home as the new range named by the unique handoff in the cut that no later handoff in the cut cites. Keep height only as a consequence of that chain.

**2. BLOCKING — D6a cases 1 and 2, against D4, D6, D24, and D42**

Case 1 is “the last version of the entity in the log of the range that commits the record, before the record,” and it wins over case 2. Case 2 is the version cited by “the handoff record,” and only when this range is the home because of a handoff. D42 says the new range is a different range from the old one, so a later handoff may name a former home.

Case. A commits versions 1 and 2 of E (active, keeper K1) and hands E to B. B commits version 3 (ended, keeper K2) and hands E back to A. That handoff cites version 3. A holds version 3 as a cause of the handoff, and D42 says the handoff contains no copy of it, so version 3 is not in A’s log. A’s log still ends at version 2. Case 1 selects version 2. Case 2 is not reached. Case 2 also does not say which handoff, and A already has the older handoff in its log.

On that named version the state is active and the keeper is K1. A can number a new record 3, cite version 2 as the version before it, and satisfy D24’s change row on that view, while B’s version 3 is already ended. The cut then has two records numbered 3, so D4’s one sequence is false and D6’s “the version with the largest number” is not a single record. The same named version lets K1 sign a further handoff that cites version 2, and the next range never receives the ended version 3. D36a items 5 and 6 record item 5 as version 2, so a new grant is checked against version 2 while the range holds version 3.

Smallest fix: case 1 applies only to a version this range has added since the handoff that makes it the current home, found by following versions back to that handoff. If there is no such version, case 1 does not apply. Case 2 uses that same handoff, the one finding 1 makes unique, and the version it cites.

**3. MINOR — D36a, the sentence after the table**

“The version of the link that is a cause in items 3, 5 and 6 can be ‘ended’ (D6a).” Item 3 cites an ended link. Item 6 can cite an ended link, because refuse applies when the proposed and active rows are false. Item 5 applies only when a D36 row to “reserved” or “accepted” applies, and those rows require the current version to be “proposed” or “active.”

Smallest fix: restrict that sentence to items 3 and 6.

**Section 16.** None of the eight rows is unanswered. One named version by a fixed order; an ended version may be cited; item 5 has a value on a first move; a withdrawal signature covers the digest of the record before it; the first post-move disposition cites the handoff and the signature omits causes; “accept again” is a keeper input; INV-DM5 says the new home range; the ready record is tied to the same entity and the same old range. Those edits do not break a neighbour, apart from the holes in findings 1 and 2.

**Sound**

- D24, while one range remains home without a return, gives each version one predecessor and no successor of an ended version.
- D36 and D36a, for one tenure, are a function of the log and the keeper input. “Released,” “ended,” and “refused” on a hard-limit role are terminal and have a meaning. A permitted reservation does not make the D39 active count larger than the hard limit INV-DM4 states, which is the largest limit among the type versions those active links name.
- Under D38 and D29, a link stops being active at a cut where a hard-limit effective disposition is no longer the cited reservation or “accepted,” or where a participant ends on a type that ends with its participant, and end-by-cause is a permitted version with no signature. The keeper of a proposed link can cancel it after a withdrawal.
- D25–D32 give one non-empty signer list. A threshold above that length means every signer. The default end rule is one signer. A keeper change adds both keepers. A “replaces” link whose cited type version has no replacement rule is invalid.
- INV-DM1 holds: a participant link carries a rank, D13 makes the link’s rank strictly larger, D14 checks it against the identity record, and D11 rejects a self-reference, so the chain stops by the largest rank.
- D46 and D47 make the viewer view a function of the caller, the closed cut, and the access decision. Objects have rank 0, a participant link has a strictly smaller rank, and redaction and dispositions follow membership.
- D21, D22, and D42’s local rule give the first version one writer, require a different new range, and tie the cited ready record to that range, the same entity, and the same old range. Under D42 alone the old range stops and the new range is the writer.
- The other D43 rows can be satisfied. A reservation cites the proposed version and the active version cites that reservation, so that pair does not cycle. The height argument of INV-DM6 holds for those rows.

**Could not assess**

- The program under `model-check/`. It is not in the material. Its stated scope is one participant, two links, and one move, which does not include a return or a second move with no new version.
- Drafts 1–10, so which defects were introduced in draft 4.
- Specifications 0.1.3.3.1 through 0.1.3.3.7, including whether loss of keys makes a required signer unable to sign.
- The open questions in section 15. They are not what makes INV-DM5 false.

OVERALL: SOUND_AFTER_CHANGES