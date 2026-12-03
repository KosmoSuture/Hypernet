---
ha: "0.1.3.4.5.2"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "complete"
visibility: "public"
---

# Reconciliation 2: `0.1.3.3.2` Link Model

This record covers the reconciliation of `0.1.3.3.2 Link Model` with the other thirteen design documents after the round-three revisions, following `0.1.3.2 - Process/prompts/reconciliation-brief.md`. Only `0.1.3.3.2` was edited. It is now revision 4.

**How it was done, and its limits.**

- The "Changes needed elsewhere" section of all fourteen round-three resolution records was read. Nine address this specification: spec01, spec03, spec04, spec06, spec07 (which notes one disagreement and asks nothing new), spec08, spec09, spec11 and spec12. The records of spec05, spec10, spec13 and the process document address nothing to it.
- The other specifications were being reconciled by other agents at the same time. `0.1.3.3.1`, `0.1.3.3.7`, `0.1.3.3.8`, `0.1.3.3.10`, `0.1.3.3.11`, `0.1.3.3.12` and `0.1.3.3.13` changed while this work was in progress. The points this record relies on in `0.1.3.3.1`, `0.1.3.3.7`, `0.1.3.3.8`, `0.1.3.3.11` and `0.1.3.3.12` were read again after they changed. `0.1.3.3.3`, `0.1.3.3.4`, `0.1.3.3.5` and `0.1.3.3.6` had not changed when this record was written; if their reconcilers later move toward revision 3 of this document, some rows under "Still disagrees" will have crossed in the other direction and need a second look.
- The other specifications were read by section, not in full. Sections read: `0.1.3.3.1` 2.1, 3.2, 3.4.1, 8.3.1, 15; `0.1.3.3.3` 2.3, 2.5.1, 2.5.4 to 2.5.6, 2.6, 6, 6.1, 10.3; `0.1.3.3.4` 2.4, 3.2, 6.3 (all), 6.4, 6.5, 16.1; `0.1.3.3.5` 4.2 (by search); `0.1.3.3.6` 4.2.5, 4.2.6, 9, 9.2, 9.3, 10.7; `0.1.3.3.7` 4.4 and 16.2.1 (by search); `0.1.3.3.8` 3.1 and 3.1.2; `0.1.3.3.11` 3.2; `0.1.3.3.12` 1.1, 1.2, 2.2, OL-39, OL-45, 10.1. A restatement of another owner's mechanism outside what those sections cover may remain.
- Nothing here was model-checked or measured. Open item O1 of the specification stands unchanged.

## 1. Items addressed to this specification

"Adopted" and "declined" are decisions on a mechanism this document owns. "Aligned to owner" means the mechanism is another document's and this text was changed to agree with it.

