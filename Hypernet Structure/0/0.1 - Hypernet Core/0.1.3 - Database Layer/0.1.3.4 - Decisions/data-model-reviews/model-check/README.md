# Model check of the state tables of 0.1.3.3.14

This document is written to the STE writing rules (documentation standard 0.1.3.2.6, stage 1).

## 1. Purpose

The reviews of drafts 5 and 6 found contradictions between neighbouring rules. A program finds such contradictions
with less cost than a review. `dm_model.py` is that program. It is a tool for proof. It is not database code.

## 2. What the model contains

- One participant: absent, alive, or ended.
- Two links that name the participant in one role. The role has a hard limit of 1, or it has no hard limit.
- For each link: the state in its home range (D24), and the last version that the range of the participant holds.
- For each link: the current disposition (D36), and the last disposition that the home range of the link holds.
- Each range can hold old data of the other range. The model makes each order of delivery.

## 3. What the program examines

| Name | Property |
|---|---|
| P1 | The number of links with the disposition "reserved" or "accepted" is not larger than the hard limit. |
| P2 | For one current disposition, a maximum of one row of D36 applies. |
| P3 | When no range can do a step by itself: an ended link and an ended participant have no "reserved" or "accepted" disposition, and an active link with a hard limit has the disposition "accepted". |

## 4. Results on 2026-11-28

| Rules | States | Result |
|---|---|---|
| Draft 6 | 24,383 | Violation of P3: a reservation stays after a second active version. This is finding 3 of the OpenAI review of draft 6. The program prints the steps. |
| Draft 7 | 24,060 | No violation of P1, P2 and P3. |

To do the check again: `python dm_model.py draft6` and `python dm_model.py draft7`.

## 5. Limits

1. The status of INV-DM4 is "model checked" for this model only: one participant, two links, a limit of 1.
2. The model does not contain signatures, keepers, causes, cuts, moves between ranges, erase, or "replaces" links.
3. The author of the model is the author of the document. A different vendor did not examine the model.
4. The model is in Python and not in TLA+. No Java is installed on this computer. Research report 0.1.3.1.16
   recommends TLA+ for the replication rules.

## 6. The second model, 2026-11-29

`dm_model2.py` adds to the first model: one move of the participant from range A to range B, a change of keeper,
the signed inputs of the keeper ("withdraw" and "accept again"), item 5 of D33, and the named version (D6a).

| Name | Property |
|---|---|
| P4 | When a case of D36a applies, a valid record for it exists: a writer, a value for item 5, and permitted causes. |
| P6 | A signed input of the keeper is good for one record only. |
| P7 | The first version of a link has one possible named version of the participant. |

| Rules | States | Result |
|---|---|---|
| Draft 10 | approximately 330,000 | Violations of P3, P4, P6 and P7. They are six of the eight findings of the two reviews of draft 10. The program did not find the two others: the missing input for "accept again", and the words of INV-DM5. |
| Draft 11 | 294,610 | No violation of P1, P3, P4, P6 and P7. |

Limits: the limits of section 5 apply. The author wrote the rules of draft 10 into the model after the author
read the reviews. Thus the result for draft 10 shows that the model can show these defects. It does not show that
the model finds a defect that no review found.

## 7. The third model, 2026-11-29

`dm_model3.py` adds a second move: the home range goes from A to B, and then to A or to C.

| Name | Property |
|---|---|
| P8 | The named version of the participant, for a record of its home range, is the last version of the participant. |
| P9 | Each handoff record has the handoff record before it in its past. An erase record of a new home range has the handoff in its past. |

| Rules | States | Result |
|---|---|---|
| Draft 11 | 2,054,106 | Violations of P8 and P9. They are the two findings that the two reviews of draft 11 gave. |
| Draft 12 | 2,054,106 | No violation of P1, P3, P4, P6, P7, P8 and P9. |

Limits: the limits of sections 5 and 6 apply. The author wrote P8 and P9 after the author read the reviews.

## 8. The fourth model, 2026-12-08: the rules of draft 23

`dm_model4.py` is a new program. It does not use the three programs before it. It contains the rules as draft 23
states them. No review and no model examined these rules before.

### 8.1 What the model contains

The three programs before it keep a summary of each link. The fourth program keeps the records.

- Each range has a log. A record has a position, its causes and its height (D43).
- The genesis set is a small set of root records (D18). Each link type is a root record.
- A range decides only from the records that it holds, at its held cut (D36a).
- A range takes one item of its input: a record of a different range with its proof, a request, or an input of a
  keeper. Then the range adds each automatic record, by steps 1 to 3 of D36a. This is one step of the model.
- When a range takes a record with its proof, the range holds each record at or before the smallest closed cut of
  that record (D36a, item 1).
- The program makes each order of the items, for each range.
- The program computes each cut of the logs of each state. It tests each closed cut (D44) one time.
- The model contains: the state table (D24), the named version (D6a), the conditions of a first version (D13, D14,
  D14a, D21), the end by a cause (D29), the "replaces" link and "superseded" (D32), the disposition table (D33 to
  D38), the active link (D39), the "ready" record, the handoff record and its list of link addresses (D42), the
  causes and the height (D43), and the cuts (D44).

### 8.2 The bounds

The model has 15 scenarios. Each scenario is small. The command `python dm_model4.py list` shows them.

| Scenario | Bounds |
|---|---|
| hard | 2 ranges. 1 participant with 2 versions. 2 links with a hard limit of 1. The keeper can withdraw. |
| hard3 | 2 ranges. 1 participant with 1 version. 3 links with a hard limit of 2. No withdrawal. No end of the participant and of links 2 and 3. |
| hard-ends | As "hard", with 1 version of the participant. The link type says that the link ends when a participant ends. Link 1 can have 2 versions "active". |
| hard-policy | As "hard". The policy of version 1 of the participant refuses. The policy of version 2 permits. |
| soft | 2 ranges. 1 participant with 2 versions, which can be absent. 2 links with no hard limit. Withdrawal and "accept again" for link 1. The policy of version 2 refuses. |
| repl | 2 ranges. 1 old link and 1 "replaces" link in one range. An object in the other range fills "new" with a hard limit of 1. Its keeper can withdraw. Largest rank 2. |
| repl-ends | As "repl". The type "replaces" has no hard limit and says that the link ends when a participant ends. |
| repl-p | As "repl". The "replaces" link is in the range of the object. |
| repl-po | As "repl". The old link also names the object, with a hard limit of 1. |
| repl-rank | As "repl". Largest rank 3. The writer tries each rank 1, 2 and 3 for the two links. |
| repl2 | 2 ranges. Largest rank 3. An old link, a "replaces" link for it, and a second "replaces" link for the first "replaces" link. |
| repl3 | 3 ranges. The object, the old link and the "replaces" link are each in a different range. |
| handoff | 2 ranges. 1 entity moves. 3 handoff records. 1 "ready" record for each range. 1 link below the entity names the entity with a hard limit of 1. |
| handoff2 | 2 ranges. 1 entity with 2 versions moves. 2 handoff records. 2 links below the entity. |
| det | As "hard" with 1 version. The program also keeps the set of the items that each range took. |

The command `python dm_model4.py ranks` tests the rank rules with arithmetic only, for a largest rank of 1 to 5.

### 8.3 The properties

| Name | Property, in the words of draft 23 |
|---|---|
| P1 | At each closed cut, the count of D37 is not larger than the hard limit. |
| P2 | For one sequence, the rows of D36 that apply with no input of a keeper give one new value at most. |
| P3 | When each range holds each record: a link whose current version is "active" is active (D39); an ended link and an ended participant keep no "reserved" and no "accepted"; an active link with a hard limit has "accepted". |
| P4 | When a rule requires a record, the range holds each cause that the rule requires, and each item has a value. |
| P6 | In a sequence, each record cites exactly the record before it. Thus one signed input is good for one record. |
| P8 | The named version of an entity in its home range is the last version of the entity. In item 2 of D36a, it is the version "ended". |
| P9 | The handoff records of one entity are one chain. |
| INV-DM1 | The rank of a committed link is in the interval of D13 and is larger than the rank of each participant link. |
| INV-DM2 | The first record of a sequence cites a version of the link, and the role map names the participant. |
| INV-DM3 | A record "reserved" or "accepted" has a version of the participant whose policy permits. "Accepted" after "reserved" gives the same version. |
| INV-DM4 | At each closed cut, the number of active links (D39) is not larger than the hard limit. |
| INV-DM5 | At each closed cut, each entity has exactly one home range. Only that range added a record for the entity after the last handoff record. |
| INV-DM6 | Each record has one cause or more, and its height is 1 plus the largest height of its causes. |
| D24, D36 | Each change of state and each change of a disposition in a log is a row of the table. A version "ended" by a cause obeys the condition of validity of D29. |
| C2 | The smallest closed cut of each record is a closed cut. It is a part of each closed cut that contains the record. It is the cut of the smallest positions (D44). |
| HELD | The held cut of each range is a closed cut (D36a). |
| S1 | At each closed cut, the definition of "superseded" (D32) and the test with the cut M (D32, D29 case 3) give the same answer. |
| S2, S3 | A link that is superseded at a closed cut is superseded at each larger closed cut. A superseded link is not active. |
| D38 | The effective disposition does not change when the range adds the record of item 2. |
| AUTO | Between two items, one sequence gets a maximum of three automatic records, and the steps stop (D36a). |
| DET | One state of a range and one item give exactly one next state (D36a). |
| H1 | In each state, a maximum of one range can add a record for an entity. That range is the home range by the complete logs. |
| H2 | A range with a "ready" record and no handoff record can add no record for the entity (D42). |
| D1, D21 | No address has two first versions. The list of a handoff record is the list of the links below the entity. |

P7 of the second model has no check. D6a says "the first of these that exists". Thus one named version follows
from the form of the rule.

### 8.4 Results on 2026-12-08

| Scenario | States | Closed cuts tested | Result |
|---|---|---|---|
| ranks | no states | no cuts | No violation. |
| hard | 192,434 | 42,411 | No violation. |
| hard3 | 147,254 | 50,717 | No violation. |
| hard-ends | 48,548 | 10,984 | No violation. |
| hard-policy | 42,356 | 10,809 | No violation. |
| soft | 1,295,246 | 123,627 | No violation. |
| repl | 5,169 | 1,038 | No violation. |
| repl-ends | 4,260 | 1,028 | No violation. |
| repl-p | 12,645 | 2,164 | No violation. |
| repl-po | 9,557 | 2,500 | No violation. |
| repl-rank | 1,842 | 600 | No violation. |
| repl2 | 24,489 | 4,028 | No violation. |
| repl3 | 30,990 | 470 | No violation. |
| handoff | 16,076 | 4,347 | No violation. |
| handoff2 | 544,636 | 117,172 | No violation. |
| det | 74,436 | 2,864 | No violation. |

The total is 2,449,938 states. The commands `all` and `mutations` together took approximately 3 minutes on this
computer.

Each scenario tests each property of section 8.3 that it can show. A scenario with no "replaces" link does not
show S1, S2 and S3. A scenario with no move shows H1, H2, P9 and D21 only in a simple form.

A result "no violation" is a result for these bounded models only. It is not a proof for the data model.

The program found no violation of a property that draft 23 states. It found states that the text permits and that
a reader must know. Section 8.6 gives them.

### 8.5 Can the checks fail?

A check that can not fail shows nothing. The command `python dm_model4.py mutations` puts nine faults into the
rules, one at a time. Each fault gave a violation of the expected property.

| Fault | Violation found |
|---|---|
| A reservation does not test the count of D37 | P1 |
| No record of item 3 of D36a | P3 |
| No step 1 of D36a | P3 |
| "Activate" needs no "reserved" record | D24 |
| A "ready" record makes the second range the home range | H1 |
| A handoff record does not cite the handoff record before it | INV-DM5 |
| A new home range does not use the list of the handoff record | D1 (two first versions for one address) |
| D6a, case 1, uses a version of an earlier time as home range | P8 |
| A version "active" of the "replaces" link is sufficient for "superseded" | S1 |

### 8.6 Findings

The program prints the steps and the logs for each finding. The findings are not violations of a stated property.
They are results of the rules, or they are cases where the text is silent.

**F1. A "replaces" link that was not active for its home range supersedes the old link.** Scenarios repl, repl-ends,
repl-po, repl2 and repl3 show it. The steps in "repl" are these. The range of the object adds the reservation.
The object ends. The home range of the "replaces" link takes the end of the object. Then it takes the request
"activate". D24 says: "The version is valid from these cited records only." Thus the version "active" is valid.
In the same item, step 1 of D36a adds a version "ended" by a cause. The smallest closed cut M of the version
"active" does not contain the end of the object. Thus the "replaces" link is active at M. By D32, the old link is
superseded at each closed cut that contains M. D29, case 3, ends the old link. Scenario repl2 shows the same
result for a "replaces" link that was superseded before it became active. The text gives one answer, and S1 is
true. But the result is possibly not the intended result: a keeper withdraws, the home range knows the
withdrawal, and the replacement still occurs. This is a question for the author of the data model.

**F2. D24, row "activate", does not say what the home range does when it holds a later record.** The sentence is:
"A later record of the participant, such as a withdrawal, does not make the version invalid". The text does not
say if the home range adds the version when it holds the withdrawal or the end of the participant at that time.
The program permits it. This choice makes F1 possible. With the other choice, F1 stays possible for a withdrawal
that the home range does not hold at that time, but then the "replaces" link was active for its home range.

**F3. D24, row "activate", has no condition "not superseded".** A link that is "proposed" can be superseded (D32).
D29 says: "A link that is 'proposed' ends only by a cancel". The home range can activate that link. Step 1 of
D36a then ends it in the same item. The text gives one answer.

**F4. A "ready" record has no limit of use (D42).** The sentence is: "The 'ready' record that it cites names the
same entity and the same old home range." No rule says that one "ready" record is good for one handoff record.
In scenario "handoff", the entity moves from A to B, then from B to A, then from A to B again. The third handoff
record cites the "ready" record of the first. Range B added no new "ready" record. A signed input of a keeper is
good for one record only (D36a). A "ready" record has no such rule.

**F5. A "ready" record has no condition (D42).** The sentence is: "The second range adds a 'ready' record. The
record names the entity and the old home range." The text does not say that the named range is the home range at
that time. It does not say that the home range itself can not add a "ready" record that names a different range.
The program permits the two. In scenario "handoff", range A adds such a record when A is the home range. A later
handoff record from B to A cites it.

**F6. "The present time as home range" starts at a record of a different log (D6a).** The sentence is: "The
present time as home range starts at the handoff record that last made this range the home range (D42)." That
record is in the log of the old home range. The text does not say which position of the log of the new home
range is the start. The program uses: after the last handoff record that the range itself added for the entity.
With this choice, P8 is true in each state.

**F7. "After that handoff record" is not defined for two logs (INV-DM5).** The sentence is: "Only that range has
added a record of D22a for the entity after that handoff record". The program uses: a record is before the
handoff record when it is at or before the smallest closed cut of the handoff record.

**F8. The citation of a participant that exists but is not necessary (D14a, D43).** D43 requires "the current
version of each participant that D14a says must exist". For a role "any object" with no hard limit, the
participant can be absent. The text does not say if the first version cites a participant that exists. The
program does not cite it.

**F9. The order of the items changes the log.** This is not a fault. D36a says that the next state is a result of
the state and of the next item. The program tested this property in each step of each scenario (DET), and it is
true. D36a does not say that two orders of the same items give the same log. In scenario "det", 2,228 of 12,535
pairs of a range and a set of items have more than one log. An example: a range takes "make the participant",
"end the participant" and a proposed link. If the link comes before the end, the log has "reserved" and then
"released". If the link comes after the end, the log has "refused".

**F10. Results of the rank rules (D13, D32).** For a largest rank of 1 to 5, the two limits of D32 name each case
in which an old link and a "new" participant are valid and no "replaces" link is valid. Two results follow from
them. If the largest rank is 1, no link of a type with a replacement rule is valid. If the largest rank is 2 and
the version of the type "replaces" gives a replacement rule, no "replaces" link is valid.

### 8.7 Faults of the program during the work

One fault was a fault of the program and not of the data model. The first form of the fault "a version 'active'
is sufficient" (section 8.5) gave no violation in scenario "repl". In that scenario, a "replaces" link with a
version "active" is always active at the cut M. The check was moved to scenario "repl-p", where it fails as
expected. No run of the correct rules gave a violation. Thus no trace needed a decision between a fault of the
data model and a fault of the program.

### 8.8 Limits

1. The author of the model is one AI model. No different vendor examined the program. A fault in the program can
   hide a fault in the data model.
2. The bounds are small: 2 or 3 ranges, 1 object that is a participant, 2 or 3 links, a hard limit of 1 or 2,
   1 or 2 "replaces" links, 3 handoff records.
3. Signatures and keys are not in the model. A request has each necessary signature. Thus the model does not
   test D25 to D28, D30 and D31. The model does not show that a signed input can not be used two times. It shows
   only that a sequence is one chain (P6).
4. The consent rule is "anchor only". D26 does not apply.
5. Each link type is a root record. No log contains a version of a type.
6. "The policy permits" is a table from the number of the version of the participant to yes or no.
7. The model has no erase record (D40), no payload, no digest, and no view (D46 to D49). INV-DM2 is tested
   without the identity digest.
8. A link does not move. Only an object moves.
9. No participant fills two role occurrences of one link. No link has two participants with a hard limit.
10. The number of the items that a range took is a part of the state in D36a. It is not in the model. No rule
    reads it.
11. Some properties are true because of the form of the program: INV-DM6 (a range cites only a record that it
    holds), H2, and the determinism of one step. For these, the check finds a fault of the program or a rule that
    requires a cause that the range does not hold (P4). It does not find a different class of fault.
12. The model does not test REQ-DM3. Each bounded model has a finite number of ranges.
13. The model does not contain the protocol of 0.1.3.3.4. It assumes that each range has one log and that a proof
    is complete (section 1 of the data model, limits 1 and 4).

### 8.9 To do the check again

```
python dm_model4.py list
python dm_model4.py ranks
python dm_model4.py all
python dm_model4.py mutations
python dm_model4.py repl
python dm_model4.py handoff
python dm_model4.py det
```

`all` and `mutations` together take approximately 3 minutes. Each other command takes less than 2 minutes. Python 3.14 and its standard library are sufficient.

## 9. The fifth model, 2026-12-08: the rules of draft 24

`dm_model5.py` is a copy of `dm_model4.py` with the changes of draft 24. `dm_model4.py` did not change. Thus the
result for draft 23 (section 8) stays repeatable. No review and no model examined the rules of draft 24 before.

### 9.1 What the model contains

The model contains each part of section 8.1, and these changes.

