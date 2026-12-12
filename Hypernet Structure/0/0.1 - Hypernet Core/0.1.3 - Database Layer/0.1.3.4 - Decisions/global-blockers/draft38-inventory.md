# Inventory of draft 37 of the formal data model, for the plan of draft 38

Date: 2026-12-10. Written by Claude (Fable 5.2), as a read-only analysis. No review of this inventory exists.

Source file: `0.1.3.3 - Design/0.1.3.3.14 Formal Data Model - Entities Links and Attachments.md`
(1860 lines, 170,670 bytes, status "proposal, draft 37, not accepted"). The complete file was read.
Each line number in this inventory is a line number of that file. An identifier is the text of the file.

The planned changes (given by the requester):

- C1. No cascades. One lifecycle act writes one record. The state of a link is derived from its two ends.
- C2. Two link classes: a unilateral reference, and an accepted link with a signed acceptance record.
- C3. Incarnation identifier: (address, digest of the creation record). A link to an empty address binds nothing.
- C4. Epochs: authority epoch (keeper change) and acceptance epoch (cancels old acceptances in one record).
- C5. Payloads are always encrypted with a key for each version. The log keeps a non-content commitment only.
  Payload bytes and each free-form or person-linked field are outside the permanent log and can be erased.
- C6. Content state has independent dimensions (visibility, moderation, holds, erasure, screening policy).
  Three separate acts: hide, hold, erase.
- C7. Three access scopes: owner-only, named recipients, public.
- C8. No cap on versions. No fan-in limits.

Marks in the tables: RW = REWRITE, AM = AMEND, DEL = DELETE, U = UNAFFECTED, UNSURE = not clear, with the reason.

Two facts that the author must know before the tables:

1. Draft 37 has no cap on versions. D4 (line 374) says "1, 2, 3 and so on". The words "largest number" occur
   only for group members and conditions (line 1134), causes (line 1457), the rank (line 462) and the ordinal
   (line 1659). Thus the first half of C8 changes no rule of this file. If a cap exists, it is in a different
   document.
2. "Fan-in limit" has two candidates in draft 37: the hard limit and the soft limit of a link type (D17 item 7,
   D36, D37, INV-DM4), and the cap on the causes of a record (D43, line 1456), which stops the move of an entity
   with many disposition sequences (section 15, item 30). This inventory reads C8 as the removal of the two.
   If the hard limit of a type stays as a rule of the type, each mark "DEL" for C8 below becomes "RW".
   This is UNSURE and needs a decision.

---

## 1. Section outline

| Lines | Section |
|---|---|
| 1-9 | Front matter (`ha: "0.1.3.3.14"`, status "proposal, draft 37, not accepted; three reviews: sound, no finding") |
| 11 | `# 0.1.3.3.14 Formal Data Model: Entities, Links and Attachments` |
| 13-292 | Text before section 1: the STE note (13), **Status.** (15-242, the record of the reviews of drafts 1 to 37), the eight bounded models (244-290), "Each invariant has the status stated" (292) |
| 294 | `## 1. Purpose and limits` (four limits, lines 307-318) |
| 320 | `## 2. Technical names used in this document` (table, lines 322-357) |
| 359 | `## 3. Entities` (D1 to D9) |
| 445 | `## 4. Links` |
| 447 | `### 4.1 Role occurrences` (D10) |
| 454 | `### 4.2 The reference to a participant, and the rank` (D11 to D16, INV-DM1) |
| 516 | `### 4.3 Link types` (D17 to D19) |
| 605 | `### 4.4 The address and the home range of a link` (D20 to D23) |
| 632 | `## 5. The states of an entity` (D24) |
| 663 | `## 6. Keeper, signers, and the rules for signatures` (D25 to D32) |
| 868 | `## 7. Dispositions` |
| 870 | `### 7.1 The record` (D33 to D35) |
| 900 | `### 7.2 The permitted changes` (D36, D36a to D36e, D37, INV-DM7, INV-DM2, INV-DM3, INV-DM4) |
| 1318 | `### 7.3 The effective disposition, and when a link is active` (D38, D39) |
| 1343 | `## 8. End, erase and move` (D40 to D42, INV-DM5) |
| 1449 | `## 9. Causes and cuts` (D43 to D45, INV-DM6, REQ-DM3) |
| 1563 | `## 10. Views` (D46 to D49) |
| 1614 | `## 11. Storage is not part of this model` (REQ-DM1 is named at line 1618) |
| 1624 | `## 12. What the model can represent` |
| 1636 | `## 13. Invariants and requirements` (table, lines 1638-1649) |
| 1655 | `## 14. What other documents must supply` (table, lines 1657-1665) |
| 1667 | `## 15. Open questions` (items 1 to 30, lines 1669-1839) |
| 1841 | `## 16. The changes of draft 37` |

---

## 2. Table of each numbered rule

There are 70 identifiers: 68 with a bold definition in sections 3 to 10 (D1 to D49 with the letter variants,
INV-DM1 to INV-DM7, REQ-DM3), and REQ-DM1 and REQ-DM2, which have a row in section 13 only.
Tables 2b to 2d add 41 numbered items that are not D, INV or REQ rules (limits, open questions, rows of section 14).

### 2a. The 70 identifiers

