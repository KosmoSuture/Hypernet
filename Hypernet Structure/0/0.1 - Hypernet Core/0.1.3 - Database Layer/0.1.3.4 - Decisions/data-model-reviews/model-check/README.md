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
