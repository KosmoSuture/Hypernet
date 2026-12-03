---
ha: "0.1.3.4.5.9"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "complete"
visibility: "public"
---

# Reconciliation of 0.1.3.3.9 with the other round-three revisions

This record covers one file: `0.1.3.3 - Design/0.1.3.3.9 Rust Workspace Testing Roadmap and Contributing.md`, now revision 4. It follows `0.1.3.2 - Process/prompts/reconciliation-brief.md`. No other design document was edited.

The "Changes needed elsewhere" section of all fourteen round-three records was read. Ten records address `0.1.3.3.9` by name (spec01, 03, 05, 06, 07, 08, 10, 11, 12, 13). The process record has one item that could apply. The spec02 and spec04 records address nothing to this document by name.

Several other specifications were being reconciled while this one was. Their text was read as it stood at the time; a later change in one of them can reopen a row below.

## 1. Items addressed to 0.1.3.3.9

`0.1.3.3.9` owns the crate layout, the test and model plan, and the milestones. An item about one of those was decided on its merits ("adopted" or "declined"). An item about a mechanism another document owns was made to agree with the owner ("aligned to owner").

| # | Source record | Item | Outcome | Section changed | Reason |
|---|---|---|---|---|---|
| 1 | spec01 | M1 exit names the vector list of O-2 | Adopted (in place since revision 3; extended) | 5.1 M1 exit 1; register row V1 | The envelope vectors of `0.1.3.3.6` O-2 were missing from the list and are added |
| 2 | spec01 | M1 exit names the format decisions O-3, O-7, O-12 | Adopted (in place since revision 3; extended) | 5.1 M1 exit 3 | Six more format decisions that other owners place at M1 are added |
| 3 | spec01 | The model list includes O-8 and O-9 | Adopted (in place) | 4.9 rows M2, M3, M4, M5, M8 | O-9's M2 part is now carried by model M5 (one range, device blocks), which revision 3 left unnamed |
| 4 | spec03 | Models M2, M3, M4, M7 extended as O-13 states | Adopted (in place) | 4.9 rows M2, M3, M4, M7 | Moved from the table of 4.2 into the register |
| 5 | spec03 | The tests of its section 19 | Adopted (in place) | 4.9 rows V5, V7; 5.1 M2 exit 7, M4 exit 7, M6 exit 2 | |
| 6 | spec03 | BAS-1 in the release checklist | Adopted (in place) | 4.3; 4.9 row L4; DR-0027 item 5; DR-0030 item 1 | The crash counts and duration are no longer restated; `0.1.3.3.3` section 5.2 owns them |
| 7 | spec05 | Model MA for the per-zone entry | Aligned to owner | 4.9 row MA | `0.1.3.3.5` OI-1 restated the properties; the register cites them |
| 8 | spec05 | A succession model with an equivocating signer | Adopted, one part declined | 4.2; 4.9 row MP; 2.1; 5.1 M4 exit 1 | New model MP. Declined: freezing the closing-entry and placement-record formats at M1, because M1 delivers no code that reads them. They freeze at M4 with MP as the exit criterion (D-18) |
| 9 | spec05 | Scope of `hn-anchor` | Aligned to owner | 2, row `hn-anchor` | Bindings, zone trees, history batches and binding rotation replace the per-range map and salt rotation |
| 10 | spec06 | Invariant tests for INV-32 to INV-40 | Adopted | 4.9 row V12 | The suite is `0.1.3.3.6` section 18 item 3; merge gate G3 already requires the check with the feature |
| 11 | spec06 | The exit-transition test | Adopted | 4.9 row V13; 6.1 class C6; 5.1 M5 exit 10 | |
| 12 | spec06 | The action-authorization tests | Adopted | 4.9 row V14; 6.1 class C5 | The cases are cited from `0.1.3.3.6` section 14.1 and not listed here |
| 13 | spec06 | The models of its O-1 | Adopted | 4.2; 4.9 row MK; 5.1 M2 exit 2 | New model MK. It gates the first `hn-identity` code, which is M2 |
| 14 | spec07 | `hn-gateway`: REST then Connect | Aligned to owner | 2, row `hn-gateway`; 3 | Native gRPC is not in the first release; the tonic proposal is withdrawn |
| 15 | spec07 | Coverage matrix: webhook egress, publication equality, timing distribution, early-data replay, cursor resumption | Adopted | 6.1 classes C3 and C5, static-path row; 4.9 rows V11, V16, V17, L17 | |
| 16 | spec07 | M5 exit: the stage C gate as now written | Aligned to owner | 5.1 M5 exit 2, 4, 6 | The exit cites `0.1.3.3.7` section 2.1. The 1,000-pair probe of revision 3 is replaced by the owner's stricter test |
| 17 | spec08 | Idle-trace oracle and message-class test in the per-change gate from the first commit | Adopted | 4.7 rule G8; 4.9 row V3; 7.3 | |
| 18 | spec08 | Budget manifest and noise baselines as harness deliverables | Adopted | 4.9 rows V4, L8; 5.1 M2 exit 8 and 9 | |
| 19 | spec08 | Open items of its section 13 against milestones | Adopted | 5.2 | |
| 20 | spec10 | The takeover and ledger models | Adopted | 4.9 rows MP, ML; 5.1 M6 exit 1 | Takeover is an extension of MP; the ledger is new model ML |
| 21 | spec10 | The simulation scenarios of its section 18 | Adopted | 4.3; 4.9 rows V22, L29, L37, L38 | |
| 22 | spec10 | The fan-out protocol in `hn-serving` | Adopted | 2, row `hn-serving` | |
| 23 | spec11 | Conformance tests: placement, Sybil enrolment, single-domain fault injection, over-budget stub refusal, grant budget invariant | Adopted | 4.9 rows V10, V21; 6.1 classes C5 and C9, new row for placement records | |
| 24 | spec11 | A model for the audit protocol (OM3) | Adopted | 4.9 row MU | The protocol is not yet specified in `0.1.3.3.4`, so the properties are provisional (D-9) |
| 25 | spec11 | OM items against milestones | Adopted | 5.2 | Most OM items block a stage of `0.1.3.3.11` or a named act and no milestone; they are listed as such |
| 26 | spec12 | A model for transfer and for succession | Adopted | 4.9 rows MT, MK | MT is an M1 exit criterion for the ownership-epoch fields, as LO-1 states |
| 27 | spec12 | Simulations for LO-1 and LO-4 | Adopted | 4.9 rows L24, L40 | |
| 28 | spec12 | Conformance tests: a host-signed version is rejected; a restricted non-public address is indistinguishable from an absent one | Adopted | 4.9 row V18; 6.1 class C5 | |
| 29 | spec13 | A model of the action gateway (OP-O12) | Adopted | 4.9 row MG; 5.1 M5 exit 1 | |
| 30 | spec13 | The full supported-set matrix of OP-23; approval-object tests; rollback after activation; canonical interpretation across the format window | Adopted | 6.1 classes C5, C6, C8; 4.9 rows V15, V24; 5.1 M7 exit 8 | "Canonical interpretation" is cited from the record, since no rule of `0.1.3.3.13` names it yet |
| 31 | spec13 | M5 exit item 8: the runbook list is longer | Aligned to owner | 5.1 M5 exit 8; 4.9 row V20 | The exit cites the list of `0.1.3.3.13` section 10 and its rule OP-36 |
| 32 | process | Specifications that cite "T2: this process" or the weight cap | No change needed | none | `0.1.3.3.9` cites neither |

