---
ha: "0.1.3.4.5.11"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "complete"
visibility: "public"
---

# Reconciliation of 0.1.3.3.11 (Operating and Economic Model) with the other specifications

This record covers the reconciliation of `0.1.3.3.11` after review round three, under the brief `0.1.3.2.2`. The specification moved from revision 2 to revision 3. Only that file and this record were written.

Two things a reader should know first.

- **Every other specification was read at the revision it had when this work was done** (revision 2 or 3; none had been reconciled yet). Other documents were being reconciled separately, so a statement here that "the owner's text says X" describes that moment and may already be out of date.
- **The specification grew.** The work removed four restatements and added one section (3.4) and six rules, because three records asked this document for answers it had not given. Sizes are in the last section.

No founder decision and no attorney question was decided. Sections 14 and 15 of the specification were not edited.

## 1. Items addressed to this specification

The "Changes needed elsewhere" section of every round-three resolution record was read (process, and specifications 01 to 10, 12 and 13). Seven records address this specification. The records for 01, 03, 05, 06 and 09 and the process record address nothing to it.

| # | Source record | Item | Outcome | Section changed | Reason |
|---|---|---|---|---|---|
| 1 | spec02 | Charging linkers beyond the free budgets | **Declined**, as revision 2 already had it | 3.2 (EC-18 shortened to a reference; EC-19 unchanged) | This document owns payment. No charge between operators exists in the first version: a stub over a budget is refused under `0.1.3.3.2` section 9, and the only paid path is the stub voucher, which stays disabled until FD-13 and AQ-2 |
| 2 | spec02 | Charging linkers for the reserved reply room of a non-vetoable link | **Adopted**, as revision 2 already had it | 3.2 (EC-20), unchanged | The reply room is stored bytes in the linker's own range and is billed there. The target-side budget of such a type cannot be charged to the linker; that stays open (OM10) |
| 3 | spec04 | The failure-domain commitment as a hosting-agreement term; the floor is an audit standing | **Aligned to owner** | 4.1 | `0.1.3.3.4` section 10.3 owns K1 to K4. The restated table and the restated "plain statement" were replaced by a reference, keeping only what this document adds to each condition |
| 4 | spec07 | Who pays for a pinned refresh | **Adopted** | New 3.4; DR-0047 item 10 | The owner, as a flat line per range and period. Agrees with `0.1.3.3.7` section 9.3 item 6 ("at the owner's cost") |
| 5 | spec07 | Who pays for a longer replay window | **Adopted** | New 3.4; 6.1 (committed stored size) | The owner, as stored bytes. Agrees with `0.1.3.3.7` section 8.2 |
| 6 | spec07 | Who pays for webhook deliveries | **Adopted** | New 3.4; 6.1 (byte served) | The owner, as bytes served under the egress cap. The cost units of `0.1.3.3.7` rule W9 are admission control and are not money |
| 7 | spec08 | G17 to follow its section 6 item 4 | **Aligned to owner** (already so in revision 2) | 4.1 (EC-22), unchanged; section 12 G17 note updated | EC-22 already matches items 4b to 4d. `0.1.3.3.10` section 11.3 now agrees too, and the note saying it did not was corrected |
| 8 | spec08 | Joule estimates to use ledger coefficients and name their hardware baseline | **Aligned to owner** (already so in revision 2) | 6.1, unchanged | The joule row and the meter record already carry `coeff_version` and `baseline_id` |
| 9 | spec10 | The rate card and budget unit | **Aligned to owner** for the protocol; the project's own rate card **left open** | 6.1 (EC-29), 6.2 (EC-30), section 12 question 8, OM9, new OM17 | `0.1.3.3.10` section 11.4 owns the budget ledger and defines the unit by the owner's rate card. Revision 2's proposal of fixed resource units was withdrawn. The project's own rate card is a price and is blocked by EC-37 until the economic parameters record is complete |
| 10 | spec10 | Hosts quote capped rates in that unit | **Adopted** | 6.2 (EC-30); DR-0049 item 4 | Revision 2 put an egress cap in the range's policy, where the owner has no such field. The cap is now in the host's rate plan and inside any quoted rate |
| 11 | spec10 | A lease of at most 1 hour | **Adopted** | 6.1 (EC-29) | Serving replicas are billed by their ledger reservations. The stale reference to "assignment" and "retirement" entries was replaced by `Reserve` and `Release` |
| 12 | spec10 | Whether parents must lend capacity | **Declined as an obligation; not decided as a founder matter** | New 3.4 (EC-46); new OM17 | Follows from EC-39: an obligation to lend unpaid capacity is a free tier and falls under FD-1. `0.1.3.3.10` item OI-10 calls this a founder and panel decision, and it stays open |
| 13 | spec12 | The non-payment sequence and its cost to a host | **Adopted** | New 3.4 (EC-43); 3.1 wording | The host carries the unpaid cost, charges accrue to the owner, nothing reaches the commons. States and periods are cited from `0.1.3.3.12` section 3 and not set here (founder decision F3 there) |
| 14 | spec12 | Export escrow | **Cost stated; choice not made** | New 3.4 (EC-44) | Whether and who funds it is founder decision F3 of `0.1.3.3.12`. This document states only what each option costs and that a commons-funded option must be a fixed line |
| 15 | spec12 | Funding of a shared appeal reviewer from the commons line | **Cost stated; choice not made** | New 3.4 (EC-45) | Founder decision F6 of `0.1.3.3.12`. If adopted it is a flat line per period, never per case |
| 16 | spec13 | The audit period as a per-range value (24 hours active, 6 days Quiescent) | **Per-range form adopted; the length not set** | 7.1; 6.1; 6.3; new EC-47; DR-0050 item 2; new OM16 | See "Still disagrees" item 1. The owners of the number disagree, and the contract default is FD-14, which this work may not decide |

