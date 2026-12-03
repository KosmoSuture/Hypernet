---
ha: "0.1.3.4.5.5"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "complete"
visibility: "public"
---

# Reconciliation 2: 0.1.3.3.5 Resolution and Control Plane

This record covers one specification, `0.1.3.3 - Design/0.1.3.3.5 Resolution and Control Plane.md`, taken from revision 3 to revision 4 under the brief `0.1.3.2 - Process/prompts/reconciliation-brief.md`. Only that file and this record were edited. No model was run and nothing was measured.

## 1. How the work was done, and its limits

- The specification was read in full. The "Changes needed elsewhere" section of all fourteen round-three resolution records was read; twelve address this specification (spec01 to spec04, spec06, spec07, spec09 to spec13, and its own record, which lists three disagreements with `0.1.3.3.4`). The process record and spec08 address nothing to it.
- The other specifications were read by section, at the places each item pointed to, and not in full. A restatement of another owner's mechanism outside those places may remain.
- **The other specifications were being reconciled at the same time.** `0.1.3.3.4` and `0.1.3.3.6` changed while this one was being edited: both adopted revision 3 of this document on succession, the per-zone anchor, `cut`, the anchor-binding event and the standby takeover. This specification was first aligned to their revision 3 texts and then realigned to their revision 4 texts. The reconciliation records of `0.1.3.3.4`, `0.1.3.3.6`, `0.1.3.3.3` and `0.1.3.3.12` did not exist when this record was written, so anything those records ask of this document has not been seen. Section 4 says which rows crossed.
- The arithmetic was redone by hand and each sum is written where it stands. Nobody checked it.

## 2. Items addressed to this specification

"Adopted" and "declined" are decisions on a mechanism this specification owns. "Aligned" means the mechanism belongs to another document and this text was changed to agree with it.

