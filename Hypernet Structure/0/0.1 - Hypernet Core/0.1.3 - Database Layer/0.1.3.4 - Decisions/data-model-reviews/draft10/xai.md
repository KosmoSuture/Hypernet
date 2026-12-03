NOT_SOUND. Four findings. Two are blocking, so these definitions are not ready to hand to protocol, storage, or a formal model.

Section 16. The order of cases (D36a) and the handoff signature covering the height (D30) are answered, and those sentences match their neighbours. The other four rows are not closed: the named version is still not a single version, item 5 has no value after a move, the new disposition-cause rule contradicts the handoff row, and INV-DM5 still speaks of "the range" a handoff names after the record gained two range fields.

### 1. D43, later disposition record — BLOCKING

D43 says a later disposition cites the previous record and the D36a causes, and "It cites no other cause." The same table says the first record in a new home range cites the handoff, and "If more than one row applies to a record, the record cites the causes of each row that applies." D30 says a disposition signature covers items 1 to 5 of D33, of which item 4 is the causes. D36a says "The signature of a withdrawal covers no cause other than the record before it."

Concrete case. P is homed in range A. Link L has disposition R, "reserved" or "accepted". A commits handoff H to range B, citing R. B must then record a withdrawal, or the release that follows L ending (D36a orders 1 and 3).

If that record is the first one B adds, all four sentences apply at once: it must cite H, it must cite nothing beyond R, the signature must cover the causes, and the signature must cover no cause beyond R. No record satisfies them. D37 counts every link whose current disposition is "reserved" or "accepted", with no test that the link is still active under D39. After L has ended, a hard limit of 1 stays full, and every transition that would clear it is this same kind of record.

If the record omits H, the signature rule holds. The closed cut with A's position at R and B's position at the new disposition contains every cited cause and does not contain H, because H is later than R in A's log. INV-DM5 then takes the home to be the first home range, because "the cut contains no handoff record." The new disposition is a D22a record added by B, so the invariant is false at a closed cut.

Smallest fix. The first disposition a home range adds for a sequence also cites the handoff that made that range the home, and it cites nothing else. Later records of the sequence cite the previous record, so the handoff stays in their past. A withdrawal signature covers D33 items 1, 2, 3 and 5, the purpose, and the previous disposition, and it does not cover the handoff.

### 2. D6a, D25, D36, D36a item 5 — BLOCKING

Section 16's named-version row is not answered. D6a case 2 says the named version "is one version of the entity that the record cites as a cause ... and that does not have the state ended." D25 takes the participant's keeper from that version, and D14a says the signer list "is the list that D25 or D32 gives." Many versions satisfy case 2, so many lists do.

Concrete case. P has version 1, keeper Alice, and version 2, keeper Bob, both "active", and the link's range holds both with proof. Consent rule "each participant". Naming version 1 lists Alice. Naming version 2 lists Bob. Both first versions satisfy D6a and D25, and D27 then asks for different signatures.

The ended-state filter makes other required records impossible. D36 defines the link's current version as "the last version of the link that the range of the participant holds with its proof", which may be "ended". D36a order 6 cites that version as the cause of a refusal. Case 2 forbids an ended named version. When the only held version is the cancel, no citation satisfies both, and the refusal cannot be added. Case 1, for an entity whose home is the committing range, has no such filter. A ready record is added by the destination, so it uses case 2: an ended entity has no legal named version, and the move in D42 cannot start.

Case 1 is undefined after a move. It says the named version "is the last version of the entity in the log of that range before the record." D42 says the handoff "contains no copy" of that version. The new log therefore has none. D36a orders 5 and 6 set item 5 to "the last version of the participant in the log of the range before the record", or "none" only "if the participant does not exist." The participant exists, so item 5 has no value. The keeper who must sign the next version is the keeper of that missing version, so the new home range cannot add the version that would fill its log.

Smallest fix. Make the named version unique: the last version in the committing range's log, if it has one; otherwise the version cited by the handoff that made this range the home; otherwise, for another home range, the held version with the largest number. Any state is allowed. A rule that needs a keeper (D25, D26, a keeper signature) is satisfied only when that version is not "ended". Point D36 and D36a item 5 at this same version.

### 3. INV-DM5 — MAJOR

D42 now says the handoff "names the entity, the old home range, and exactly one new home range." INV-DM5 still says the home "is the range that the last handoff record of the entity in the cut names." The record names two ranges. Taking the old field makes every later record of the destination a violation of "Only that range has added a record of D22a." D42's sentence "the new home range is the home range" is a different statement from the invariant.

Smallest fix. Say the home range is the new home range named in the handoff of greatest height in the cut. Once finding 2 lets the destination write a version, that version cites the handoff and the next handoff cites that version, so height does order a chain of moves. The invariant still has to say so.

### 4. D42 — MAJOR

D42 never requires the new home range to be a different range from the old. After the handoff, "the old home range adds no record for the entity, and the new home range is the home range." A handoff in which those two fields are the same range leaves that range forbidden to add a repair, a second handoff, or an erase (D40). The entity has a version, so INV-DM5 applies, and it has no writer.

The same paragraph cites "the ready record of that range" without requiring that record to name this entity and to name the committing range as its old home range.

Smallest fix. A handoff is valid only when the new home range differs from the old, the old home range is the range committing the record, and the cited ready record names that same entity and that same old home range.

### What is sound

D24's rows are a closed set for an entity that is not mid-move: objects start "active", links start "proposed", and nothing follows "ended".

Inside one log, before any move, the D36 rows and the D36a order name one next disposition, and a closed cut that contains a later reservation contains the earlier release, so I found no D39-active set above the hard limit.

D29 and D38 take a hard-limit link out of the D39-active set when the effective disposition leaves "accepted" or the cited "reserved" record, and cancel or the end rule remains available to a keeper or a signer.

For a list that is already one list, D27 is a threshold of at least 1 capped at the length of the list, D28 selects from that list, D31 adds the two keepers, and D32 substitutes a non-empty list of existing identities.

INV-DM1 holds: D11 rejects a self-participant, and D13 with D14 make the rank a strictly smaller whole number at each link step, so every such chain is finite and no longer than the largest rank.

INV-DM6's height argument holds for any finite cause list the record actually has; roots sit at height 0.

D46, D47 and D47a are a total function of caller and closed cut, because a participant link has a strictly smaller rank and objects are rank 0.

D30's handoff coverage, height included, matches the fields D42 lists.

### Not assessed

Only draft 10 was given, so which defects draft 4 introduced, and which findings of drafts 1 to 9 sit outside section 16, cannot be judged. The model-check program was not in the material; the document says that program omits signatures, causes, cuts and moves. Specifications 0.1.3.3.1 through 0.1.3.3.7 were not provided. Nothing here asks those documents for a condition they cannot meet. Section 15's questions were left as written: items 2 and 3 do not by themselves falsify an invariant, and the stuck D37 count in finding 1 is a defect in D43, separate from item 2.

OVERALL: NOT_SOUND