| Id | Line | Summary | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | Why |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D1 | 361 | Each entity has one address; no address is given two times. | U | U | AM | U | U | U | U | U | C3: the key of a lifetime becomes (address, creation digest). UNSURE if an address can get a second lifetime; draft 37 forbids it here and in D40 ("The address stays"). |
| D2 | 364 | An address is a list of components; prefix tree; total order of addresses. | U | U | U | U | U | U | U | U | The order of addresses is used by D36a tie-breaks, which C1 removes, and by D42 (list order), which stays. |
| D3 | 370 | An entity is an object or a link; the mark `~` shows a link address. | U | UNSURE | U | U | U | U | U | U | C2: the link class needs a place (address mark, type, or identity record). No decision yet. |
| D4 | 374 | Versions 1, 2, 3...; header (number, state, keeper, access policy, payload digest), payload, signatures; a version does not change, but an erase removes a payload. | AM | U | U | AM | RW | AM | AM | U | C1: remove "a version ended by a cause has none". C4: epoch items in the header. C5: the digest becomes a non-content commitment, the payload leaves the log, the erase exception goes. C6: "state" is one of several dimensions. C7: the access policy becomes a scope. C8: no cap exists already. |
| D5 | 382 | State of a version is "proposed", "active" or "ended"; first version of an object is "active", of a link "proposed". | U | AM | U | U | U | AM | U | U | C2: a unilateral reference has no reason to start "proposed". C6: lifecycle state stays one dimension; the others are new. |
| D6 | 385 | Current version at a cut; state, payload, keeper, policy of the entity are those of the current version; absent entity. | U | U | AM | AM | AM | AM | AM | U | C3: "absent" and "exists" are per lifetime. C4: epochs at a cut. C5: no payload in the log. C6: the state at a cut is a tuple. C7: scope. |
| D6a | 390 | Named version: which version of an entity a record of one range uses and cites (three cases). | U | AM | AM | AM | U | U | AM | U | C2: the list "D25, D26, D31, D32" of keeper rules changes. C3: named version of one lifetime. C4: "the keeper for this record" needs the authority epoch. C7: "access policy of the named version" wording. |
| D7 | 421 | The identity record in version 1: address, type reference, rank and signers, first keeper, payload digest, role occurrences, made class. | U | AM | AM | U | AM | U | U | U | C2: item 3 (signers) and a possible class item. C3: item 6 references carry the lifetime digest; relation to "creation record" must be defined. C5: item 5. |
| D8 | 431 | The identity digest is the root of a hash tree of salted leaves of D7; hidden leaves must not be guessable. | U | U | AM | U | AM | U | U | U | C3: decide if the identity digest IS the incarnation identifier, or if the digest of the complete first version is. The two are different in draft 37. C5: the salted leaf is already a non-content commitment; item 5 leaf changes. |
| D9 | 440 | Payload of an object is content, of a link a map of properties; keeper and policy are in each header; version 1 names the first keeper. | U | U | U | AM | RW | U | AM | U | C5: the map of properties is free-form, thus outside the log. C4: change of keeper is a new version and raises an epoch. |
| D10 | 449 | A link has a finite role map in the identity record; (role name, ordinal) is unique. | U | U | U | U | U | U | U | U | The role map is fan-out, not fan-in. UNSURE for C5: the role map names participants, which can be person-linked, in the permanent identity record. |
| D11 | 456 | A role occurrence gives the participant address; for a link participant also the identity digest and the rank. | U | AM | RW | U | U | U | U | U | C3: each reference must give the lifetime digest, also for an object. Draft 37 gives it for a link only. |
| D12 | 460 | The rank of an object is 0. | U | U | U | U | U | U | U | U | |
| D13 | 462 | A link gives its rank; larger than each participant link; below the maximum if the type has a replacement rule. | U | U | U | U | AM | U | U | U | C5: reads the replacement rule from a type version (see section 4). |
| D14 | 468 | First version of a link is accepted only if the range holds the identity record of each participant link and digest and rank agree. | U | U | AM | U | U | U | U | U | C3: the same test is needed for an object participant (hold its creation record, compare the digest), or the reference "binds nothing". |
| D14a | 479 | A link must obey the named version of its link type; rules for a "replaces" role map; when a participant that does not exist is permitted. | U | AM | RW | U | AM | U | U | AM | C2: "the list of signers is the list that D25 or D32 gives". C3: lines 491-499 contradict C3 ("An object that comes later at an address ... also obeys it"). C5: reads the type payload. C8: "the role has no hard limit" (line 492). |
| D15 | 501 | The home range keeps the identity record for the life of the log; erase does not remove it. | U | U | U | U | UNSURE | AM | U | U | C5: the identity record holds the first keeper, the signers and the participants. These can be person-linked. Its leaves are salted, but the home range "holds all leaves" (line 438). C6: wording on erase. |
| INV-DM1 | 505 | No link is its own participant; a chain of links has a bounded length (rank). | U | U | U | U | U | U | U | U | Arithmetic only. |
| D16 | 513 | A role occurrence can name an object address with no object; section 7 gives its dispositions. | AM | AM | RW | U | U | U | U | U | C3: such a link "binds nothing". C1/C2: no disposition at the target. |
| D17 | 518 | A link type version gives: role names, counts, permitted types, covering/hidden, consent rule, signature/end/replacement rules, hard and soft limits, "ends when a participant ends". | AM | RW | U | U | AM | U | U | DEL (item 7) | C1: item 8 becomes an input of a derivation, not a trigger of a record. C2: item 5 (consent rule) overlaps the two link classes. C5: these rules are "in the payload of each version of the type" (line 1364). C8: item 7. |
| D18 | 535 | Type reference; root types; genesis set and its four conditions; first version at a keeper address of a root record; a root record is in no log. | U | U | AM | U | AM | U | U | U | C3: a root record names a keeper by address before the identity has a version (condition 4, lines 551-559). That is a reference to an empty address. C5: keys of an identity; "the home range of a type keeps each version of the type". |
| D18a | 571 | Definition of a type and of a link type. | U | U | U | U | AM | U | U | U | C5: D4 and D40 use this definition to keep type payloads in the clear and not erasable. |
| D18b | 578 | Made class of a type (item 7 of D7) and class of an entity: object, link, identity, type-making. | U | UNSURE | U | U | AM | U | U | U | C2: possibly two made classes for links. C5: item 3 reads the payload of a type-making root type ("its payload gives exactly one class", line 590). |
| D19 | 603 | A link type is an entity and can be a participant. | U | U | U | U | U | U | U | U | |
| D20 | 607 | A link address is the anchor address plus a `~` component with a random number that the maker selects. | U | U | UNSURE | U | UNSURE | U | U | U | C3: a link address is below an anchor address, not below an anchor lifetime. C5: the address shows the anchor (section 15, item 9); an address is permanent. |
| D21 | 612 | First home range of a link is the home range of its anchor; the range keeps the list of used link addresses below the anchor. | U | AM | U | U | U | U | U | U | C2: "lives in the range of the maker" is already true if the anchor belongs to the maker. Draft 38 must say that the maker keeps the anchor. |
| D22 | 620 | First home range of an object comes from its address (0.1.3.3.5). | U | U | U | U | U | U | U | U | |
| D22a | 624 | After version 1, only the home range adds a record for an entity; list of the kinds of record. | AM | RW | AM | AM | U | AM | U | U | C1/C2: "disposition record" in the list; the D33 clause for an empty address. C4: an epoch record, if it is not a version. C6: records for hide, hold, moderation, erasure. |
| D23 | 629 | The anchor is not always a participant; first keeper of a link is the keeper of its anchor. | U | AM | U | U | U | U | U | U | C2: this is the rule "belongs to its maker"; state it as such. |
| D24 | 634 | Table of the only permitted changes of state; note on the two tests of "activate". | RW | RW | U | AM | U | AM | U | AM | C1: delete the row "end by a cause" and the reference to D29 case 2 in "activate". C2: rows "propose" and "activate" per class. C4: change of keeper. C6: the path to erase. C8: "activate" cites a "reserved" record. |
| D25 | 665 | List of signers of a link, from the consent rule (anchor only, each participant, named roles); the list does not change. | U | RW | U | AM | AM | U | U | U | C2: the consent rules are a second mechanism for acceptance; choose one. C4: "current keeper of a participant" at one time, fixed for all time, against an authority epoch. C5: reads the type. |
| D26 | 679 | A participant that gives a signer must exist and is cited. | U | RW | AM | U | U | U | U | U | Follows D25. |
| D27 | 683 | Signature rule: how many signers must sign an "active" version. | U | AM | U | U | AM | U | U | U | C2: UNSURE; if acceptance records replace signers, the rule covers the maker only. C5: rule is read from the type. |
| D28 | 687 | End rule: which signers sign an "ended" version that is not a cancel and not an end by a cause. | AM | AM | U | U | AM | U | U | U | C1: remove "not an end by a cause". |
| D29 | 691 | End by a cause: the home range adds an unsigned "ended" version in three cases (participant ended; hard-limit disposition lost; superseded). | DEL | DEL | U | U | U | U | U | DEL (case 2) | The three cases become clauses of the derived state (D39). The header rule (lines 719-723) goes with it. |
| D30 | 725 | What a signature covers (version, disposition record, handoff record); keys come from the cited version of the identity; exception for a keeper of a root record; the waiver for an ended keeper; staleness. | AM | RW | AM | AM | RW | AM | U | U | C1: lines 790-792. C2: the row "A disposition record" becomes the acceptance record. C3: signature covers the lifetime digest; exception for an identity with no version. C4: epoch in the covered items; the waiver against the authority epoch. C5: keys are read from the payload of an identity. C6: signatures of hide, hold and erase records (item 23). |
| D31 | 803 | Change of keeper: an "active" version that names a different keeper; old and new keeper sign. | AM | AM | U | RW | U | U | U | U | C4: this is the record that raises the authority epoch. C1/C2: "controls the dispositions of that participant". |
| D32 | 809 | The standard type "replaces"; "superseded" at a cut; rank limits; test of superseded with proof. | RW | AM | U | U | AM | U | U | AM | C1: "superseded" is already a derived predicate; delete the cascade text (lines 844-847) and the tie to D29 case 3. C2: class and signers of a "replaces" link. C5: validity of the type version reads the type. C8: step 2 of the proof (lines 859-864) uses "reserved". |
| D33 | 872 | The disposition record and its sequence at the home range of the participant; six items; sequence for an empty object address. | RW | RW | RW | AM | U | U | AM | AM | C2: becomes the signed acceptance record, for an accepted link only. C3: lines 887-889 (a sequence at an empty address becomes "the sequence of the object") must go. C4: the record names an epoch. C7: item 5. C8: value "reserved". |
| D34 | 891 | Current disposition at a cut; each record cites the record before it; "not known". | AM | RW | U | AM | U | U | U | U | C4: an acceptance counts only in the current acceptance epoch. |
| D35 | 895 | The first record of a sequence needs the cited version of the link with its proof. | U | RW | AM | U | U | U | U | U | C2: UNSURE if a capability can give acceptance before the link exists; then this rule has no equal. |
| D36 | 902 | Table of the permitted changes of a disposition; "the policy permits"; one decision for reservation and acceptance; withdrawal. | RW | RW | AM | AM | U | U | AM | RW | C1: the rows that a link end or a participant end triggers become derived. C2: the automatic decision by policy becomes a signature or a capability; the row "not known to refused" goes. C8: the rows with "reserved" and the counts. |
| D36a | 939 | One record or group for each position; the input; automatic records and their steps; the table of items 1 to 6; held cut; state of a range; determinism requirement; list "no activation". | RW | RW | U | AM | AM | AM | AM | AM | C1: steps 1 to 3, the termination reason, items 2, 3, 3a, 4, 5, 6 go. Keep: input, "hold", proof, held cut, state, the requirement of one result. C2: items 1 and 5 (inputs of a keeper). C5: lines 1078-1080 and the content of a proof. C6: kinds of request. C7: inputs of the access decision. C8: item 3a. |
| D36b | 1132 | The group: members, envelope, group digest, four tests, one position. | AM | AM | U | U | U | AM | U | AM | C1: sentences on automatic records (1141-1144, 1188-1189, 1208-1211). C2: decide if an acceptance record can be a member. C6: the list of records that are not members. C8: the hard-limit note; test 3 simplifies. |
| INV-DM7 | 1241 | A cut contains all members of a group or none. | U | U | U | U | U | U | U | U | |
| D36c | 1247 | Conditions of a group: "version" and "absent"; a condition does not read a payload. | U | U | AM | UNSURE | U | U | U | U | C3: a condition can name a lifetime. C4: a condition "epoch" can be useful. C5: already agrees (no payload read). |
| D36d | 1284 | Kind of a group; only "one range"; reserved for a later step over two ranges. | U | U | U | U | U | AM | U | U | C6: the sentence that lists the record kinds (line 1288). |
| D36e | 1291 | No time in the model; reserved. | AM | U | U | U | U | UNSURE | U | AM | C1/C8: "no reservation and no wait ends by time". C6: a hold or a retention period can need time. |
| D37 | 1297 | The count for a hard limit; counts and the new record are one step in the log of the participant. | DEL | DEL | U | U | U | U | U | DEL | See fact 2 at the top. |
| INV-DM2 | 1304 | A disposition record implies a committed version of that link that names the participant. | U | RW | AM | U | U | U | U | U | Becomes "an acceptance implies a committed link lifetime that names the target". |
| INV-DM3 | 1308 | No "reserved" or "accepted" record against the policy of the participant; one decision for the two. | U | RW | U | AM | U | U | AM | AM | Becomes "no accepted link without a signature of the keeper of the target, or a capability". |
| INV-DM4 | 1313 | The number of active links is not larger than a hard limit. | U | U | U | U | U | U | U | DEL | See fact 2. |
| D38 | 1320 | Effective disposition: the current disposition, corrected when the participant is ended, without a record. | RW | RW | U | AM | U | U | U | AM | D38 is the one place where draft 37 already derives in place of a cascade. It is the pattern for C1. |
| D39 | 1326 | When a link is active at a cut (four conditions); note; caution on reservations. | RW | RW | AM | AM | U | AM | U | AM | The central derived definition of draft 38. It takes the three cases of D29. The note "D29 then makes the version ended" (line 1336) goes. C6: which dimensions of an end make the link not active. |
| D40 | 1345 | End by a version "ended"; erase record after it; what an erase removes and keeps; erase applies to each later read; a proof carries erase records. | U | U | AM | U | RW | RW | U | U | C5: nearly each sentence is about payloads in the log. C6: erase is no longer "after ended" only; hide and hold are new acts. C3: "The address stays". |
| D41 | 1397 | When an anchor ends, the links below it do not end; no new link below an ended anchor. | AM | U | UNSURE | U | U | U | U | U | Already "no cascade". C1: say if such a link is active by derivation. C3: anchor lifetime. |
| D42 | 1400 | Move in two records ("ready", handoff); the handoff cites the last record of each disposition sequence and the digest of the list of link addresses. | AM | AM | AM | AM | AM | AM | U | AM | C1/C2: the cause "last record of each disposition sequence". C4: epochs move with the entity. C5: the payload bytes and keys are outside the log and must also move. C6: holds and erasure state must move; an ended entity can be erased, moved and erased again (line 1852). C8: the cause cap stops a move (item 30). |
| INV-DM5 | 1439 | One home range for each entity at each closed cut; the handoff records are one chain. | U | U | U | U | U | U | U | U | Does not use dispositions. |
| D43 | 1451 | Each record cites causes and gives a height; cap on causes; table of the causes of each kind of record. | RW (rows) | RW (rows) | AM | AM | U | AM | U | AM | C1: row "A version ended by a cause"; "No automatic record of D36a cites more than five causes". C2: the two disposition rows, the handoff row. C6: row "An erase record" and new rows. C8: row "A version active after proposed"; the cap as a limit in practice. |
| INV-DM6 | 1491 | Each record has a finite past. | U | U | U | U | U | U | U | U | True while each record has a finite list of causes and a height. |
| D44 | 1501 | Positions, cuts, "at or before", closed cut, "part of". | U | U | U | U | U | U | U | U | |
| REQ-DM3 | 1523 | Each record is at or before a closed cut that names a finite number of ranges; smallest closed cut. | U | U | U | U | U | U | U | U | |
| D45 | 1552 | Visible state and history at a closed cut; mark "erased"; validity interval in a payload. | AM | AM | U | U | AM | RW | AM | U | C6: the visible state is a function of several dimensions. C5: no payload in history. |
| D46 | 1565 | A caller can see an entity when the access policy of the current version permits; requirement of one result. | U | U | U | U | AM | AM | RW | U | C7: with three scopes the decision can be in the model. "Named recipients" is a person-linked field (C5). |
| D47 | 1575 | Viewer view, built by rank; covering roles; redaction; item 4 shows dispositions. | AM | AM | U | U | U | AM | AM | U | The construction by rank stays. |
| D47a | 1592 | History view with versions as elements; item 5 shows disposition records. | AM | AM | U | U | AM | AM | AM | U | |
| D48 | 1605 | Entity graph view; a node for an empty object address. | U | AM | AM | U | U | U | U | U | C3: a node for an address with no lifetime. |
| D49 | 1611 | Binary projection of a link with two role occurrences. | U | U | U | U | U | U | U | U | |
| REQ-DM1 | 1647 (used at 1618) | The home range of a participant keeps its current dispositions in the order link type, link address. | RW | RW | U | U | U | U | U | UNSURE | For a unilateral reference the target holds nothing. An index of incoming references is then not an authoritative structure. UNSURE if the order was needed only for the counts of D37. |
| REQ-DM2 | 1648 (text 1651-1653) | A committed structure for one audience, for a proof of a complete list. | U | AM | U | U | U | U | UNSURE | U | C7: "audience" may become the three scopes. |