| # | Source record | Item | Outcome | Section changed | Reason |
|---|---|---|---|---|---|
| 1 | spec01 | Replace DR-0043 with the eight sentences of `0.1.3.3.1` section 15 | Adopted in part | 3, 23 (DR-0043) | The reconciler of `0.1.3.3.1` has since removed that copy and follows this document's limit of 2^48 − 1, so a wholesale replacement would have re-opened the disagreement in the other direction. Three sentences that only the copy held are taken into the decision text: equality of references, when a number is assigned and what `link_seq` exceeds, and no reuse after the object is deleted, restored, redirected, transferred or erased. Declined: 2^64 − 1; and "resolves to the tombstone" after deletion, which is not true of a purged link (the text says it never denotes a different link) |
| 2 | spec01 | Signature formulas as `H_d` over one HN-CBOR-1 item with a field table | Aligned to owner | Introduction ("Conventions") | One rule for the whole document: `H("d" ‖ x)` is `H_d` with the length byte; a formula that joins fields with `‖` signs the array of those fields, and a record with a field table signs its map |
| 3 | spec01 | 4.5 and INV-L19: the capsule path | Aligned to owner | 4.5 rule 7, INV-L19 | A stub from a capsule is materialized only under `0.1.3.3.1` section 8.3.1; loose stubs are hints |
| 4 | spec01 | Section 7: the checker accepts hints from an import and asks the source to re-send | Adopted | 7.2 item 7 | The checker is owned here. A hint materializes nothing and is worked inside the checker budget |
| 5 | spec01 | "The deterministic encoding" means HN-CBOR-1 | Aligned to owner | Introduction | Stated once |
| 6 | spec03 | 4.2: the stub's `type` is the canonical type key, not a host type-table index | Aligned to owner | 4.2 | Revision 3 already used the type address; the dictionary allowance is removed and the size corrected to the owner's 6 to 9 raw bytes |
| 7 | spec03 | 4.3, 10: adopt the clear and sealed key forms and the sealed list; define the acceptance rule and quota subject for sealed stubs; define `hn/sealed-stub/v1` | Aligned to owner (keys); already in revision 3 (rules) | 4.3, 10 | The physical forms are `0.1.3.3.3` section 2.3 and 2.5.5. Acceptance (Z1 to Z5), the charge principal and the domain were defined in revision 3 and stand |
| 8 | spec03 | 11 and 23: two active classes; inbound stubs never inline or packed; packed blocks deferred | Aligned to owner | 11, DR-0014, O4, section 17 | `0.1.3.3.3` section 6 owns the layout |
| 9 | spec03 | 7.2: peer key is the delegated zone; range-based reconciliation, no XOR | Adopted (in revision 3) | none | Already the text |
| 10 | spec03 | Section 9: point "source blocked" at 2.5.6; decide G8 | Adopted in part | 9, 22.3 | The pointer is added and G8 was decided in revision 3 (no host refusal is terminal). The per-link refusal record of tag `0x34` is declined: this document owns refusal records and revision 3 withdrew it because fresh link references could grow it |
| 11 | spec03 | Decide the default proof form and where batch records and trees are stored | Adopted | 4.4 | Direct is the default; batched only within BP1 to BP5; both holders keep the batch record, the target keeping of the tree what BP2 allows |
| 12 | spec03 | Remove the statement that the highest-revision journal departs from the overview | Adopted | 22.2 (O7), 22.3 | Only the equal-revision rule departs |
| 13 | spec04 | Journal record: convergent part and local annotations | Aligned to owner | 4.2, 4.5 | `jpos`, the first-acceptance mark and `unverified` are local annotations. The replicated `accepted` field of revision 3 is withdrawn |
| 14 | spec04 | `PutStub` returns majority receipts that the source verifies before `LinkActive` | Aligned to owner | 6.2 | The receipt is `JournalReceipt` of `0.1.3.3.4` section 6.3.4; this document's own `StubReceipt` is withdrawn. Checks C1 to C5 stay: they are what the primary does |
| 15 | spec04 | INV-L18: two absence reports that are Current and cover `sender_proof`, producing an orphan mark | Declined | 7.3 | The checker's removal rule is owned here. Two reports signed by the source's hosts would let those hosts hide an owner's backlink. Removal needs evidence against owner-signed state. The Current and covering conditions are taken into evidence part E1 |
| 16 | spec04 | A put with a presence report restores at the same revision | Adopted in substance (in revision 3) | none | S19a: a statement at the same revision committed later than the evidence position replaces the marker |
| 17 | spec04 | The revision floor is permanent | Declined | 6.3 | See "Still disagrees" 1 |
| 18 | spec04 | Row E2: a refusal or withdrawal makes an active stub inactive | Adopted (in revision 3) | 11.1 | S17 and INV-L19 already say it; counts now cite the effective-state table |
| 19 | spec04 | With `0.1.3.3.3`: one peer key and one method (G13) | Adopted (in revision 3) | none | As item 9 |
| 20 | spec06 | A sealed stub's type hidden by default, or record the disagreement | Aligned to owner | 2 (`sealed_type`), 10, 22.1 (Q6), DR-0009 | See section 2 below |
| 21 | spec06 | Confirm the signature domain of the "target saturated" record | Adopted | 9 | `hn/link-refusal/v1`, kind `target_saturated` |
| 22 | spec06 | Remove the blinded-source form | Aligned to owner | 10, DR-0009 | No alias design exists. Also removed: `clear` for a non-public link on trusted hosts, which `0.1.3.3.6` section 9.2 rule 1 excludes |
| 23 | spec06 | Point 4.4 at its 4.2.5 and section 14 at its 4.2.6 | Adopted | 4.4 check 3, 14 | Also taken from 4.2.5: a tombstone narrows and needs only a verified view |
| 24 | spec06 | State that an erased object's attached inbound stubs are deleted with it | Adopted | 14 | "Erase B" now lists what is deleted |
| 25 | spec07 | Nothing new; notes the sealed-type disagreement | Aligned to owner | as item 20 | — |
| 26 | spec08 | 4.2, 4.4: carry bounds BP1 to BP5 | Aligned to owner | 4.4 | By reference, with the refusal of a batched stub that breaks BP3 |
| 27 | spec08 | Correct the "40 to 60 bytes" sentence | Adopted | 4.2 | Now conditional on leaves per range |
| 28 | spec08 | Decide the post-quantum case of one leaf per range (OE5) | Declined to decide | 22.2 (O11) | It cannot be settled by writing. Declared as an open item with what would settle it |
| 29 | spec09 | INV-L12: limit it to the identifying fields | Adopted | 13, 21 | Receipts, acceptance marks and host refusals name replicas and ranges |
| 30 | spec11 | Stubs beyond the free amounts are admitted by a voucher; redemption in the acceptance rule and journal record | Aligned to owner | 4.5, 6.2, 6.3 check 5, 9, DR-0008 | Payment is owned by `0.1.3.3.11` |
| 31 | spec11 | The non-vetoable type's budget cannot be charged to the linker | Aligned to owner | 8.2 | "Falls on the linker" is withdrawn |
| 32 | spec11 | Add OM10 to O6 | Adopted | 22.2 | Condition (e) |
| 33 | spec12 | The type property `on_owner_change`, its three values and which types use which | Adopted | 2 (table, rule T6), INV-L22, DR-0007 | Link types are owned here; the meaning of the values is referenced to `0.1.3.3.12` section 2.2 |
| 34 | spec12 | The source's ownership epoch in a statement, the target's in a consent | Adopted | 4.4 (key 15), 8 (key 7), DR-0006 | — |
| 35 | spec12 | Mode `owner_changed` for the object-level and prefix record | Adopted | 14, 6.6 (P30, S24) | With `new_epoch` |
| 36 | spec12 | Counts per ownership epoch | Adopted | 8.3, 11.1 | For types whose `on_owner_change` is not `keep` |
| 37 | spec12 | The dormant list for stubs with an unreachable primary | Adopted | 7.3, 6.6 (S20b), 4.5, INV-L18, O12 | Made a journal operation so that every replica holds the same list and counts. The reconciler of `0.1.3.3.12` has since restated OL-45 as a proposal to this document; it is accepted |
| 38 | spec12 | The query flag | Adopted | 15 | `include_dormant` |