Counts: 8 adopted (items 2, 4, 5, 6, 10, 11, 13, 16), 2 declined (items 1, 12), 4 aligned to owner (items 3, 7, 8, 9), 2 where only the cost was stated because the choice is a founder decision in another document (items 14, 15).

### The known items in the task message

- **The audit period.** Item 16 above and "Still disagrees" item 1.
- **The durability figure in `0.1.3.3.13`.** That document withdrew its percentage in its revision 2. It now publishes three observed indicators (section 2.8), one of which is a loss count per object-year with an upper bound of 3 divided by the object-years observed. Read literally, EC-28 forbade a ledger from stating that. EC-28 now names those indicators as measurements that may be published as defined there, and says none of them is a tier's durability. The sentence in section 5 saying `0.1.3.3.13` still carried the figure was corrected. The loss-event definition was replaced by a reference to the same section.

## 2. Reduced to references

| What was restated | Replaced by a reference to | Kept here |
|---|---|---|
| Conditions K1 to K4, as a four-row table with their definitions, and the "plain statement" about what a passed challenge proves (4.1) | `0.1.3.3.4` section 10.3 | What each condition means for payment and the hosting agreement |
| The placement test items 1 to 4: distinct sites, `failure_domains_min`, `regions_min`, one fragment per site (EC-23) | K3 of `0.1.3.3.4` section 10.3; `0.1.3.3.10` section 4.1 and INV-ER1; `0.1.3.3.3` section 11.2 | The two additions no owner holds: common control counted as one operator, and `no_majority_group` |
| The loss-event definition (section 5) | The Loss indicator of `0.1.3.3.13` section 2.8 | The scope the loss model uses |
| The handling of a stub over a budget: refusal code, retry time, what is and is not stored (EC-18) | `0.1.3.3.2` section 9, control 4, and INV-L24 | "No charge is created" |
| The budget unit proposal of section 12 question 8 and OM9 | `0.1.3.3.10` section 11.4 | Nothing; the proposal was withdrawn |
| "24 hours" as the audit period (7.1) | The three owners, by name, with their figures | Rules stated in periods |

Not reduced, and why: the audit protocol steps of 7.1 (beacon, picks, `AuditPass`, quorum) remain in full. `0.1.3.3.4` owns the audit, but its section 10.1 does not hold this protocol, so removing it here would delete the only copy. It is now marked as a proposal to the owner, with the owner's text governing. The lock-in table of 4.4 cites the recovery paths of `0.1.3.3.4` section 9.1 and adds what the owner can lose in each; it was left as it is.

## 3. Still disagrees

