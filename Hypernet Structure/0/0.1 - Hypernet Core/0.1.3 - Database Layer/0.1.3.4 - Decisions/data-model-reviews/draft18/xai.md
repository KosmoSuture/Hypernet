OVERALL: SOUND_AFTER_CHANGES

Draft 18 is a usable logical model. The six unproved claims hold, including the D32 equivalence. Two rule texts still disagree with a neighbour, and two smaller gaps should be closed before a formal model or a model checker treats the prose as the spec.

## Findings

**1. MAJOR — D29, D43, and section 16 do not state one validity predicate for an end by a cause.**

Case A. Link L has participants P1 and P2. Both are ended. The type says the link ends when a participant ends. The home range holds both end versions. The end version cites only P1.

D29 says the version cites one or more end versions. Section 16 says that is enough for validity. D43 says the version must cite each ended participant the range holds. One predicate accepts this record. The other rejects it. D36a tells the honest range to follow D43, so the honest log cites both. A checker, and any other range that accepts the record, still has two answers.

Case B. R is a “replaces” link and L is its “old” participant. The end of L by D29 case 3 must cite the version of L before it (D43, “a later version”). That version is a record of a participant of R. D29 case 3 says the version cites no record of a participant of a “replaces” link. Read as a rule on the whole cause list, the cause set is empty, and the automatic end of a superseded link cannot be formed.

Smallest fix: say that case 3 adds only the first “active” version of each “replaces” link that passes the test at its smallest closed cut, and that every other D43 row still applies, including the version before it. Then pick one validity rule and delete the other. Either a non-empty subset of the passing witnesses is valid, which is the section 16 rule, or only the full set D43 names is valid.

**2. MAJOR — “Exactly one new and one old” is not a condition a range tests on a later version of the type.**

The standard type “replaces” is published with one “new” and one “old”. The keeper then signs an ordinary change, the D24 row “change”, whose payload sets “old” to the interval 1..2. D14a accepts a new “replaces” link that cites that version and names two old links. D32 builds the signer list from “the” old link and from the replacement rule of that old link’s type. Two old links of two types give two lists. The signer list is not defined, and D27 has nothing to count.

D32 asserts that every version of the type has exactly one of each role, and section 16 says D14a rejects every other role map. D14a only checks the link against the type version it names. A later version of the type is what widens the map.

This does not make a one-to-one replacement impossible. It makes the one-to-one rule fail after a normal edit of the type.

Smallest fix: a version of the standard type “replaces” is valid only when “new” and “old” each have exactly one occurrence and the participant of “old” is a link. D14a rejects any other role map for that type address even when the cited type version allows it.

**3. MINOR — The finiteness claim in D36a is true, and the reason given for it does not prove it.**

The reason says that items 2 to 6 add a finite number of records while the records the range holds do not change. In the same paragraph the range adds a record and runs the steps again on the new log. Step 1 and step 2 also enable each other: an end makes a disposition due, and a disposition can make another end due.

The set is still finite. An automatic step does not create a link. A link gains an “ended” version at most once. At the start of a drain the range holds finitely many links and finitely many sequences. On one sequence, items 2 to 6 have no cycle: “refused” returns to “accepted” only on a keeper input, or when the link is active and the participant is not ended, and the automatic rows that write “refused” are the rows in which the link has ended or the participant has ended.

Smallest fix: replace that reason with this measure. Each drain step decreases the number of not-ended links this range homes, or it advances one sequence along D36. Both parts are bounded.

**4. MINOR — INV-DM3 is not a consequence of the D36 row “reserved” to “accepted”.**

That row was not changed. It writes “accepted” when the first “active” version cites this “reserved” record, and it copies the participant version number from the “reserved” record. It does not say “the policy permits”. INV-DM3 says a range adds “reserved” or “accepted” only when the policy of the version named in the record permits that record.

D36 defines “the policy permits” as a decision about the new record. The inputs of that decision belong to 0.1.3.3.6. If that decision can allow “reserved” and refuse “accepted” for the same participant version and the same link, this row breaks INV-DM3.

Smallest fix: require that decision to be one answer for the link and that pinned participant version, shared by the reservation and the acceptance that cites it. Item 4 of D36a then preserves INV-DM3.

## Section 16

Two rows are only partly answered.

- OpenAI finding 3, and the same guide row: which witness to cite when several apply. The procedure is now “cite each one the range holds”. The validity predicate is still two predicates. Finding 1.
- OpenAI finding 1, and guide 12.1 row 3: exactly one “old”. True for a type version that already has that shape. Not enforced on the next version of the type. Finding 2.

The other rows are answered. In particular, the blocking case-3 test (xAI finding 2), the single input order (the D36a findings), the rank test (xAI finding 3), and position 0 (xAI finding 4) are answered in the body, not only in the table. Rows that say “not changed” match section 15 or section 14. I did not treat those open product questions as defects.

## The six claims