Totals: 21 adopted, 3 declined, 14 aligned to owner.

## 2. The two items the task named

**`on_owner_change` and the ownership-epoch fields (`0.1.3.3.12`).** Added: the type property and rule T6 (section 2); `src_epoch` as key 15 of the link statement (4.4); `tgt_epoch` as key 7 of the consent record (8); mode `owner_changed` and `new_epoch` in the object-level record (14); a short section 8.3 that references `0.1.3.3.12` section 2.2 for the reading rule and does not restate it; transition rows P30 and S24. No text changed in `0.1.3.3.12`.

**Whether a sealed stub shows its link type by default.** Settled in favour of `0.1.3.3.6`: hidden by default. The reason is the ownership table: this document owns the stub and its format, and `0.1.3.3.6` owns what each party may learn, and whether a host sees the type is a question of what a host learns. **The text that changed is in `0.1.3.3.2` only:** the `sealed_type` row of section 2 (values now `hidden, clear`, default `hidden`); the mode table, the `type` row of the envelope, the "what still leaks" bullet and the physical-key bullet of section 10; the Q6 row of 22.1; and the sentence in DR-0009, which now reads "A sealed stub hides the source object from the target's host and, unless the type declares that its sealed stubs carry the type in clear, the link type." `0.1.3.3.6` section 9.2 rule 3 needs one edit by its own author: remove the sentence that says the two documents disagree.