1. **The audit period.** Three positions, none adopted here.
   - `0.1.3.3.8` row B-BG-07: one exchange per counted replica per audit period, "proposed 7 days, as `0.1.3.3.3` section 11.2". Row B-SYS-10: at most 5 audit exchanges per replica per 30 days for a Quiescent range. `0.1.3.3.3` section 11.2 also says 7 days.
   - `0.1.3.3.13` section 2.3: a per-range value, 24 hours for a range being read or written and 6 days for a Quiescent one.
   - `0.1.3.3.11` revision 2 said 24 hours for every range. Revision 3 says per range and sets no length. Its section 14 (FD-14) still recommends "audit daily" as a contract default, because that section may not be edited.
   - The owners disagree with each other: 7 days against 24 hours for an active range. The Quiescent figures (7 days, and 6 days) both fit under the 5-per-30-days ceiling. `0.1.3.3.4` section 10.1 states no period and defers to `0.1.3.3.8`.
   - Consequence: the counts in 7.1 (two periods to lose standing, three for fault F4, seven void periods) differ in days by up to a factor of 7 depending on which is adopted.
2. **The response size of an audit.** `0.1.3.3.8` row B-BG-07: at most 4 KiB per exchange. `0.1.3.3.13` section 2.3: at most 2 KiB per range per period. This document used 40 KiB in an illustration; it now uses 4 KiB and names both.
3. **The audit protocol itself.** `0.1.3.3.4` section 10.1: an auditor sends `Challenge { nonce, picks }` and the host answers. `0.1.3.3.11` section 7.1 and `0.1.3.3.13` section 2.3: nothing is delivered; the host derives its picks from a witnessed beacon and collects a quorum of auditor signatures. Payment on attestation (EC-32) depends on the second form. The owner has not adopted it.
4. **When standing ends.** `0.1.3.3.4` K1: the replica "has answered its challenges correctly within the audit period". `0.1.3.3.8` section 5.1 and `0.1.3.3.11`: a replica unaudited for two periods stops counting. This document follows `0.1.3.3.8`.
5. **Control groups and `no_majority_group`.** `0.1.3.3.4` K3, `0.1.3.3.10` `failure_domains_min` and `0.1.3.3.3` `fd = (operator, site, provider)` count declared operators and sites. `0.1.3.3.11` also requires that operators under common control count as one and, for the Standard tier, that no control group holds a majority. No owner carries either. The specification now says the owners' text governs what the engine refuses, which weakens DR-0048 item 3 from "the engine refuses" to "checked by the owner's client and the auditors" until they do.
6. **Does a backup prevent a loss event?** `0.1.3.3.13` section 2.8 counts a loss only if no counted replica, backup or cold copy can produce the entry. Revision 2 here counted only counted replicas and fragments. This document now follows `0.1.3.3.13`, which makes a loss rarer by definition. The loss model (OM1) should state which it uses.
7. **Public-serving grant slots and the budget ledger.** `0.1.3.3.10` section 11.4: one ledger per policy, the owner's, and a replica serves only inside a reservation in it. `0.1.3.3.11` section 3.1: the commons funds slots for a range it does not own. Nothing says how a grantor funds a reservation. New open item OM18; no grant can be filled until it is settled.
8. **Adoption of an ownerless public range.** `0.1.3.3.11` PG-2 admits "an adopter recorded under `0.1.3.3.12` section 3". That section proposes adoption in one sentence and defines no record.
9. **The meter record as personal data.** `0.1.3.3.13` section 3.3 and the overview's DR-0049 row say the meter record is the owner's personal data. Here that is true of the owner's meter copy; the settlement record is an accounting record of two parties and survives the owner's erasure (EC-8).
10. **"Joule" as a budget unit.** `0.1.3.3.10` section 11.4 lets a rate card name its unit "joule". `0.1.3.3.11` EC-29 says no energy quantity is a billing unit. They can both stand if a budget unit is read as a limit on reservations and not as a bill, and the specification now says so; `0.1.3.3.10` does not.
11. **Parent capacity.** `0.1.3.3.10` item OI-10 expects "a decision in `0.1.3.3.11`" on whether parents must lend capacity and on the rate card of the project's own branches. This document gives only the default that follows from EC-39 and leaves the decision open (OM17), because it is a founder and panel matter.