Totals: 31 items by name. 26 adopted (one with a part declined), 5 aligned to owner, none declined outright.

Aligned without being asked, because the owner's text had moved:

- M7 exit 7 said "a human is on call". `0.1.3.3.13` rule OP-35 requires a rota of at least two named humans.
- Section 6.3 item 6 said a floor raised for a vulnerability "may take effect at once". The deadline and signer are `0.1.3.3.13` rule OP-48.
- M7 gains exit 9: the conditions of `0.1.3.3.11` section 11 and the attorney and founder items that `0.1.3.3.12` and `0.1.3.3.13` say block opening to strangers. `0.1.3.3.12` question A14 names `0.1.3.3.9` as where it blocks.
- The spec02, spec07, spec08, spec11, spec12 and spec13 records ask `0.1.3.3.4` to add protocols to its section 13.1. Those are in the register as extensions of M1, M2, M3, M7, M8 and M9, so the plan does not wait for `0.1.3.3.4`.

## 2. The known item: one table

The task named one item: every other specification now names models, measurements and tests that must exist before implementation, and this document must collect them.

Done as section 4.9, "Register of required models, measurements and tests": one table with the columns asked for (what it is, owning specification and item, properties or thresholds, the milestone it gates).

| Part | Rows | Source |
|---|---|---|
| A, formal models | 19: M1 to M10 and nine lettered models | `0.1.3.3.4` 13.1; the open items of `0.1.3.3.5`, `.6`, `.10`, `.11`, `.12`, `.13` |
| B, measurements | 45: L1 to L45 | The declared open items and verification plans of all thirteen specifications |
| C, named tests | 26: V1 to V26 | `0.1.3.3.3` section 19, `0.1.3.3.7` section 17.2, `0.1.3.3.10` section 18, and the tests the records asked for |