| # | Source record | Item | Outcome | Section changed | Reason |
|---|---|---|---|---|---|
| 1 | spec01 | Allocation of the next child number becomes the first-manifest rule and the tail range | Aligned | 3.3 item 2, 3.5 | `0.1.3.3.1` section 2.4 owns it. The text now references it and no longer says allocation is a write to the parent zone |
| 2 | spec01 | At most 4 redirects, one error `REDIRECT_LIMIT`, `NOT_FOUND` for an ungranted hop | Aligned | 6.3, 1.1 (`MAX_REDIRECTS`), 13 | One limit, prefix-level and object-level redirects counted together. Revision 3 followed a prefix redirect once |
| 3 | spec01 | Canonical scheme `hml://` | Aligned | 1, term "Address" | Resolution acts on the canonical key; the written form is referenced |
| 4 | spec02 | A version for the `detached` table | Aligned | 4.2, `detached_ref` | The table is the detached index of `0.1.3.3.4` section 2.4; its version is `detached_epoch`, which `detached_ref` carries |
| 5 | spec02 | A prepared range activates only on the parent record that lists it | Aligned | 4.3.1 rule S8 | Revision 3 said a detached range falls under the closing-entry rules. `0.1.3.3.4` section 2.4 creates it with no entry in the parent's log, on a bundle that carries the index listing it. S8 now says so, and says that two bundles for one `detached_epoch` are detected, not prevented |
| 6 | spec02 | The delegated zone as the checker's peer key | Adopted | 1, term "Zone" | One sentence; the zone is this document's unit |
| 7 | spec03 | A declared failure domain per `cold` replica, and an `fd_rule` | Adopted in another form | 4.2, `standing_refs`, `constraints` | The record cites each counted replica's signed failure-domain commitment by hash. It does not copy operator, site and provider: the commitment already states them (`0.1.3.3.4` section 10.3, K2), the record must stay bounded, and a gated record should not carry operator names. `fd_rule` is part of the policy that `constraints` commits to |
| 8 | spec03 | A limit profile in `constraints` | Adopted | 4.2, `constraints` | The policy the field commits to names the profile |
| 9 | spec03 | Detached boundary bytes follow the stored key | Aligned | 4.2, "Stub-key bounds" | `0.1.3.3.3` section 2.3 owns the key form. This document's own form, three bytes shorter, is withdrawn. Longest bound 83 bytes, was 80 |
| 10 | spec04 | Detached list out of the record; lineage; sizes | Adopted | 4.2 | Done in revision 3. Sizes recomputed again in revision 4 |
| 11 | spec04 | The authority signs the epoch that changes the signer; how a standby delegation comes into force | Adopted | 4.6 rule 3 | Done in revision 3; case (c) now refers to the takeover protocol of `0.1.3.3.10` section 13.1 |
| 12 | spec04 | The stapled proof carries the anchored tuple; terminal entries; batched updates | Adopted | 4.7.1 | Done in revision 3 (check C5, rule W1, rule A3) |
| 13 | spec04 | F4 without the chain, F5 and the anchor grace wherever the client rule is restated | Aligned | 4.7, 7.9 | The restated table is replaced by a reference to `0.1.3.3.4` sections 3.5.3 and 3.5.4 |
| 14 | spec06 | The coalesced salt-rotation rule | Adopted | 4.7.1, 1.1, DR-0016 item 5(f) | On the merits: rotation at every departure let a party that takes and drops `resolve` grants force a new map entry each time, and creations are limited to a tenth of the shard cap. Applied to the per-zone binding. See section 4 row 3: `0.1.3.3.6` withdrew the rule while this was being adopted |
| 15 | spec06 | The unanchored rule "as above" | Aligned | 7.9, DR-0017 item 5 | The rule is referenced from `0.1.3.3.4` section 3.5.1, and the narrowing lists from `0.1.3.3.6` DR-0035 item 5 |
| 16 | spec06 | The placement record carries the hash of a class O enrolment and cannot label class O without it | Adopted | 4.2, `standing_refs`, "Host trust class" | INV-32 of `0.1.3.3.6`. The class names are now O, C and U |
| 17 | spec06 | The key transparency log as a map: structure, sharding, witness load, sizing in 11.4 | Adopted in part | 11.4 | Witness load and sizing are added, because witnesses are this document's. Structure and sharding are declined: `0.1.3.3.6` owns that log and has defined its structure (its section 4.2.3); the shard count is its open item O-4 |
| 18 | spec06 | Delegation records signed under a voided event are void | Adopted | 3.6 step 3 | |
| 19 | spec07 | Section 10.2 and the DR-0025 paragraph follow its new items; the anchor proof is published per range | Aligned | 10.2, 17, 4.7.1 | The paragraph cites items 1 to 7 of revision 3 of `0.1.3.3.7` and no longer asks for a wording change that has been made |
| 20 | spec07 | Confirm that static publication requires an `open` range | Adopted | 10.2, 17 | Confirmed: a reader needs the placement record and the binding |
| 21 | spec07 | Adopt or correct air-gap rules A1 to A9 | Adopted, with one correction | 8.4 | A site's local witnesses do not meet the independence rule of section 7.7, so what rests on them is labelled *locally witnessed* |
| 22 | spec09 | Adopt or correct model MA and its properties | Adopted, with corrections | 18.1, OI-1 | One entry per zone, not per range; binding rotation, not salt rotation. Its three properties are adopted and two are added |
| 23 | spec09 | Gated resolution is the stated way to find a node that can run a query | Adopted | 4.2, "Host trust class" | |
| 24 | spec09 | Publish the resolution cost model that M6 checks | Adopted | 11.5 | The model is sections 11.2 and 11.5; its assumed inputs are listed |
| 25 | spec10 | Voters commit a core change under a delegation only with evidence E1, E2 or E3 | Aligned | 4.3.1 rule S2, 4.6 rule 4 | Referenced from `0.1.3.3.10` section 5.4 |
| 26 | spec10 | `silence_timeout` 300 seconds | Aligned | 4.6 table | |
| 27 | spec10 | Case (c): silence votes that follow a takeover request | Aligned | 4.6 rule 3 | Revision 3 said "the voters' own observation" |
| 28 | spec10 | The standby delegation is a stewardship grant for term + 1 with its own validity | Aligned | 4.6 table | |
| 29 | spec10 | "Different" records means different bytes | Adopted | INV-CP14, 4.6 rule 6, DR-0016 item 3 | |
| 30 | spec10 | The DR-0046 item numbers have changed | Aligned | 17 | The binding table uses items 2, 3, 4, 8, 9 and 10, 15 and 16, 18, 21 |
| 31 | spec10 | Cite its section 3.3 for when a Librarian holds `primary` | Adopted | 4.7.1, writer table | |
| 32 | spec11 | A witnessed entry for timestamping an audit response | Adopted | 4.7.2 rule H7 | A leaf in the host's own history batch; no new log entry kind and no cost to witnesses |
| 33 | spec11 | The beacon as a defined checkpoint value, with a stage 0 statement | Adopted | 7.2 | The text also says what witnessing does not prevent: an operator choosing among checkpoints |
| 34 | spec11 | Enrolment records in an operator's key history | Declined | none | Key events are owned by `0.1.3.3.6` section 4.2. The request belongs there |
| 35 | spec11 | Operator, control group, site and region per counted replica in the placement record | Declined as fields | 4.2 | Region is already a field. The other three are in the failure-domain commitment, which the record now cites by hash (row 7) |
| 36 | spec12 | DR-0044 item 1 and section 8.2: a change of `child_pid` with the child's signature takes effect only as the commit of a matured transfer | Adopted | 8.2, 3.2, INV-CP10, DR-0044 item 1 | Revision 3 made every co-signed change effective on inclusion, so one stolen signing key could hand a prefix away at once |
| 37 | spec12 | A `reason` on a contested change of `child_pid` | Adopted | 3.2, 8.2, DR-0044 item 2 | One byte |
| 38 | spec12 | The ownership epoch in delegation and placement records | Adopted | 3.2, 4.2 (`own_epoch`) | Eight bytes in each; every size that depends on them is recomputed |
| 39 | spec12 | A fourth case of section 4.6 rule 3: change of signer at a transfer | Adopted | 4.6 rule 3 case (d), 4.3.1 rule S2 | |
| 40 | spec13 | A capability attestation in the node certificate; the supported set in signed release metadata | Declined | 5.2 (a pointer) | The node certificate is specified in `0.1.3.3.6` section 4.6 and release metadata in its section 17 and in `0.1.3.3.13` |
| 41 | spec13 | A report format and a trust-report endpoint for split-view evidence; a node that receives a conflicting view reports it | Adopted in part | 7.8 item 7 | The duty and the content of a report are defined. The endpoint's address and wire form are left to `0.1.3.3.7` and `0.1.3.3.13` |
| 42 | spec13 | Cite OP-58 for the recovery-set and `resolve` ceremonies | Adopted | 8.5, OI-8 | |
| 43 | spec05 (own record, section 8) | Three disagreements with `0.1.3.3.4`: how a range becomes unanchored; condition U1; the per-range wording of the anchor | Closed by `0.1.3.3.4` revision 4 | 4.3.1, 4.7, 7.9, 7.10 | That document now follows this one on all three. Section 7.10 item 2 quotes its U1, with the two limits it added |
| 44 | spec10 reconciliation, D5 | The replacement host set is named by the grant, not by the policy | Aligned | 4.6 rule 4 | `0.1.3.3.10` section 4.2 and `0.1.3.3.6` section 6.2 |
| 45 | spec13 reconciliation, row 4 | Reads after the anchor grace during a log outage | Aligned | 7.9 | `0.1.3.3.4` section 3.5.3: *unverifiable*. Revision 3 said stale by a known age for 24 hours |
| 46 | spec09 reconciliation, row 1 | When the formats freeze | Aligned | 18.1 (OI-1, OI-5, OI-13, OI-16) | `0.1.3.3.9` owns milestones: M4 and M2, not M1 |
| 47 | Number check against `0.1.3.3.6` | Key event size; signature sizes | Aligned | 3.2, 4.8, 6.2, 11.2, 11.4, 11.5 | See section 5 |

