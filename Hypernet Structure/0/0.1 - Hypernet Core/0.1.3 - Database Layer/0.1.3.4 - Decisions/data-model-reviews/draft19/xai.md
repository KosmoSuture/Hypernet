The model is sound apart from two places where an automatic end is not fixed by the range state, and one proof paragraph that does not define a cut. The height rule, the one-time policy decision, the single validity rule for an end by a cause, the rank ceiling, and the viewer-view requirement all hold.

## Findings

**1. Definition. BLOCKING.** An automatic end by a cause is not a function of the range state, so the new determinism claim is false.

Concrete case. Link `L` is active on range `H`. A "replaces" link `R` is on range `S`, which is also the home of participant `P`. `S` records a reservation, then a withdrawal `W`, then the first version "active" `V` of `R`. `V` is still valid: D24 says a later withdrawal does not invalidate the activate version. The smallest closed cut of `V` includes `W`, because `W` is earlier in the same log. `R` is not active at that cut, so case 3 must not end `L`. `H` then takes `V` with a commitment proof. D36a adds `V` to the held set and does not add the log prefix. From the records `H` holds, `R` looks active. D36a says to add the end of `L` if case 3 applies. D24 says to commit only a valid version, and D29 says this end is valid only when `R` is active at that smallest cut. The state defined in D36a (log, held records and lists, count of items taken) is the same in a world where `W` does not exist. The required next record is not.

The same gap hits case 2. "Item 2 of D39 is false" is a fact about a cut. The cause is "a record that made it false". If `H` holds both the end version of `P` and the later disposition of item 2, D38 says that disposition does not change the effective disposition. One reading cites only the end version. Another cites both. Those sets can have different heights, so two nodes with the same state add different records. That is the blocking failure of draft 18 again, for this class of record.

Smallest fix. Define both triggers on the held set only.
- Taking a record holds every record of its smallest closed cut, including the log prefix, not only its causes.
- Case 3 applies only when those held records show that the "replaces" link is active at that cut. The only case-3 cause is its first version "active".
- Case 2 applies for a hard-limit participant when the held records show that item 2 of D39 fails. Cite the end version if it is held, and cite the latest disposition if it is held and it is not the disposition item 2 requires. Cite nothing else for that participant.

**2. Definition. MINOR.** The existence argument that takes a largest position does not define a cut.

Concrete case. `REQ-DM3` gives at least one closed cut of a record. Any closed cut can be extended, so the positions have no largest value. "Take the largest position that the closed cuts of the records give" does not name a position.

The next paragraph does not use that step. The component-wise minimum exists, and its proof that the smallest closed cut is closed and unique is correct. No rule needs more than `REQ-DM3` plus the cut evidence that section 14 already assigns to 0.1.3.3.4. That evidence can be supplied: the smallest cut is the closure of the record under causes and log prefixes.

Smallest fix. Delete the largest-position paragraph, or replace it with: pick one closed cut of each record in the finite set and take the component-wise maximum.

## Section 16

OpenAI finding 3 is not fully answered. The state is now defined, and ordinary disposition steps are a function of it. Ends by cases 2 and 3 are not. Finding 1 is that hole.

OpenAI finding 6 is answered for the defect that was filed. A link whose type version gives a replacement rule is below the largest rank, so a "replaces" link can sit at the largest rank. The two residual limits are stated correctly and do not make an invariant false. They are open question 16.

The other rows are answered, and the fixes do not break a neighbour:

- Height is one number for one cause set, and `INV-DM6` still follows.
- One validity condition remains one condition. "Cite each witness" is only the home range's procedure.
- Case 3 no longer forbids the previous version. That cause stays under the later-version row.
- A "replaces" link has one "old" and one "new" even if a later type version says otherwise.
- The one-time decision matches `INV-DM3`, the unchanged "reserved to accepted" row, and the withdrawal rows.
- The viewer-view requirement matches D47's induction on rank.
- The address list is an input item and is part of the state. After a move, the new home can reject a duplicate link address.
- The D32 reason no longer confuses the current disposition with the effective one. Activity at a larger cut still implies activity at the smallest cut, so the "superseded" test is well defined.

## The other checks