### 2b. The four limits of section 1

| Item | Line | Summary | Affected by |
|---|---|---|---|
| Limit 1 | 307 | One log for each range; the protocol must show it. | U |
| Limit 2 | 309 | A valid record does not show truth or agreement ("anchor only"). | C2: AM. A unilateral reference states this openly. |
| Limit 3 | 313 | "The model defines no class of data that a host can not read. Each record of this model is clear text to its home range." | C5: RW. It contradicts C5 directly. |
| Limit 4 | 317 | Each record is at or before a closed cut. | U |

### 2c. The seven rows of section 14

| Row | Line | Affected by |
|---|---|---|
| 0.1.3.3.1 Object Model | 1659 | C1 ("five causes, the most that an automatic record cites"), C3 (form of the incarnation identifier), C5 (digest of the payload of an identity, form of the map of properties, payload of a type-making root type), C8 (cap on causes bounds role occurrences): AM |
| 0.1.3.3.2 Link Model | 1660 | C2: RW (consent rules, link classes, "rules against abuse", "private links") |
| 0.1.3.3.3 Storage Engine | 1661 | C1/C2: AM (REQ-DM1); C5: AM (payload store outside the log) |
| 0.1.3.3.4 Replication | 1662 | C1: AM ("keeps the tables of sections 5 and 7"); C5/C6: RW of the sentence on a proof with erased versions; "check INV-DM2 to INV-DM7" changes with the invariants |
| 0.1.3.3.5 Resolution | 1663 | U |
| 0.1.3.3.6 Security | 1664 | C2 (decision for a reservation), C4 (keys and their change), C5 ("The encryption of a payload, if the design needs it"; keys in the payload of an identity), C7 (access policy language): RW |
| 0.1.3.3.7 APIs | 1665 | C1, C5, C6, C8: AM (last three sentences) |

