---
ha: "0.1.3.4.5.7"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "complete"
visibility: "public"
---

# Reconciliation 2: 0.1.3.3.7 APIs and Connectivity

Document edited: `0.1.3.3 - Design/0.1.3.3.7 APIs and Connectivity.md`, revision 3 to revision 4. Only that file and this record were written. The brief followed is `0.1.3.2 - Process/prompts/reconciliation-brief.md`.

`0.1.3.3.7` was revised last in round three. Its own resolution record (section 5 there) shows that it had already applied the items of the spec01 to spec06, spec08 and spec09 records. Those were checked again against the current text and are listed in section 1.1. The items of the spec10, spec11, spec12, spec13 and process records were written while `0.1.3.3.7` was being revised and had not been seen; they are section 1.2.

## 1. Items addressed to this specification

### 1.1 Items of the spec01 to spec06, spec08 and spec09 records

All were applied in revision 3. Each was checked against the current text of this specification and of the owner. One needed a further change (the last row).

| Source record | Item | Result | Section | Reason |
|---|---|---|---|---|
| spec01 | Limits follow `0.1.3.3.1` section 8.5 | aligned-to-owner | 16.7 | Already cited as owner. The three restated phone-profile numbers were removed in revision 4 |
| spec01 | Fourteen codes (`BAD_REFERENCE` to `SCHEMA_CONFLICT`) | adopted (revision 3) | 16.2.1 | Present, each with its owner's section |
| spec01 | `include_deleted` needs `read-history`; `allocate` routes to the tail range | aligned-to-owner (revision 3) | 3, 4.5 | Present, citing `0.1.3.3.1` |
| spec01 | Compression declares the expanded length first | adopted (revision 3) | 4.3 | Present |
| spec02 | `conflict`, `retry_later(clock)`; the certificate; `parent_epoch`; block records, sealed envelope, reply, verdict, object-level records; `count_unavailable`; table version on reads | adopted (revision 3) | 4.4, 16.2.1 | Present, by reference to `0.1.3.3.2` |
| spec03 | `SourceBlocked`, `IndexBuilding`, `Busy`; the erasure state report | adopted (revision 3) | 16.2.1, 5.3, 12.3 | Present |
| spec04 | `Held`, `Behind`, `UnknownToken`, `NotYetValid`, `Expired`, `Stale`; the receipt set; the confirmation checkpoint; `retry_of`; the `forked` marking | adopted (revision 3) | 16.2.1, 16.9, 3.2 | Present. `QUEUED_HELD` and `STALE_REQUEST` are renamed on the wire on purpose |
| spec05 | No views in `HELLO`; the 144-byte view; `RESOLVE_MORE`; checkpoint fetch; none in early data | adopted (revision 3) | 4.4, 14.4 | Numbers checked against `0.1.3.3.5` sections 4.8 and 7.8: they agree |
| spec05 | Four-part anchor proof; F4 and F5 wording; cold-resolve budget; `RESOLVE` padding | aligned-to-owner (revision 3) | 4.5, 9.2, 9.3, 16.4, DR-0025 item 4 | Agrees with `0.1.3.3.5` section 4.7.1 and `0.1.3.3.4` section 3.5.3 |
| spec06 | `class_o_lapsed`; `retry_later` for a stale key view; the INV-14 answer for tombstones; envelope reads; counter records; canonical destinations; the mediator | adopted (revision 3) | 6.2, 16.2.1, 16.6, 4.5, 10.4 | Present |
| spec08 | Two personal-mode write statuses and the durable acknowledgement; resumption-cache bound; relay keep-alive; OE18 | adopted (revision 3) | 16.9, 14.4, 14.6, 16.2.1 | Numbers agree with B-RT-09, B-RT-10, B-WIRE-10 to B-WIRE-12 |
| spec09 | `QUERY_NOT_AVAILABLE_HERE` names no host; cross-range limits; stage C gate; the format floor; classes C1 to C12 | adopted (revision 3) | 6.2, 6.4, 2.1, 16.1, 17.2 | Agrees with `0.1.3.3.9` sections 6.1 to 6.3 |
| spec08 | "Moved" followed once | **changed in revision 4: aligned-to-owner** | 14.5 | The mechanism belongs to `0.1.3.3.5`, whose INV-CP9 says at most two. Revision 3 followed `0.1.3.3.8` and the overview. The owners disagree; see section 3 |

### 1.2 Items of the spec10 to spec13 and process records