**(a) The D32 equivalence is true.** For one “replaces” link R, with V its first “active” version and M the smallest closed cut of V, a closed cut C has a closed part at which R is active exactly when V is at or before C and R is active at M. So D29 case 3 tests supersession.

The written reason is the right argument. Two details belong in it. The home-range position of M is the position of V, because a cause and a log prefix cannot force that same log past V. D39 item 2 uses the effective disposition: if R is active at the later cut, each hard-limit participant is not ended there, so effective and current agree, and the disposition chain after the cited “reserved” record does not move backward.

**(b) The smallest closed cut is one cut.** Position 0 for an omitted range, or for a range with no record in the past, makes the component-wise minimum well-defined. The proof that this minimum is closed, unique, and a part of every closed cut that contains the set is correct. An earlier record that rides along in a prefix is in every closed cut that contains the set. It can change D39 only by a fact that is already true at every such cut. It does not make a “replaces” link active at M when it is inactive at every closed cut, and it does not do the reverse. A proof of V’s cause tree is smaller than M. Section 14 already requires 0.1.3.3.4 to give evidence of which records are at or before a cut. That requirement can be met: M is finite.

**(c) One input produces one log, and the automatic set is finite.** The input is one sequence. Keeper withdrawals, “accept again”, versions, erases, “ready” records, and handoffs are items of that sequence. The four address keys choose only among automatic records. D38 matches item 2 of the current table: a hard-limit participant goes to “ended”, any other participant goes to “refused”, and “reserved” goes to “released”. Adding the item-2 record does not change the effective disposition. The drain tries ends again after dispositions, so an end that becomes due only after a disposition is still added. Finding 3 is the missing measure, not a second log.

**(d) The honest range has one witness set.** Cases 1 and 3 fire when at least one witness exists. The range cites each witness it holds, and for case 3 only those that pass the test at M. That set is finite and determined by the log and the input. Finding 1 is the remaining clash about whether a smaller set is valid.

**(e) The rank test is local.** For each role occurrence that carries a link address, the range holds the committed identity record, checks the digest and the rank, and checks that the new link’s rank is larger. Objects stay at rank 0 and have no rank field. A committed link therefore has a strictly smaller rank at each participant step, at least 1, so every participant chain is finite and no cycle exists. INV-DM1 follows from that arithmetic. A later version cannot change the rank.

**(f) One “new” and one “old” does not block a replacement.** One “replaces” link supersedes one old link. The signer list is the deduplicated replacement rule of that old link’s cited type version. One-to-many and many-to-one are several “replaces” links, and case 3 already cites several. The successor only has to exist; it can still be “proposed”, so it does not need the old link’s hard-limit slot before the old link ends. Finding 2 is the way this rule becomes undefined later.

## The other checks

D24 and D36, read as state machines, have a defined next record for every reachable state. A version ends at most once. A hard-limit sequence does not leave “refused”, “released”, or “ended”. The honest drain frees a slot, items 2 and 3, before it adds a reservation, item 5, and it adds one disposition at a time, so two reservations cannot both see the old count. INV-DM2 stays tied to D35. INV-DM4 stays inside the largest hard limit named by the versions being counted. INV-DM5 stays one chain of handoffs. The gap is INV-DM3 on the acceptance of a reservation, finding 4.

A link is not D39-active while a hard limit is exceeded. A link that has lost a required disposition, a required participant, or has been superseded is ended by D29 once the home range holds the witness. The keeper can withdraw a reservation, and the signers can end by D28. A link with no remaining signer is open question 11; it does not by itself make an invariant false.

D25 and D32 each give one non-empty signer list, with duplicates removed. D27 and D28 can be satisfied from that list. A “replaces” link takes its list from D32 only. Ended participants are refused by D6a before they enter a D25 list.

INV-DM1 has no cycle and no unbounded participant chain left.

Every first record in D43 can be added: a root record has height 0 and no causes, and every later row cites records that can already exist. Cause chains are finite because height decreases. A closed cut is a tuple of real log prefixes. I found no closed cut whose state the model both requires and forbids.

D21, D22, and D42 give one writer. A “ready” record does not add a record for the entity. After one handoff the old range stops, and a later record of the new range cites that handoff, so a closed cut cannot show the new writer and omit the handoff. An entity with a version has a first home range, or the new range named by the last handoff in the cut.

D47 is a function of the caller and the closed cut. Covering participants have a strictly smaller rank, so the rank order decides each link once. D46 is part of that function once 0.1.3.3.6 makes the access decision a function of the caller and the current version.

The changes do not break the unchanged rows of D24, D36, D37, D38, D39, or D42. Item 2 of D36a is still the row D38 names.

## What I could not assess

I did not run the three checkers. The document says they omit versions after the first active version, erase, and “replaces” links, and that they do not contain the draft-18 rank test, D29, D36a, or D44. I judged those from the text. I did not compare draft 18 with the draft-17 file; the section 16 paraphrases were the source for “is this finding answered?”. Cost, the policy language, and the replication protocol were treated only as requirements this model places on them. Those requirements can be met.

OVERALL: SOUND_AFTER_CHANGES