### 2d. The thirty open questions of section 15

| Item | Line | Subject | Effect of C1 to C8 |
|---|---|---|---|
| 1 | 1669 | Is a replacement rule sufficient when a home range adds no valid version? | C1: AM. With derivation, no version is needed. |
| 2 | 1671 | A reservation waits for the home range of the link. | C8: DEL. |
| 3 | 1673 | "anchor only" links, "refused" records, who pays. | C2: DEL (answered: a reference writes nothing at the target). |
| 4 | 1678 | Items that an erase keeps; law. | C5, C6: RW (answered in the main part). |
| 5 | 1685 | The largest rank. | U |
| 6 | 1686 | Symmetric links. | U |
| 7 | 1687 | Two links with the same type and role map. | U |
| 8 | 1690 | Cost of causes and proofs; "Can a proof omit the other payloads?" | C5: AM (a proof carries no payload bytes; type and key data stay a problem). |
| 9 | 1702 | The host sees the shape of the graph. | C5: AM. C1/C2 remove "a disposition record" and "a hard limit needs the link type in the clear". |
| 10 | 1709 | Trust reads links, not attachments. | C2: AM. |
| 11 | 1711 | The list of signers does not change; a keeper that ended; frozen cases. | C2, C4: RW. |
| 12 | 1733 | The type reference does not change. | U |
| 13 | 1737 | Import, upgrade, recovery, cost model. | U |
| 14 | 1741 | Answered in draft 24 ("any link"). | U |
| 15 | 1745 | Order of automatic records and requests. | C1: DEL. |
| 16 | 1747 | Limits of the rank for "replaces". | U |
| 17 | 1756 | Member tested in the state of earlier members. | U |
| 18 | 1760 | No condition on the content of a payload. | C5: AM. A range can never read ciphertext; the question becomes harder. |
| 19 | 1764 | Kind of a group for two ranges. | U |
| 20 | 1768 | No time. | C8: AM (reservation). C6: UNSURE (holds). |
| 21 | 1771 | Signed records become old; a party stops a move by links that add disposition records. | C2: AM (the attack by "anchor only" links ends). C4: AM. |
| 22 | 1788 | The test of the home range for "activate". | C1, C8: RW or DEL. |
| 23 | 1793 | An erase record has no signature; who can ask. | C6: must be answered in draft 38. |
| 24 | 1799 | Form of the end rule. | C2: UNSURE. |
| 25 | 1802 | Answered in draft 32 (D18b). | U |
| 26 | 1810 | Rank and signers in one leaf. | C2: AM. |
| 27 | 1812 | Group digest does not cover causes. | U |
| 28 | 1815 | Group that activates a link and ends a participant. | C1: AM. With derivation the group is not a contradiction. |
| 29 | 1819 | Item 3a of D36a. | C1, C8: DEL. |
| 30 | 1823 | A handoff record cites each disposition sequence; cap on causes; a party stops a move for all time. | C1, C2, C8: DEL (answered, if the handoff record cites no sequence). |