- **(a) Height.** Well defined for every record a range can add. A non-root has a finite non-empty cause set, a cause is committed before the record, and the height is one plus the largest height in that set. A cycle cannot be committed. Every rule that uses height still holds.
- **(b) Finite cuts.** No rule needs a stronger fact than `REQ-DM3`. The smallest-cut proof is valid. The infinite-range example cannot be committed in finite time, so the requirement on 0.1.3.3.4 can be met.
- **(c) Finiteness.** The bound of three automatic disposition records for one sequence between two items holds. Each sequence's automatic graph is acyclic, and the longest path has length 3. The link set does not grow inside the gap. One chain named in the reason, reserve then accept, cannot occur inside one gap, because a link does not become active there. The bound still holds.
- **(d) One decision.** A policy change between reservation and acceptance does not produce a state another rule rejects. The acceptance stores the reservation's version number, `INV-DM3` reuses that decision, and the keeper can withdraw. The consent claim is the claim in the text.
- **(e) One validity rule.** A smaller cause set is valid. The home range's fuller citation is not a second validity rule.
- **(f) Rank.** The residual ceiling is stated correctly. It does not break `INV-DM1` or the induction from the largest rank downward.
- **(g) and checks 8.** For one caller and one closed cut, the viewer view is one function when the D46 requirement holds, by induction on rank. If the requirement fails, the document says the view is not defined. It does not promise a view it cannot compute. The history view uses the same requirement.
- **Check 2.** No permitted row breaks `INV-DM2`, `INV-DM3`, `INV-DM4`, or `INV-DM5`. The disposition rows the automatic table needs are in D36. The undefined step is the end in finding 1.
- **Check 3.** A hard-limit count is enforced on one log, one record at a time, and releases are ordered before new reservations. Active hard-limit links are a subset of the reserved and accepted links. The count cannot pass the limit. A proposed or active link can still be cancelled, ended by its end rule, or withdrawn. No state is active above the limit, and none is frozen with no party able to act.
- **Check 4.** Signer lists are non-empty after the D25 and D32 rules. A threshold above the list means every signer. A missing or ended keeper makes the first version fail. Cancel remains available from "proposed". Nothing here makes a required signature set unsatisfiable. Open question 11 stays outside this.
- **Check 5.** Rank is a positive whole number and drops at every participant link, so there is no cycle and no chain longer than the largest rank.
- **Check 6.** The cause table covers every record kind. Roots give the first records a start. A closed cut cannot contain a cause cycle. The case-3 rule does not make a closed cut display a state the model calls impossible. The failure is the local decision in finding 1.
- **Check 7.** At a closed cut there is one home. The ready record gives the new range no right to write. After the handoff, the old range writes nothing. There is a defined gap while the new range has not yet held the handoff and its causes. In that gap nobody writes. That is one home, not two writers and not a missing home.
- **Check 9.** The new over-strong sentence that the state alone fixes every next record is finding 1. The new largest-position paragraph is finding 2. The other draft-19 edits do not add a contradiction.

## What is sound

- Height is one whole number for one cause set, and it strictly decreases along causes.
- `REQ-DM3` is enough for the smallest closed cut, and that cut's own proof is correct.
- One sequence adds at most three automatic disposition records between two input items, so the automatic phase ends.
- One policy decision covers a reservation and the acceptance that follows it, and the keeper can withdraw.
- An end by a cause has one validity condition. The fuller citation rule binds only the home range.
- The rank ceiling leaves only the two limits D32 already states.
- The viewer view is one function of caller and closed cut when 0.1.3.3.6 meets D46.
- Hard limits cannot be exceeded by an active link, and the disposition and version tables match.
- Signer sets that can be committed can be signed.
- Participant chains are finite and well founded.
- The cause table can start from the root records, and the cut theorems do not call a reachable closed cut impossible.
- An entity has one home at a closed cut.

## What I could not assess

I did not have draft 18 or the review files, so the section 16 audit uses the findings as this draft states them. I did not run the three small models. The document says they do not contain the draft-19 rules. I did not treat section 15 as a defect list. Whether the largest rank is large enough for real replacement chains is open question 16, and it does not make an invariant false.

OVERALL: SOUND_AFTER_CHANGES