- One position of a log holds one record, or the members of one group in the order of the list (D36b, D44).
- A request for a group has conditions "version" and "absent" (D36c). The range tests each condition in the state
  before the group. Then it tests each member in the state that the earlier members give. It adds all members at
  one position, or it adds no member.
- A member can cite an earlier member of its group as a cause (D43). The height uses that cause.
- D24, row "activate": the home range adds the version only if each item of D39 is true at its held cut with the
  version added. The program tests the condition of validity (D39 at the smallest closed cut of the version)
  again on each log.
- D42: the home range adds no "ready" record for its entity. One "ready" record is good for one handoff record.
- D6a, D14a and INV-DM5: the text of draft 24 now states the choices F6, F7 and F8 of section 8.6. The program
  did not change there.
- D30, D43: a version that a party made has exactly the causes of the table. The program makes each request for
  the present state of the range. A request that became old is not valid, and the range adds no record for it.
  Thus the logs are the same with old requests. The program counts each case in which one other item makes a
  request old.

### 9.2 The scenarios and the bounds

The scenarios of section 8.2 stay. Scenario "handoff" now has 2 "ready" records for each range. These scenarios
are new.

| Scenario | Bounds |
|---|---|
| hard-two | 2 ranges. 1 link names p with a hard limit of 1 and q with no hard limit. The type says that the link ends when a participant ends. |
| g-transfer | (a) Objects a and b in one range, 3 versions each. G1 = [change a, change b] with "version a 1" and "version b 1". G2 = [change b, change a] with "version a 1". G3 = [change a, change b] with "version a 2". Requests for one version of a or of b. |
| g-absent | (b) Objects a and b, 2 versions each. GA = [make a, change a] with "absent a". GB = [change b] with "absent a" and "version b 1". Requests for one version: make, change, end. |
| g-link | (c) One range is the home range of object p (2 versions), link l1 (hard limit 1) and link l2 (no hard limit). K1 = [make p, propose l1] with "absent l1". K2 = [propose l1, activate l1]. K3 = [change p, activate l1]. K4 = [activate l1, change p]. K5 = [activate l1, end p]. K6 = [end p, activate l1]. K7 = [propose l2, activate l2]. K8 = [activate l1, end l1]. K9 = [propose l1, propose l1]. The keeper of p can withdraw. |
| g-repl | As "repl-p", with the group X1 = [activate R, end p]. |
| g-two | (d) Object a, 4 versions. T1 = [make a, change a] with "absent a". T2 = [change a, change a] with "version a 1". T3 = [change a, end a] with "version a 2". T4 = [end a, change a]. |
| g-move | (e) 2 ranges. Entity e (3 versions) moves, 2 handoff records. 1 link below e. In each range: M1 = [change e] with "version e 1"; M2 = [propose l1] with "absent l1"; M3 = [change e, propose l1] with the two conditions; M4 = [change e] with "version e 2". |

### 9.3 The properties

Each property of section 8.3 stays. A member counts as a version. These properties are new.

| Name | Property |
|---|---|
| INV-DM7 | Each cut, closed or not, contains all members of a group or no member. The smallest closed cut of a member contains each member. |
| G1 | The members of a group have one position (D44). |
| G2 | Each condition of a group in a log is true in the state before the group (D36b, D36c). |
| G3 | No record that is not a member is between two members. Thus an automatic record comes after the complete group. |
| G4 | A member cites no later member. The height stays 1 plus the largest height of the causes (INV-DM6). C2 stays true: one smallest closed cut. |
| D24v | Each version "active" in a log obeys the condition of validity of D24: D39 is true at its smallest closed cut. |
| ACT1 | A link does not get a version "active" and, in the same item, a version "ended" by a cause that the range held with the version "active". This is the decision for F1. |
| D42r, D42i | One "ready" record for one handoff record. The home range adds no "ready" record for its entity. |
| DET | One state and one item give one next state. A request for a group is one item. |

D45 has no separate check. The visible state is a result of the records at or before a cut. Thus INV-DM7 at each
cut gives it.

### 9.4 Results on 2026-12-08

| Scenario | States | Closed cuts tested | Result |
|---|---|---|---|
| hard-ends | 46,191 | 10,390 | No violation. |
| hard-policy | 41,216 | 10,446 | No violation. |
| det | 53,922 | 2,754 | No violation. |
| repl | 4,369 | 882 | No violation. |
| repl-ends | 2,589 | 598 | No violation. |
| repl-p | 8,582 | 1,341 | No violation. |
| repl-po | 6,830 | 1,829 | No violation. |
| repl-rank | 1,677 | 546 | No violation. |
| repl2 | 17,935 | 3,001 | No violation. |
| repl3 | 28,087 | 416 | No violation. |
| handoff | 75,987 | 18,234 | No violation. |
| hard-two | 3,845 | 957 | No violation. |
| g-transfer | 605 | 111 | No violation. |
| g-absent | 944 | 179 | No violation. |
| g-two | 77 | 21 | No violation. |
| g-move | 53,719 | 14,520 | No violation. One case of two answers in the text (V2). |
| g-link | 56,222 | 8,066 | VIOLATION of D24v and ACT1, groups K5 and K8 (V1). |
| g-repl | 9,636 | 1,657 | VIOLATION of D24v and ACT1, group X1 (V1). |
| hard, hard3, soft, handoff2 | not run | not run | NOT RUN for draft 24. See below. |

The total is 412,433 states for the scenarios that ran.

**Runs that are not complete.** The command `python dm_model5.py all` was stopped by the computer, because the
computer had too little memory at that time. The four large scenarios "hard", "hard3", "soft" and "handoff2"
did not run with the rules of draft 24. The rules that they test are the same rules as in "hard-ends",
"hard-policy", "det", "handoff" and "g-move", with larger bounds. A person must start these four runs again.
The command `python dm_model5.py mutations` ran to its end, and each of its 14 faults gave a violation of the
expected class. After that run, three small changes were made to the program: the check D42i, the count of the
groups, and the two classes ACT1 and OBS-SELF. The fault "old-activate" was tested again after these changes.
The other 13 faults were not tested again.

How many times a range added each group: G1 6, G2 18, G3 58; GA 20, GB 2; T1 1, T2 2, T3 5, T4 0; K1 1, K2 0,
K3 99, K4 99, K5 470, K6 0, K7 1,216, K8 470, K9 0; X1 168; M1 306, M2 374, M3 8, M4 4,246. A group with the
count 0 was never valid: K2 (a link with a hard limit has no reservation before its first version is in the
log), K6 and T4 (a member after an end), K9 (one address two times, D21).

A result "no violation" is a result for these bounded models only. It is not a proof for the data model.

### 9.5 Violation V1: a group makes a version "active" that is not valid (D24, D36b)

Scenario "g-link", group K5. The log of range P after two requests:

```
P:1.1  version 1 of p, active                   member 1 of group K1
P:1.2  version 1 of l1, proposed                member 2 of group K1
P:2    disposition of p for l1: reserved
P:3.1  version 2 of l1, active, cites P:2       member 1 of group K5
P:3.2  version 2 of p, ended                    member 2 of group K5
P:4    version 3 of l1, ended by a cause, cites P:3.2
P:5    disposition of p for l1: released
```

D36b says: "Each member, in the order of the list, is valid in the state that the earlier members of the list
give." In that state, p is not ended, and D39 is true for l1. Thus the range adds the group. D24 says:
"Condition of validity: each item of D39 is true for the link at the smallest closed cut of the version". D36b
says: "The smallest closed cut of one member contains each member of its group". That cut contains the end of
p. Thus D39 is false there, and the version "active" is not valid. The note of D24 says: "Thus a version that
the home range adds by its test obeys the condition of validity." For a member of a group, this sentence is
false. Group K8 = [activate l1, end l1] gives the same result: at the smallest closed cut, the current version
of l1 is "ended". Group X1 = [activate R, end p] gives it for a "replaces" link. In X1 the old link is not
superseded, because the "replaces" link is not active at that cut.

Judgment: this is a fault of the data model, not of the program. The program follows the order of tests of
D36b. A second range that tests the condition of validity rejects a record that the home range added. Also, the
decision for F1 is not complete: a group gives a version "active" and a version "ended" by a cause in one item.
The mutation "old-activate" shows that the two checks also find the row of draft 23.

### 9.6 Two answers V2: the state of a condition (D36c)

D36c says: "An entity has that address, and its current version in the state before the group has that number".
D36c also says: "The test of a condition uses only the log of the range before the group." In scenario "g-move",
entity e moves from A to B. B is the home range. B added no version of e. The condition "version e 1" is true by
the records that B holds, and it is false by the log of B only. The program printed this case. A second case follows from the same two sentences, and the program did not print
it as a separate trace: "absent l1" when A committed l1 before the move. By the log of B only, that condition is
true, and the address is then given two times. The program uses the records that the range holds. With this choice, D1 and G2 are true.

### 9.7 Findings

**Answers to F1 to F8 of section 8.6.**

- F1, F2: gone for one record. In each "repl" scenario, no run gave ACT1. A home range that holds the withdrawal
  or the end rejects "activate".
- F1, the case that stays (section 15, item 22): scenario "repl" shows it (class OBS-22). Range P ends p. Range L
  holds the reservation and not the end. L activates R. The old link is superseded and ends in the same item.
- F1 comes back in a group: see V1.
- F3: has one answer now. A superseded link that is "proposed" is not activated.
- F4: has one answer now. No run gave two handoff records with one "ready" record (D42r).
- F5: has one answer now (D42i). One case stays and the text permits it: a range adds a "ready" record that
  names a range that is not the home range, and a later handoff record cites it.
- F6, F7, F8: the text states the choice of the fourth model. No choice was necessary.

**N1. A link that is "proposed" keeps a reservation that no automatic record releases (D24, D36, D39).** Scenarios
"repl-po" and "hard-two" show it (class OBS-STUCK). In "repl-po", p has a reservation for the old link o, which
is "proposed". A "replaces" link becomes active. Now o is superseded at each later cut. The home range rejects
"activate o" always. The reservation of p for o stays "reserved" and counts for the hard limit (D37). In draft
23, the home range activated o and ended it in the same item, and item 3 of D36a released the reservation. In
draft 24, only a cancel of o or a withdrawal of the keeper of p releases it. In "hard-two", the same occurs when
a second participant ends and the type says that the link ends then. INV-DM4 and P3 are true in these states.
The result is a wait with no end, not a wrong state.

**N2. A "replaces" type that says "the link ends when a participant ends" ends each of its links.** Scenario
"repl-ends" shows it (class OBS-SELF). The "replaces" link becomes active. The old link is superseded and ends.
The old link is a participant of the "replaces" link. Thus the "replaces" link ends in the same item. The old
link stays ended (D29). The text gives one answer.

**N3. Requests that become old (D30, D43).** A range rejects a request when D43 requires different causes at the
time when the range takes it. The program found these cases. In each case, the party must sign again.

| Request | Made old by | Can a different party repeat it with no limit? |
|---|---|---|
| A handoff record | A new disposition record of the entity. It comes from: a link that a different range proposes, activates, cancels or ends and that names the entity; a first version of a link in the same range; an input of the keeper | Yes. With the consent rule "anchor only", each party can propose a link that names the entity. Each such link gives a new record "reserved" or "refused". Thus a party with no right on the entity can stop its move for as long as it sends links. D30 had this rule for a handoff record before draft 24. |
| A handoff record | A new version of the entity | Only a signer of the entity. |
| The first version of a link | A new version of a participant of a different range that the home range takes (D6a, case 3) | Yes: the keeper of the participant. Section 15, item 21, names this case. |
| The first version of a link | A new version of a participant link or of the anchor in the same range | Yes: the signers of that entity, by versions "active". |
| A later version (change, end) | A different version of the same entity | Only the signers of the same entity. |
| A group | A version of an entity of a member, or a second group with such a member | Yes: each keeper of one member can make the group of the others old. |

No request "activate" became old in a run. Its causes are the version before it and the "reserved" records.

**N4. A link with a hard limit can not be made and activated in one group (D36b).** Group K2 was never valid. The
"reserved" record is an automatic record, and it comes after the group. Group K7, for a link with no hard limit,
is valid.

**N5. With the stronger test, a version "active" of a "replaces" link and "active at the cut M" are the same for
one record.** The fault "a version 'active' is sufficient for 'superseded'" gives no violation in "repl-p" now.
It gives a violation only with the group X1.

### 9.8 Faults of the program during the work

1. The check H1 used the state before the group for a later member. It gave a false violation for group K7. The
   check now uses the state that the earlier members give.
2. The check G2 used versions that a different range added after the group. It gave a false violation in
   "g-move". The check now uses only versions that do not have the group in their past.
3. The first form of ACT1 also gave the case N2. ACT1 now names only a cause that the range held with the
   version "active".
4. Two faults of the mutation run had no effect with the rules of draft 24. "Activate needs no reserved record"
   has no effect, because the test of D39 rejects the version. It now runs together with "old-activate". "A
   version 'active' is sufficient" now runs in scenario "g-repl".

### 9.9 Limits

Each limit of section 8.8 applies. These limits are new.

1. Four scenarios did not run with the rules of draft 24 (section 9.4).
2. A group is one of a small list of groups for each scenario. The program does not make each possible group.
3. The kind of a group (D36d), the group digest, signatures, and the mark "any link" (D17) are not in the model.
4. The study of old requests looks at one other item between the request and its taking. It does not keep a
   request for a longer time. The answer "with no limit" in N3 comes from the text, not from a run.
5. INV-DM7 and G1 are true because of the form of the program: one entry for one position. The faults "split" and
   "auto-between" show that the checks can fail.
6. No different vendor examined the program.

### 9.10 To do the check again

```
python dm_model5.py list
python dm_model5.py g-link        (V1)
python dm_model5.py g-repl        (V1 for a "replaces" link)
python dm_model5.py g-move        (V2)
python dm_model5.py repl          (the case of item 22 that stays)
python dm_model5.py repl-po       (N1)
python dm_model5.py handoff
python dm_model5.py mutations
python dm_model5.py all           (contains the four large scenarios; needs free memory)
```

Each scenario of the table of section 9.4 that ran took less than 10 seconds.

## 10. The sixth model, 2026-12-08: the rules of draft 26

`dm_model6.py` is a copy of `dm_model5.py` with the changes of drafts 25 and 26. `dm_model4.py` and
`dm_model5.py` did not change. No review and no model examined the rules of draft 26 before.

### 10.1 What changed in the model

- D36b, test 3: a member "activate" is tested at the held cut with the complete group added.
- D36b, test 4: the range rejects a group that makes a link and ends its anchor.
- D36c: a condition "version" uses the named version (D6a, each case). A condition "absent" uses the records that
  the range holds and the list of D21. The program also has the rule for the addresses that a condition can
  name.
- D43: the first member cites the named version of each condition "version" and the last handoff record of that
  entity. For "absent" on a link address, it cites the last handoff record of the anchor.
- D36a, item 3a, and D36, row "reserved to released": the automatic release of a reservation for a link that is
  "proposed". The record cites exactly the records of the facts that are true (the words of draft 26 for fact 3).
- D43, row "the first record in a new home range": in each present time as home range. The fifth model had this
  form already.
- Memory: the search keeps a 64-bit hash of each state, and not the state. It keeps a state only until it
  examined the state. Two different states with one hash would hide a state. For the largest run (2.6 million
  states) the chance is smaller than 1 in 1 million. The check DET also keeps hashes. The four large scenarios
  do not study the requests that became old (section 9.7, N3).

### 10.2 New scenarios

| Scenario | Bounds |
|---|---|
| hard-pair | 2 ranges. 1 link names p (range P) and q (range L), each with a hard limit of 1. The two keepers can withdraw. |
| g-anchor | One range. Object e and link l1 below e. N1 = [propose l1, end e]. N2 = [end e, propose l1]. N3 = [propose l1, change e]. |
| g-ends | One range. Link l1 names p (hard limit 1) and q. The type says that the link ends when a participant ends. E1 = [activate l1, end q]. E2 = [end q, activate l1]. E3 = [activate l1, change q]. E4 = [activate l1, end p]. |
| g-cond | 2 ranges. Entity e (3 versions) moves from A to B and back. Object f stays in B. In B: M5 = [change f] with "version e 1", M6 = [change f] with "version e 2". In A: M7 = [change e] with "version e 1". |

Scenario "repl" also has the groups Y1 = [activate R, activate o] and Y2 = [activate o, activate R].

### 10.3 New properties

| Name | Property |
|---|---|
| C3a | A record of item 3a is a change from "reserved" to "released". Other than the record before it and a handoff record, it cites only records of the list "no activation", and one or more of them. |
| P3b | When each range holds each record, no link that is "proposed" and can never become active keeps a reservation. This is finding N1 of the fifth model. |
| G5 | No group makes a link and ends its anchor (D36b, test 4). |
| G6 | The first member cites the named version of each condition "version" (D43). |
| G7 | At the smallest closed cut of a member, the range is the home range of the entity of each condition "version". |
| H3 | At the smallest closed cut of a version or of a disposition record, the range that added it is the home range of the entity (INV-DM5; D43, row "the first record in a new home range"). |

Each property of sections 8.3 and 9.3 stays. D24v and ACT1 now also test each member "activate".

### 10.4 Results on 2026-12-08

Each scenario ran in its own process, one at a time. Each scenario ran in full, with the bounds of sections 8.2,
9.2 and 10.2. No scenario was reduced. No scenario was stopped.

| Scenario | States | Closed cuts tested | Result |
|---|---|---|---|
| ranks | no states | no cuts | No violation. |
| hard | 180,396 | 39,327 | No violation. |
| hard3 | 147,254 | 50,717 | No violation. |
| hard-ends | 46,191 | 10,390 | No violation. |
| hard-policy | 41,216 | 10,446 | No violation. |
| hard-two | 3,289 | 839 | No violation. |
| hard-pair | 2,258 | 443 | No violation. |
| soft | 1,295,246 | 123,627 | No violation. |
| repl | 4,369 | 882 | No violation. |
| repl-ends | 2,589 | 598 | No violation. |
| repl-p | 8,582 | 1,341 | No violation. |
| repl-po | 6,852 | 1,793 | No violation. |
| repl-rank | 1,677 | 546 | No violation. |
| repl2 | 17,935 | 3,001 | No violation. |
| repl3 | 28,087 | 416 | No violation. |
| handoff | 75,987 | 18,234 | No violation. |
| handoff2 | 2,552,827 | 493,209 | No violation. |
| det | 53,922 | 2,754 | No violation. |
| g-transfer | 605 | 111 | No violation. |
| g-absent | 944 | 179 | No violation. |
| g-two | 77 | 21 | No violation. |
| g-link | 51,210 | 7,215 | No violation. |
| g-repl | 8,582 | 1,341 | No violation. |
| g-move | 53,719 | 14,520 | No violation. |
| g-cond | 12,527 | 2,693 | No violation. |
| g-anchor | 430 | 79 | No violation. |
| g-ends | 4,551 | 653 | No violation. |