---

## 3. Automatic records, disposition records, cascades, "ends with it", counts and bounds

### 3a. Automatic records and cascades

| Id | Line | What is there |
|---|---|---|
| Status | 135-136 | "an automatic end by a cause could cite more causes than each limit" (history of draft 29) |
| D4 | 379 | "a version ended by a cause has none [signature]" |
| D17, item 8 | 533 | "if a link of this type ends when one of its participants ends" (the cascade switch of a type) |
| D24 | 640 | row "activate": "... D39 then says that the link is not active, and D29, case 2, ends it" |
| D24 | 644 | row "end by a cause": "No signature. The version cites the cause (D29)" |
| D24, note | 652-661 | the two tests of "activate" |
| D28 | 687-688 | "not a cancel and not an end by a cause" |
| D29 | 691-723 | the three cases; "The home range cites exactly one cause"; the header of such a version |
| D30 | 790-792 | "A version ended by a cause has no signature"; "the range selects the causes" of a disposition record |
| D32 | 844-847 | the chain: the old link ends (case 3), thus the "replaces" link ends (case 1) |
| D36 | 911-913 | rows "reserved to released", "accepted to ended", "accepted to refused": triggered when "the participant ends" or "the current version of the link is ended" |
| D36a | 964-967 | definition: "the range adds each automatic record that applies" |
| D36a, step 1 | 969-989 | the range tests the three cases of D29 for each link; tie-breaks by the order of addresses |
| D36a, step 2 | 990-995 | the range examines each disposition sequence |
| D36a, step 3 | 996-997 | repeat until no automatic record applies |
| D36a | 999-1016 | "The number of automatic records between two items is finite", with the reason |
| D36a, table | 1018-1026 | items 2, 3, 3a, 4, 5, 6 are automatic; item 1 and one case of item 5 are inputs of a keeper |
| D36a | 1059-1062 | "Steps 1 and 2 decide from the state which automatic record applies" |
| D36a | 1095-1097 | which automatic record cites the named version of the participant |
| D36a, list "no activation" | 1099-1126 | item 3a: release of a reservation; INV-DM4 argument |
| D36b | 1135-1136 | "A version ended by a cause ... and a disposition record are not members" |
| D36b | 1141-1144 | "a reserved record is an automatic record"; one group can not propose and activate a hard-limit link |
| D36b | 1188-1189 | "the range adds no automatic record until the group is complete" |
| D36b | 1208-1211 | "It adds no automatic record between two members ... An automatic record is never a member" |
| D38 | 1320-1324 | the effective disposition gives the result of item 2 before the record exists (derivation, not cascade) |
| D39, note | 1335-1336 | "D29 then makes the version ended" |
| D41 | 1397 | "When an anchor ends, the links below it do not end because of that" (explicit non-cascade) |
| D43 | 1457-1458 | "No automatic record of D36a cites more than five causes" |
| D43, table | 1477 | row "A version ended by a cause" |
| Section 14 | 1659 | "five causes, the most that an automatic record cites" |
| Section 15 | 1745 (item 15), 1819 (item 29) | order of automatic records; item 3a |

### 3b. Disposition records (definition and each use)

| Id | Line | What is there |
|---|---|---|
| Section 2 | 339, 340 | terms "disposition", "attachment" |
| D16 | 513-514 | dispositions for an empty object address |
| D22a | 625-627 | "a disposition record of that entity as a participant" is a record for an entity |
| D30, table | 730 | what the signature of a disposition record covers |
| D31 | 806-807 | "The current keeper of a participant controls the dispositions of that participant" |
| D32, reason | 859-864 | step 2 uses the sequence "reserved", "accepted", "ended", "released" |
| D33 | 872-889 | the record |
| D34 | 891-893 | current disposition |
| D35 | 895-898 | first record of a sequence |
| D36 | 902-937 | the permitted changes; withdrawal; "accept again" |
| D36a | 1018-1026, 1084-1097, 1128-1130 | table; inputs of a keeper; causes |
| INV-DM2 | 1304 | |
| INV-DM3 | 1308 | |
| D38 | 1320 | effective disposition |
| D39, item 2 | 1329-1330 | |
| D42 | 1412-1414 | the handoff record cites "the last record of each of its disposition sequences that is not empty" |
| D43, table | 1476, 1481, 1482, 1483, 1484 | rows for "reserved" causes, first and later disposition record, handoff record, first record in a new home range |
| D43 | 1488-1489 | "a handoff record cites a finite number of disposition sequences" |
| D45 | 1552-1555 | the visible state contains the effective disposition of each participant |
| D47, item 4 | 1583-1584 | |
| D47a, item 5 | 1602-1603 | |
| D48 | 1608-1609 | "It does not keep ... the dispositions" |
| Section 11 | 1618 | "REQ-DM1 applies to each disposition" |
| Section 13 | 1641, 1642, 1647, 1652-1653 | INV-DM2, INV-DM3, REQ-DM1, "A second order of the dispositions" |
| Section 14 | 1664 | "A decision for a reservation that is also the decision for its acceptance" |
| Section 15 | 1673 (3), 1703 (9), 1709 (10), 1771-1787 (21), 1823-1834 (30) | |

### 3c. Counts, fan limits and bounds

| Id | Line | What is there |
|---|---|---|
| D10 | 449 | the role map is a finite list |
| D13 | 462-463 | the largest rank |
| D14a | 492 | "the role has no hard limit" |
| INV-DM1 | 506 | chain length is bounded by the largest rank |
| D17, item 2 | 521-522 | smallest and largest number of occurrences of a role; the mark "no limit" |
| D17, item 7 | 532 | "each hard limit and each soft limit on the number of links of this type for one participant" |
| D24 | 640 | "activate" needs one "reserved" record for each participant in a role with a hard limit |
| D29, case 2 | 697-700 | |
| D36 | 902, 907-914, 918-919 | hard limit decides the rows; "each count of D37 ... is below its limit" |
| D36a | 980-983, 999, 1100, 1108-1111, 1122-1125 | case 2; "a count of D37 includes each record before it, and a release comes before a new reservation"; item 3a |
| D36b | 1134 | largest number of members and conditions |
| D36b | 1141-1144 | hard limit needs two requests |
| D37 | 1297-1302 | the count |
| INV-DM4 | 1313-1316 | |
| D38 | 1322 | "if the participant fills a role with a hard limit" |
| D39 | 1329, 1336-1337, 1339-1341 | item 2; "A soft limit has no rule"; caution |
| D43 | 1456-1458 | cap on the causes of a record |
| D43, table | 1476, 1477 | |
| REQ-DM1 | 1647 | the order that makes the count cheap |
| Section 14 | 1659 | the cap on causes "also bounds, in practice, the number of role occurrences ... the list of signers ... and the number of conditions"; row 1665 "One group can not propose and activate a link that has a hard limit" |
| Section 15 | 1671 (2), 1703 (9), 1819 (29), 1823-1839 (30) | |