How completeness was checked: the declared-open-items table of each of the thirteen specifications was read in full, with the verification plans of `0.1.3.3.4` section 13 and `0.1.3.3.10` section 18, the test list of `0.1.3.3.3` section 19 and the conformance list of `0.1.3.3.7` section 17.2. Every item settled by a model, a measurement or a test has a row. Every item, whatever settles it, is placed in section 5.2. This was a reading, not a mechanical check; the normative body text of the larger specifications was searched by keyword and not read end to end, so a requirement stated only in body text could be missing.

Six models were required by other specifications and absent from revision 3: MP (placement succession and takeover), MK (key events and recovery dispute), MT (ownership transfer), ML (budget ledger), MU (audit attestation), MG (operator action gateway).

## 3. Reduced to references

| What was restated here | Now a reference to |
|---|---|
| BAS-1 crash counts and duration (10,000 kills, 1,000 power cuts, 72 hours) in 4.3 | `0.1.3.3.3` section 5.2 |
| Rules for a dictionary used before encryption (hash in authenticated data, same key domain) in 4.4 | `0.1.3.3.3` section 12.1 and its item O-11 |
| Expansion ratio and decompression window values in 4.4 | `0.1.3.3.1` section 8.5; `0.1.3.3.3` section 13.1 |
| The gate of the MCP feature (agent mediator, capability that cannot be passed on) in the `hn-gateway` row | `0.1.3.3.7` section 2.1, stages E and F |
| The existence-probe test of M5 exit 4 (1,000 pairs, timing bucket) | `0.1.3.3.7` sections 16.6 and 17.2 |
| Properties of MA written by this document | `0.1.3.3.5` OI-1 |
| Takeover and ledger properties listed under MS | `0.1.3.3.10` OI-1 and OI-2, as models MP and ML |
| The runbook list implied by M5 exit 8 | `0.1.3.3.13` section 10 |
| "Regressions against the budgets block the merge" in 7.3 | `0.1.3.3.8` section 8.2 |
| "A floor raised to close a vulnerability may take effect at once" in 6.3 | `0.1.3.3.13` rule OP-48 |
| The model table of 4.2 and the measurement table of 4.8 (two lists in this document) | One table, section 4.9 |

Kept, because only this document holds it: the crate table and section 2.1; the action map and trace check (4.2.1); the seed corpus; update rules U1 to U9, which `0.1.3.3.13` cites from here; the severity classes and release gate; the merge gate; classes C1 to C12; the floor rule; all of section 9.

References from other documents to "`0.1.3.3.9` section 4.2" for the model list and "section 4.8" for load tests still resolve: both sections remain and point to 4.9.

## 4. Still disagrees