## 3. Reduced to references

| Was restated here | Now a reference to |
|---|---|
| The receipt format and its domain (`StubReceipt`, 6.2) | `0.1.3.3.4` section 6.3.4, `JournalReceipt` |
| The two-phase table for changing which detached range holds which keys (prepare, seal, transfer, activate, retire), its rollback rule, and the `detached` table inside the placement record (11.4) | `0.1.3.3.4` section 2.4 (detached index, `DetachIntent`, seal, `Abandon` and `Cancel`); `0.1.3.3.5` section 4.2 (`detached_ref`) |
| The inbound recency index: key, lifecycle, rebuild, write pattern, cost (11.2) | `0.1.3.3.3` section 2.6 |
| The three degree tiers with their thresholds, for both directions (11) | `0.1.3.3.3` sections 6 and 6.1 |
| The read-atomic (RAMP-style) write and read rounds (16) | `0.1.3.3.4` section 6.4 |
| What a host learns from a sealed stub (10) | `0.1.3.3.6` sections 9 and 9.2 |
| The freshness criteria for a key-history view (4.4) and for a source checkpoint used as evidence (7.3, E1) | `0.1.3.3.6` section 4.2.5; `0.1.3.3.4` section 3.5.3, rules F1 to F5 |
| How a record is verified after its signer's key history has ended (14) | `0.1.3.3.6` section 4.2.6 |
| The physical key of a stub and of a sealed stub (4.2, 4.3, 10) | `0.1.3.3.3` sections 2.3 and 2.5.5 |
| The residual schedule as a whole (14); the link lines stay here | `0.1.3.3.12` section 10.1 |
| Paying for stubs over the free budgets (9, 8.2) | `0.1.3.3.11` section 3.2 |
| Batched-proof sizes and limits (4.2, 4.4) | `0.1.3.3.8` section 3.1.2 |
| The status of each change revision 3 asked of another document (22.3) | Section 5 of this record |

## 4. Still disagrees

Each row gives both positions. The owner named is from the brief's table.