No rule of draft 37 gives a cap on the number of versions of an entity.

---

## 4. Places where a rule, an invariant or a step reads a payload

Draft 37 states its own summary at lines 1078-1080 and 1372-1377: of the payloads, the rules read only the
payload of a type, and the keys and "the digest of the rest of the payload" of an identity. The table gives each place.

### 4a. The payload of a type (D17) is read

| Id | Line | What is read |
|---|---|---|
| D13 | 464-465 | whether the named type version gives a replacement rule (D17, item 6) |
| D14a | 479-484 | role names, intervals of occurrences, permitted types of each role, the marks "any object", "any link", "any entity" |
| D14a | 492 | whether the role has a hard limit |
| D17 | 518-533 | the definition; line 1364 says: "The rules of D17 are in the payload of each version of the type" |
| D18 | 566-569 | a type reference gives address, version number and digest of the type version; the home range of a type keeps each version |
| D18b, item 3 | 588-591 | the version of a type-making root type: "its payload gives exactly one class" |
| D24 | 640, 642, 643 | rows that use D27 and D28 |
| D25 | 665-666 | the consent rule |
| D27 | 683-685 | the signature rule |
| D28 | 687-689 | the end rule |
| D29, case 1 | 695 | "the link type says that the link ends when a participant ends" |
| D32 | 811-821 | validity of a version of the type "replaces" (role names, numbers); the replacement rule gives a list of identities |
| D36 | 902, 907-914 | hard limit of a role |
| D36a, step 1 | 970-973 | same as D29 |
| D36a, list | 1106 | D17, item 8 |
| D37 | 1297-1301 | the limit in the version of the type that the new link refers to |
| D39, item 4 | 1332 | D17, item 8 |
| D47, D47a | 1579-1582, 1598-1601 | "covering" and "can be hidden" (D17, item 4) |
| D40, item 2 | 1364-1366 | an erase removes no payload of a type |

Note: the made class of a type is item 7 of the identity record (D7, line 429), not a payload item. Only the
class that a type-making root type gives is in a payload (line 590).

### 4b. The payload of an identity (keys) is read

| Id | Line | What is read |
|---|---|---|
| D4 | 377-378 | an erase does not remove "the keys of an identity and the digest of the rest of its payload" |
| D18, condition 4 | 551-554 | keys for a keeper address with no record (from 0.1.3.3.6, not from a payload) |
| D18 | 556-559 | the first version at a keeper address of a root record is signed by such a key |
| D30 | 741-743 | "A signature is valid if a key signed it that is a key of that identity in that cited version" |
| D30 | 754-755 | "the form of the keys in the payload of an identity" |
| D30 | 760-761 | the waiver: "The key must still be a key in the cited version" |
| D36a, requirement | 1071-1080 | inputs of the test of a signature: "its keys and the class of the entity" |
| D40, item 1 | 1356-1363 | the keys stay after an erase; the payload digest of an identity is the digest of (digest of keys, digest of the rest) |
| D40, caution | 1393-1395 | the kept keys connect an erased identity with its signatures |
| Section 14 | 1659, 1664 | forms of these items |

### 4c. The access policy (a header item, not a payload) is read

| Id | Line | What is read |
|---|---|---|
| D4, D6, D9 | 375-376, 386, 440-441 | the access policy is in the header of each version |
| D33, item 5 | 880-882 | the number of the version of the participant "whose access policy the range used" |
| D36 | 907, 908, 914, 921-931 | "the policy permits": the range decides alone, from the policy, if a link attaches |
| D36a, requirement | 1066-1070 | inputs of the access decision |
| INV-DM3 | 1308-1311 | |
| D29 | 719-720 | the header of an "ended by a cause" version copies the access policy |
| D46 | 1565-1573 | the view decision; "It reads no payload that an erase removes" |
| D47, D47a | 1578-1584, 1595-1603 | |
| Section 11 | 1617-1618 | the policy of the link, not of the anchor, controls a read |

Under C5 and C7: the scope "named recipients" is a list of identities. That is a person-linked field in a
permanent header. This is a conflict that draft 38 must solve (see section 6).

### 4d. Places that say that the range does NOT read a payload (these agree with C5)

| Id | Line | Text |
|---|---|---|
| Section 1, limit 2 | 312 | a valid group does not show that the content of a payload is correct |
| D29 | 721-722 | "the same payload: a range tests this by the digests of the payload in the two headers" (a comparison of digests only) |
| D36b, example | 1219-1239 | "The range does not read the numbers 100, 75, 30 and 55" |
| D36c | 1275-1282 | "a condition does not read a payload" |
| D40 | 1371-1377 | "No rule of validity, no invariant and no step of D36a reads a payload that an erase removes" |
| D45 | 1557-1558 | the validity interval in the payload of a link "is data" |
| D46 | 1571 | |
| Section 15, item 8 | 1693-1695 | |
| Section 15, item 18 | 1760-1763 | |

### 4e. Other places that hold or carry a payload or its digest

| Id | Line | What |
|---|---|---|
| Section 1, limit 3 | 313-316 | "Each record of this model is clear text to its home range" |
| D4 | 375-378 | the header gives "the digest of the payload" |
| D7, item 5 | 427 | digest of the payload of version 1, in the identity record |
| D8 | 431-438 | that digest is one salted leaf of the identity digest |
| D9 | 440 | payload of a link is a map of properties |
| D30, table | 729 | the signature of a version covers the header, thus the payload digest |
| D36b | 1161-1163 | a signer of one member authorizes the payload digest of each member |
| D40 | 1352-1389 | erase, mark "erased", proofs |
| D40, caution | 1391-1393 | a guess of a payload can be tested against the kept digest |
| D45, D47a | 1556-1557, 1592 | history gives the mark "erased" |

---

## 5. Proofs, theorems and arguments

"Depends" says if the argument uses automatic records, cascades or disposition sequences.