| # | Source record | Item | Result | Section changed | Reason |
|---|---|---|---|---|---|
| 1 | spec10 | The head pointer is a checkpointed read that nobody signs as a pointer; its lifetime is the owner's, never the Librarian's | aligned-to-owner in substance; **declined** as to form | 9.3 item 8, 9.4 rules P1 and P3, DR-0025 item 5 | Both statements already hold: the head file is unsigned, freshness comes from the range checkpoint, and the head's cache lifetime and the refresh policy are the owner's. Revision 4 corrects the use of `cdn.publish`: its effect, authorizing origins, is owned by `0.1.3.3.10` section 5.1, the publisher chooses no version and no lifetime (INV-ER18), and `publish` is refused during an unresolved fork (INV-ER19). Declined: returning to a per-object pointer that carries the checkpoint (`CurrentPointer`). That form must be uploaded again for every public object in every freshness period, which is objection R1 of round three. See section 3 |
| 2 | spec10 | Wire forms for `Attach`, `Attached`, `Full`, `TakeoverRequest`, `StewardAlive`, `SilenceVote`, the health challenge and proof, the serving index and page, a ledger inclusion proof | adopted | 4.4 (`CTL_*`, `CHECKPOINT`), new 16.2.2, 3.1 | Carriage only; the records stay in `0.1.3.3.10`. Frame numbers are open item OA-18 |
| 3 | spec11 | Wire form of the meter record | adopted | 16.2.2, 18 | `CTL_METER`, host to owner, per range and period. Section 18 no longer lists metering as out of scope |
| 4 | spec11 | The voucher on `PutStub` | adopted, conditionally | 16.2.2 | `PutStub` is owned by `0.1.3.3.2` section 6.2, which has no voucher field. This document adds none of its own; until the owner adds it a stub over budget answers `BUDGET_REFUSED` (OA-18) |
| 5 | spec11 | The audit response and receipts | adopted | 16.2.2 | `CTL_AUDIT`, by reference to `0.1.3.3.4` section 10.1 and `0.1.3.3.11` section 7.1 |
| 6 | spec11 | Operator-reliant and owner-reliant labels in what a client shows | adopted | 16.2.2 | Derived by the SDK; a gateway's statement of one is labelled as its own assertion |
| 7 | spec12 | Transfer offer, acceptance, cancel | adopted | 16.2.2 | Owner-signed control records committed with `COMMIT`. Refusals map to `CONFLICT`, `HELD` and `CONTROL_STATE_STALE` |
| 8 | spec12 | `HELD` | aligned-to-owner | 16.2.1, 15 | The row now cites OL-17 and says the code is never sent for an order hold the owner may not be told of. The enterprise table no longer says a hold "blocks erasure" |
| 9 | spec12 | `retry_later` for stale control state | adopted | 16.2.1 | New code `CONTROL_STATE_STALE` (503). Kept apart from `KEY_VIEW_STALE` because the state to refresh is different |
| 10 | spec12 | The `restricted` answer for public objects and the INV-14 response otherwise | adopted | 16.2.1, 16.6, 9.4 rule P6, 19 | New code `RESTRICTED` (451). On the static path the operator publishes no file for the object. The head-tree leaf is unchanged, which is open item OA-16 |
| 11 | spec12 | Export retrieval | adopted | 16.2.2 | The sync messages or a file; no new message |
| 12 | spec12 | The residual schedule and per-host erasure state | aligned-to-owner | 16.2.1 "other wire forms" | The state is now per host; the schedule's template is `0.1.3.3.12` section 10.1, and `0.1.3.3.6` section 12.3a governs where they differ, as `0.1.3.3.12` itself says |
| 13 | spec12 | Appeal | adopted in part | 16.2.2 | The record and its carrier are named. The endpoint and the appeal record are not defined: `0.1.3.3.12` gives no fields (OA-16) |
| 14 | spec13 | A request flag that permits a stale-labelled answer | no change needed | 4.5, 16.2.1 rule 2 | `accept` exists since Gap Closure 1, default `Current` |
| 15 | spec13 | `retry_of` as the retry key for the indicator | adopted | 3.2 | `retry_of` is now allowed on reads, naming an earlier attempt. It changes no answer |
| 16 | spec13 | `UNSUPPORTED_FIELD` and `UNSUPPORTED_ALGORITHM` fail closed for clients as well as peers | adopted | 16.1, 16.2.1 | By reference to OP-49 item 3 |
| 17 | spec13 | The busy answer under signer overload | adopted | 16.2.1 (`BUSY` row, rule 3), 19 | `BUSY` with a retry time; the `Freshness` record with reason 5 is still sent. See section 3 for the gap in `0.1.3.3.4` |
| 18 | process | Item 8: specifications that cite "T2: this process" or the weight cap | no change needed | none | This specification cites neither |