The total is 4,601,322 states. The longest run was "handoff2": 377 seconds. "soft" took 117 seconds.

One change was made to the program after the first 16 small runs: the check D34/P6 now counts only records of
the same sequence (section 10.7, item 1). That check has an effect only on a record of item 3a that cites a
disposition record of a different participant. Only "hard-pair" has such a record, and it ran again.

A result "no violation" is a result for these bounded models only. It is not a proof for the data model.

How many times a range added each group: K1 1, K2 0, K3 99, K4 99, K5 0, K6 0, K7 1,085, K8 0, K9 0; X1 0;
Y1 0, Y2 0; N1 0, N2 0, N3 2; E1 0, E2 0, E3 12, E4 0; M1 306, M2 374, M3 8, M4 4,246; M5 42, M6 352, M7 108;
G1 6, G2 18, G3 58; GA 20, GB 2; T1 1, T2 2, T3 5, T4 0.

### 10.5 Answers to the points of the request

1. **V1 is gone.** The range added K5, K8 and X1 zero times. The same is true for E1, E4 (a type that ends the link
   when a participant ends), Y1 and Y2 (a "replaces" link and its old link in one group). No group in a run
   added a version "active" that fails D24 at its smallest closed cut (D24v), and no run gave ACT1. The fault
   "old-test3" (the test of draft 24) gives D24v again.
2. **V2 has one answer.** "g-move", "g-cond" and "g-absent" gave no violation of G2, G6, G7 and D1. In "g-cond",
   range B added M5 and M6 for an entity whose named version is in the log of A. The fault "cond-log" gives G2.
3. **Test 4.** The range added N1 and N2 zero times. Test 2 already rejects N2: the anchor is ended in the state
   of that member. The fault "no-test4" gives G5 for N1.
4. **Item 3a.**
   - One state gives one record: DET is true in each scenario, and C3a is true.
   - N1 is gone: P3b is true in "repl-po" and "hard-two". The fault "no-3a" gives P3b.
   - The fault "3a-d25" (the words of draft 25 for fact 3) gives C3a in "hard-pair": the record cites a
     disposition "reserved" of the different participant.
   - INV-DM3, INV-DM4, P1 and P3 are true. The largest number of automatic records after one item is 4 (in
     "repl2"), and one sequence gets a maximum of three.
   - The case that the reviewers describe is in "hard-two" (class OBS-3A): P makes p and q. L proposes l1. P
     reserves p. P ends q. P releases the reservation of p by item 3a, and cites the end of q. L holds the
     reservation and not the end of q. L activates l1. The version is valid. When each range holds each record,
     l1 is ended (P3). INV-DM4 is true at each closed cut.
5. **The return move.** H3 is true in "handoff" (3 handoff records, with a return), "handoff2", "g-move" and
   "g-cond". The fault "first-once" gives H3.

### 10.6 The mutation run

Each fault ran in its own process: `python dm_model6.py mutation <name>`, with a limit of 150,000 states. The
command `python dm_model6.py mutations` gives the list. Each of the 21 faults gave a violation of the expected
class. The new faults are: old-test3 (D24v), no-test4 (G5), cond-log (G2), no-cond-cause (G2, with G6 and G7),
3a-d25 (C3a), no-3a (P3b), first-once (H3).

One fault changed. "A version 'active' is sufficient for 'superseded'" gives no violation with the rules of
draft 26, in each scenario. With test 3, a "replaces" link that has a version "active" is always active at the
smallest closed cut of that version. Thus the two rules give the same result. The fault now runs together with
"old-test3", and then it gives S1.

### 10.7 Faults of the program during the work

1. The check D34/P6 said that a disposition record cites no disposition record but the one before it. A record
   of item 3a cites a disposition record of a different participant (fact 3). The check gave a false violation
   in "hard-pair". It now counts only records of the same sequence.
2. Two faults of the mutation run were in a scenario that did not show them ("cond-log" and "no-cond-cause" in
   "g-move"). Scenario "g-cond" now shows them.

No run of the rules of draft 26 gave a violation that is a fault of the data model.

### 10.8 Findings: silent cases and choices

**R1. D36a, item 3a, fact 2, includes the participant of the record itself.** The sentence is: "the link type says
that the link ends when a participant ends (D17, item 8), and a participant of the link is ended: the end version
of each such participant". If the participant of the sequence is ended, item 2 applies first, because it has a
smaller order number. Thus the text has one answer. The program follows it.

**R2. D36a, item 3a, fact 3, does not name the value "ended" and the value "not known".** The sentence is: "its
current disposition for the link is 'released' or 'refused'". For a link that is "proposed", a participant with a
hard limit has no disposition "ended", because "ended" comes only after "accepted". Thus no case is lost. A
disposition "not known" is not a fact: the range of that participant did not decide. This is one answer.