| No. | Id | Line | Claim | Kind | Depends on cascades or automatic records? |
|---|---|---|---|---|---|
| 1 | D2 | 368 | The order of addresses is a total order. | determinism | No. It is used by the tie-breaks of D36a (C1 removes them) and by D42. |
| 2 | D6a | 408-409 | "there is exactly one named version, or none" | determinism | No. |
| 3 | D14a | 497-499 | A participant that obeys the type at version 1 obeys it always. | invariance | No. The last sentence conflicts with C3. |
| 4 | INV-DM1 | 509-511 | Chains of links stop (rank decreases). | termination, well-founded | No. |
| 5 | D18 | 556-559 | Only the holder of the keys of condition 4 can make that identity. | security | No. Uses keys (C5) and an empty address (C3). |
| 6 | D18b | 596-597 | Each entity has exactly one class and it does not change. | determinism | No. |
| 7 | D24, note | 652-661 | If D39 is true at a closed cut B that contains the version, it is true at the smallest closed cut M. | monotonicity | Yes. It uses "reserved" records and says D29 case 2 ends the link. |
| 8 | D25 | 675-676 | The causes of version 1 give the list of signers. | determinism | No. |
| 9 | D30 | 741-751 | The test of a signature has the same result in each range, and a later version of the identity does not change it. | determinism, convergence | No. Depends on keys that stay readable for all time (C5). |
| 10 | D32 | 823-829 | "superseded" is monotone over larger cuts; "superseded" and "active" are defined by induction on the rank. | well-founded definition | Partly. The definition is a derivation and survives. |
| 11 | D32 | 844-847 | With D17 item 8 on the type "replaces", each "replaces" link ends in the same item of the input. | consequence | Yes. Pure cascade (case 3 then case 1). Disappears. |
| 12 | D32 | 849-866 | Test of superseded: B exists if and only if the version is at or before C and R is active at M (four steps). | equivalence | Yes, step 2 uses the disposition sequence and D38. Steps 1, 3, 4 survive. |
| 13 | D34 | 891-893 | A sequence has one order, also after a move. | determinism | It is about disposition sequences. Needed again for acceptance records. |
| 14 | D36a | 999-1016 | "The number of automatic records between two items is finite"; "Thus the steps stop". | termination | Yes, completely. Disappears with C1. |
| 15 | D36a | 1036-1050 | The held cut is a closed cut, and the range holds each record at or before it; it names a finite number of ranges. | closure, finiteness | No. Uses the proof rule of item 1. Survives. |
| 16 | D36a | 1052-1064 | The state of a range is a result of its input; two nodes with the same state and input add the same records. | determinism, convergence | Partly. Lines 1059-1062 are about automatic records. Without them the claim is simpler. |
| 17 | D36a | 1066-1082 | Requirement: access decision and signature test have one result for each input. | determinism (requirement, not proved) | No. The access decision for a disposition goes with C2. |
| 18 | D36a | 1084-1093 | One signed input of a keeper is good for one record only. | replay protection | Uses the disposition sequence. Needed again for acceptance and withdrawal. |
| 19 | D36a | 1101-1102 | Each fact of the list "no activation" stays true at each larger closed cut. | monotonicity | Yes (item 3a). |
| 20 | D36a | 1120-1126 | Item 3a gives no new case for INV-DM4. "This is an argument; no run of a model covers this case." | safety argument | Yes. Disappears with C8. |
| 21 | D36b | 1191-1196 | Test 3 uses the complete group, because the smallest closed cut of a member contains the group. | consistency | Partly (uses D39). Survives in a simpler form. |
| 22 | INV-DM7 | 1245 | The members of a group have one position, thus a cut has all or none. | atomicity | No. |
| 23 | D36c | 1265-1273 | A second range can test the conditions of a group. | determinism across ranges | No. |
| 24 | D38 | 1323 | The effective disposition does not change when the range adds the record of item 2. | consistency | It is the bridge between derivation and cascade. Under C1 the record does not exist, and the claim is not needed. |
| 25 | D40 | 1358-1363 | The test of a signature has the same result before and after an erase. | determinism | No. Depends on kept keys (C5). |
| 26 | D40 | 1371-1377 | An erase does not change a result of validity or the elements of a view. | non-interference | No. Under C5 this becomes the central claim, for all payloads. |
| 27 | D40 | 1379-1387 | A proof with erase records is finite (induction on the items that the ranges take); the held cut stays closed. | finiteness | No. Depends on erase records in proofs (C5, C6). |
| 28 | D42 | 1431-1437 | The new home range holds each address of the list; the test of the digest is a result of the state. | determinism | No. |
| 29 | INV-DM5 | 1439-1447 | The handoff records of one entity are one chain; one home range at each closed cut. | uniqueness | No. |
| 30 | D43 | 1454-1455 | A record with a given set of causes has exactly one height. | determinism | No. |
| 31 | D43 | 1487-1489 | Each record has a finite list of causes. | finiteness | Partly: the last sentence is about the disposition sequences of a handoff record. |
| 32 | INV-DM6 | 1494-1496 | The tree of causes is finite. | finiteness, termination | No. |
| 33 | REQ-DM3 | 1525-1529 | Counter-example: an endless chain of ranges has no closed cut. | necessity of the requirement | No. |
| 34 | D44 | 1531-1535 | For each finite set of records there is a closed cut. | existence | No. |
| 35 | D44 | 1537-1546 | The smallest closed cut exists and there is exactly one. | existence, uniqueness | No. |
| 36 | D45 | 1558-1560 | History and visible state contain a complete group or no part of it. | atomicity | No. |
| 37 | D47 | 1588-1590 | There is exactly one viewer view, if D46 obeys its requirement. | determinism | No. |

INV-DM2, INV-DM3 and INV-DM4 (lines 1304-1316) have no reason in the text. Each has the status "stated" (line 292).

Evidence from programs (lines 153-161, 190-200, 244-290): the bounded models `dm_model4.py` to `dm_model8.py`
contain the rules of drafts 23 to 33. Each of them contains automatic records, dispositions and hard limits.
None contains erase records or views (line 280). No run contains the changes of drafts 35 to 37 (line 288).
Thus no model result applies to draft 38. The results "sound" of the reviews (lines 15-242) also do not apply.

---

## 6. Judgment

### 6.1 What stays as it is

- The ground of the log: D2, D12, D19, D22, D44, REQ-DM3, INV-DM6, INV-DM5, INV-DM7, and the smallest closed cut
  (proofs 33 to 35). No change from C1 to C8 touches them.
- The rank and INV-DM1 (D13, D14 items 1 to 4). The reason is arithmetic.
- The group (D36b to D36e) in its main lines: members, envelope, group digest, conditions. Only the sentences
  on automatic records and on the hard limit leave. D36c already says that a range reads no payload.
- The "hold", proof and held-cut part of D36a (lines 939-962, 1028-1050), and the requirement of one result (1066-1082).
- The handoff chain of D42 and the list of link addresses of D21.
- The construction of the views by rank (D47, D47a), D48, D49.
- D38 and D39 as a method. They already derive a state at a cut from the records of two ranges with no new
  record. Draft 38 extends this method; it does not invent it.
- The anchor rules D20, D21, D23. A link already lives in the range of its anchor and its first keeper is the
  keeper of the anchor. With one sentence ("the maker keeps the anchor"), this is "the link lives in the range of its maker".

### 6.2 What needs a rewrite

- Section 7 as a whole (D33 to D36, D36a table, D38, D39). Dispositions become acceptance records (C2), with
  epochs (C4), without "reserved" (C8), without automatic rows (C1).