Counts for 1.2: 12 adopted (two of them in part or conditionally: 4 and 13), 3 aligned to the owner (1, 8, 12), 1 declined in part (1, the pointer form), 2 needed no change (14, 18). Item 1 is counted twice because it has two results.

Found during the check and not asked by any record: `0.1.3.3.13` section 2.6 counts a write as good "at the level the request asked for". Section 16.9 rule 8 now lets a personal-mode write name `local` or `durable`. The version window of 16.1 now names the notice of OP-19 and the security cutoff of OP-48.

## 2. Reduced to references

| Where | What was removed | Now refers to |
|---|---|---|
| 13.1, bullet on lifetimes | The maxima and defaults (15 minutes, 24 hours, 90 days, 30 days) and the history of earlier revisions | `0.1.3.3.6` INV-12 |
| 13.1, session binding row | The list of what the holder proof covers | `0.1.3.3.6` INV-10. The transport-specific part (once per session on HNP, per request over HTTP) stays |
| 16.7, batch verification | The bisection arithmetic and the revision history | `0.1.3.3.6` DR-0022 item 6. The 10-minute individual verification stays, because only this document has it |
| 16.7, frame limits | 1 MiB, 256 descriptors, 16 to 1 | `0.1.3.3.1` section 8.5 |
| 10.3, first rule | The four agent controls | `0.1.3.3.6` section 14 (DR-0037). The stage F gate in 2.1 still lists what must pass |
| 16.2.1, freshness table | The column that restated the conditions for each outcome | `0.1.3.3.4` section 3.5.4 |
| 16.9 rule 2 | How dedup state is written, replicated, moved and inherited | `0.1.3.3.4` section 3.3, INV-M4, INV-G11 |
| 15, legal hold row | "block erasure while active" | `0.1.3.3.12` section 7 |
| 15, service levels row | "to be defined with the Foundation" | `0.1.3.3.13` section 2 and `0.1.3.3.11` section 5 |
| 9.4 rules P1 and P3 | An own reading of `cdn.publish` and `cdn.withdraw` | `0.1.3.3.10` sections 5.1 and 9.5 |
| 14.5 | An own number for moved notices | `0.1.3.3.5` INV-CP9 |

Not reduced, on purpose: section 15.1 (air-gapped sites). It restates nothing; `0.1.3.3.5` section 8.4 and `0.1.3.3.13` have not adopted it, and it exists only here (OA-8).

## 3. Still disagrees