| # | Subject | Position of 0.1.3.3.9 | Other position |
|---|---|---|---|
| 1 | When the closing-entry, placement-record and key-event formats freeze | At the milestone that first delivers code reading them: M4 (model MP) and M2 (model MK). Section 4.2 rule 2; D-18 | `0.1.3.3.5` OI-1 and OI-5: at M1 |
| 2 | Whether the serving set needs a formal model | Yes: model MS for the ordering properties | `0.1.3.3.10` section 18 assigns INV-ER2, ER4, ER9 and ER14 to simulation only |
| 3 | Threshold for timing of the hidden-or-absent answer. **Two owners disagree; this document did not choose between them** and uses the stricter as the M5 gate (D-17) | none of its own | `0.1.3.3.7` section 16.6: 10^6 interleaved samples per case, total variation distance at most 0.01, classifier at most 50.5%. `0.1.3.3.6` O-11: 10^5 paired requests, classifier at most 55% |
| 4 | Model MC (capability revocation) | Required, with the bound of DR-0021 item 7 as its property | `0.1.3.3.6` has not adopted or corrected it |
| 5 | Extensions to models M1 to M9 | Listed in the register, each with the item that asks for it | `0.1.3.3.4` section 13.1, which owns those models, lists none of them yet |
| 6 | Model MT at M1 needs an ownership-epoch field in the link statement | M1 exit 4 requires it, following `0.1.3.3.12` LO-1 | `0.1.3.3.2` had not been checked for the field; if it has none, the link statement cannot freeze at M1 |
| 7 | Migration acceptance | DR-0029 items 2 to 8: equal projection hashes | `0.1.3.3.4` section 12 still says "a file export of the result matches the source by content hash" |
| 8 | Busy-polling | DR-0026 item 5, a seven-part policy | `0.1.3.3.8` section 5.4 states only "a configuration flag, off by default, for dedicated cores that are saturated". Compatible, but the policy is not adopted there |
| 9 | Overview register | See section 5 | DR-0024, DR-0026, DR-0062 and DR-0063 rows still carry superseded wording |

Not placed: four mechanisms have no owning crate (ownership transfer; holds and control records; audit attestation and metering; the operator action gateway). Declared as D-16, not decided here, because the log entries they need are not yet in `0.1.3.3.4`.

## 5. Changes for the overview

Exact sentences for `0.1.3.3.0`. None was made.

1. Document table, row `0.1.3.3.9`. Replace "Crates, assurance, milestones, how to help" with: "Crates; assurance; the register of every model, measurement and test required before implementation; milestones; decision text for DR-0002, DR-0005, DR-0026, DR-0027, DR-0029 and DR-0030; how to help".
2. Register, DR-0026. Replace "readiness-based I/O by default" with: "event-driven I/O by default, readiness or completion by platform".
3. Register, DR-0062. Replace "read-all-earlier formats" with: "formats and suites at or above a published floor on the serving path, lower formats by offline conversion only; a floor rises by T3 decision or by a security cutoff".
4. Register, DR-0063. Replace "without a human on call" with: "without a rota of at least two named humans on call".
5. Register, DR-0024. Replace "gRPC and REST gateway" with: "REST/JSON and Connect gateway; native gRPC is not in the first release". (Also asked by the spec07 record.)
6. Register. Add a row: "DR-00xx | T2 | The `hn-gql/1` profile of ISO GQL. Not written. No GQL claim, endpoint or query code before it is accepted | Specified in 0.1.3.3.9 section 9, DR-0005 items 2 and 3".
7. Register, DR-0007 (or section 3.2 where it says the link protocol is modelled before the format freeze). Add: "The models required before implementation, and what each gates, are the register of 0.1.3.3.9 section 4.9."
8. Section 6. Add: "The scale targets are checked by a cost model and by operation at increasing scale, not by simulation; a 10^4-node simulation tests protocol behavior only (0.1.3.3.9 section 4.8)."

## 6. Decision text

One sentence of section 9 changed. DR-0030 item 4: "Floors only rise, by T3 decision." became "Floors only rise: by T3 decision, or by a security cutoff under `0.1.3.3.13` rule OP-48." The old sentence contradicted section 6.3 item 6 of this document and DR-0062 item 4 of `0.1.3.3.13`. The change is marked under the decision. DR-0002, DR-0005, DR-0026, DR-0027 and DR-0029 are unchanged. Invariants: this document defines no numbered INV; rules U1 to U9, G1 to G7 and C1 to C12 keep their numbers, and G8 is new.

## 7. Size

| | Bytes |
|---|---|
| Before (revision 3) | 98,846 |
| After (revision 4) | 135,640 |

The document grew by 36,794 bytes. The register accounts for it: the two tables it replaced held 30 rows, and it holds 90, because six models, 28 measurements and 26 named tests required by other specifications were not in revision 3. The reductions of section 3 removed less than the register added.