- D24 (the table of states), D25 to D28 (signers and consent rules against the two link classes), D30 (covered
  items, keys, waiver), D31 (authority epoch), D32 (superseded as pure derivation).
- D40 (erase) and D45 to D47a (visible state and views), for C5, C6 and C7.
- D4, D7, D8, D9, D11 (header, identity record, payload commitment, reference to a participant), for C3, C4, C5.
- D43, the table of causes: seven rows of sixteen change or go (erase record, "active" after "proposed", "ended" by a cause, first and later disposition record, handoff record, first record in a new home range).
- Section 1 limit 3, section 13, section 14 rows 0.1.3.3.2, 0.1.3.3.4 and 0.1.3.3.6.

### 6.3 What disappears

- D29 (end by a cause) and its row in D24 and D43.
- Steps 1 to 3 of D36a, the termination argument (proof 14), items 2, 3, 3a, 4, 6 of the table, the list "no activation".
- D37 and INV-DM4, the value "reserved", the rows of D36 that use it, D17 item 7 (if C8 removes the hard limit of a type).
- The paragraph of D33 on a sequence at an empty address (lines 887-889), and D14a lines 497-499.
- REQ-DM1 in its present form.
- Section 15, items 2, 3, 15, 29, 30, and a large part of items 21 and 22.
- Proofs 7, 11, 14, 19, 20, 24 and step 2 of proof 12.

### 6.4 Dependencies that make a change harder than it looks

1. **C5 against D30 (the hardest).** The test of a signature must give the same result in each range at each
   later time (lines 741-751, 1358-1363). For this, draft 37 keeps the keys of an identity for all time, also
   after an erase (D40 item 1), and it admits that this connects an erased person with its signatures (lines
   1393-1395). C5 says that each person-linked field is outside the permanent log and can be erased. A public
   key of a person is person-linked. Draft 38 must choose: keys are a permanent non-content item (then C5 has an
   exception), or a range records the result of the test and later ranges trust that record (then proof 9 and
   the rule "from the cited version only" change), or signatures use keys that are not linked to a person.
2. **C5 against the rules of types.** D14a, D17, D18b item 3, D25, D27, D28, D32, D39 and D47 read the payload
   of a type (section 4a). "Payloads are always encrypted" makes these rules not readable by a range. The rules
   of a type must move from the payload to a structured, clear part of the record, or a type must have its own
   exception. D40 item 2 and D18a already treat a type as an exception for erase.
3. **C5 and C7 against the header.** The keeper, the access policy, the list of signers and the role map are in
   the permanent header or identity record. "Named recipients" (C7) and "keeper" are identities, thus
   person-linked. Also a link address shows its anchor (D20; section 15 item 9). Draft 38 must say which
   identifiers are permitted to stay in the log (for example an address with no free text), or C5 can not be met.
4. **C1: a written end is permanent, a derived end is not.** D29 writes a version "ended", and D24 says "No
   version comes after a version with the state ended". Line 710: "the link stays ended, also if the replaces
   link ends later". With derivation, a link can become active again if the condition can become false again:
   an acceptance after a new acceptance epoch, an end that is hidden and then shown, a hold that ends. D32 solved
   this for "superseded" by a monotone definition ("there is a closed cut B, a part of C"). Draft 38 must give
   each derived condition in a monotone form, or say that a return to "active" is permitted.
5. **C1: the log of a link that is derived as not active stays open.** Its current version is "active". Its
   keeper can add a version. If the rule of validity for that version reads the state of the other end, the
   problem of D24 "activate" returns: a home range tests at its held cut, a second range can not test what the
   home range held (lines 652-661, item 22). The simple answer is: the version is valid, and only the derived
   state says "not active".
6. **C1 needs no record for each link for convergence.** This is good news. No proof of closure or finiteness
   (proofs 15, 27, 32 to 35) uses a record for each link. The derivation at a closed cut is already defined
   over the records of two ranges (D39). The cost moves to the reader: to derive the state of a link, a reader
   needs a closed cut that contains the two ends. A range that holds a link and not the latest records of the
   target gives an old answer, as it does now (D6a case 3, lines 417-419).
7. **C2 against the signers.** Draft 37 already has a form of acceptance: the consent rules "each participant"
   and "named roles" make the keeper of a participant a signer of the link (D25, D27). C2 adds an acceptance
   record at the target. Two mechanisms for one purpose give two answers. D27, D28, D31 and D32 depend on the
   list of signers. Also item 11 (a signer that can not sign freezes the link) stays if the list stays.
8. **C2 against INV-DM2 and D35.** A disposition record now needs the cited version of the link with its proof.
   If a capability gives acceptance in advance, the acceptance exists before the link, and INV-DM2 has no
   direct equal. Draft 38 must say where an acceptance record lives (the range of the target, as D33, or the
   range of the maker, as the "reserved" cause of D24) and which record cites which. The replay rule of D36a
   (lines 1084-1093, one signed input for one record) is needed again.
9. **C3 against the start of the database.** A root record names a keeper by address before that identity has
   a version (D18 condition 4; the exception of D30, lines 744-751). This is a reference to an empty address
   that must bind. C3 says that such a reference binds nothing. The genesis set needs an exception or a
   different form. The same question applies to each header item that names an identity by address only
   (keeper, signers).
10. **C3: two candidates for the identifier.** The identity digest (D8) is a salted hash tree of the identity
    record. Signatures, role occurrences and disposition records already use it. "The digest of the creation
    record" is a different value (it would also cover the header, the causes and the height). If draft 38 uses
    the identity digest, D11 and D14 extend from link participants to all participants with few changes. Then
    the first version of a link must cite the creation record of each object participant, with its proof.
    Thus a reference to an object of a different range brings the smallest closed cut of that object into the
    range of the maker (D36a item 1; cost in section 15 item 8).
11. **C4 against records that become old.** An epoch in the header is a new version of the entity. Each signed
    version, group member and handoff record that cites the old version then becomes not valid (D30, lines
    772-780; section 15 item 21). If the epoch is a separate record, D22a, D43 and D42 need a new kind of
    record, and the handoff record must carry the epochs.
12. **C6 and C5 against erase in proofs.** D40 makes an erase reach other ranges by a rule on proofs (lines
    1379-1389), and it requires a version "ended" first (line 1346) and no signature (item 23). With C5 the
    log does not change at an erase; the bytes and the key are outside it. But a second range that holds a
    copy of the bytes must still learn of the erase. The erase record and its travel stay necessary. The act
    "hold" needs a rule against "erase" (which act wins), and D42 must move holds with the entity.
13. **C8, if the hard limit of a type stays.** A count needs one place of order. D37 uses the log of the
    participant ("one step"). With C2, only an acceptance record at the target can give that place. Thus a
    hard limit is possible for an accepted link only, never for a unilateral reference.
14. **Outside this file.** Lines 209-210 and 239-240 say that six specifications of the first program follow
    draft 34 and draft 37. Each of them names the rules of section 7. Draft 38 makes them old.