Totals: 25 adopted (four of them in part or in another form), 3 declined, 19 aligned.

## 3. Reduced to references

| What was restated here | Now a reference to |
|---|---|
| The table of client states and checks (rules F1 to F5, the anchor grace, the three outcomes) in 4.7, and the paragraph of shared terms and numbers | `0.1.3.3.4` sections 3.5.3, 3.5.4 and 3.5.1 |
| The replica-role table in 4.2 | `0.1.3.3.4` section 7. Kept: where each role is listed in the record |
| The byte form of a stub-key boundary in 4.2 | `0.1.3.3.3` section 2.3 |
| The discussion of how detached ranges are partitioned in 4.2 | `0.1.3.3.4` OI-14 and gap G4; OI-11 here. Kept: the recommendation, in one sentence |
| The unanchored rule quoted in 7.9, and conditions U1 to U4 quoted in 7.10 | `0.1.3.3.4` section 3.5.1; `0.1.3.3.6` DR-0035 item 5 |
| How a verifier obtains and accepts key events, and the activation rules of a rotation, in 3.2 and 3.6 | `0.1.3.3.6` sections 4.2 to 4.2.5, INV-33, INV-34 |
| The allocation rule in 3.3 and 3.5 | `0.1.3.3.1` section 2.4 |
| The evidence for a standby takeover and the meaning of `successor_key` and `silence_timeout` in 4.6 | `0.1.3.3.10` sections 4.2, 5.4 and 13.1 |
| The static read path in 10.2 and the DR-0025 paragraph | `0.1.3.3.7` section 9 and its DR-0025 |
| What a relay may forward and the hole-punching figures in 10.3 | `0.1.3.3.7` sections 14.3 and 14.2 |
| The ceremonies named in 8.5 | `0.1.3.3.13` OP-58 |
| Appendix A, the superseded per-range anchor text (about 22 kB) | The round-three snapshot, `0.1.3.4 - Decisions/snapshots/round3/0.1.3.3.5 Resolution and Control Plane.md`, sections 4.7 and 4.7.1 |
| The anchoring and witness arithmetic repeated in 11.4 and 7.6 | Section 4.7.3 of the same document |
| The revision notes for revision 2, Consistency Pass 1 and Gap Closure 1, most of the revision 3 note, and about twenty asides of the form "revision 2 said" | `Consistency Pass 1.md`, `round3-resolutions/spec05 resolution.md`, and the snapshot |