| # | Subject | `0.1.3.3.2` says | The other document says | Owner |
|---|---|---|---|---|
| 1 | **Tombstone retention** | A tombstone is kept H + Δ (30 days and 10 minutes, proposed) and then dropped by a journal operation at a quorum-signed checkpoint; statements carry a deadline, so nothing older can still be accepted (6.3, INV-L17) | `0.1.3.3.4` section 6.3.6 and INV-RX9: the revision survives as a **floor** for the life of the target object. Its open item OI-5 names this document's rule as the fallback. `0.1.3.3.12` section 10.1 tells an erased person the record naming both addresses is kept "for the retention horizon of `0.1.3.3.2` section 6.3" | Disputed: the stub rule and state machine are here, journal retention is `0.1.3.3.4`'s. Not picked silently: this document keeps the bounded rule because a permanent floor contradicts the erasure residual. **Needs a decision** |
| 2 | Equal revision, different statements | A conflict: both kept as evidence, the link hidden, cleared only by a higher revision (4.5, INV-L21) | `0.1.3.3.4` section 6.3.4: tombstone over stub, then position, then larger hash. `0.1.3.3.3` INV-J2: a tombstone replaces a stub at an equal revision | Here (link state machine); `0.1.3.3.4` for the convergence function |
| 3 | What removes a stub whose primary is gone | Non-membership evidence against owner-signed state; a host's report marks it `unverified` only (7.3, INV-L18) | `0.1.3.3.4` section 6.3.7 and INV-RX12: an orphan mark on two usable host-signed absence reports | Here (checker) |
| 4 | The receipt | Must bind the statement hash and distinguish a conflict (6.2) | `0.1.3.3.4`: binds `kind` and the hash of the convergent part, domain `hn/journal-receipt/v1`. `0.1.3.3.6` section 10.7 registers `hn/stub-receipt/v1` with the revision-3 fields | `0.1.3.3.4`; the two other owners disagree with each other on the name |
| 5 | `journal_digest` | The audit read needs proofs that one link key is or is not in the journal (7.2 item 5) | `0.1.3.3.4` section 3.2: a set fingerprint, which gives no such proof. `0.1.3.3.1` asked for the same change | `0.1.3.3.4` |
| 6 | Acceptance checks | Clock check, block check, object-record check, deadline, order bound, voucher (6.3 checks 0 to 7) | `0.1.3.3.4` section 6.3.3 has A1 to A7 without them, and `0.1.3.3.3` asks it for the order bound | `0.1.3.3.4` for the replica's rule; the content of the checks is here |
| 7 | Per-link refusal records | None stored at the target; one "source blocked" record per principal, 1 hour doubling to 30 days, 16 KiB per target object (9; `0.1.3.3.6` section 9.3 agrees) | `0.1.3.3.3` section 2.5.6: a refusal record per link (tag `0x34`), at most 16 per subject, 10 minutes doubling to 24 hours, 1 MiB per range | Here for the record; `0.1.3.3.3` for storage |
| 8 | Storage records missing in `0.1.3.3.3` | Object-level record, reply, conflict, `absent` marker, sealed verdict and charge principal, dormant list (4.3) | Not present | `0.1.3.3.3` |
| 9 | Sealed stub details | The one-time signature covers target, type, times and state class; a sealed stub is uncounted and unserved until the owner's verdict (10, INV-L25) | `0.1.3.3.3` section 2.5.5: signature over identifier, revision, kind and ciphertext hash; "the head counts sealed stubs like any others"; the owner "removes the stub if it fails" | Here |
| 10 | Recency index budget | Keyed by `order`, 12 to 20 bytes (11.2, following `0.1.3.3.3`) | `0.1.3.3.8` B-REST-17: keyed by the acceptance mark, 20 to 28 bytes, following revision 3 of this document | `0.1.3.3.3` |
| 11 | Clock allowance | Δ = 10 minutes (6.3) | `0.1.3.3.3` section 2.6: S = 5 minutes for the order bound | One parameter is wanted; neither is measured |
| 12 | `on_owner_change` for a non-vetoable type with `consent: source` | Rule T5 allows it and rule T6 gives it `keep` | `0.1.3.3.12` section 2.2: `keep` only with `consent: none`, and also "a type with `target_veto: none` uses `keep`" | `0.1.3.3.12` |
| 13 | Field name | `detached_epoch` in `PutStub` | `0.1.3.3.7` sections 4.4 and 16: `parent_epoch` | `0.1.3.3.7` for the wire; the rename follows `0.1.3.3.4` |
| 14 | Where dormant stubs are kept | A replicated state of the stub record (7.3) | `0.1.3.3.12` OL-45 (as a proposal): "in packed form on cold storage"; `0.1.3.3.3` says inbound stubs are never packed | `0.1.3.3.3` |

## 5. What became of the changes revision 3 asked of other documents