**R3. The release of item 3a does not wait for the home range of the link.** The range of the participant
releases when it holds the fact. The home range of the link can hold less. Section 10.5, item 4, shows the
result. The text states it ("a home range of the link that does not hold it can add a version 'active' that is
valid, and D29, case 2, then ends the link"). One more result follows from the text, and no scenario of the program shows it: after the release, the count of
D37 is free, and the range of the participant can reserve a second link, while the first link becomes active for
its home range until that range takes the release. By D39, the first link is not active at a cut that contains
the release. No scenario has two links with two participants with a hard limit each. Thus INV-DM4 is not tested
for this case.

**R4. D36c, "absent" for an object address after a move.** The sentence is: "For an object address, this range is
the range that D22 gives for the address." The range that D22 gives is the first home range. If the object moved
to a different range, the first home range holds its first version, and the condition is false. The text has one
answer. The program has no scenario with a condition "absent" for an object that moved.

**R5. D36b, test 2, and the home range of a member that the same group moves.** A handoff record is not a member.
Thus no group changes a home range. No choice was necessary.

**R6. Items of draft 25 and 26 that the model does not contain.** The envelope of a group, the group digest, the
check of item 5 of D33 in a signed input of a keeper, the marks "any link" and "any entity", and the largest
number of members. They need signatures, digests or types, which the model does not have.

The case of section 15, item 22, stays as the text says (class OBS-22, scenario "repl"). The results N2 to N5 of
section 9.7 stay.

### 10.9 Limits

Each limit of sections 8.8 and 9.9 applies, but for item 1 of section 9.9: each scenario ran. These are new.

1. The search keeps hashes of states (section 10.1).
2. The four large scenarios do not study the requests that became old.
3. The model has one link with two participants with a hard limit ("hard-pair"), with small bounds: 2,258 states.
   Fact 3 of item 3a has no larger test.
4. The mutation runs stop at 150,000 states. A fault is "found" when the expected class is in the states before
   that limit.
5. No different vendor examined the program.

### 10.10 To do the check again

Run one scenario in one process, one at a time.

```
python dm_model6.py list
python dm_model6.py ranks
python dm_model6.py g-link
python dm_model6.py g-repl
python dm_model6.py hard-two        (item 3a, class OBS-3A)
python dm_model6.py hard-pair
python dm_model6.py handoff2        (377 seconds, 2.6 million states)
python dm_model6.py soft            (117 seconds, 1.3 million states)
python dm_model6.py mutations       (the list of the faults)
python dm_model6.py mutation no-3a  (one fault)
```

Do not use `python dm_model6.py all` on a computer with little free memory.

## 11. The seventh model, 2026-12-08: the rules of draft 30 (signatures)

`dm_model7.py` is a copy of `dm_model6.py` with the changes of drafts 27 to 30. Draft 31 changed words only. Thus
the model is also a model of draft 31. `dm_model4.py`, `dm_model5.py` and `dm_model6.py` did not change. No earlier
model contained signatures. No review and no model examined the rules of drafts 27 to 30 before.

### 11.1 What the model contains

The model contains each part of section 10.1, and these parts.

- A signature is abstract. It is (identity, key, digest). There is no cryptography. The digest is a hash of the
  items that D30 says the signature covers, and of the address of the identity.
- Each version has a keeper and, for an identity, a small set of keys in its header. A root record names a keeper
  (D18). An identity that a root record names has the keys of D18, condition 4.
- Each scenario has the identity K. A root record names K. K has the key "k" and no version. In each scenario of
  `dm_model6.py`, K is the keeper of each entity. Thus each old scenario runs under the rules of draft 30, and each
  record that a party makes has a signature.
- The requirements of a signature for each row of D24, for an input of a keeper and for a handoff record
  (`reqs_of()`): the first keeper; the keeper; the new keeper (D31); the signature rule (D27, each signer); the end
  rule (D28, one signer). The waiver of D30 is a property of the requirement "keeper" on an end of an object, a
  cancel, a change of keeper and a handoff record.
- The test of one signature (`sig_status()`, D30): the cited version is the cause that is a version of the identity.
  Two such causes: not valid. The key must be in the cited version. The cited version must not be "ended", but for
  the waiver. With no cited version: a root record must name the identity, and no version of the identity may be at
  or before the smallest closed cut of the record, other than the record itself and a later member of its group.
  The keys are then the keys of D18, condition 4.
- The home range adds the named version of the identity of each signature as a cause (D43). A party tries each key
  that a party holds. The home range adds the record only if its test gives "yes".
- D31: a change of keeper names a different identity.
- D40: the home range can erase an identity after its end. The erase record keeps the keys. It has no signature.
- D36a, step 1, and item 3a (draft 30): an automatic record cites exactly one cause, by the order of the text.
- D36b: each member gives the group digest and its place. Each signature of a member covers the group digest.
- Memory: as in section 10.1. The test SIG1 is done one time for each held cut. The test of D30 is done one time for
  each record and its smallest closed cut.

### 11.2 New scenarios

| Scenario | Bounds |
|---|---|
| sig-key | 2 ranges P, L. Identity i in L: keys of D18 k0; version 1 has k1; a change of keys to k2; end; erase. Object f in P, kept by i, 2 versions, end. i keeps itself. |
| sig-end | 2 ranges P, L. Identity i in L: keys of D18 k0; version 1 has k1; end with k1, with k2 (no party holds k2), or with no key. Identity j: keys of D18 kj, no version. Object e in P, kept by i; it can get the keeper j. Link l below e names e (no hard limit); it can get a new keeper. Check of section 15, item 11. |
| sig-end3 | As sig-end without the link. e has 3 versions. For the fault "self-handover". |
| sig-self | 2 ranges A, B. Identity i keeps itself and moves (2 handoff records, 1 "ready" record for each range). i can end with k1 or with no key. |
| sig-group | Range P: identity i (keeps itself; k0; key sets k1 and k2) and object f (kept by i). GK1 = [change i to k2, change f]; GK2 = [change f, change i to k2]; GK3 = [change i to k2, change i to k1]; GK4 = [make i, make f]; GK5 = [make f, make i]. |
| sig-keeper | 2 ranges P, L. Identity i in L (k0; key sets k1, k2; end). Object p in P, kept by i. Link l1 in L names p with a hard limit of 1. The keeper of p can withdraw. |

### 11.3 New properties

| Name | Property |
|---|---|
| SIG1 | One answer (D30). The home range added each signed record only when its test gave "yes". Each range that holds the record, also the home range later, must give "yes" from the records that it holds. The test with the words of draft 30 reads only the record and the records at or before its smallest closed cut. |
| D30, D30W | At each closed cut, each signed record is valid by the words of draft 30 (no fault), from its smallest closed cut only. D30W: a signature whose cited version is "ended" counts for a requirement other than the keeper's. |
| SIGC | Each signature covers the items of the record as it is in the log. |
| SIGX | An automatic record, a "ready" record and an erase record have no signature. |
| D31 | An identity whose cited version is "ended" gives, as keeper, no more than one change of one entity. |
| FROZEN, F11 | Section 15, item 11. If the cited version of the keeper is "ended": the end of an object, the cancel of a "proposed" link, a change of keeper to an identity that can sign, and the move must be valid. In the two frozen cases (no key in the cited version; no party holds a key of it), none of them may be valid. An active link is the stated link case: it is only counted. |
| ERASE | When a range gets the erase record of an identity, each test of a signature of that identity that was true before is true after it. |
| AUTO1, AUTO5 | A version "ended" by a cause and a record of item 3a cite exactly one cause of their cases (draft 30). No automatic record cites more than five causes (D43). |
| STALE1 | A signed version, member or handoff record whose signer has a newer version that the range holds is old: the range does not take it. |
| STALE2 | A signed input of a keeper is not old because of a newer version of the keeper alone. The range takes it if the key is in the newer version and that version is not "ended". If not, it rejects it. |
| G8 | Each member gives the group digest and the place that D36b computes from the complete group. |

Each property of sections 8.3, 9.3 and 10.3 stays.

### 11.4 Results on 2026-12-08

Each scenario ran in its own process, one at a time, with the bounds of sections 8.2, 9.2, 10.2 and 11.2. Each
scenario ran in full. No scenario was reduced. No scenario was stopped.

| Scenario | States | Closed cuts | Tests of SIG1 | Signed records | Result |
|---|---|---|---|---|---|
| ranks | no states | no cuts | - | - | No violation. |
| hard | 175,729 | 37,725 | 276,136 | 7,476 | No violation. |
| hard3 | 147,254 | 50,717 | 364,481 | 5,515 | No violation. |
| hard-ends | 44,612 | 9,892 | 68,520 | 1,722 | No violation. |
| hard-policy | 39,617 | 9,912 | 66,523 | 1,902 | No violation. |
| hard-two | 3,129 | 781 | 4,323 | 216 | No violation. |
| hard-pair | 2,152 | 419 | 2,116 | 76 | No violation. |
| soft | 1,295,246 | 123,627 | 1,112,176 | 33,178 | No violation. |
| repl | 4,276 | 860 | 4,733 | 143 | No violation. |
| repl-ends | 2,589 | 598 | 2,820 | 88 | No violation. |
| repl-p | 8,582 | 1,341 | 6,782 | 124 | No violation. |
| repl-po | 6,405 | 1,660 | 8,501 | 249 | No violation. |
| repl-rank | 1,677 | 546 | 2,486 | 129 | No violation. |
| repl2 | 17,935 | 3,001 | 14,644 | 294 | No violation. |
| repl3 | 28,087 | 416 | 2,133 | 31 | No violation. |
| handoff | 74,109 | 17,707 | 118,811 | 9,200 | No violation. |
| handoff2 | 2,364,421 | 449,953 | 3,479,106 | 166,395 | No violation. |
| det | 53,922 | 2,570 | 14,446 | 455 | No violation. |
| g-transfer | 605 | 111 | 540 | 130 | No violation. |
| g-absent | 944 | 179 | 811 | 185 | No violation. |
| g-link | 51,210 | 7,215 | 48,863 | 4,911 | No violation. |
| g-repl | 8,582 | 1,341 | 6,782 | 124 | No violation. |
| g-two | 77 | 21 | 69 | 24 | No violation. |
| g-move | 53,719 | 14,520 | 89,219 | 7,171 | No violation. |
| g-cond | 12,527 | 2,693 | 17,882 | 1,692 | No violation. |
| g-anchor | 430 | 79 | 345 | 62 | No violation. |
| g-ends | 4,551 | 653 | 3,711 | 446 | No violation. |
| sig-key | 1,846 | 246 | 1,159 | 67 | No violation. |
| sig-end | 101,963 | 7,623 | 56,361 | 1,791 | No violation. |
| sig-end3 | 900 | 144 | 646 | 79 | No violation. |
| sig-self | 71 | 28 | 75 | 15 | No violation. |
| sig-group | 871 | 187 | 804 | 216 | No violation. |
| sig-keeper | 4,531 | 1,132 | 6,566 | 356 | No violation. |

The total is 4,512,569 states. The longest run was "handoff2": 396 seconds (400 seconds with the start of the process). "soft" took 141 seconds.

Some old scenarios have fewer states than in section 10.4 (for example "hard-ends" 44,612 and not 46,191). The
bounds did not change. Draft 30 gives one cause to a version "ended" by a cause and to a record of item 3a. Thus
two logs that had two different automatic records before now have one record, and two states become one state.

A result "no violation" is a result for these bounded models only. It is not a proof for the data model.

What the new scenarios showed (the program prints these counts):

| Scenario | What occurred |
|---|---|
| sig-key | 23 signed records cite an "ended" version with the waiver (the end of f by an ended i). 5 records use the keys of D18. 57 records cite a version of i in the log of a different range. 960 signed requests became old by a newer version of i, and the range rejected each one. 5,158 tests of a signature before and after an erase gave the same answer. |
| sig-end | 204 changes of keeper. 327 signatures with the waiver. 673 records use the keys of D18. Section 15, item 11: in 2,157 cases (a state and an entity), the keeper had ended and held a key, and each request that the waiver permits was valid. In 3,996 cases, the cited version had no key or only the lost key k2, and no such request was valid. 7,371 cases are the stated link case: an active link whose keeper ended. |
| sig-self | An identity that keeps itself and ended signs its own handoff record with the waiver (6 records). In the case "ended with no key", it can not move. |
| sig-group | 20 members cite an earlier member as the version of their signer (GK1, GK3). The range added GK1 28 times, GK2 28, GK3 30, GK4 1, GK5 1. In GK5, member 1 (make f) uses the keys of D18, and member 2 (make i) is a later member. |
| sig-keeper | 1,132 signed versions became old by a newer version of i and were rejected. For an input of the keeper with a newer version of i: 55 inputs stayed good (the key is in the newer version), and 342 became old (no key, or "ended"). |
| all | The largest number of causes of an automatic record was 4 ("hard-ends", "handoff", "g-move"). |

### 11.5 Answers to the points of the request

1. **D30, the test of a signature.** No violation of D30, D30W, SIG1 or SIGC in any scenario.
2. **One answer.** SIG1 is true in each state of each scenario: each range that holds a signed record gives the
   answer of the home range. The faults of drafts 27 and 28 give SIG1 (section 11.6). Thus the model could have
   shown those faults.
3. **D31 and section 15, item 11.** No violation of D31, FROZEN or F11. The two frozen cases of item 11 are the only
   frozen cases for an object, a "proposed" link and a move in these bounds.
4. **Erase.** No violation of ERASE. With the erase of draft 28, ERASE and SIG1 come.
5. **One cause.** AUTO1 and AUTO5 are true. DET is true. D29 (the test of a second range) is true with one cause.
6. **Group.** G8, G4 and SIG1 are true for the members. A member cites an earlier member as the version of its
   signer, and never a later member.
7. **Staleness.** STALE1 and STALE2 are true. A stale request was never taken with new causes (SIGC).

### 11.6 The mutation run

Each fault ran in its own process: `python dm_model7.py mutation <name>`, with a limit of 150,000 states.
The command `python dm_model7.py mutations` gives the list. 33 faults ran. 32 gave a violation of the expected
class. The 21 faults of `dm_model6.py` each gave their class again under the rules of draft 30.

| Fault | Scenario | What the fault is | Result |
|---|---|---|---|
| d27-key | sig-key | D30 of draft 27: the key is judged by what the evaluating range holds; no cited version | SIG1 (1,330 states). Range P signs f with k1 when it holds version 1 of i. Range L holds version 2 (keys k2) and gives "no". |
| d28-none | sig-key | D30 of draft 28: "the identity has no version" read as "the range holds none" | SIG1 (1,846 states). Trace: L makes i (version 1, signed with k0, no cited version), then version 2. L now holds a version of i and gives "no" for its own version 1. Also: P makes f with k0; P takes version 1 of i; P gives "no" for f. |
| erase-keys | sig-key | D40 of draft 28: an erase removes the keys of an identity | ERASE and SIG1 (1,846 states). |
| waiver29 | sig-end | D30 of draft 29: the waiver is a property of the signature and counts for D27, D28 and the new keeper | D30W (103,343 states): a change of keeper of the active link l, signed by the ended i, counts for D27. |
| self-handover | sig-end3 | D31 without "the new keeper is a different identity" | NOT FOUND (900 states, the same as the correct rules). See finding S1: the waiver of draft 30 alone stops the fault. |
| self-handover+waiver29 | sig-end3 | the same, with the waiver of draft 29 (the rules of draft 29) | D31 (977 states): the ended i gives e to itself two times. |
| auto-all | hard-two | D36a of draft 29: an automatic record cites each cause of each case and each fact | AUTO1 (3,289 states; the same states as `dm_model6.py`). |
| no-waiver | sig-self | D30 of draft 28: no waiver | FROZEN (50 states): the self-kept identity i ended and can not sign its own handoff record. |
| keeper-covers-causes | sig-keeper | the signature of an input of a keeper covers the causes | STALE2 (4,531 states). |
| rewrite-stale | sig-key | the range takes a stale signed version and gives it the new causes | SIGC (6,196 states). |
| later-member | sig-group | the exception of D30 does not exclude a later member | SIG1 (871 states), group GK5. |
| gd-place | sig-group | each member gives the place 0 | G8 (871 states). |

The 21 faults of section 10.6 gave: nocount P1, noitem3 P3, nostep1 P3, noreserve+old-activate D24, ready-right H1,
nochain INV-DM5, nolist D1/D4, oldtime P8, sup-version+old-test3 S1, old-activate ACT1, ready-twice D42r, split
INV-DM7, cond-after G2, auto-between G3, old-test3 D24v, no-test4 G5, cond-log G2, no-cond-cause G2, 3a-d25 C3a,
no-3a P3b, first-once H3. Each run took 15 seconds or less.

### 11.7 Faults of the program during the work

1. `cited_versions()` first ignored a root record. A link below a root anchor then had no keeper, and scenario
   "repl" had 6 states. The anchor of a link can be a root record (D6a). The program now reads it.
2. The fault "no-waiver" first had no effect: the program did not read it. It now removes the waiver.
3. The test ERASE compares the tests before and after the item that first gives the erase record to a range. With a
   fault that reads the newest version (d27-key), the same item can also give a newer version. Then ERASE comes for
   that reason, not for the erase.

No run of the rules of draft 30 gave a violation. Thus no trace needed a decision between a fault of the data
model and a fault of the program.

### 11.8 Findings: silent cases and choices

**S1. D31 "The new keeper is a different identity" has no effect in these bounds.** The fault "self-handover"
removes that sentence. It gave the same 900 states as the correct rules, and no violation. Reason: a version that
names its own keeper as new keeper needs the signature of the new keeper, and the waiver does not count for the new
keeper (D30). The draft-29 fault needs the two old rules together ("self-handover+waiver29"), and then D31 comes.
Thus draft 30 has two protections for one fault. This is not a fault. The sentence of D31 is still useful: it
says that such a version is not a change of keeper.

**S2. D30 "Each range tests a signature against the cited version, and against no other record that it holds."**
For the test of the requirements, the range must also read the list of signers (the identity record of a link)
and the named version of the entity (its keeper). The list of the inputs in D36a gives these. They are at or
before the smallest closed cut. Thus the rule has one answer, but the sentence can be read as a limit that the
test does not obey. A reader must read the sentence as "the keys come only from the cited version".

**S3. The keys of D18, condition 4, stay good (the second cost of D30).** In "sig-key", range P signs f with k0
after range L made version 1 of i, which does not contain k0. P does not hold that version. The record is valid
in each range. The text states this cost.

**S4. An ended identity can not make an object or propose a link as keeper.** The waiver does not list the rows
"make an object" and "propose a link". The text gives one answer. It does not state it.

**S5. D36a, step 1, case 2: "If not, it is the current disposition ... whose value is 'released' or 'ended'".** No
run gave a case where the value is different (class P4). One answer in these bounds.

**S6. The erase record.** The model permits the home range to erase each ended identity, with no signature. Section
15, item 23, asks who can ask for it. The model does not answer it.

### 11.9 Limits

Each limit of sections 8.8, 9.9 and 10.9 applies, but for limit 3 of section 8.8 (signatures are now in the model).
These are new.

1. A signature, a key and a digest are abstract. The model does not test a scheme of signatures or the loss of
   keys (D30 gives them to specification 0.1.3.3.6).
2. The consent rule is "anchor only". The list of signers is one identity. The signature rule is "each signer"; the
   end rule is "one signer". D26 and the list of D32 for a "replaces" link are not in the model (the "replaces"
   link uses its first keeper).
3. No scenario has an identity that moves and is the keeper of a different entity, or a group of more than two
   members, or more than two identities.
4. A party signs only with a key that is in the scenario and not lost. It never signs with a wrong key. The test of
   a wrong key is in the faults only.
5. The study of old requests looks at one other item between the request and its taking (as in section 9.9).
6. The test of the group digest uses an abstract digest. The program builds each group correctly. Thus G8 finds
   only a fault of the program (the fault "gd-place" shows that G8 can fail).
7. D31, "the new keeper differs", can not be tested from a record: a version that names the same keeper is a
   plain change. The property D31 tests the result (one change by an ended keeper).
8. No different vendor examined the program.

### 11.10 To do the check again

Run one scenario in one process, one at a time.

```
python dm_model7.py list
python dm_model7.py sig-key
python dm_model7.py sig-end          (section 15, item 11; 10 seconds)
python dm_model7.py sig-self
python dm_model7.py sig-group
python dm_model7.py sig-keeper
python dm_model7.py handoff2        (about 400 seconds)
python dm_model7.py soft            (141 seconds, 1.3 million states)
python dm_model7.py mutations       (the list of the faults)
python dm_model7.py mutation d28-none        (one fault)
python dm_model7.py mutation d28-none show   (one fault, with the traces)
```

Do not use `python dm_model7.py all` on this computer.

## 12. The eighth model, 2026-12-08: the rules of draft 33 (made class and class)

`dm_model8.py` is a copy of `dm_model7.py` with the changes of drafts 32 and 33. `dm_model4.py` to `dm_model7.py`
did not change. No review and no model examined the rules of drafts 32 and 33 before. This is item W1 of the
acceptance plan (0.1.3.7.6).

### 12.1 What the model contains

The model contains each part of section 11.1, and these parts.

- Each type has a made class (D18b): "object", "link", "identity" or "type-making". A root type gets its made
  class from the genesis set. A link type of the old scenarios is a root type with the made class "link". The root
  type T has the made class "object".
- A root type can get later versions. Each version of the type-making root type gives one class (D18b, item 3).
- A type that the type-making root type made has its made class in its first version (item 7 of D7). Its type
  reference names one version of the type-making root type. The party tries each version that it holds and each
  of the four classes. The home range keeps only the valid ones.
- The class of an entity (D18b): "object" for a root type; else the made class of the type that its type reference
  names. The type reference is in the first version.
- The home range tests each first version (`first_version_ok()`): D14a (the type of a link has the made class
  "link"); D24 "make an object" (the made class of the type is not "link"); D18b item 2 (a made type is never
  "type-making"); D18b item 3 (the maker rule); the class "link" and a link address; and the new rule of D18 for a
  keeper address of a root record.
- D30: the cited version must be of an entity with the class "identity".
- D40: the home range erases only an entity with the class "identity".
- In the scenarios of `dm_model7.py`, an identity names the root type IT, with the made class "identity".

### 12.2 The new scenario

| Scenario | Bounds |
|---|---|
| cls | 2 ranges P, L. Type-making root type TM in L: version 1 (the root record) gives "identity"; the home range can add version 2, which gives "link". Made types MI and ML in L. Identity i in P at the keeper address of the root TI; a party can name the type MI or T for it. Identity j (keys of D18: kj) tries to make the first version of i with itself as first keeper (squatting). Object g, class "object", with a key kg in its payload (a keeper that is not an identity). Object e: type T or ML; it can get the keeper g or i. Object h: its first keeper is the type MI. Link lm (type ML) and link lx (type MI) below AN. |

### 12.3 New properties

| Name | Property |
|---|---|
| CLS1 | Each entity has exactly one class at each closed cut, and each range that holds it gives the same class. The class of an entity does not change from one closed cut to a larger one. |
| CLS2 | A type is never a link or an identity. The class of a root type is "object". |
| CLS3 | An entity has the class "link" if and only if it has a link address. |
| MAKER | A made type has a made class that is not "type-making" and that is the class that the version of the type-making root type that its type reference names gives (D18b, item 3). |
| D14a, D24 | A link names a type with the made class "link". An object does not name a type with the made class "link". |
| SQUAT | The first version at a keeper address of a root record has that address as first keeper, the class "identity", and a signature of that address with a key of D18, condition 4, and no cited version (D18, draft 33). |
| D30 | As in section 11.3, with the test of the class. |

Each property of sections 8.3 to 11.3 stays. SIG1 now also uses the test of the class.

### 12.4 Results on 2026-12-08

Each scenario ran in its own process, one at a time, with the bounds of sections 8.2 to 12.2. Each scenario ran
in full. No scenario was reduced. No scenario was stopped.

| Scenario | States | Result |
|---|---|---|
| each of the 33 scenarios of section 11.4 | the same number as in section 11.4 | No violation. |
| cls | 586,755 (84,003 closed cuts; 762,485 tests of SIG1; 19,151 signed records) | No violation. |

The total is 5,099,324 states. The longest run was "handoff2": 403 seconds. "soft" took 144 seconds. "cls" took
99 seconds.

Each old scenario has exactly the state count of section 11.4. Thus the class rules of draft 33 removed no state
of an old scenario: each old entity has a valid class.

In "cls", the program saw 31 pairs (entity, first version) at closed cuts: 7 of the class "object", 8 "link", 10
"identity" and 6 "type-making". The class of each was the same at each closed cut and in each range. MI and ML
are names only: each of them can get each made class that a version of TM gives. These requests were never valid
in a log (the checks D30, SQUAT, D14a, D24 and MAKER test each record of each log, and no check failed): the first
version of i with the first keeper j (squatting), or with a type whose made class is not "identity"; an object
whose type has the made class "link" (D24); a link whose type does not have the made class "link" (D14a); object
h, whose first keeper is the type MI (D30: a type is not an identity); a change of the keeper of e to g (D30: g is
not an identity, although its payload has a key).

A result "no violation" is a result for these bounded models only. It is not a proof for the data model.

### 12.5 The mutation run

Each fault ran in its own process, with a limit of 150,000 states. 37 faults ran: the 33 of section 11.6 and 4 new
ones. 36 gave a violation of the expected class. "self-handover" gave no violation, as in section 11.6 (finding
S1). The 33 old faults gave the same state counts as in section 11.6.

| Fault | What the fault is | Result |
|---|---|---|
| d32-class | D18b of draft 32: the class of a type is its own item 7 | D30 (42,233 states). The type MI has the made class "identity" and a key km in its payload. With the reading of draft 32, MI is an identity, and it signs the first version of h as its first keeper. The words of draft 33 reject that signature. |
| no-squat | D18 without the rule of draft 33 for a keeper address | SQUAT (limit reached). Trace: L makes MI from version 1 of TM (class "identity"); P takes it; P makes the first version of i with the first keeper j, the keys of j and the signature of j. This is the attack of section 16 of draft 33. The fault also permits i with the class "object". |
| no-class-test | D30 without the test of the class | D30 (limit reached): the type MI signs h. |
| maker-current | D18b item 3 read with the named version of D6a (the last version of TM that the range holds) | MAKER (limit reached): L holds version 2 of TM and makes a type that names version 1 with the made class "link". |

### 12.6 Faults of the program during the work

1. The root type IT, which gives the class "identity" to the identities of the scenarios of section 11, first got
   the made class "object". No identity could then be made, and the six "sig" scenarios had from 1 to 2,047 states
   (not 71 to 101,963). No check found this: a model that reaches fewer states shows no violation. The program now
   gives IT the made class "identity". The six scenarios ran again and have the counts of section 11.4. All the
   faults ran after this change.

No run of the rules of draft 33 gave a violation. Thus no trace needed a decision between a fault of the data
model and a fault of the program.

### 12.7 Findings: silent cases and choices

**T1. D18b item 3 uses the technical words "named version" for a different thing.** The sentence is: "its made
class is the class that the named version of its type gives for the types that it makes. That version is the
version that the type reference names (D18)." "Named version" is defined in D6a: for a range that is not the home
range, it is the last version that the range holds. The second sentence gives one answer. But a reader who uses the
definition of D6a gets a rule that two ranges test with two results: the fault "maker-current" shows it (MAKER).
A change of words removes the risk: "the class that the version of its type that its type reference names gives".

**T2. CLS2 can not fail in this model.** By the words of draft 33, the class of a made type is the made class of
the type-making root type, which is "type-making". Thus "a type is never a link or an identity" follows from the
definition. The check finds only a fault of the program. The fault of draft 32 shows in D30 instead.

**T3. An identity at a keeper address needs a type that gives the class "identity".** In "cls", i can be made only
after MI is made from version 1 of TM and P holds MI. If no type of the genesis set gave "identity", the keeper
address could never get a first version, and its keys of D18, condition 4, would stay good for all time (D30, the
second cost). Section 14 states that the genesis set must contain such a type. The model shows the dependency.

**T4. An entity that names the type-making root type directly, with no item 7.** D7 requires item 7 for a type, and
D18a makes such an entity a type. Thus the text gives one answer (not valid). The model rejects it. It does not
state it in D18b.

**T5. A key in the payload of an entity that is not an identity has no effect.** Object g has a key in its payload.
D30 rejects each signature that cites g. The text gives one answer (section 15, item 11).

### 12.8 Limits

Each limit of sections 8.8 to 11.9 applies. These are new.

1. One type-making root type with two versions, and two made types. No made type gets a later version. A made type
   does not move.
2. The link types and the root type T of the old scenarios are root types with a fixed made class.
3. The payload that gives a class (a version of the type-making root type) is a table of the scenario
   (Cfg.tm_classes), not a payload that a party writes.
4. The class of an entity of an old scenario is fixed by the scenario. Only "cls" makes a party choose a type.
5. CLS2 and CLS3 can fail only by a fault of the program (T2).
6. No different vendor examined the program.

### 12.9 To do the check again

Run one scenario in one process, one at a time.

```
python dm_model8.py list
python dm_model8.py cls             (99 seconds, 586,755 states)
python dm_model8.py sig-end
python dm_model8.py handoff2        (about 410 seconds)
python dm_model8.py mutations
python dm_model8.py mutation no-squat show
```

Do not use `python dm_model8.py all` on this computer.

## 13. The conformance model of the state machine, 2026-12-08 (item W2 of 0.1.3.7.6)

### 13.1 What it is

`sm_model.py` is a new program. It is the step function of 0.1.3.7.2 draft 6 ("SM"), written test by test, in the
order of SM, with the code of SM 7.12 for the first test that fails. Each function cites its test number (T1 to T10,
V1 to V10, S1 to S10, G1 to G5, K1 to K13, E1 to E9, A1 to A12, C1 to C4, Q1 to Q20, N1 to N4). It calls `permits`,
`keys_of`, `key_valid`, `root_keys` and the signature test of 0.1.3.7.4 ("SEC").

It is a tool for proof and test. It is not the database. It has no bytes, no storage and no real cryptography. A
record is a named tuple with the fields of FMT. A digest is a SHA-256 of a canonical form. A signature is abstract.

`permits` has a switch (request of the coordinator, 2026-12-08). Rule "old" is SEC draft 3 and early draft 4. Rule
"new" is SEC proposal 14.1: clause (c) only for "accepted"; the keeper of each participant that exists may also sign
version 1 of a link; clause (d) reads each envelope of each version of the link up to the cited version. Rule "table"
is the policy table of `dm_model8.py`, for the conformance runs only.

### 13.2 The files

| File | What it does |
|---|---|
| `sm_model.py` | The state machine (SM sections 3 to 7, 9, 10), `permits` (SEC 4.2) and the check R26. |
| `sm_traces.py` | The trace runner: FMT 12.10 and 12.12 (items 1 to 23), RQ 9 (items 24 to 46), the three traces of SM 13. |
| `sm_cases.py` | The cases of SM 19.3 (gate G6). |
| `sm_probes.py` | One request with one wrong field for each code of SM 7.12, and the coverage of the codes. |
| `sm_harness.py` | The conformance harness against `dm_model8.py`. |

### 13.3 What ran, and the bounds

1. The traces, under rule "new" and under rule "old". The expected values are the values that FMT 12.5, 12.11 and
   12.12, SM 13 and 19.5, and RQ 9 write. FMT gives no causes and heights for positions 13, 15, 16 and 17 in a table.
   For these positions the runner uses the records that the FMT tool `vectors/compute_vectors.py` builds.
2. The cases of SM 19.3, under the two rules.
3. 59 probes.
4. The harness, on 27 scenarios, one scenario in one process, one at a time. The harness explores each state of
   `dm_model8.py` in breadth-first order. Thus the first trace of a disagreement is a shortest trace. In each state it
   runs these candidates in both programs: each request that `dm_model8.py` tries (each set of keys); each group of the
   scenario, also with false conditions and with a failed test 3 or 4; mutations of each valid request (a cause
   removed or added, the height + 1, the number + 1, a wrong key, a signature removed or added, `pver` + 1, a wrong
   value, a condition removed, the members in the other order); and each valid request of the state before (a stale
   or repeated request). It compares accept or reject, each record that an accepted item adds and each automatic
   record (kind, entity, version, state, keeper, value, `pver`, purpose, causes, height, order), and R26 in both
   programs after each item.

The one-range form of a scenario puts each entity in one range. The scenarios with a move (handoff, handoff2,
g-move, g-cond, sig-self) did not run (SM P5). repl2 did not run (two types "replaces"; SM axiom R has one address).
repl3 has the one-range form "repl". cls has the form "cls1" (no type-making root type, SM P13). In the "repl" family,
the anchor of the "replaces" link is kept by an identity w that the scenario makes first. Reason: DM D32 says "Each
identity in the list must exist" (finding F6). "repl-raw" is the form without w.

No run was reduced. No run was stopped. The total is 70,788 states. The longest run was "soft": 65 seconds.

### 13.4 Results: the traces

| Trace | Rule "new" | Rule "old" |
|---|---|---|
| FMT items 1 to 23 and RQ items 24 to 46 (positions 1 to 62; 9 rejections with their codes; 71 entries) | All values agree | All values agree |
| SM 13.1, trace 1 (8 items, 12 positions) | All values agree | All values agree |
| SM 13.2, trace 2 (14 items, 9 positions) | All values agree | All values agree |
| SM 13.3, trace 3 (8 items, 12 positions) | All values agree | All values agree |

Each record, cause set, height, `pver`, position and rejection code is the value of the documents. R26 is true after
each item. The two rules give the same 62 positions. SEC vector D16 (item 15 signed also by `0.99.2`): rule "old"
rejects it (`signature-not-permitted`, S1); rule "new" accepts it, and then (`1.11`, P) is "reserved" at position 21
and (`1.8`, P) is "refused" at position 22 (rank 6 before rank 7). The documents state D16 only in words.

### 13.5 Results: the cases of SM 19.3 and the probes

Each of the 15 groups of cases passed under each rule: S2 to S5; S3a; S10 with the waiver (end of an object, change
of keeper by an ended keeper, a link that the ended keeper also signs: `signature-missing`); V3.7 yes and no; an
earlier member gives the keys (SEC S8, S9; a group with an identity member); the two-code case of Qwen; P16 and the
list of D32; a hard limit across two keepers under clauses none, (a), (c) and (d) of `permits`, and SEC D15; `count_below`
at the limit; item 3a by fact 3 and by fact 1; each terminal row of D36; the keeper input with a root keeper and with
a cited version; the rank of item 3a in A9; K12 after a new version of the participant; each FMT 7.3 rule-2 fault.
Clause (b) can not decide a reservation in the TEST manifest: at the proposal, the first keeper is the keeper of the
cited version (clause a).

Each of the 59 probes gave the code of its test. Each code of SM 7.12, and each code of FMT that has a test of state
in SM, was reached at least once, but `not-home-range` and `condition-address` of G2b (axiom H).

### 13.6 Results: the conformance

| Scenario | States | Result |
|---|---|---|
| g-transfer, g-absent, g-link, g-two, g-anchor, g-ends | 111, 179, 4,729, 21, 62, 445 | Agree |
| hard, hard3, hard-ends, hard-policy, soft, hard-two, hard-pair, det | 3,067, 1,722, 689, 652, 38,428, 155, 197, 255 | Agree |
| sig-group, sig-key, sig-end, sig-end3, sig-keeper, cls1 | 187, 269, 8,260, 171, 422, 54 | Agree, but disagreement A |
| repl, repl-ends, repl-p, repl-po, g-repl | 2,748, 1,442, 2,748, 526, 2,748 | Agree, but disagreements A and B |
| repl-rank | 457 | Agree, but disagreements A, B and C |
| repl-raw | 44 | Agree, but disagreement B |

"Agree" means: the same accept or reject for each candidate, the same records and automatic records for each
accepted item, and R26 true in both programs in each state. The disagreements:

- **A. An extra signature (profile rule P11).** SM rejects a version with a signature that no requirement uses
  (`signature-not-permitted`, S1). `dm_model8.py` accepts it. Shortest trace: 1 item, "make object f, signed by i and
  also by K" (sig-group). Judgment: SM restricts what the DM permits; SM 11 states it (P11). Not a fault.
- **B. An identity of the list of D32 with no version.** SM rejects the first version of a "replaces" link
  (`replaces-signer-not-found`, V5.6a). `dm_model8.py` accepts it. Shortest trace: 3 items: make object p; propose o,
  rank 1; propose r, rank 2. Judgment: a fault of `dm_model8.py`. DM D32: "Each identity in the list must exist." The
  model uses the root keeper with no version as the one signer (its limit 2 of section 11.9) and does not test it.
  SM follows the DM.
- **C. A rank that is not the smallest (profile rule P1).** `profile-rank-not-smallest` (V4.5). Shortest trace:
  1 item, "propose o, rank 2". Judgment: SM 11, P1. Not a fault.

With the policy of SEC in place of the table (option `rule=new`), "sig-keeper" also differs: after "make object p"
(keeper i) and "propose l1" (keeper K), `dm_model8.py` reserves p and SM refuses p at position 3. Judgment: by design.
Policy form 1 refuses a link of a different keeper (SEC 3); the table of the model permits it.

### 13.7 Can the checks fail?

`python sm_traces.py selfcheck` puts two faults into `sm_model.py`. Each gave mismatches (6 and 3).
`python sm_harness.py fault <fault> <scenario>` puts one fault into `sm_model.py`. Each fault gave a disagreement:
no-v9 (hard), no-count (hard), no-3a (hard-two), rank-swap (hard-two), no-waiver (sig-end). rank-swap and no-3a give
no disagreement in "hard": "hard" has one participant, so the two items never compete.

Faults of this program during the work, each found by a check and corrected: automatic entries had the next item
number (the check of the 42 entries of FMT 12.10); a record (a named tuple) was read as a group (the trace of item 3);
the harness read the index of a root record from the wrong field (scenario g-anchor).

### 13.8 Findings: sentences that are silent or give two answers

| No. | Text | Finding | Choice of the model |
|---|---|---|---|
| F1 | SM V4.3b, "the type address of q is in the list, or q is a root type and q is in the list" | A root type has no type address. Only the second clause applies to it. Words only. | The second clause. |
| F2 | SM V7.1a, "the cause has the one form of FMT 7.2 for the record that it names" | A form-1 cause of a position that holds a group, a form-2 cause of a position with one record, and a form-3 cause in a record that is not a member name no one record. `cause-form` and `cause-not-held` are both possible. | `cause-form`. |
| F3 | SM V2.3, V9.2, E8, "if cur.n = 2^64 - 1, the code is number-too-large" | The sentence gives the code of a failing test. With the 64-bit fields of FMT, the right value can not be written, so the test always fails. A program with wider numbers can pass it. | The test fails when the value is 2^64 - 1. Suggested words: "if cur.n = 2^64 - 1: number-too-large; else if h.n is not cur.n + 1: version-number". |
| F4 | SM 5, "The step never iterates a set in an order that this table does not give"; A6 iterates `S.pairs` | `S.pairs` is not in the table. No effect: A10 takes the smallest key. | Any order. |
| F5 | SM V4.6, `replaces-role-map` | With the table of D32 (FMT 9.3), V4.1, V4.2 and V4.3b find each wrong role map first, unless the fill of "old" permits an object. The code is reachable only then. Not a fault. | As written. |
| F6 | DM D32 "Each identity in the list must exist"; SM V5.6a | A root keeper with no version can sign by D30, but can not be in the list. `dm_model8.py` does not test it (disagreement B). A test manifest with "replaces" must give a list of identities that exist. | As SM. |
| F7 | SM 6, the table writes `keys_of(S, w)` and `key_valid(S, e, w)` | S5 uses T. SEC 11 lists it already. Words only. | T. |
| F8 | SM 7.9, the words of clauses (a) to (d); the column "may sign" of "propose a link"; P11 | They are the rule of SEC draft 3. Under SEC 14.1 they must change (SEC 11). | The switch "old" / "new". |
| F9 | SEC 14.1 (ii), "each envelope of each version of l up to lv" | "Up to" by position or by number of the version. One answer in one range. State it before more ranges. | Each version in the list of the entity, up to and with `lv`. |
| F10 | SM V2.7 and the row "each change of keeper" | A change of keeper on "activate" (proposed to active) is permitted, with N of the signers, the current keeper (waivable) and the new keeper. No document shows a case. | As written. |
| F11 | SM K10, `policy-refuses` | Not reachable under SEC (P6). Reachable with the table policy of `dm_model8.py`. | As written. |
| F12 | SM 7.8, E1 to E8 | An erase of each ended entity is permitted, as DM D40 permits. `dm_model8.py` erases only identities (a bound). Thus the harness has no evidence for the erase of an object or a link; the traces have one (FMT item 8). | As written. |

### 13.9 Limits

1. No bytes. The tests of form of T3 are only the tests that an abstract record shows: the kinds, rules 1 to 5 of FMT
   7.3, the header, the conditions, Q1, Q3, Q4, Q4a, Q6, the causes limit and the signers and signatures limits. The
   encoding, the lengths, `item-too-large`, Q2, `record-too-large` and the key order are not in the model.
2. No cryptography, no digest of the log entries (`S.head`), no database digest from bytes, no range identity from
   bytes. S9 can fail only by a probe: a party in the harness always signs correctly.
3. The conformance uses the policy table of `dm_model8.py`. Policy form 1 of SEC runs in the traces and the cases only.
4. The link types of the harness have consent "anchor only" and no `sign_n` (the limit of `dm_model8.py`). Consent
   "each participant", `sign_n`, more than one signer and groups of three members run in the traces and the cases only.
5. One range only (axiom H). No move, no record of a different range, no time item.
6. The bounds are the bounds of the scenarios of `dm_model8.py`, with the mutations and replays of section 13.3.
   "Not translated" candidates (a mutation with no version before it, or a member that cites a later member) have no
   item form in SM; the harness counts them and skips them.
7. The store, recovery and replay (0.1.3.7.3) and the reads (0.1.3.7.5 sections 3 to 8) are not in the model.
8. One AI model wrote the program. No different vendor examined it.

### 13.10 To do the check again

Run one command at a time. Each harness scenario runs in its own process.

```
python sm_traces.py                 (the traces under the rules "new" and "old", D16, then the cases of SM 19.3)
python sm_traces.py new             (the traces under one rule)
python sm_traces.py selfcheck       (two faults; each must give mismatches)
python sm_cases.py                  (the cases of SM 19.3 only)
python sm_probes.py                 (59 probes and the coverage of the codes of SM 7.12)
python sm_harness.py list
python sm_harness.py g-link         (about 10 seconds)
python sm_harness.py soft           (about 65 seconds)
python sm_harness.py sig-keeper rule=new        (with the policy of SEC in place of the table)
python sm_harness.py fault no-count hard        (a fault in sm_model.py; it must give a disagreement)
```

Do not run two scenarios at the same time on this computer.

## 14. The conformance model of SM draft 7, 2026-12-08 (items W2b, W2c and W2d of 0.1.3.7.6 draft 3)

### 14.1 What changed in the model

`sm_model.py` now follows 0.1.3.7.2 draft 7 (amended 2026-12-08) and 0.1.3.7.4 draft 5. `Config.draft = 6` gives the
behaviour of draft 6 for V5.6b, the column "may sign" and P18 only, for the comparisons below. The changes:

1. V5.6b: each identity of the replacement rule has the class "identity" (`replaces-signer-not-identity`). The test
   of an ended identity is now V5.6c.
2. `cand_cls(T, v)`: V3.5, V3.7 and V6 read it.
3. S0 (SM 3.2): `S.ent` has the root records; `S.head` is the database digest; `S.payload` is empty. Each log entry
   chains `S.head` (abstract digest). `replay()` applies the committed records from S0 with no test.
4. The column "may sign" of "propose a link" has no participant whose named version is "ended".
5. P18: if the automatic phase would add more than `Config.p18_bound` records (65,536), T9 rejects the item as a whole.
6. The order of the tests of form of FMT draft 7 for the fields of this model: in key order of the version record;
   a cause by its first item, its length, its fields; the count of kind-6 leaves (`too-many-role-occurrences`) and of
   the signers before the leaves; the rank of leaf 3 and of each kind-6 leaf (0: `field-form`; above 8:
   `rank-too-large`); the lists of values (`field-form`); then the rules 1 to 5 of FMT 7.3.
7. P17 is a code of T9 (`number-too-large`), not a halt.
8. `permits` rule "new" is SEC draft 5: clause (c) only for "accepted"; clause (d) reads E(S, l, lv).

### 14.2 What ran (W2b)

Each run is one process, one at a time. No run was reduced or stopped.

| Run | Result |
|---|---|
| Traces under rules "new" and "old": items 1 to 46, SM 13.1 to 13.3 | Each value agrees. R26 and the four halt invariants are true after each item. A replay from S0 gives the same derived fields. The two rules give the same 62 positions |
| SEC D16, D17, D19 | D16: rule "new" accepts; rule "old" rejects (S1). D17: (`1.11`, P) "accepted" by Q15 and (`1.8`, P) by Q18, as SEC states. D19: draft 7 gives `signature-not-permitted`, as SEC states; draft 6 accepts |
| 27 groups of cases (15 of draft 6, 12 new), under each rule | Each passes |
| 70 probes | Each gives its code. Each code of SM 7.12 is reached, but `not-home-range` (axiom H) |
| Harness, 27 scenarios and one SEC-policy run | 70,788 states (corrected 2026-12-08: "87,390" was a sum that also took the fault runs; see 16.4). As section 13.6, without disagreement B (below) |

The new groups of cases: V5.6b (also: draft 6 accepts the list with an object, the defect of OpenAI 1); the ended
co-signer (SEC D19; with consent "each participant", V5.5 `participant-ended` comes first); `cand_cls` for each made
class, with a non-kind-33 payload under the root `identity`, and V3.7 by `cand_cls`; a change of keeper on
"activate"; a change of keeper to an ended identity; an item-4 record with four causes (group [activate L, change
L]); a rank-9 candidate after 8 links of the ranks 1 to 8 (`rank-too-large` in T3); P18 at and above the bound
(5 records with the bounds 5 and 4; 200 records with the bounds 200 and 199; the rejected item adds no record);
P17 (an automatic record above position 2^64 - 1); the consent rules "named roles" and "each participant"; SEC S12;
S0 and the replay; the four halts with a planted fault for each.

P18 did NOT run at the real number 65,536. Reason: the automatic phase of this literal model examines each link and
each pair in each pass (no list of STORE 5.5), and each step copies the state; 65,536 records need more than
65,536 links in the state. A run of that size is not possible on this computer in this form.

### 14.3 Fault B is fixed in the harness

`sm_harness.py` adds to `dm_model8.py`, at run time, the test of DM D32 "Each identity in the list must exist" (the
first keeper of a "replaces" link must have a version). With it, the "repl" family has no disagreement B. The form
"repl-raw" runs without the test and keeps disagreement B (37 cases; the same shortest trace as in 13.6).
`dm_model8.py` did not change. The remaining disagreements are A (P11) and C (P1, repl-rank), as in 13.6.

### 14.4 The four halts as invariants (W2c)

`halt_invariants()` checks, at each reached state of each trace, case and harness scenario: `pair-without-disposition`
(each participant of each link has a disposition record); `end_cause` case 2 always has a record (also in each pass of
each automatic phase, `check_case2()`); `automatic-record-limit` (each automatic record has 4 causes or less, SM 7.10;
stricter than the limit 512 of SM 7.11); and `automatic-bound` (the count of the item is not above La + 3 x Sp).
No invariant failed and no halt was raised in any run (70,788 harness states, corrected from 87,390, see 16.4; each item of the traces and cases).

A planted fault reaches each halt: `bound-zero` gives `automatic-bound` (harness "hard", 8 cases; case group);
`auto-cites-all` gives `automatic-record-limit` (harness "hard", 8 cases); `no-q19` gives `pair-without-disposition`
(harness "hard", 92 cases); `out-refused` gives `end-cause-case-2-without-record` (case group). In the harness,
`out-refused` gives only other disagreements: `dm_model8.py` sends the value "ended", and SM rejects it at K11 first.

### 14.5 Findings of draft 7

| No. | Text | Finding |
|---|---|---|
| G1 | SM 3.2, S0: "`S.payload` ... are empty" | `tr` and `apply` read the payload of a root record (a root link type; version 2 of a root type with no payload entry). It is in `S.G` (SM 3.1), not in `S.payload`. One answer, but S0 should say where `tr` reads it. |
| G2 | SM 3.2, "A replay starts from S0" | A replay can not make `S.keys` of an erased identity again (SM 3.2 says so). The replay must take those keys from the store. The model does. |
| G3 | SM 7.11 and 7.10 for `automatic-record-limit` | 7.11 halts above 512 causes or `record-too-large`; 7.10 says 4 causes or less. The invariant can be either. The model checks 4. |
| G4 | SM 7.3, the column "may sign" without an ended participant | With consent "each participant" or "named roles", V5.5 gives `participant-ended` first. The new S1 restriction decides only for a participant that gives no signer (consent "anchor only"). |
| G5 | SEC D19 | SEC writes "As D16, but `1.11` is ended before item 15". The causes of P then name the ended version of `1.11`. The model builds it so; the code is S1. |
| G6 | SM 9.2, P18 | "If count = 65,536: return the code" before the record is added: exactly 65,536 records are accepted, and 65,537 are rejected. This agrees with "more than 65,536". |
| G7 | The pin of W2d | A log holds the times of the run. Two runs of the same program then have two digests. The manifest pins the output as made; it does not show that a second run gives the same bytes. |

### 14.6 The manifest (W2d)

`sm_pin.py` writes `sm_logs/<run>.txt` (the complete output of each run) and `sm_manifest.txt` (and
`sm_manifest.json`): the SHA-256 of each model file and of each input specification, the Python version, and for each
run its command, its log and the SHA-256 of the log. Each run prints the manifest at its end. A run whose model files
changed later has the mark "STALE".

### 14.7 To do the checks again

```
python sm_traces.py                 (traces, D16, D17, D19, then the 27 groups of cases)
python sm_cases.py
python sm_probes.py                 (70 probes)
python sm_harness.py repl           (fault B fixed)
python sm_harness.py repl-raw       (without the fix: disagreement B)
python sm_harness.py fault halt-no-q19 hard
type sm_manifest.txt
```

## 15. The conformance model of SM draft 8 (amended 2), 2026-12-08 (item W2e of 0.1.3.7.6 draft 4)

### 15.1 What changed in the model

`sm_model.py` follows 0.1.3.7.2 draft 8 (amended 2) and 0.1.3.7.4 draft 6. `Config.draft = 8` is the default.

1. A4 and A11 test P18 first, then P17 (one code at the limit). The working bound of P18 is 4,096.
2. V2.6 reads "Entity" from the address mark. The model did this already.
3. V4.2 tests the maximum only when it is present ("no limit").
4. S10 with an eligible signer: `h.keeper` for the first or new keeper, `cur.keeper` for the keeper requirement, a
   member of `signers(l)` for D27 and D28, each identity one time. The model did this already (13.1); no result
   changed. `sig_ok` gives the validity of one envelope only (the statuses "valid" and "waivable only").
5. A change of keeper: the keeper requirement of the row is replaced by one waivable requirement. The model did this
   already.
6. `permits`, clause (d): E takes no envelope whose cited version is "ended" (SEC draft 6). `E_DIFF` counts each call
   in which this change decides the result.
7. `holds_erased(a)`.
8. P19: V6.6 (last in V6), `profile-payload-versions`; `S.pcount` counts the versions that came with a payload entry;
   an earlier member of the group counts; `Config.p19_bound` = 4,096.
9. "exhausted" is P20 (no change of behaviour).
10. The selection of the automatic phase has three modes (`Config.auto_mode`): "full" (A1 to A12 literally; the
    default), "dirty" (the same choice: a link or pair is examined again only when an input of `end_cause` or
    `seq_item` changed; `Config.auto_check` compares each choice with "full"), and "list" (the list of SM 9.2 /
    STORE 5.5, as written).

### 15.2 What ran

Each run is one process, one at a time. The manifest (`sm_manifest.txt`) pins each log.

| Run | Result |
|---|---|
| Traces, rules "new" and "old": items 1 to 46, SM 13.1 to 13.3 | Each value agrees; R26 and the halt invariants are true after each item; the replay from S0 agrees; the two rules give the same 62 positions |
| RQ 9.6 (draft 5): items 47 and 48, positions 63 to 68, rule "new" | Each stated value agrees: 63 one group (P "ended", P2 "proposed"); 64 (`1.11`, P2) "reserved" (clause d); 65 (`1.8`, P2) "refused"; 66 P2 "active"; 67 "accepted" (item 4); 68 "accepted" (item 5); 48 items, last position 68, 9 rejections. RQ gives no causes and heights; the runner checks derived values (63.1 {#20} h 4; 63.2 {root(0.6.2), #15.1, #19} h 3; 64 {#63.2, #19} h 4; 65 {#63.2, #15.1} h 4; 66 {#63.2, #64} h 5; 67 {#64, #66, #19} h 6; 68 {#65, #66, #15.1} h 6) |
| RQ 9.6 item 47 under rule "old" | `signature-not-permitted` (S1): the co-signature of version 1 is the working rule only |
| The same traces with `auto_mode = "dirty"` and the check against "full" at each pass | Each value agrees; the log has the same SHA-256 as the log of "full" |
| SEC D16, D17, D19 | As in 14.2 |
| 31 groups of cases under each rule (27 of 14.2; S13, S14, D20, P19 at a small bound) | Each passes |
| P19 at the real bound 4,096 | 4,096 versions with a payload entry: accepted; 4,097: `profile-payload-versions`; 4,097 with no payload entry: accepted; a group of two versions with payloads after 4,095: member 2 rejected (an earlier member counts); the same group with no payload in member 2: accepted |
| P18 at the real bound 4,096 | 4,096 records (the end of `1.5`, a holder in 4,096 proposed `holds-name` links: item 3a for each name): accepted, halt invariants true; 4,097 records: `profile-result-too-large`, no record added |
| 73 probes | Each gives its code; each code of SM 7.12 is reached, but `not-home-range` (axiom H) |
| Harness, 27 scenarios | 70,788 states (corrected from 87,390, see 16.4); the same results as 14.3: agreement, but A (P11) and C (P1); B only in "repl-raw"; no halt; no invariant failed |
| Harness with the policy of SEC, rule "new": sig-keeper, sig-end, sig-end3, repl | 8,511 states; `E_DIFF` = 0; the differences are those of the policy (form 1 refuses a participant of a different keeper, as in 13.6) and P11 |
| Faults | Each fault gives a disagreement, as in 13.7 and 14.4 |

**What was reduced for P18 and P19.** Nothing of the rules. P19 ran with the ordinary step, one object with 4,096
versions. P18 ran with the ordinary step for each of the 8,195 items of the set-up (112 seconds), but the automatic
phase used the mode "dirty" (`case2_each_pass` off for that run; the halt invariants ran on the end state). Reason:
the literal mode "full" examines each of the 8,192 pairs in each of the 4,096 passes. The mode "dirty" gives the same
choice as "full" in each pass of each run that checked it: the traces and cases, and the P18 scenario with 200 links.
It did not run with that check at 4,096 links.

### 15.3 Findings of draft 8

| No. | Text | Finding |
|---|---|---|
| H1 | SM 9.2, "A list in memory inside one item (STORE 5.5)": step 2 examines a pair (p, l) only if p or l is in X, or a sequence (p, ·) or (·, l) is in Y | **The list is not sufficient.** Item 3a by fact 2 (DM D36a: a different participant of l ended) changes a pair (p, l) when neither p nor l got a version and no sequence of p or l got a record. Shortest case: trace 3 of SM 13.3, item 4 (the end of `1.5`): under the list, position 7 ((`1.6`, L) "released", item 3a) is not made, and R26 fails (`seq_item` is not "none" after the automatic phase). Repair: step 2 also examines each pair (p, l) such that a participant of l is in X (as step 1 already does for links). The mode "dirty" of the model uses that rule and agrees with "full". |
| H2 | SEC draft 6, E without an "ended" cited version; SEC D20 | **In a reachable state the change decides no call** (`E_DIFF` = 0 in each run). Reason: an envelope with an "ended" cited version is valid only for the waivable keeper requirement, and its signer is `cur.keeper`. A keeper of a link is its first keeper (clause b) or became keeper by a version that it signed as new keeper with a cited version that was not "ended" then (V5.8b); that envelope is in E. Thus clause (b) or (d) already gives "yes". D20 is "function only": the model reproduced "no" only after it removed that earlier envelope from the state, which DM D31 does not permit. The change is safe; it is not a test that a log can show. |
| H3 | SEC D20 as written: "participant P 'refused' ... P kept by K" | In a log, after K became the keeper of L, Q18 gives P "accepted" by clause (a). The state of D20 needs P "refused" at that time; it is not reachable either. |
| H4 | SEC S14 | "An 'activate' of a link with signers {B} ... changes its keeper from A to C": signers {B} with a first keeper A needs consent "each participant" or "named roles" (with "anchor only" the signers are {A}). The case uses "each participant". |
| H5 | SM V6.6 | "the number of the versions of a in T that came with a payload entry is 4,095 or less": the version 1 counts (it always has a payload entry). Thus an object can have 4,096 versions with a payload, version 1 included. |
| H6 | 15.1 of SM and the pin (14.5, G7) | The logs of the traces and cases hold no time; two runs (full and dirty) gave the same SHA-256. The logs of the harness hold the time of the run. |

### 15.4 To do the checks again

```
python sm_traces.py                       (traces, RQ 9.6, D16, D17, D19, then the 31 groups of cases)
python sm_traces.py both mode=dirty       (the same with the mode "dirty" and its check)
python sm_traces.py new mode=list         (the list of SM 9.2 as written: trace 3 fails, finding H1)
python sm_cases.py big                    (P19 and P18 at 4,096; about 4 minutes)
python sm_probes.py                       (73 probes)
python sm_harness.py sig-end rule=new     (E_DIFF)
type sm_manifest.txt
```

## 16. The conformance model of SM draft 9, 2026-12-08 (B-qwen F8: the list of 9.2 against the full scan)

### 16.1 What changed in the model

`sm_model.py` follows 0.1.3.7.2 draft 9. `Config.draft = 9` is the default.

1. `auto_mode = "list"` is now the list of SM 9.2, draft 9, exactly as written. Before each pass of A1 the
   candidates are computed again from X and Y. Step 1 takes each active link l with l in X, or a participant of l in
   X, or a sequence (., l) in Y, or l "old" of a "replaces" link in X. Step 2 takes each pair (p, l) with p in X, or
   l in X, or a participant of l in X, or (p, .) in Y, or (., l) in Y, or l "old" of a "replaces" link in X.
   `auto_mode = "list8"` keeps the list of draft 8 (amended 2), for finding H1.
2. With `auto_check`, each choice of step 1 and of step 2 (thus each automatic record, and the end of each item) is
   compared with the full scan in the same state. A difference stops the run (`Halt auto-mode-mismatch`).
3. V5.4 and V5.5 do not apply to a "replaces" link.
4. `S.payload` has a row only for a version that brought a payload entry. `payload_row()` is `payload_of` of SM 3.1
   (the row of the largest m <= n; for a root type, its payload in S.G). `apply` adds no row for a version with no
   payload entry; a replay makes the same rows.
5. `root_named()` in V3.7, V5.8a, S7 and K7d.
6. S9 is `verify()` of SEC 7.2 (it tests `alg` = 1). No change of result.

### 16.2 What ran

Each run is one process, one at a time. The manifest pins draft 9 and each log.

| Run | Result |
|---|---|
| Traces and the 36 groups of cases, rules "new" and "old", mode "full" | Each value agrees; each group passes |
| The same in mode "list" (draft 9), each choice compared with "full" | Each value agrees; each group passes; no difference in any pass |
| The same in mode "dirty", compared with "full" | Each value agrees |
| Traces in mode "list8" | Trace 3 fails at item 4 (finding H1, as in 15.3) |
| New groups of cases: H1 (trace 3 in the three modes); B-qwen F1 (l names p and q, each with a hard limit, both "reserved"; q withdraws; X is empty, Y = {(q, l)}); V5.4 and V5.5 for a "replaces" link; the rows of `S.payload`; `root_named` | Each passes. B-qwen F1: "full", "list" (checked at each pass) and "list8" give the same two records: the release of q (item 1) and the release of p (item 3a, fact 3) |
| 73 probes | Each gives its code; each code of SM 7.12 is reached, but `not-home-range` |
| P19 and P18 at 4,096 | As in 15.2 |
| P18 at 4,096 in mode "list", compared with "full" at each pass | 4,096 records, accepted; the list and the full scan chose the same record in each of the 4,097 passes (455 seconds; the set-up used the mode "dirty", 112 seconds) |
| Harness, 27 scenarios, mode "full" | 70,788 states; as 15.2 (A, C; B only in "repl-raw"); no halt |
| Harness, 27 scenarios, mode "list", compared with "full" at each pass of each reached state | 70,788 states; the same results; no `auto-mode-mismatch`; no halt; no invariant failed |
| Harness, SEC policy, rule "new" | 8,511 states; `E_DIFF` = 0 |
| Faults | As in 15.2 |

### 16.3 Findings of draft 9

| No. | Text | Finding |
|---|---|---|
| J1 | SM 9.2, "The list" (draft 9) | Sufficient in each run: the traces, the 36 groups of cases, 70,788 harness states, and P18 at 4,096. No pass chose a different record from the full scan. This is a result for these bounds, not a proof. |
| J2 | SM 9.2, the second worked case (B-qwen F1) | It agrees with SM: the condition "(., l) in Y" takes the case; the list of draft 8 (amended 2) also gives it. The case that the list of draft 8 (amended 2) misses is H1 (fact 2), not B-qwen F1 (fact 3). |
| J3 | SM 9.2, "The inputs", end_cause case 3 and fact 1 | The table names "the first version 'active' of each 'replaces' link R". `in_force(R, position of f)` also reads the dispositions and the participants of R, but only at or before the cut of f, which does not change later. Thus "R in X" is sufficient; the table is right. |
| J4 | SM 6, `root_named` | With FMT 10.3, G8 (each root keeper has 1 to 8 keys), `root_named(a)` is true if and only if `root_keys(G, a)` is not empty. The change does not change a result; the model checks the equivalence for each address of the TEST manifest. |
| J5 | SM V5 (draft 9) | A "replaces" type with consent "each participant" and an ended participant in "new": draft 9 accepts the proposal; draft 8 gave `participant-ended` (case). |

### 16.4 A correction to sections 14 and 15

Sections 14.2, 14.4 and 15.2 gave "87,390 harness states". That number was wrong: the sum also took the state
counts of the fault runs and of the runs with the SEC policy. The 27 scenarios have 70,788 states (as in section
13). The results in those sections did not change. SM draft 9, 15.1, cites the wrong number and must take 70,788.

### 16.5 To do the checks again

```
python sm_traces.py both mode=list        (traces and 36 groups in the list of draft 9, checked at each pass)
python sm_traces.py new mode=list8        (the list of draft 8: H1)
python sm_harness.py soft mode=list       (one scenario in the list mode, checked at each pass)
python sm_cases.py biglist                (P18 at 4,096 in the list mode, checked at each pass; about 10 minutes)
type sm_manifest.txt
```

## 17. The conformance model of SM draft 10 (amended), 2026-12-08

### 17.1 What changed in the model

`sm_model.py` follows 0.1.3.7.2 draft 10 (amended), SHA-256 `6a3ec30e628cecd665e846f80ca0425a29319b644cbbbe1d465e4c4ef68a0ba2`,
and FMT draft 10 (amended). `Config.draft = 10` is the default.

1. A1a, the early test of P18: before each pass of A1, `fan(X*)` (the pairs of `S.pairs` whose participant is in
   X*) above `Config.p18_bound` (4,096) gives `profile-result-too-large`. X* holds each entity that in this item gets
   a first version, a version "ended", or a change of keeper. The test runs in each mode ("full", "dirty", "list"),
   because it is a part of the rule of P18.
2. `auto_mode = "list"` is the list of SM 9.2, draft 10: X* for "p" and for "a participant of l", X for l, and no
   "(p, .) in Y". "list9" keeps the list of draft 9; "list8" that of draft 8 (amended 2).
3. The guard `automatic-bound` counts records. The model did this since draft 8. The fault "count-passes" gives the
   guard of draft 9.
4. FMT draft 10: Q3a (each member of a group has one envelope or more, else `group-form`); `check_log_entry()` (the
   shape of a log entry and the rules of key 8); an input item of a kind other than 64 or 65 is rejected by its
   number. Each log entry now holds the places of the payloads of its item.
5. `PERMITS_LOG` records the step of SEC 4.2 that decides each call of `permits`.
6. New faults: "no-a1a", "xstar-all", "list-no-part-xstar", "count-passes", "no-q3a", "no-shape".

### 17.2 What ran

Each run is one process, one at a time. The manifest pins each log and the six specifications.

| Run | Result |
|---|---|
| Traces (items 1 to 48, traces 1 to 3) and the 42 groups of cases, rules "new" and "old", in each of the modes "full", "list" (draft 10), "list9" and "dirty"; each mode other than "full" compared with "full" at each pass | Each value agrees; each group passes; no pass differs. The four logs have one SHA-256 (`dc9230f8…0321`) |
| Traces in mode "list8" | Trace 3 fails at item 4 (H1), as before |
| A1a at a small bound (5 links): the end of an entity that 5 links name, bound 5 and bound 4 | Bound 5: accepted, 5 records. Bound 4: `profile-result-too-large` by A1a, before the first record (the state is unchanged). With relates links (no record would come): still rejected by A1a; under draft 9: accepted with no record |
| X* at a small bound | A new payload of the entity (same keeper): accepted. Its end, and a change of its keeper: rejected by A1a. A first version at an address that 5 links already name: rejected by A1a |
| A1a and P18 at the real bound | 4,096 links: `fan(X*)` = 4,096, A1a passes, 4,096 records, accepted. The list of draft 10 chose the same record as "full" in each of the 4,097 passes (457 s). 4,097 links: rejected by A1a before any record. A new payload of the entity named by 4,097 links: accepted in "full" and in "list", no automatic record |
| P18 at 4,096 with the earlier case (`sm_cases.py big`) and P19 at 4,096 | Pass. The 4,097-link rejection is now made by A1a, not by A11 (the label of that case still names A4 and A11) |
| The guard | Items with no automatic record: no halt. Fault "count-passes": item 1 halts (`automatic-bound`), as the sixth review said of draft 9 |
| The hand claim of SM 19.5 for draft 10 (positions 19 to 41) | Confirmed. Each record, value, `pver`, cause set and height agrees; `fan(X*)` is 0 at each of the items 14 to 23; the deciding step of `permits`: 22 P12 (D1 "no"), 28 P8, 29 P10 (clause c; clause d is also true: `0.99.2` signed #27), 35 P8, (`1.11`, M2) P12 (D12 "no"), 40 P8, 41 P11 (clause d, D13) |
| FMT draft 10 | Each of the 71 log entries of items 1 to 46 has the shape of FMT 13.4. Eight wrong entries give `log-entry-form`. Input kinds 1, 32 and 80 give `unsupported-record-kind`, 5 `unsupported-handoff`, 66 and 67 their codes. A member with no envelope gives `group-form` (Q3a) |
| Faults of the new rules | Each found: no-a1a (the relates case is accepted; the holds-name case is rejected only at A11), xstar-all (the payload change is rejected), list-no-part-xstar (trace 3 in mode "list" stops with `auto-mode-mismatch`), count-passes, no-q3a (the member gets `signature-missing`), no-shape (the mixed entry passes) |
| 77 probes | Each gives its code; each code of SM 7.12 is reached, but `not-home-range` |
| Harness, 27 scenarios, mode "full" | 70,788 states; as 16.2 (A, C; B only in "repl-raw"); no halt |
| Harness, 27 scenarios, mode "list" (draft 10), compared with "full" at each pass of each reached state | 70,788 states; the same results; no `auto-mode-mismatch`; no halt; no invariant failed |
| Harness, SEC policy, rule "new" | `E_DIFF` = 0 |

The harness fault run "halt-count-passes" did not run: the name was not in the table of `sm_harness.py`, and the
file was not changed during the sequence (its SHA-256 pins the other logs). The case of 17.2 ("The guard") shows the
fault.

### 17.3 The key check, and findings of draft 10

| No. | Text | Finding |
|---|---|---|
| K1 | SM 9.2 (draft 10): the list with X* and without "(p, .) in Y" | **It stays equal to the full scan** in each run: the traces and 42 groups (each pass), 70,788 harness states (each pass), and 4,096 records at the real bound (each of 4,097 passes). No pass differed. A result for these bounds, not a proof. The proof of 9.2 (only the existence, the end and the keeper of p are read; the policy can not change) agrees with the model: the fault "xstar-all" changes no record, only the result of A1a. |
| K2 | SM 9.2, A1a, "an entity that more than 4,096 links name can not be made (at an address that the links already name), ended, or given a new keeper" | Confirmed, also when no automatic record would come (relates links). Under draft 9 the same item was accepted with no record: draft 10 rejects items that add nothing. This is the stated cost; it is a change of result, not only of work. |
| K3 | FMT draft 10, source table: "State machine, 0.1.3.7.2, draft 10 (amended), `3d4dfca7…fbd2`" | **The pin is stale.** The file on disk (the draft 10 amended that this run read) has SHA-256 `6a3ec30e…0ba2`. 0.1.3.7.6 pins `6a3ec30e…`. FMT 0.1.3.7.1 must take the new digest. |
| K4 | `sm_cases.py`, case "P18 at the working bound": its label says that the 4,097-link item fails at A4 or A11 | Under draft 10 it fails at A1a first. The result (rejected, no record) is the same. |

### 17.4 To do the checks again

```
python sm_traces.py both mode=list        (traces and 42 groups in the list of draft 10, checked at each pass)
python sm_cases.py biga1a                 (A1a and P18 at 4,096 and 4,097; the payload change; about 10 minutes)
python sm_harness.py g-link mode=list
python sm_probes.py                       (77 probes)
type sm_manifest.txt
```

### 17.5 V6.3a, the fault count-passes in the harness, and the halt derived-check (2026-12-09)

The seventh review found that the record of section 17 does not name V6.3a. This run adds it.

1. **V6.3a.** `linktype_ok()` now has two steps: `fmt_linktype()` (V6.3, the whole FMT pass of FMT 9.1, first fault
   gives the code) and `v63a()` (the role table of DM D32, only for `G.replaces_type`, and only after the FMT pass
   passed). The model had this order before, in one function; the run now names it and tests it.
2. **Cases** (group "V6.3a", rules "new" and "old"): a type record of "replaces" with a fault of FMT 9.1 (`sign_n`
   0) and a fault of the table (three roles): `type-record-form`; the same with an end rule (key 3):
   `unsupported-end-rule`; only the table fault: `replaces-type-form`. Each passes. Planted fault "v63a-first"
   (V6.3a before the FMT pass): the record with both faults gets `replaces-type-form`; the case finds it.
3. **The harness fault "count-passes"** is now in the table of `sm_harness.py` ("halt-count-passes"). Run on
   "hard": `SM HALT automatic-bound` at the first item, as the case of 17.2 showed.
4. **The halt `derived-check`** (STORE 0.1.3.7.3, rule UC: a derived row that an item write puts or changes is
   checked before the commit) is a halt of the storage. It is outside this abstract model: the model has no store,
   no tables T7, T8, T11, T12 and no commit. The model checks the four halts of the step (17.2, 14.4); it does not
   check `derived-check`.
5. All the runs of section 17 ran again with this `sm_model.py`; the manifest pins them. The results are those of
   17.2.

## 18. The conformance model of SM draft 11, 2026-12-09

### 18.1 The record of the V6.3a run (section 17.5)

The run of 17.5 implemented SM draft 10 (amended); at its start, the file had SHA-256
`10b148271f5f0c6ed0e716acc4e8b1e4800dc833ab29c7fc1001137afe16f527`. Draft 11 was written to disk while that run went
on. Thus its manifest (kept as `sm_manifest_draft10_v63a.txt` and `.json`) gives the digest of draft 11 for
0.1.3.7.2; the model of that run (`sm_model.py` `58b1fa18…d284`) does not read the specification, so the results
are those of draft 10 (amended). Results: traces and 43 groups agree in each mode; 141,576 harness states (27
scenarios in modes "full" and "list"); no halt; each fault found, also "halt-count-passes".

### 18.2 What changed in the model

`sm_model.py` follows 0.1.3.7.2 draft 11, SHA-256 `2922c07c600041557c751b6a46cd71bd80a259bdc698aa80f490a86d81950d6f`.
`Config.draft = 11` is the default.

1. **V6.3b** (after V6.3a): each address of a fill `[1, types]` of a link type record is a root type of S.G, else
   `fill-not-a-type`. Fault "no-v63b".
2. **The type `Result`**: `step_result()` gives `Accepted {state, entries}`, `Rejected {state, entry, code}`,
   `Exhausted {state}` or `Halt {reason}`. `result_ok()` tests the properties of SM 7.1.
3. **K7f** is `verify()` of SEC 7.2. The model did this since draft 6; no result changes.
4. **`unsupported-type-making` in T3**, at step (4) of the order inside `idrec`: a leaf of kind 2 and a leaf of kind 7.
   Thus V3.6 can not fail; it stays as a second guard. A leaf 7 outside 1 to 4 gives `identity-record-form`.
   `DRAFT_FORM` gives the tests of form of draft 10 for the comparison.
5. **P18 as two conditions** (A1a; A4 and A11). The model had both since section 17; no change.

### 18.3 What ran

| Run | Result |
|---|---|
| Traces (items 1 to 48, traces 1 to 3) and 47 groups of cases, rules "new" and "old", in modes "full", "list" (draft 10 and 11 list), "list9" and "dirty"; each mode other than "full" compared with "full" at each pass | Each value agrees; each group passes; no pass differs. One log SHA-256 for the four modes (`3ecf3038…3264`) |
| New groups: V6.3b; `unsupported-type-making`; the type `Result`; K7f | Each passes. V6.3b: a fill that names the object 1.6, or 0.4.2 and 1.6: `fill-not-a-type`; a fill of 0.4.2: accepted; the same bad record under draft 10: accepted; a "replaces" record with a table fault and a fill fault: `replaces-type-form` (V6.3a first); fault "no-v63b" found. Type-making: T3 gives `unsupported-type-making`; under the form tests of draft 10, V3.6 gave `identity-record-form`. Result: each of the four kinds came (the probes give `Rejected`, a valid item `Accepted`, items = 2^64 - 1 `Exhausted`, a planted fault `Halt`), and each has the properties of SM 7.1. K7f: a forged signature on a withdrawal gives `signature-invalid`; `alg` 2 is refused at K7e first |
| 79 probes | Each gives its code; each code of SM 7.12 is reached, but `not-home-range` (axiom H). New: `fill-not-a-type`, `unsupported-type-making`, leaf 7 outside 1 to 4 |
| P19 and P18 at 4,096; A1a at 4,096 and 4,097; the payload change at 4,097; the list of 9.2 against "full" at each of the 4,097 passes | Pass, as in section 17 |
| Harness, 27 scenarios, modes "full" and "list" (each pass compared) | 141,576 states (70,788 in each mode); the same results as before (A, C; B only in "repl-raw"); no `auto-mode-mismatch`; no halt but in the fault runs |
| Harness with the SEC policy | `E_DIFF` = 0 |
| Faults | Each found (ten harness faults, also "halt-count-passes") |

### 18.4 Findings of draft 11

| No. | Text | Finding |
|---|---|---|
| L1 | SM V6.3b and FMT, point 1 (a) of section 18: "G7 (the load of a manifest) must test what V6.3b tests" | **Closed (18.5).** FMT draft 11 (amended), 10.3, adds G7a; the model's genesis loader now does it. |
| L2 | SM K7f: "K7f by verify (no result changes)" | Agreed. An envelope with `alg` other than 1 never reaches K7f: K7c or K7e refuse the pair `[alg, key]` first (the keys are pairs with `alg` 1). |
| L3 | SM 7.1, `Rejected.state` "is never S: its items, log and head changed" | Agreed in each probe: only `items`, `log` and `head` change. |
| L4 | SM 7.2: V3.6 "can not fail in the first program" | Agreed: no run reached V3.6 after the change. Its code `identity-record-form` is still reached by T3 (FMT 7.3 rule 2, leaf sets, leaf 7 outside 1 to 4). |

### 18.5 L1 closed: G7a at the load of a manifest (2026-12-09)

FMT 0.1.3.7.1 draft 11 (amended), 10.3, adds G7a: for each root type with the made class "link", each address in a
fill `[1, types]` is the `addr` of a root entry of the manifest; else `fill-not-a-type`. G7a comes after G7 and before
G8. The genesis loader of `sm_model.py` (`Genesis`) now does G7a in that place, in address order of the root types,
role order and address order of the types. Planted fault "no-g7a" skips it.

Case group "G7a" (rules "new" and "old"): a TEST manifest with a root link type 0.6.5 whose fill names 0.4.9 (no
root entry) is rejected with `fill-not-a-type`; the same type with the fill 0.4.2 loads; the TEST manifest of FMT
12.4 loads; under the fault "no-g7a" the bad manifest loads, and the case finds it. Each passes.

Nothing else changed. The traces and 48 groups of cases (rules "new" and "old", modes "full" and "list"), the 79
probes, the 27 harness scenarios in both modes, the runs at 4,096 and the faults ran again with this `sm_model.py`:
each result is that of 18.3. The manifest pins the new runs.

### 18.6 To do the checks again

```
python sm_traces.py both mode=list
python sm_cases.py                         (47 groups)
python sm_probes.py                        (79 probes)
python sm_cases.py biga1a
python sm_harness.py soft mode=list
type sm_manifest.txt
```

## 19. The conformance model of SM draft 12, 2026-12-09

### 19.1 The record of the G7a run (section 18.5)

The G7a run (18.5) ran with `sm_model.py` `4361a1c8…2bbb`. Draft 12 of SM and of FMT was written to disk while it
went on; its manifest is kept as `sm_manifest_draft11_g7a.txt` and `.json`. All its runs passed; 70,788 states in
each harness mode; no stale run.

### 19.2 What changed in the model

`sm_model.py` follows 0.1.3.7.2 draft 12, SHA-256 `050538febd14c05c40c60f5147659f19391263a20977372344f1465d0c65938a`.
`Config.draft = 12` is the default.

1. **P2 wider (V6.5):** a later version of a link type whose record gives a hard limit to a role gets
   `profile-type-version`. Fault "no-p2-wide".
2. **The orders of FMT draft 12**, for the fields of this model: an array is counted before its elements (more than
   64 conditions give `group-too-many-conditions` before the kind of a condition; more than 512 causes give
   `too-many-causes` before the form of a cause); `payloads` has 0 to 16 entries, else `field-form`, when the array
   is read; the gate of the kind of a record comes before its body (as before). The model has no bytes, so
   `record-too-large` is not in it.
3. **A1a as the store counts it:** `fan_xstar_capped()` calls a `count_prefix` with the cap 4,096 minus the sum so far
   and stops above 4,096. At each pass the model compares its verdict with the full sum, and tests that it reads at
   most 4,097 keys (a difference is a Halt).
4. **The cases that need a hard limit in a type other than `holds-name`** now name a root link type 0.6.6 ("xrel")
   of a TEST manifest. Draft 12 refuses a hard limit in a later version of `relates`, which those cases used before.
   Position 3 of those cases is still a version 2 of `relates` (with no hard limit), so their positions did not
   change.

### 19.3 What ran

| Run | Result |
|---|---|
| Traces (items 1 to 48, traces 1 to 3) and 51 groups of cases, rules "new" and "old", in modes "full", "list", "list9" and "dirty" (each compared with "full" at each pass) | Each value agrees; each group passes; no pass differs; one log SHA-256 (`6682aeca…9db2`) |
| New groups: P2 wider; the orders of FMT draft 12; the capped count of A1a | Each passes. P2: `relates` version 4 with a hard limit: `profile-type-version`; with none: accepted; the hard one under draft 11: accepted; fault "no-p2-wide" found. FMT 12: 65 conditions with a bad first kind: `group-too-many-conditions`; 17 payload entries: `field-form`; 513 causes with a bad first cause: `too-many-causes`. Capped count: the same verdict as the full sum, at most bound + 1 key reads, for four sets |
| 79 probes | Each gives its code; each code is reached, but `not-home-range` |
| P19 and P18 at 4,096; A1a at 4,096 and 4,097 (the capped count compared at each pass); the payload change at 4,097; the list against "full" at each of 4,097 passes | Pass |
| Harness, 27 scenarios, modes "full" and "list" | 141,576 states; the same results (A, C; B only in "repl-raw"); no halt but in the fault runs. No harness scenario makes a later version of a link type, so P2 changes nothing there |
| Harness with the SEC policy | `E_DIFF` = 0 |
| Faults | Each found (ten harness faults; "no-p2-wide" in its case) |

### 19.4 Findings of draft 12

| No. | Text | Finding |
|---|---|---|
| M1 | SM V6.5 and P2 (draft 12) | The rule changed the cases of this model, not the TEST log: the cases that took a hard limit in version 2 of `relates` (a cross-keeper hard limit, item 3a by fact 3, B-qwen F1, the ended co-signer) now need a root link type with that limit. A test manifest that needs such a type must name it in the genesis set. |
| M2 | A program fault in this model, found in this run | The case "unsupported-type-making" set the order of the tests of form back to draft 11 at its end, not to the value before it. In the runs of section 18 that value was 11, so no result was wrong; in this run it was found (the case of the FMT 12 orders failed) and corrected before the pinned runs. |

### 19.5 To do the checks again

```
python sm_traces.py both mode=list
python sm_cases.py                         (51 groups)
python sm_probes.py                        (79 probes)
python sm_cases.py biga1a
type sm_manifest.txt
```

## 20. The conformance model of SM draft 13, 2026-12-09 (incomplete: the run was stopped)

### 20.1 What changed in the model

`sm_model.py` (`e0c39538…043c`) follows 0.1.3.7.2 draft 13, SHA-256
`1e72d572b7f21d7f0d362932fd10d5f4b777164031b784ab066f90373ba75494`. No rule of the step changed in draft 13; the
tests of form quote FMT draft 13. The manifest of the complete draft-12 run is kept as `sm_manifest_draft12.txt`.

1. A count below the minimum of an array gives `field-form`, before the elements: no cause in a version or an erase
   record; no signer in leaf 3; no member in an envelope; no record in a request (the last two the model had).
2. The `pver` of a keeper input is 1 or larger (FMT 7.5); the rules 1 to 4 of FMT 7.5 for a keeper input are in T3
   (rule 4 the model had; rules 1 to 3 pass for each kind-65 table, which requires each key).
3. Planted fault "elements-first" (the elements of the array `causes` before its count).
4. S9 and K7f call `verify()` of SEC 7.2. The model's `verify()` hashes the tagged message: the abstract form of
   `H_d(tag, M)`.
5. **Not in the model** (no bytes): the set order and "no element two times" of an array (`causes` is a frozenset
   in the model, so `[[0, D], [9]]` out of item order can not be written); Q2 as a sum of encoded lengths; depth 17
   inside a payload; `record-too-large`; the depth and encoding codes of FMT 4.6, steps 1 and 2.
6. Two probes of V4.6 and V4.7 used a "replaces" link with an empty list of signers; under FMT 13 that is
   `field-form` in T3. The probes now give a list of one signer; V4.6 and V4.7 come before V5.7, so their codes stay.

### 20.2 New case groups

| Group | Result |
|---|---|
| FMT draft 13 | Each passes: a version with no cause, an erase record with no cause, a link with leaf 3 empty, an envelope with no member, a request with no record: `field-form`; a keeper input with `pver` 0, and one with purpose "accept again" and value "ended": `field-form`; 513 causes with a bad first cause: `too-many-causes`; fault "elements-first": `cause-form` (found); a version with no cause under the form tests of draft 12: a later code |
| An accepted group of three members or more (SM 15.1 listed it as not run) | Each passes: a group of five members with three conditions (a new key of the identity I; a change of A signed with that key, citing member 1; a new object 1.9; a link N below A to 1.9, citing members 2 and 1 by form 3; a change of B by its keeper 0.99.2), accepted at one position, in the order of the list, with the automatic records (A, N) and (1.9, N) "refused"; a group of three versions of one entity (make, change, end), accepted |

### 20.3 What ran, and what was stopped

The pinned sequence ran one process at a time. **The system stopped it for low memory** while it ran the harness
(after "sig-group" in mode "full"; the next scenario was "soft", the largest, 38,428 states). It was not started
again (the rule of the session: a run stopped for memory is not restarted without a request).

| Run | Result |
|---|---|
| Traces (items 1 to 48, traces 1 to 3) and 53 groups of cases, rules "new" and "old", in modes "full", "list", "list9" and "dirty" (each compared with "full" at each pass) | Each value agrees; each group passes; one log SHA-256 (`7439e96d…4993`) |
| Traces in mode "list8"; the self-check | As before (H1; the two faults found) |
| 79 probes | Each gives its code; each code is reached, but `not-home-range` |
| P19 and P18 at 4,096; A1a at 4,096 and 4,097; the list against "full" at each of 4,097 passes | Pass |
| Harness, mode "full": g-transfer, g-absent, g-link, g-two, g-anchor, g-ends, sig-group, hard, hard3, hard-ends, hard-policy (11 of 27) | 11,864 states; the same results as before (sig-group: disagreement A only) |
| **Not run in this draft:** harness "full" for soft, hard-two, hard-pair, det, sig-key, sig-end, sig-end3, sig-keeper, repl, repl-ends, repl-p, repl-po, g-repl, repl-rank, cls1, repl-raw; harness mode "list" (27); SEC policy (4); harness faults (10) | — |

The step did not change in draft 13, and the form tests that changed reject only records that no harness scenario
makes (an empty array), but the runs that were not done are not evidence for this draft.

### 20.4 To do the rest again

```
python sm_harness.py soft          (and each scenario of 20.3 that did not run, one at a time; also mode=list)
type sm_manifest.txt
```

## 21. The conformance model of SM draft 14, 2026-12-09 (a light run)

### 21.1 What changed in the model

`sm_model.py` (`56e80cbb…464b`) follows 0.1.3.7.2 draft 14, SHA-256
`c30c7d9478a883e0ed878cfdc258cae178cf51561b96d914523d8ac69110eac0`, and FMT draft 14. The manifest of the stopped
draft-13 run (section 20) is kept as `sm_manifest_draft13_partial.txt` and `.json`.

1. **S1 tests `may_sign` as a union**: the column "may sign" of the row and, for a change of keeper, `cur.keeper`
   and `h.keeper`. The model did this since draft 6 (`row_requirements()`); no result changed. Fault "no-union"
   removes the second part for a link.
2. **Key 9 = `addr` in the signed map of a version** (FMT 8.3, draft 14): `ver_message()` covers `addr`. Each
   abstract signature value changed; no record, cause, height or code of the traces changed. Fault "no-key9" gives
   the map of draft 13.
3. **V2.5 is the binding of `idd` to `addr`** (the test did not change). Fault "no-v25" skips it.
4. **FMT draft 14, 9.1, the order inside a kind-32 payload:** first the walk in key order (key 3 gives
   `unsupported-end-rule` at its place), then the rules between fields: `max` not smaller than `min`, one role with
   `cover` 1, the names of `consent [3, names]`; each of them `type-record-form`. Before, the model tested `max` and
   `cover` before key 3. Fault "kind32-old-order" gives that old order.
5. **Not in the model** (no bytes): the order inside one payload entry (FMT 13.2: items, `place`, `salt`, `payload`,
   then `payload-too-large`) and the shape of a leaf (FMT 6.1, step 0: each leaf a 3-item array with a uint kind and
   32 random bytes).

### 21.2 What ran, exactly

Each run was one process, one at a time. **This was a light run on purpose (the request): the harness and the runs
at 4,096 did not run.** The harness runs of section 20 that the system stopped for low memory were not started
again (the standing rule: no restart of work that the system stopped for memory, unless the founder asks).

| Run | Ran | Result |
|---|---|---|
| Traces (items 1 to 48, traces 1 to 3) and 56 groups of cases, rules "new" and "old", in modes "full", "list", "list9" and "dirty" (each compared with "full" at each pass) | Yes | Each value agrees; each group passes; one log SHA-256 (`35e8b9f5…f27b`) |
| Traces in mode "list8"; the self-check | Yes | As before (H1; the two faults found) |
| 79 probes | Yes | Each gives its code; each code of SM 7.12 is reached, but `not-home-range` |
| P19 and P18 at 4,096; A1a at 4,096 and 4,097; the list against "full" at 4,096 (`sm_cases.py big`, `biga1a`, `biglist`) | **No** | Not run for draft 14 (last run: draft 13, section 20) |
| Harness (27 scenarios in modes "full" and "list"; the SEC policy; the harness faults) | **No** | Not run for draft 14. The last complete harness run is that of draft 12 (section 19) |

### 21.3 The new case groups

| Group | Result |
|---|---|
| S1 with `may_sign` as a union | Each passes. An active link L (signers {0.99.1}, keeper 0.99.1): version 3 names the keeper 0.99.2 (not a signer), signed by 0.99.1 and 0.99.2: accepted. The same, also signed by the identity 1.3 (not a signer and not the new keeper): `signature-not-permitted`. Fault "no-union": the first version gets `signature-not-permitted` (found) |
| A version moved to a different address | Each passes. Version 3 of 1.5 with its address set to 1.6: `version-number` (1.6 is at version 1). A version 2 made for 1.5 (the `idd` of 1.5, causes of 1.6, signed) and placed at 1.6: V2.5 `identity-digest-mismatch`. Fault "no-v25": S9 refuses it (`signature-invalid`), because key 9 binds the address in the signature. Faults "no-v25" and "no-key9", the party signs the map of draft 13: the moved version is accepted. Thus each of the two bindings (V2.5 in the state, key 9 in the signature) alone stops the case, and the model needs both faults to accept it |
| FMT draft 14, kind 32 | Each passes. No role with `cover` 1 and an end rule: `unsupported-end-rule`; `max` smaller than `min` and an end rule: `unsupported-end-rule`; no role with `cover` 1 and no end rule: `type-record-form`. Fault "kind32-old-order": the first record gets `type-record-form` (found) |

### 21.4 To do the checks again

```
python sm_traces.py both mode=list        (traces and 56 groups, checked at each pass)
python sm_probes.py                       (79 probes)
type sm_manifest.txt
```

## 22. The conformance model of SM draft 15 (amended), 2026-12-09 (a light run)

### 22.1 What changed in the model

`sm_model.py` (`8fd056b8…b9aa`) follows 0.1.3.7.2 draft 15 (amended), SHA-256
`a2dffee23fde31b6aa751a0cf946d6438a6a688dd664bea4e187067406c17acd`, and FMT draft 15, 6.1. The manifest of the draft-14
run is kept as `sm_manifest_draft14.txt` and `.json`.

1. **Step (2) inside `idrec`:** the limit of 65 signers (`too-many-signers`) applies only when the identity record
   has exactly one leaf of kind 3. The model's identity record has a new field `dup3` (a second leaf of kind 3).
   Two leaves of kind 3 are not a set of FMT 6.1: `identity-record-form` (was `too-many-signers` with more than 65
   signers). Fault "signer-limit-any" gives the old code.
2. **Step (4) inside `idrec`:** a made-type set (leaf 2 and leaf 7) gives `unsupported-type-making` only at an
   object address; at a link address it is not the set of a link: `identity-record-form` (was
   `unsupported-type-making`). Fault "type-making-any-address" gives the old code.
3. **S1 and P11, the surplus signer:** an envelope of a signer in `may_sign` that meets no requirement is valid. The
   model accepted it since draft 6 (S10 counts; no test refuses an unused envelope). No change.
4. **Not in the model** (no bytes): depth 17 on entry (`encoding-nesting`); the errors of an address field (B1 to B3);
   row 11 of FMT 12.8 (a library must reject it: real Ed25519 only).

### 22.2 What ran, exactly

Each run was one process, one at a time. **A light run (the request): the harness and the runs at 4,096 did not
run; the harness runs that the system stopped in section 20 were not started again.**

| Run | Ran | Result |
|---|---|---|
| Traces (items 1 to 48, traces 1 to 3) and 57 groups of cases, rules "new" and "old", in modes "full", "list", "list9" and "dirty" (each compared with "full" at each pass) | Yes | Each value agrees; each group passes; one log SHA-256 (`67f83bca…72b0`) |
| Traces in mode "list8"; the self-check | Yes | As before |
| 79 probes | Yes | Each gives its code; each code is reached, but `not-home-range` |
| `sm_cases.py big`, `biga1a`, `biglist` (4,096) | **No** | Last run: draft 13 (section 20) |
| Harness | **No** | The last complete harness run is that of draft 12 (section 19) |

### 22.3 The new case group "FMT draft 15"

Each check passes: two leaves of kind 3 with 66 signers in the first: `identity-record-form`; one leaf of kind 3 with
66 signers: `too-many-signers`; fault "signer-limit-any": `too-many-signers` (found); a made-type set at a link
address: `identity-record-form`; at an object address: `unsupported-type-making`; fault "type-making-any-address":
`unsupported-type-making` at the link address (found); position 39 of the TEST log (SEC D13): M3 "activate" with
`sign_n` 1, signed by 0.99.1 and 0.99.2, is accepted with its two envelopes and agrees with the documents (0.99.2 is
a surplus signer).

### 22.4 To do the checks again

```
python sm_traces.py both mode=list        (traces and 57 groups, checked at each pass)
python sm_probes.py                       (79 probes)
type sm_manifest.txt
```

## 23. The conformance model of SM draft 16, 2026-12-09 (a light run)

**The input.** SM draft 16 (SHA-256 `5870992575676579efbdccb6f2b16597d53dd341af5aef93a529164f314d057b`) and SEC
draft 9 (`614177b0546afe5ad975ca1d80700b5a6b33a64c9d884b66e13f6106dce2e371`), the current text of each. SM 19.22
changes four codes of malformed items (FMT draft 17). No item that was accepted is now rejected, and no item that
was rejected is now accepted.

**The changes in `sm_model.py`.** Each change has a fault. The case group "SM draft 16 (FMT draft 17): four codes
of malformed items" (`case_form16` in `sm_cases.py`) tests each change and finds each fault.

| SM 19.22 | The model | Fault | The case finds the fault by |
|---|---|---|---|
| (1) kind 32: key 3 with an unknown key, or with a missing required key, gives `type-record-form` (was `unsupported-end-rule`) | `LinkType` has two new flags, `unknown` and `missing`. `fmt_linktype` gives `type-record-form` for them before the walk of the values (steps 4(a) and 4(b) first). Key 3 alone still gives `unsupported-end-rule` | `kind32-key3-first` (key 3 is tested first) | the unknown key with key 3 gives `unsupported-end-rule` |
| (2) a kind-6 leaf has 3 items for an object participant and 5 for a link participant, else `field-form` at step (3) | In the idrec form test: `q_idd` and `q_rank` both present if and only if `q` is a link address, else `field-form`. The test is before the rank test and before `participant-self` | `occ-length-off` | a link participant of 3 items gets to V4.3c and gives `participant-digest-mismatch` |
| (3) each listed leaf kind one time, else `identity-record-form` at step (4) | `IdRec.dups` (new) lists the kinds other than 3 that occur two times; `leafset_ok` rejects it. Kind 3 two times was `IdRec.dup3` (draft 15) | `dup-kind-ok` | the record with leaf 2 two times is accepted |
| (4) an identity payload with 9 keys or more gives `identity-payload-form` | V6.2 did this since draft 15 (amended). Only the fault is new | `id-keys-any` | the payload with 9 keys is accepted |

**What the model cannot express.** (a) The model does not keep the bytes of a record. Thus "unknown key" and
"missing key" of kind 32, and a second leaf of one kind, are flags on the abstract record, not keys of a map. The
model tests the order of the codes, not the decoding. (b) The code that each of these records gave before draft 16
is FMT's (SM 19.22 says so for (2) and (4)). The model does not show the earlier code, except for (1). (c) The
decision state D of STORE draft 14 is not in the model. SM says that D holds the same values as S, and that D
changes no result. The model counts in S. (d) G2 and G2a are tests of the load, not of the step. The model does
not test them in this run.

**One probe input changed.** Probe `participant-self` put the address of the link itself into a kind-6 leaf of 3
items. Under change (2) this leaf gives `field-form` first, because step (3) is before FMT 7.3 rule 3. The probe now
gives the leaf 5 items. It again gives `participant-self`. This is a change to the input of the probe, not to its
expected code.

**What ran.** Each command ran in its own process, one at a time. Each run took less than 10 seconds.

| Command | Result |
|---|---|
| `python sm_traces.py` (rules new and old) | chain items 1 to 48, SM 13.1 traces 1 to 3: all values agree; 58 case groups pass under each rule |
| `python sm_traces.py both mode=dirty`, `mode=list`, `mode=list9` | the same; the log is identical to the full mode |
| `python sm_traces.py new mode=list8` | H1 found at trace 3, item 4, as before |
| `python sm_traces.py selfcheck` | pass |
| `python sm_probes.py` | 79 probes, 0 failed |
| `python sm_cases.py new`, `python sm_cases.py old` | 58 case groups pass under each rule |

**What did not run.** The conformance harness (`sm_harness.py`), the runs of 4,096 links (`big`, `biga1a`,
`biglist`), and the harness remainder that the system stopped for low memory in section 20. The last of these
stays stopped until the founder asks.

**The manifest.** `sm_manifest.txt` and `sm_manifest.json` pin `sm_model.py`
`8775f90a4dba6dc70a703e6d47ad37ccbed3900588d3b700a2593d7c7198de59`, `sm_cases.py` `88741a22827889b4fcdc9c3b3febd30e476f48a9ec66f966f7cb58a59ad05a4e` and `sm_probes.py` `0451aaf09af99e307ca168735e0ba025ed06d1d4a87258c5337e2b2c4317f53c`, and the inputs above. No run is stale.
The copy `sm_manifest_draft15_partial.*` is the manifest of section 22, but its entry for `sm_cases new` is
already from this run: I ran the first case run before I made the copy. The values of section 22 are in section 22.

## 24. The conformance model of SM draft 17, 2026-12-09 (a light run)

**The input.** SM draft 17 (SHA-256 `16d21b78414a6d5ee4dee4a1b028ca4de5a9ba97d9c9e45fedead33dfad62f89`) and SEC
draft 9, amended (`4e80623580fba43221cd62ab5caf48684021fa789367d09be3a592cf554d00c3`), the current text of each.
The amendment of SEC adds SM drafts 15 to 17 to SEC section 11. SEC says that no rule and no vector changed. The
model has no change for SEC.

**K12a in `sm_model.py`.** After K12 and before K13: if the largest height of the causes of the record of K13 is
2^64 - 1, the step gives `number-too-large`. `build_disp` has a new argument `test_height`. K13 calls it with the
argument `False`, and `keeper_input` then does the test K12a itself. A11 still uses the test in `build_disp`.

**An error in the model before draft 17.** At K13 the model called `build_disp`, and `build_disp` returned the
string `number-too-large` for a height above 2^64 - 1. K13 then put that string into the result as if it were a
record. No trace, case or probe reached it. Draft 17 removes the error: K12a gives the code.

**The fault `no-k12a`.** The test is not done, and K13 makes the record with the height 2^64. The probe finds it:
the release of 1.6 after chain item 4, with the last disposition (#5) at 2^64 - 1, is accepted with the height
18446744073709551616. With chain item 6 the fault is hidden: the record of K13 is then a cause of the automatic end
of L, and A4 gives `number-too-large`. For this reason the fault probe uses the release, which makes no automatic
record.

**The other four height sites.** The model tested the limit at each one before this run:

| Site | The test in the model | Probe before this run | Probe added in this run |
|---|---|---|---|
| V9.2 | `"number-too-large" if mh == MAXU` | yes (`V9.2`) | none |
| E8 | `"number-too-large" if hh == MAXU` | yes (`E8`) | none |
| A4 | `end_by_cause`: `h > MAXU`, `h` = 1 + the largest height of the causes | no (only P17 and P18 probes for positions) | `A4`: chain item 6, the current version #7 of L at 2^64 - 1 |
| A11 | `build_disp`: `h > MAXU` | no | `A11`: the end of the holder 1.5 in `p18_world(1)`, the last disposition #4 at 2^64 - 1 |

The test `h > MAXU` after the sum 1 + max is the same as the test of SM "the largest height is 2^64 - 1" before
the sum, because Python integers have no limit. In A4 and A11 the test of P18 comes first, as SM says: the model
tests P18 in the loop of the automatic phase, before it adds each record.

**New probes (5; now 84):** `K12a` with chain item 6 (#8 at 2^64 - 1); `K12a` with the release after item 4 (#5 at
2^64 - 1); the fault `no-k12a` with the same release; `A4`; `A11`. Each probe changes the height of one stored record
of a real state of the chain, and then builds the item from that state. No probe adds 2^64 records.

**What ran.** Each command ran in its own process, one at a time. Each run took less than 10 seconds.

| Command | Result |
|---|---|
| `python sm_traces.py` (rules new and old) | chain items 1 to 48, SM 13.1 traces 1 to 3: all values agree; 58 case groups pass under each rule |
| `python sm_traces.py both mode=dirty`, `mode=list`, `mode=list9` | the same; the log is identical to the full mode |
| `python sm_traces.py new mode=list8` | H1 found at trace 3, item 4, as before |
| `python sm_traces.py selfcheck` | pass |
| `python sm_probes.py` | 84 probes, 0 failed |
| `python sm_cases.py new`, `python sm_cases.py old` | 58 case groups pass under each rule |

The logs of the traces and of the case groups are identical to those of section 23 (`bd5a7bf1...`,
`1f881d91...`, `f3d0395e...`). No case group was added: the new tests are probes.

**What did not run.** The conformance harness (`sm_harness.py`), the runs of 4,096 links (`big`, `biga1a`,
`biglist`), and the harness remainder that the system stopped for low memory in section 20. The last of these
stays stopped until the founder asks.

**The manifest.** `sm_manifest.txt` and `sm_manifest.json` pin `sm_model.py`
`f8f582b60729b91513082519477194e72c3bc40f81ef0bd1a75bae9d0c368ccf`, `sm_probes.py`
`3bc8bb80ea3573a193b2524714edd1919afd34fb6bd4058d65a7c72005e76c1c`, `sm_cases.py` (not changed) and the inputs
above. No run is stale. `sm_manifest_draft16.*` is the complete manifest of section 23.

## 25. The conformance model of SM draft 18, 2026-12-09 (a light run)

**The input.** SM draft 18 (SHA-256 `cc67e9ca08a5986e9b34c79676953171e4af24bba1154fe76668eda2f89757b6`) and SEC
draft 9, amended (`4e80623580fba43221cd62ab5caf48684021fa789367d09be3a592cf554d00c3`; not changed since section
24). SM 19.26: P21 gives each cap of FMT 11 the code of FMT 11. SM says that no result of the step changes.

**One change in `sm_model.py`.** Before this run, the model gave `field-form` for an envelope with more than 16
members (and fewer than 17 records). FMT 11 and P21 give `group-too-many-members`. The model now gives
`group-too-many-members` above 16, and `field-form` below 1 (FMT 4.6, step 5). No trace, case or probe reached
the old code. All other caps had the code of P21 in the model before this run.

**The fault `p21-draft17`.** The reading of P21 in draft 17: `group-too-large` for a group of 17 records and for 17
members. The case finds both.

**The case group "P21 (SM draft 18): each cap of FMT 11 at the cap and one above, with its code"** (`case_p21`). The
tests at the cap check that the form tests do not give the code of the cap. The tests above the cap check the
code.

| Cap | At the cap | One above |
|---|---|---|
| role occurrences, 64 | not `too-many-role-occurrences` | `too-many-role-occurrences` |
| signers, 65, one leaf of kind 3 | not `too-many-signers` | `too-many-signers`; with two leaves of kind 3: `identity-record-form` |
| signature envelopes of a version, 67 | not `too-many-signatures` | `too-many-signatures` |
| records of a request, 16; payload entries, 16 | a group of 16 new objects with 16 payload entries: accepted by the step | 17 records (a group of 17 new objects): `field-form`; 17 payload entries: `field-form` |
| a group of 17 records (2 members repeated) | - | `field-form` at `records` (not `group-too-large`, not `group-too-many-members`) |
| members of an envelope, 16 | not `group-too-many-members` | `group-too-many-members`; 0 members: `field-form` |
| conditions of an envelope, 64 | not `group-too-many-conditions` | `group-too-many-conditions` |
| identity-payload keys, 8 | accepted by the step | `identity-payload-form` (V6.2) |

**What the model cannot express.** The model does not keep bytes. Thus it has no test of the encoded sizes of FMT
11: `group-too-large` (Q2, 1,048,576 bytes), `item-too-large`, `record-too-large` and `payload-too-large`. Thus
the one code that P21 now gives only to a size, `group-too-large`, is not in the model except as the fault. The
cap of 512 causes (`too-many-causes`) is not in this group; two earlier case groups test it (513 causes).

**What ran.** Each command ran in its own process, one at a time. Each run took less than 10 seconds.

| Command | Result |
|---|---|
| `python sm_traces.py` (rules new and old) | chain items 1 to 48, SM 13.1 traces 1 to 3: all values agree; 59 case groups pass under each rule |
| `python sm_traces.py both mode=dirty`, `mode=list`, `mode=list9` | the same; the log is identical to the full mode |
| `python sm_traces.py new mode=list8` | H1 found at trace 3, item 4, as before |
| `python sm_traces.py selfcheck` | pass |
| `python sm_probes.py` | 84 probes, 0 failed |
| `python sm_cases.py new`, `python sm_cases.py old` | 59 case groups pass under each rule |

**What did not run.** The conformance harness (`sm_harness.py`), the runs of 4,096 links (`big`, `biga1a`,
`biglist`), and the harness remainder that the system stopped for low memory in section 20. The last of these
stays stopped until the founder asks.

**The manifest.** `sm_manifest.txt` and `sm_manifest.json` pin `sm_model.py`
`48e364a00f6a0c383caf49f09b31a8468c42dbaeb911fc39b6ee7386c2fccf8d`, `sm_cases.py`
`ea247873abf9c926c7f634302f55b846e949eef14eddea39fd9851c56fad44dd`, `sm_probes.py` (not changed) and the inputs
above. No run is stale. `sm_manifest_draft17.*` is the complete manifest of section 24.

## Note on dates (2026-12-08)

The records of sections 13 to 16 were made on 2026-12-08. Some of them first carried the dates 2026-12-09 and 2026-12-10. Those dates were an error of the coordinator: the work was done on 2026-12-08. The dates in this README are corrected. One comment in `sm_model.py` said 2026-12-09 (a date that this README does not use as a record date); it was corrected to 2026-12-08 in the run of section 17, and the manifest pins the corrected file.
