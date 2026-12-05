## 1. Accuracy

No BLOCKING or MAJOR accuracy fault remains.

- **MINOR — Section 12.2 misdefines rank.** It says: “**The largest rank, which is the largest depth of links on links**.” The largest permitted rank is a numerical ceiling. If D13 were enforced, it would bound link-on-link depth; it would not necessarily equal the actual depth. In draft 17, the missing rank check means it does not currently provide even that bound.

- **MINOR — Section 8.2 calls a record set a closed cut.** It says: “**B1 only: closed**” and similarly for the next two sets. D44 defines closure only for a cut, which has a position for every included range. Under the example’s assumptions, a cut must include both A and B and therefore at least A1 and B1. These preliminary sets are merely “closed under the shown cause relation,” not closed cuts. Also, B1 can have no causes only if it is a root record; the diagram should say that or explicitly omit its earlier causal history.

The subsequent four-cut table correctly demonstrates D44, subject to its stated assumptions. Its arrow direction is also correct.

The summaries derived from the architecture overview, storage, replication, resolution, security, Librarian, research reports, milestone specification, review-run record and founder-decision document cannot be checked from Parts B and C. The guide normally identifies these as external, older or unwritten material.

## 2. Honesty of status

- **No finding.** Section 2 states the status accurately. It distinguishes draft 17’s own status text—which stops at the draft-16 reviews—from the two later draft-17 reviews supplied in Part C. “Sound after changes” is not presented as sound, acceptance or proof. The number and severity of the draft-17 findings are represented fairly.

- **No finding.** The guide does not give materially more confidence than the evidence supports. It repeatedly says that the invariants are merely stated, the models are incomplete, draft 6 is unreviewed, no protocol has been checked and AI review is insufficient. Section 12.1 properly attributes the positive conclusions to one xAI review and records the OpenAI disagreement about replacement signers.

## 3. Clarity

- **MAJOR — Closed cuts remain too difficult.** Replace the preliminary “sets” discussion with two notebooks:

  > Log A is a notebook and log B is another. A cut is one bookmark in each notebook. Everything before each bookmark is included. If an included page cites a receipt on another page, that receipt must also be before its bookmark. Otherwise the bookmarks do not form a valid snapshot.

  Then show only cuts `(A1,B1)`, `(A2,B1)`, `(A2,B2)` and the invalid `(A1,B2)`. State separately that draft 17 has not defined bookmark zero or which notebooks exist.

- **MAJOR — Version state, “in force” and attachment still overload the reader.** Use one compact story:

  | Fact | Belongs to | Meaning after Anna withdraws |
  |---|---|---|
  | State = active | Link’s stored history | Nobody has yet written its ended version |
  | In force = no | Whole link at this cut | A required hard-limit answer was withdrawn |
  | Attachment = no | Anna and this link | Anna no longer accepts it |

  The essential sentence is: “Withdrawal changes Anna’s answer immediately; it need not immediately change the stored state of the link.”

- **MAJOR — Named version is too abstract despite the three-case list.** Lead with its purpose:

  > A decision must use what its log could prove at that moment, not information received later. If this is the entity’s home, use the newest version written during the current stay there. If the entity has just arrived and none has been written, use the version named by the handoff. Otherwise use the newest proved copy held locally. Later information never rewrites the old decision.

## 4. What is missing

No separate BLOCKING omission was found; section 12.4 is unusually comprehensive. Two consequences from Part C need clearer founder-level treatment:

- **MAJOR — The replacement-signer defect is not explained concretely.** A permitted “replaces” link can have multiple `old` occurrences whose old links specify different signer lists. D32 gives no way to combine them. It also does not say whether a repeated identity counts once or several times. This is not merely an editorial omission: signature authorization can be undefined.

- **MAJOR — The input-order defect changes user-visible outcomes.** The guide says honest ranges can choose different records, but not that order can decide whether a withdrawal is recorded as a user action or replaced by an automatic end, and whether a reservation is evaluated under an old or new policy. Signed entity versions are not ordered against withdrawal and “accept again” inputs. This is part of the missing concurrency contract, not only a deterministic-sorting defect.

## 5. Readiness for code

- **BLOCKING — No, the project is not ready for product code, durable record formats or implementation choices that constrain the architecture.** Only disposable experiments directed at open questions are justified.

Conditions before product code, in order:

1. Define the user contract, failure and attacker model, measurable acceptance criteria, privacy and erasure requirements, bootstrap, import, upgrade and recovery requirements. Resolve the founder decisions that affect them.
2. Repair all draft-17 defects: input ordering, replacement authorization and ending, witness selection, rank enforcement and the definition of cuts. Review the repairs together.
3. Obtain one exact data-model draft with clean independent reviews and an independently run model check covering later link versions, replacement, erase, moves, dispositions and failure cases—not merely sections 5 and 7 in isolation.
4. Rewrite the object, link, storage, replication, resolution, security and API specifications on that model. Specify addresses, roots, hashes, signatures, key loss, policy evaluation, closed-cut acquisition and the query contract.
5. Check INV-DM2 through INV-DM6 against the actual replication protocol. Test partitions, equivocation, loss, recovery, handoff and concurrent inputs.
6. Have independent distributed-systems, database, security, privacy and legal experts examine the integrated plan against the measured criteria.
7. Only after the founder formally accepts that integrated plan should M1 formats and product implementation begin.

OVERALL: SOUND_AFTER_CHANGES