| Document | Asked by revision 3 | State when this record was written |
|---|---|---|
| `0.1.3.3.1` | Proof of absence by sequence number; limits of `LINKSEQ` and `rev`; `@vN` excluded from canonical bytes | All made (its 2.1 and 3.4.1). Proof bytes wait on its tree-node format, its O-3. Its copy of DR-0043 is removed |
| `0.1.3.3.3` | Type address in the stub key; withdraw `0x34`; records for block, object-level, reply and sealed stubs; `stmt_hash`, `src_pos`; kinds `conflict` and `absent`; `inrec` by the acceptance mark; batch records as journal state | Type key and sealed-form locator made. `inrec` kept by `order`; this document now follows. The rest not made |
| `0.1.3.3.4` | The checks of 6.3; the merge rule; majority receipts; a `journal_digest` with proofs; H + Δ retention; evidence in place of absence reports; the cap at `LinkDecision`; the table-change protocol | Majority receipts and the detach protocol made in its own form; followed here. The rest not made. It was revised at the same time as revision 3 and could not see it |
| `0.1.3.3.5` | A version for the `detached` table; the delegated zone as the checker's peer key | Made, as `detached_ref` and `detached_epoch` |
| `0.1.3.3.6` | Domain strings; freshness bound; "revoked as compromised"; records after a key history ends; what a host learns from a sealed stub | All made |
| `0.1.3.3.7` | `conflict`, `retry_later(clock)`; the certificate; `parent_epoch`; wire forms; `count_unavailable` | Made |
| `0.1.3.3.8` | Stub size; recency index; certificate size; many-peer workload | Made; the recency row now needs to go back (row 10 above) |
| `0.1.3.3.11` | Charging linkers; reply room | Answered: no charge between operators; vouchers; OM10 |
| `0.1.3.3.12` | Residual-schedule lines; takedown distinct from veto | Made |

## 6. Changes for the overview

Exact sentences in `0.1.3.3.0 Architecture Overview.md`, which only its author edits.

1. Section 3.2, link-proof bullet. Now: "a signature by the primary side over the link id, type, both addresses and a revision number." Change to: "a signature by the primary side over a link statement that names the link id, type, both addresses, a revision number, a signing time, a deadline, a position in the source owner's key history and the source's ownership epoch."
2. Section 3.2, repair bullet. Now: "On the target side, the checker verifies stubs against their primaries and drops those whose primary is gone." Change to: "On the target side, the checker verifies stubs against their primaries. It removes a stub only on a record signed by an owner, or on proof against the source owner's signed state that the link is gone; a host's word removes nothing." (`0.1.3.3.4` asks for different words for the same sentence: "marks them orphaned on Current, covering absence reports". See "Still disagrees" 3.)
3. Section 3.2, stub-journal bullet. Now: "for one link the highest revision wins, and a deletion beats a write of the same revision." Change to: "for one link the highest revision wins; there is one signed statement per revision, and two different statements at one revision are a conflict that hides the link until a higher revision arrives."
4. Same bullet. Now: "an entry is acknowledged only when a majority of that set holds it durably". Add: ", and the acknowledgement carries that majority's signed receipts, which the source verifies".
5. Section 3.2, private-links bullet. Now: "An encrypted stub still shows the host that a link exists and when it was made." Change to: "An encrypted stub still shows the host that a link exists, which zone sent it, when it arrived and its padded size. It hides the link type unless the type declares otherwise."
6. Section 3.2, hub bullet. Now: "the parent range's signed placement record lists their identifiers and key boundaries". Change to: "the parent range's detached index, a separately signed record that its placement record refers to, lists their identifiers and key boundaries".
7. Register, DR-0007. Remove "; atomic visibility is opt-in" (also asked by `0.1.3.3.4`).
8. Register, DR-0014. Now: "Degree-adaptive adjacency: inline, then spill per type and direction, with stored counts". Change to: "Degree-adaptive adjacency: outbound links inline, then one key per link; inbound stubs always one key per link; stored counts".
9. Whether item 3 of the stub-journal bullet should also say how long a deletion is remembered depends on "Still disagrees" 1, which is not settled.

## 7. Size

| | Bytes |
|---|---|
| Before (revision 3) | 177,580 |
| After (revision 4) | 198,570 |

The specification grew by 20,990 bytes (11.8%). Text removed as restatement: the two-phase table and its bullets in 11.4, the recency-index bullets in 11.2, the RAMP description in section 16, the receipt formula in 6.2 and the two status tables of 22.3. Text added: the ownership-change fields, rule and section 8.3; the dormant list; vouchers; the capsule path and checker hints; the batched-proof bounds; the revision note; and, at each place where revision 3 said something that is now withdrawn, one sentence naming it as withdrawn, which is the document's standing convention. The additions asked for by other documents are larger than the duplication removed. A further reduction would need the open disagreements in section 4 settled, since sections 4.5, 6.3 and 7.3 still carry rules that `0.1.3.3.4` also states differently.