Not reduced, on purpose. `AnchorCommit` is stated in 4.7.1 and in `0.1.3.3.4` section 3.5.1, identically; this document owns anchoring and keeps it. Section 14 lists what each party learns during resolution; `0.1.3.3.6` section 9.1 owns the general table, and this one holds only the resolution-specific rows. Section 4.6 keeps the fields of the stewardship grant that a resolver checks, with their sizes, as `0.1.3.3.10` section 4.2 expects.

## 4. Still disagrees

| # | Subject | This specification | The other document | Status |
|---|---|---|---|---|
| 1 | **Signatures on delegation and placement records** | One 64-byte Ed25519 signature per record. Post-quantum protection comes from the hybrid-signed checkpoint that commits to the record (3.2, 11.4) | `0.1.3.3.6` DR-0022 item 7 and its suite table: dual signatures (Ed25519 and ML-DSA-65, 3,309 bytes) on long-lived records from launch, naming delegations and placement; dual signatures on checkpoints only later | **The two owners disagree**: `0.1.3.3.6` owns the suite and this document the record formats. Not chosen here. With dual signatures a placement record is about 3.9 kB and the response ladder does not hold. Stated in 3.2; open item OI-16 |
| 2 | Size of the placement record | 640, 672, 956 and 2,836 bytes, after `own_epoch` and `standing_refs` | `0.1.3.3.4` section 2.1: 632 and 2,300. `0.1.3.3.8` B-REST-23: 632, 664, 948 and 2,300. Both were aligned to revision 3 of this document while this revision changed the numbers | Crossed. This document owns the number; the others need the new figures |
| 3 | Binding rotation | Coalesced: once per 24 hours, at most 4 urgent rotations per zone per 24 hours (4.7.1) | `0.1.3.3.6` section 10.3, DR-0035 item 7, open item O-5, residual risk 30: rotation at every revocation or lapse, and its reviewer A's objection R10 recorded as not met | Crossed. `0.1.3.3.6` proposed the coalesced rule, then withdrew it in deference to this document while this document adopted it. This document owns the rule; `0.1.3.3.6` needs to take it back |
| 4 | Key events in a `RESOLVE` answer | Named by a 40-byte reference and fetched as a static file (4.8 rule 6), because an event is 3.5 to 5.5 kB | `0.1.3.3.7` sections 4.4 and 16.4 describe the resolution bundle and the cold-resolve budget without a key-event reference or a static path for key events. `0.1.3.3.6` sections 4.2.3 and 4.2.5 do not say how many events a client needs to accept a key named this way | New in this revision. Open item OI-17 |
| 5 | Moved notices followed for one request | At most two (INV-CP9) | `0.1.3.3.8` B-RT-15 and overview section 5.1: one. `0.1.3.3.7` and `0.1.3.3.13` now follow INV-CP9 | This document owns resolution. Two is needed when a range moves twice inside the 25 hours for which a placement record may be used |
| 6 | Where failure domains are declared | In the failure-domain commitment, cited from the placement record by hash | `0.1.3.3.3` section 11.2: every `cold` replica named in a descriptor "carries a declared failure domain". `0.1.3.3.11` section 4.1: the placement test reads operator, control group and site from the placement record | Declined as fields (rows 7 and 35). The test still works: voters hold the commitments the record cites |
| 7 | Capability attestation in the node certificate | Not defined here; pointed to `0.1.3.3.6` section 4.6 | `0.1.3.3.13` relies on it (OP-20, OP-48, OP-49) and asked this document for it | Belongs to `0.1.3.3.6`, which has not been checked for it |
| 8 | Trust-report endpoint | The report and the duty to send it are defined (7.8 item 7) | `0.1.3.3.13` OP-45 requires an endpoint per log operator; no document gives its wire form | Wire form is for `0.1.3.3.7` |
| 9 | Detached-range activation | A detached range's first epoch is not protected against a signer that signs two bundles; it is detected (4.3.1 rule S8) | `0.1.3.3.4` section 2.4 and INV-G2 say the same. `0.1.3.3.9` model MA does not yet carry the property | Not a disagreement between texts. An unclosed gap, declared in OI-1 |