| # | Subject | This specification | The other document | Status |
|---|---|---|---|---|
| 1 | **The current-version pointer of the static path** | 9.2, 9.3, DR-0025: an unsigned head file per object, one freshness file per range, and a public head tree whose root the range state root commits to. No per-object statement expires | `0.1.3.3.4` section 3.5.7 and `0.1.3.3.10` section 9.5 and DR-0046 item 17: a per-object `CurrentPointer` holding the address, version, manifest hash, a range checkpoint and a read proof, cacheable until the checkpoint expires. `0.1.3.3.10` section 14.2 still says "a signed pointer with a 30 s lifetime". `0.1.3.3.3` and `0.1.3.3.4` have no public index and no `public_root` | Open (OA-2). This document owns DR-0025 and keeps the tree, because the per-object form is what objection R1 rejected. Until `0.1.3.3.3`, `0.1.3.3.4` and `0.1.3.3.10` change, DR-0025 cannot be implemented |
| 2 | Moved notices followed per request | Now follows `0.1.3.3.5` INV-CP9: at most two | `0.1.3.3.8` budget B-RT-15 and overview section 5.1: one. `0.1.3.3.13` section 2.6: two | The owners disagree. Recorded as OA-17; not chosen here |
| 3 | Retirement of a wire version | 16.1, DR-0024 item 7: a major version is retired no sooner than 24 months after its successor ships | `0.1.3.3.13` OP-19 and section 6: the minimum wire version rises with at least 6 months' notice; a release is supported for 6 months after its successor | 16.1 now applies both and admits the security cutoff of OP-48. Whether `0.1.3.3.13` means its 6 months to bound major versions as well is not settled (OA-11) |
| 4 | Timing test for the hidden-or-absent answer | 16.6, DR-0040 item 6: total variation at most 0.01 and classifier accuracy at most 50.5%, over 10^6 interleaved samples at three load levels | `0.1.3.3.6` INV-14 still says "a fixed minimum response time", and its open item O-11 proposes accuracy at most 55% over 10^5 pairs | Two thresholds for one property. Noted in OA-3 |
| 5 | A restricted public object | 9.4 rule P6: the operator publishes no file for it, and the head-tree leaf still names the version and manifest hash | `0.1.3.3.12` OL-54: "the current-version pointer of DR-0025 is no longer issued"; OL-33: no hash of removed content is published where it would help others find it | Open (OA-16) |
| 6 | Signer backlog | 16.2.1 rule 3: `BUSY` to a caller that does not accept stale data, as `0.1.3.3.13` section 2.1 item 4 says | `0.1.3.3.4` section 3.5.4: an expired checkpoint to such a caller is **Unverifiable** with reason `expired`, and the client tries another replica | Compatible, because the `Freshness` record with reason 5 is still sent, but `0.1.3.3.4` does not name the case |
| 7 | Who pays for a pinned refresh, a longer replay window and webhook deliveries | 8.2, 8.5 rule W9, 9.3 item 6: the owner or the subscriber | `0.1.3.3.11`: no rule | Open (OA-19). Section 8.2 no longer says `0.1.3.3.11` settles it |
| 8 | Voucher on `PutStub` | 16.2.2: carried only when `0.1.3.3.2` adds the field | `0.1.3.3.11` section 3.2 specifies the voucher; `0.1.3.3.2` section 6.2 has no field for it | Open (OA-18) |
| 9 | Sealed stub type in clear | Follows `0.1.3.3.6` section 9.2 (hidden by default) | `0.1.3.3.2` | Carried over from the round-three record; not re-examined here |
| 10 | Air-gap rules A1 to A9 | 15.1 | `0.1.3.3.5` section 8.4 and `0.1.3.3.13` section 7 have neither adopted nor corrected them | Open (OA-8) |

## 4. Changes for the overview

`0.1.3.3.0 Architecture Overview` was not edited. The first four were already asked by the round-three record of this specification and are still needed.

1. Line 85, the picture: `API gateways<br/>HTTP/3, gRPC, REST, GQL, MCP` should read `API gateways<br/>HTTP/3, REST, Connect, GQL, MCP`.
2. Register, DR-0024: "API surface: native protocol, gRPC and REST gateway, GQL endpoint, ..." should read "API surface: native protocol, HTTP gateway (REST/JSON and Connect; no native gRPC in the first release), GQL endpoint, sync, change streams including webhooks, a static read path, MCP for agents, embedded library with language bindings, shipped in stages behind one authorization path".
3. Register, DR-0025: "under a short-lived signed pointer to the current version" should read "with the current version named by a public head tree per range under one range checkpoint; no per-object statement is signed or expires".
4. Section 3.6: "no response is larger than the request that caused it until the sender's address is validated" should read "no response is more than 3 times the size of the request that caused it until the sender's address is validated". After "Nothing expensive happens before authentication." add: "Validating an address is not authenticating a caller; what an anonymous caller at a validated address may cost is bounded separately."
5. Section 3.5: after "Relays forward bytes they cannot read." add: "They can drop, delay, reorder and replay packets and can see which nodes communicate, when and how much."
6. Section 5.1, the sequence note: "the client retries once at the new host" should follow whichever number `0.1.3.3.5` INV-CP9 and `0.1.3.3.8` B-RT-15 settle on (OA-17). If INV-CP9 stands: "the client follows at most two such notices and then resolves again".
7. Register, DR-0056: "blocks destruction" should follow `0.1.3.3.12` (also asked by the spec12 record): "while a hold covers data, stores the system controls do not delete it and the network accepts no erasure transaction for it".
8. Section 3.5 or 3.6, if the overview states how long old protocol versions are supported: use "24 months for a major wire version, except a published security cutoff", pending OA-11.

## 5. Size

| | Bytes |
|---|---|
| Before (revision 3) | 141,108 |
| After (revision 4) | 153,237 |

The specification grew by 12,129 bytes. The references of section 2 removed about 2 kB; the carriage table of 16.2.2, the two new codes, rule P6, four open items and the revision note added about 14 kB. No invariant was added, removed or renumbered (INV-API1 to INV-API5). In the decision text only DR-0024 item 7 and DR-0025 item 5 changed.