## 4. Changes for the overview

The overview (`0.1.3.3.0`) was not edited. Its author should make these changes. Line numbers are those of revision 4.

**Register, DR-0047 (line 357).** Replace the summary with:

> Costs follow cause: owners pay for storing, replicating and serving their data, including its replay window and stream delivery; a linker pays for its own side of a link, and an inbound stub beyond the target's free byte budgets is refused, not billed; readers pay nothing by default; the commons (roots, category zones, resolver edges, witnesses, monitors, abuse handling) is a separate line with a minimum budget, and may fund public serving only as capped, flat-rate grants committed in advance.

**Register, DR-0048 (line 358).** Replace the summary with:

> Three kinds of capacity (owner-run, contracted, volunteer) map to the host trust classes. A replica counts toward a durability floor only under conditions K1 to K4 of 0.1.3.3.4 section 10.3; the floor is an audit standing backed by a signed commitment, not a proof of independent copies. An owner's own devices count toward no floor that another party promises or is paid for. No durability percentage is stated for any tier until a loss model has been run.

**Register, DR-0049 (line 359).** Replace the summary with:

> Metering is per range and period in byte-months stored and bytes served; joules are reported and never billed. No per-object, per-request or per-reader record is created. The served figure is the host's unverified report, paid only up to a cap or not billed under flat pricing. The owner's meter copy is the owner's data; the settlement record of totals and amounts is an accounting record that survives the owner's erasure for the legal retention period.

**Register, DR-0050 (line 360).** Replace the summary with:

> A contracted host is paid for a range and period only against a quorum pass attestation of the durability audit. A missing attestation is unpaid work and never by itself a fault. Consequences beyond non-payment need one of four fault classes with stated evidence, two of them appealable. Forfeiture is disabled until a bond instrument is adopted after legal review.

**Register, DR-0051 (line 361).** Replace the summary with:

> The funding sequence has four stages with recorded gates. The one-third transfer is computed by a fixed formula from a published ledger and a signed economic parameters record. This record does not choose the base of the one third or the other parameters: they are founder decisions, and while any is unset the project company publishes no price and takes no revenue. The network does not open to strangers until the listed conditions are met.

**Section 8, item 6 (line 462).** Replace "and a host that lies produces signed evidence against itself" with:

> and a host that returns a wrong answer produces signed evidence against itself. A host that stays silent, or that fetches the data from another host when asked, does not; the audit is a spot check and not a proof of independent copies.

**Section 1 (line 50)** needs no change: "budgeted for bytes, round trips and joules" is about budgets, not billing.

## 5. Other changes made in revision 3

These follow from the items above and are listed so that nothing changed silently.

- New rules EC-42 to EC-47. Existing rule numbers are unchanged. EC-18, EC-23, EC-28, EC-29 and EC-30 were reworded.
- Decision text: DR-0047 gained item 10; DR-0048 item 3, DR-0049 item 4 and DR-0050 item 2 were reworded; a paragraph lists these as changes made by reconciliation and not in answer to a ballot. DR-0051 is unchanged.
- Open items: OM9 closed for the protocol; OM16 (audit period), OM17 (project rate card and parent lending) and OM18 (grant reservations) added.
- Section 8.5: the audit exchange is 4 KiB in place of 40 KiB. The illustrative audit traffic falls from about 37 GB to about 3.7 GB a month, and the illustrative monthly total stays at about 56 TB.
- Section 17 ("Changes needed elsewhere") was checked against the current documents. One row is marked as made (`0.1.3.3.13`), one as made in part (`0.1.3.3.10` section 11.3), two requests were withdrawn (`budget.unit` and an explicit egress cap in `0.1.3.3.10`), and one row was added (`0.1.3.3.3` section 11.2).

Not verified: the row of section 17 about the hub estimate in `0.1.3.3.10` section 10.1 was not rechecked against that document.

## 6. Size of the specification

| | Bytes | Lines |
|---|---|---|
| Before (revision 2) | 116,984 | 861 |
| After (revision 3) | 134,198 | 914 |

The specification is 17,214 bytes larger. Section 3.4 with rules EC-42 to EC-46, the two ownership paragraphs of 7.1, the revision note, three open items and the additions to section 17 account for the growth. The four reductions of section 2 removed less than was added.