Closed since revision 3, and no longer disagreements: all three points with `0.1.3.3.4`; `cut` and the anchor-binding event in `0.1.3.3.6`; the unanchored rule's wording in `0.1.3.3.6`.

## 5. Numbers checked against their owners

| Number | Owner | Result |
|---|---|---|
| Anchor bound 5 minutes; history-anchor interval 60 seconds | This document, by the shared-parameter table of `0.1.3.3.4` section 3.5.1 | Agree |
| Checkpoint validity, clock tolerance, anchor grace 1 hour | `0.1.3.3.4` | Referenced, not restated |
| Unanchored limits 1 hour and 24 hours | Shared with `0.1.3.3.4` and `0.1.3.3.6` | Agree |
| Witness quorums 2 of 3, 3 of 5, 5 of 9; witness-set delay 30 days | `0.1.3.3.6` DR-0035 | Agree |
| Root 5 of 7, recovery set 4 of 6, 30 days, 72 hours | This document; `0.1.3.3.13` section 7.1 | Agree |
| `silence_timeout` | `0.1.3.3.10` | Now stated: default 300, permitted 60 to 900 |
| `TRANSFER_DELAY` 72 hours of log uptime | `0.1.3.3.12` | Referenced |
| Signature sizes | `0.1.3.3.6` DR-0022 | **Corrected.** Revision 3 used ML-DSA-44 at 2,420 bytes. The suite is ML-DSA-65 at 3,309. A co-signed checkpoint is about 13.6 kB at stage 2 and 20.3 kB at stage 3, not 10 and 15 |
| Key event size | `0.1.3.3.6` section 4.2.1 | **Corrected.** Revision 3 assumed 200 bytes and stapled the event. The owner estimates 3.5 to 5.5 kB. Events now travel by reference, and every response-size table is recomputed |
| Key-transparency log bytes | `0.1.3.3.6` section 4.2.3 | Corrected: 32-byte values, 8.8 GB a day of map entries, not 41 GB |
| Checkpoint traffic | This document | An internal error fixed: 5,120 shards, not 2,560 |
| Placement changes per second | This document | An internal inconsistency fixed: section 11.3 used 10^11 ranges and section 4.7.3 used 10^12. Both are now shown |
| Format-freeze milestones | `0.1.3.3.9` | Corrected to M4 and M2 |
| DR-0046 item numbers | `0.1.3.3.10` section 19 | Corrected |

**A consequence that the founder and the panel should see.** With key events at their owner's size, a cold lookup above the account cut costs a 384-byte answer and, where the client has no current key event for the account, a 5.5 kB static fetch. Revision 3 kept the query path primary over static tiles on bandwidth grounds, 12 GB/s against 184 GB/s at full scale. If most cold lookups need the key event, the query path costs about 9 GB/s of answers plus up to 127 GB/s of key-event fetches, which is the same order as tiles. Rebuttal 2 of the round-three resolution record ("tiles first") rested on the old figure and is weaker than it was. Section 11.2 says so; open question 8 and open item OI-17 carry it.

## 6. Changes for the overview

The overview is `0.1.3.3.0 Architecture Overview.md`. Each change gives the sentence as it stands and the sentence proposed.

1. **Section 3.3, "Freshness has a stated bound".** Stands: "The anchor is held in a witnessed map of blinded commitments, one current entry per range, so the proof also shows that no later anchor exists and a range with no changes need not be anchored again. Only the range's current placement signer can update its entry." Proposed: "The anchor is held in a witnessed map of blinded commitments with one entry per zone, which holds one leaf per range, so the proof also shows that no later placement exists and a range with no changes need not be anchored again. Only the zone's anchor writer, a steward the authority named in advance, or the authority can update a zone's entry. Range heads are also anchored by the range's hosts, with no signer, so a range stays anchored while its placement signer or its owner's device is offline."
2. **Section 3.2.** Stands: "which by default is every host that holds the range in full". Proposed: "which by default is every `voter` and `follower` of the range, of which there are at most 16".
3. **Section 3.2.** Stands: "the parent range's signed placement record lists their identifiers and key boundaries". Proposed: "the parent range's detached index, a separately signed record that the placement record references, lists their identifiers and key boundaries".
4. **Section 3.4, and DR-0044 in the register.** Stands: "A re-delegation made without the holder's signature takes effect only after a public waiting period (72 hours for accounts and 30 days for top-level categories are proposed)." Proposed: "Any change to an existing delegation made without the holder's signature takes effect only after a public waiting period, counted in the witnessed uptime of the log (72 hours for accounts and 30 days for top-level categories are proposed). A change of holder that the holder has signed takes effect only as the commit of a transfer, after the transfer's own delay."
5. **Section 3.4, diagram, box 2.** Stands: "signed by the range authority, cached for minutes". Proposed: "signed by the range's placement signer, cached for minutes".
6. **Section 3.4.** Stands: "Each range chains its own placement records, and a range authority that signs two different placements for the same epoch has produced proof of its own fault." Proposed: "Each range chains its own placement records. A placement signer that signs two different placements for the same epoch has produced proof of its own fault, and only the one successor that the voters of the previous epoch committed can take effect."
7. **Section 3.4, a new sentence** after "Clients and gateways cache the entries they use.": "A resolution answer names the log checkpoints and key events it relies on and does not carry them; a client fetches the ones it lacks as static files."
8. **Section 5.1, the note in the diagram.** Stands: "the client retries once at the new host". Proposed: "the client follows at most two such notices and then resolves again".
9. **Section 5.3, step 4.** Stands: "Only then does the range authority sign the placement record for epoch N+1 naming the new host set." Proposed: "Only then does the placement signer sign the placement record for epoch N+1. It must be the successor that the barrier names, and the new hosts act on it only together with the voters' checkpoint over the barrier."
10. **Wherever the cryptographic suite is summarized.** The overview should state once whether delegation and placement records carry post-quantum signatures themselves or rely on hybrid-signed checkpoints. `0.1.3.3.6` and `0.1.3.3.5` say different things (section 4 row 1).

## 7. Size

| | Bytes |
|---|---|
| Before (revision 3) | 225,214 |
| After (revision 4) | 214,959 |

The text removed is about 35 kB: Appendix A (22 kB), restated mechanisms, and history. The text added is about 25 kB: the items adopted in section 2, the stated disagreement on signatures, and the recomputed tables. The specification is still the largest in the set after `0.1.3.3.6` and `0.1.3.3.4`.

## 8. What was not done

- No sentence of the decision text was removed. Items changed: DR-0016 items 2, 3, 4, 5 (a new part f) and 7; DR-0017 item 5; DR-0044 items 1 and 2; the DR-0046 and DR-0025 paragraphs. Invariants keep their numbers, INV-CP1 to INV-CP25; INV-CP10 and INV-CP14 changed.
- The specification was not re-read in full after the scripted edits. The changed regions were checked by search, and the tables by column count.
- Sections 12 to 16 were left almost as they were. Two rows of section 13 restate rules that `0.1.3.3.7` owns (amplification before address validation; relay reservations) and were not reduced.
- The scripts that made the edits are not kept with the record.
