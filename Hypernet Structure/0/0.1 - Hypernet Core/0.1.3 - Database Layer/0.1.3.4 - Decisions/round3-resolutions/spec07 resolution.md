---
ha: "0.1.3.4.4.7"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "author's resolution; objections stay open until the reviewer withdraws them"
visibility: "public"
---

# Round 3 resolution: 0.1.3.3.7 APIs and Connectivity

Document revised: `0.1.3.3 - Design/0.1.3.3.7 APIs and Connectivity.md`, revision 2 to revision 3. Only that file was edited.

**Ballots.** `ballots/round3/openai-spec07.raw.txt` is reviewer A's ballot: REJECT, confidence 0.98, 8 blocking and 6 major objections, four votes, nine contradictions, seventeen "must settle before code" items. `ballots/round3/xai-spec07.raw.txt` is **not a valid ballot**. Reviewer B's run failed twice, and the file holds two sentences in which the reviewer says it could not read the middle of the document. **This revision was made from reviewer A's ballot alone.** No objection of reviewer B exists for this document in round three, and nothing here should be read as having been reviewed by two vendors. The text reviewer A saw is `snapshots/round3/0.1.3.3.7 APIs and Connectivity.md`.

Classes: **a** real defect, design changed; **b** text missing or ambiguous, text written; **c** cannot be settled on paper, declared open; **d** reviewer is wrong, rebutted.

"Met?" is the author's reading of the reviewer's own withdrawal condition. It is not the reviewer's.

The document grew from about 890 to about 1,250 lines. Fourteen objections each needed normative text, and seven other specifications handed items to this one. Where another specification owns a record or a protocol, this revision cites it by section and gives only the code and the HTTP mapping (section 16.2.1 is the main case).

## 1. Objections

| Rev. | Id | Sev. | Claim | Class | What was done | Section | Met? |
|---|---|---|---|---|---|---|---|
| A | R1 | BLOCKING | A per-object head pointer that expires every 5 to 30 seconds needs about 3.3×10^7 re-signings per second at 10^9 public objects | a | Per-object pointers withdrawn. Each range keeps a public index and a Merkle tree over it (the public head tree) whose root is committed by the range state root. Tree nodes are immutable files named by hash. Freshness is one file per range: the checkpoint the range's signers issue anyway, with a proof of the root. An unchanged object causes no signature and no upload. Refresh is per range and only for ranges that changed, are read, or are pinned. Who signs while the owner is offline is stated for both modes | 9.2, 9.3, 16.4, DR-0025 items 2 to 6 | **Partly.** The construction is the one the reviewer asked for. It cannot be built until `0.1.3.3.3` and `0.1.3.3.4` carry the public index and its root in range state (OA-2), and a cold read now costs 2 + *d* round trips where revision 2 claimed 1 (OA-1) |
| A | R2 | BLOCKING | Webhooks are an unspecified server-side request forgery capability | a | Ten normative rules: authenticated subscribers only; `https` to a host name; receiver proof before any delivery; resolve once and connect to the checked address; refused address classes including operator-listed networks; isolated egress proxy; no redirects; fixed request shape with the response discarded; quotas per subscription, host and address; failure handling. INV-API5 | 8.5, 10.4, DR-0024 item 11 | Yes. Every element of the condition is present |
| A | R3 | BLOCKING | "Authorization before any storage read" cannot hold for an anonymous read, because the public grant is stored state | a | The invariant is changed as the reviewer's second alternative proposes, and the first alternative is also provided. Before authorization a server may make at most 8 point reads of policy state, chosen by credential and address and never by existence; it reads no content, manifest, link, stub or count. For an anonymous caller that is one read of the range's public index, in which hidden and absent addresses are equally missing | 16.5 rule 2, 16.6, 9.3 item 1, DR-0040 item 3 | Yes on paper. The index is the same structure as in R1 and has the same dependency (OA-2) |
| A | R4 | BLOCKING | Apply-once retry has no durable idempotency invariant: no key scope, payload binding, retention or replication rule | b | The invariant already exists in `0.1.3.3.4` section 3.3 revision 3 (rules D1 to D8, INV-RL5, INV-RL11, INV-RL12, INV-M4, INV-G11), which this document did not cite. Section 16.9 now states the key (signing key and sequence number inside the client-signed request, whose signature covers the operations), durability (range state, same log entry, moved and inherited), retention (10 minutes, after which the signed request is refused for ever, so no state older than that is needed), the client rule, a lookup of an earlier outcome (`COMMIT_STATUS`), refusal of a reused key (`IDEMPOTENCY_MISMATCH`), and which mechanism covers each operation including `ALLOCATE` and `LINK_STUB` | 16.9, 3.2, 4.4, DR-0024 item 9 | **Partly.** Durable replication, binding and the retention argument are met. The server-side refusal of a reused key and the lookup are specified here but need `0.1.3.3.4` rule D2 to store the operations hash (OA-14); until then the SDK detects the mismatch from the receipt |
| A | R5 | BLOCKING | A prefix subscription spans ranges; a cursor of one range and one position cannot resume without loss | a | Versioned cursor with one position per range, at most 256. Rules C1 to C8: per-range order and event identity, split (predecessor to its final entry, then a control event, then successors), merge (successor held until every predecessor finishes), resume through lineage records, `CURSOR_EXPIRED` naming ranges, bound and compaction, who assembles it, hub objects. INV-API1 | 8.2, DR-0024 item 10 | Yes on paper. The cursor holds no placement epoch, because a move changes neither `range_id` nor the log; that is stated in C1 in place of the epoch field the condition named |
| A | R6 | BLOCKING | All reads in replayable early data permit replay-driven CPU and bandwidth attacks | a | Early data limited to `HELLO`, `PING`, `RESOLVE` and single point reads of at most 64 KiB; `LIST`, `HISTORY` and `LINKS` removed. Processed only with an address-validation token for the same prefix. At most once per ticket, recorded before the work. A node that cannot keep the record accepts no early data. Charged once. INV-API2 | 14.4, 4.4, DR-0023 item 5 | Yes. The condition offered three routes; this takes the second and adds single use. See rebuttal 1 on why the record is per node |
| A | R7 | BLOCKING | A pre-execution estimate is not an enforceable work budget | a | Rules Q1 to Q7: admission by estimate, metering at every operator, hard caps on work, intermediate rows and memory, cancellation checks every 1,024 rows or 10 ms, a marked partial result or refusal at a cap, charge by metered work, the same on every surface. INV-API4 | 6.4, 16.3.1, DR-0040 item 5 | Yes |
| A | R8 | BLOCKING | "Every surface calls the core authorization function" is impossible for a static file host | b | The rule is restated for surfaces on which a node answers. For the static path, authorization is exercised once, by a `publish` core operation, and files come only from the public index. Rules P1 to P5 include the conformance test that the published file set equals the index | 9.4, principle 7, 16.8, DR-0024 item 2, DR-0025 item 5 | Yes |
| A | R9 | MAJOR | A non-verifying HTTP caller is asked to trust a gateway's freshness statement | a | Both alternatives of the condition adopted. The gateway always makes the checkpoint, inclusion proof and anchor proof available in a form the WebAssembly library or an SDK verifies. Its own statement is labelled `asserted-by=gateway`, is never reported as Current by a conforming client, and is never the basis of a decision | 16.2.1 rule 1, 4.5, 5.3, principle 5 | Yes |
| A | R10 | MAJOR | Per-/48 quotas are multiplied by rotation; aggregate ceilings have no values | a, part c | A source is charged at three levels at once (subscriber, site, allocation), so a /32 gets at most 25 times one /48's budget. Cost-unit formulas written. Aggregate ceilings given per profile for target, range, node and relay. "New principal" defined. Adversarial tests listed | 16.3.1, 16.3.2, 16.5, 17.2, DR-0040 items 2 and 4 | **Partly.** Values and tests exist. Every value is an unmeasured proposal, carrier-NAT fairness is unsolved, and "distributed identities" is bounded by the ceilings, not solved (OA-4, OA-5) |
| A | R11 | MAJOR | "Cannot read or alter" is false for a relay and hides availability attacks | b | Claim replaced by "cannot read; cannot modify without detection". The relay's powers to drop, delay, reorder, duplicate, replay, censor and observe metadata are listed. Client failover: 3 seconds, the second relay under a different operator, then a direct path, with reports to the node | 14.3, 19, DR-0023 item 4 | Yes |
| A | R12 | MAJOR | Byte-identical answers conflict with a random trace identifier; a scheduling quantum is not a testable timing guarantee | a, part c | The trace identifier is removed from this response class; the bytes that may differ are named (the echoed request identifier and the HTTP date). A distribution requirement is added: total variation distance at most 0.01 and classifier accuracy at most 50.5% at three load levels with 10^6 interleaved samples per case; it gates stage C | 16.6, 16.2, 2.1, DR-0040 item 6 | **Partly.** Both parts of the condition are written. Whether a 5 ms grid meets the threshold, and whether the threshold is the right one, is unmeasured (OA-3) |
| A | R13 | MAJOR | A local witness with no stated authority leaves rejoining and conflicting histories undefined | b, part c | Rules A1 to A9: trust roots and the local witness set, scope of local authority, maximum offline authority, witness rollover, imports, conflict detection, precedence, quarantine, and a rejoin ceremony with a signed record | 15.1 | **Partly.** Every element the condition names has a rule. The rules sit in a document that does not own private networks or ceremonies, and the ceremony has never been exercised (OA-8) |
| A | R14 | MAJOR | DR-0024 commits to REST, gRPC and Connect while an open question asks whether to keep both | a | The first release has REST/JSON and Connect. Native gRPC is removed from the surface list; any further dialect needs a T2 decision with measured demand and a conformance pass | 5.1, 2, 2.1, 8.3, 12, DR-0024 item 1 | Yes |

## 2. Votes with a required change

| Decision | Vote | Required change | Where | Met? |
|---|---|---|---|---|
| DR-0023 | ACCEPT_WITH_CHANGES, blocking | Anti-replay or fixed-cost early data; restate item 4 on relays | Items 4 and 5; 14.3, 14.4 | Yes |
| DR-0024 | REJECT | Static-publication exception; secure webhook egress; durable payload-bound idempotency; multi-range cursors; one settled HTTP dialect set | Items 1, 2, 9, 10, 11; 9.4, 8.5, 16.9, 8.2, 5.1 | Yes, except the server-side part of idempotency that waits on `0.1.3.3.4` (OA-14) |
| DR-0025 | REJECT | Durable heads with inclusion proofs under an amortized range checkpoint; who signs and refreshes while the owner is offline | Rewritten in full, items 1 to 7; 9.3 | Design yes; implementable only after OA-2 |
| DR-0040 | REJECT | Bounded public-policy lookup; cost units and ceiling profiles; runtime metering and cancellation; allocation-aware IPv6 aggregation; a measurable hidden-versus-absent distribution | Items 2 to 6; 16.3.1, 16.3.2, 16.5, 16.6, 6.4 | Written in full; the numbers are unmeasured (OA-3, OA-4, OA-5) |

## 3. Contradictions listed by the reviewer

| # | Contradiction | Disposition |
|---|---|---|
| 1 | Every surface calls authorization; static hosts have no core | Closed: R8 |
| 2 | Authorization before any storage read; the public grant is stored | Closed: R3 |
| 3 | Overview: nothing expensive before authentication; 16.5 serves large public objects before authentication | Closed in part here: 16.5 now separates address validation from authentication, an anonymous answer is at most 1 MiB and charged by size, and larger public content is ranged or static. The overview's sentence "no response is larger than the request" against the 3× rule is a change needed in the overview. See rebuttal 2 |
| 4 | Gateways never trusted with correctness; gateway-computed freshness is trusted | Closed: R9 |
| 5 | Same limits on every surface; surface-specific tighter limits | Closed: 16.8 names transport limits, says such a refusal happens before authorization, and scopes the equivalence claim and the differential corpus to requests that fit every surface |
| 6 | Byte-identical answers; random trace identifier | Closed: R12 |
| 7 | DR-0024 commits to three dialects; question 4 open | Closed: R14 |
| 8 | "No surface has abilities the others lack"; admin, sync, static and MCP differ by design | Closed: principle 1 reworded; section 3.1 lists what each surface offers; equivalence is claimed per operation on the surfaces that offer it |
| 9 | Overview promises a phone with bounded memory; two size-profile schemes remain open (G11) | **Not closed, and not closable here.** It is `0.1.3.3.1` open item O-4 against `0.1.3.3.3` section 13.1. Carried as OA-13 |

## 4. "Must settle before code"

| Item | Disposition |
|---|---|
| Q1 wire body encoding | Settled as a proposal: the deterministic encoding everywhere (4.3). The byte cost is measured at M1; a change would be a T2 decision before the freeze |
| Q4 HTTP dialects | Settled: R14 |
| Q8 GQL conformance profile | **Open.** Owned by `0.1.3.3.9` DR-0005 item 2 and its item D-1; no GQL endpoint is enabled before the profile exists |
| Q5 relay protocol or dependency | **Open, class c:** OA-7. The security boundary of a relay is now stated (14.3), whichever is chosen |
| Q6 replay window and multi-range cursors | Settled as a proposal: 72 hours, part of the range's storage; cursor in 8.2 |
| Q10 browser set and WebAssembly fallback | Fallback settled: the WebSocket tunnel of 4.2. The tested browser list per release remains |
| Q11, Q19 anonymous admission, IPv6 and NAT fairness, tokens or puzzles | Aggregation and ceilings written (16.3.2). Tokens, puzzles and NAT fairness **open, class c:** OA-4 |
| Q13 version-support window | **Open:** OA-11, a public commitment that needs a T2 decision and the founder |
| Q20 freshness-shortfall status | `STALE` as a status is withdrawn (it is now Unverifiable with reason 5). The HTTP status for `UNVERIFIABLE` is **open:** OA-9 |
| Q15 browser access to private data | **Open, founder decision:** OA-10 |
| Q16 relay grace | Settled as a proposal: renew at half life, no grace (14.3) |
| Q17 puzzle energy policy | **Open:** OA-4 |
| Q18 capability lifetimes | Settled by the owner, `0.1.3.3.6` INV-12; cited in 13.1 |
| G8 host-issued refusals | Closed by `0.1.3.3.2` section 8.1; wire codes in 16.2.1 |
| G11 size profiles | **Open:** OA-13 |
| G16 "source blocked" record | Closed: format `0.1.3.3.2` section 9, storage `0.1.3.3.3` section 2.5.6, wire form 16.2.1 |
| Undeclared: idempotency | R4 |
| Undeclared: webhook validation | R2 |
| Undeclared: 0-RTT replay | R6 |
| Undeclared: scalable public freshness and the refresher | R1 |
| Undeclared: cost units, ceilings, runtime accounting | R10, R7 |
| Undeclared: air-gap authority and rejoin | R13 |

The reviewer's three predictions are adopted as tests: signatures and uploads per unchanged object over 24 hours must be zero (17.2, static path); one /32 rotating through its /48s (17.2, sources; OA-4); estimate against metered work on skewed graphs, with the count of queries above 10 times their estimate published (6.4 rule Q6; OA-6).

## 5. Items applied from other round-three records

Each was listed for `0.1.3.3.7` under "Changes needed elsewhere" in the record named. All were applied. This document gives codes, HTTP mappings and carriage; the owning section keeps the meaning.

| From | Item | Where applied |
|---|---|---|
| spec01 (`0.1.3.3.1`) | Limits follow `0.1.3.3.1` section 8.5 | 16.7 already cites that table as owner; no number here changed |
| spec01 | Codes `BAD_REFERENCE`, `REDIRECT_LIMIT`, `ADDRESS_TAKEN`, `ADDRESS_SPACE_EXHAUSTED`, `UNSUPPORTED_ALGORITHM`, `UNSUPPORTED_FIELD`, `HISTORY_PROOF_REQUIRED`, `QUARANTINE_FULL`, `BUSY`, `HELD`, `VERSION_COMPACTED`, `KEY_REVOKED`, `DELEGATE_UNTIMED`, `SCHEMA_CONFLICT` | 16.2.1 table |
| spec01 | `include_deleted` needs `read-history`; `allocate` routes to the tail range | Section 3, 4.5 |
| spec01 | Compression declares the expanded length first | 4.3 |
| spec02 (`0.1.3.3.2`) | `LINK_STUB` results `conflict` and `retry_later(clock)` | `LINK_CONFLICT`, `CLOCK_SKEW` in 16.2.1 |
| spec02 | The quorum certificate; `parent_epoch`; reads naming the table version | 4.4 (`LINK_STUB`, `LINKS`), 16.2.1 "other wire forms" |
| spec02 | Wire forms of the block records, sealed envelope, reply, verdict and object-level records; `count_unavailable` | `SOURCE_BLOCKED`, `TARGET_SATURATED`, and the "other wire forms" table of 16.2.1; admin link-health row in 12.3 |
| spec03 (`0.1.3.3.3`) | `SourceBlocked`, `IndexBuilding`, `Busy` with retry times; the erasure state report | 16.2.1; 5.3 and 12.3 for the erasure report |
| spec04 (`0.1.3.3.4`) | `Held`, `Behind`, `UnknownToken`, `NotYetValid`, `Expired`, `Stale` | 16.2.1: `QUEUED_HELD`, `BEHIND`, `UNKNOWN_TOKEN`, `NOT_YET_VALID`, `EXPIRED`, `STALE_REQUEST` |
| spec04 | The receipt set; the write-confirmation checkpoint with its hash path; `retry_of`; the `forked` marking | 16.2.1 (stub acknowledgement, `forked` in `Freshness`), 16.9 rules 4 and 7, 3.2 |
| spec04 | The three freshness outcomes as revision 3 defines them, and the confirm-against-checkpoint rule (INV-F4) | 16.2.1: reasons 5 and 6, F5, the withdrawn `STALE` status, rule 4 rewritten to INV-F3, rule 7; 16.9 rule 7 |
| spec05 (`0.1.3.3.5`) | No log views in `HELLO`; the 144-byte view message after authentication; `RESOLVE_MORE`; checkpoint fetch from a node; none in early data | 4.4 (`HELLO`, `VIEW`, `RESOLVE_MORE`, `CHECKPOINT`), 14.4 rule Z1 |
| spec05 | The anchor proof has four parts; `/.hn/a/` serves it; first-contact wording follows F4 and F5; cold-resolve budget; `RESOLVE` padding | 4.5, 9.2, 9.3 step S2, 16.4, 4.4, DR-0025 item 4 |
| spec06 (`0.1.3.3.6`) | Capability bindings: the holder proof of INV-10, the maxima and defaults of INV-12 | 13.1, DR-0024 item 6 |
| spec06 | `unavailable(class_o_lapsed)`; `retry_later` for a stale key-history view | 6.2 and 16.2.1 (`UNAVAILABLE` reason; `KEY_VIEW_STALE`) |
| spec06 | The INV-14 answer for a non-owner asking for a non-public tombstone; counter records in place of per-request denial events | 16.6 |
| spec06 | Reads that return the envelope set | `Envelopes` selector, 4.5 |
| spec06 | Sealed-stub handling and the per-party disclosure table | 16.2.1 (sealed stub carriage follows `0.1.3.3.6` section 9.2, including the hidden type by default); 14.3 cites section 9.1 for what a relay learns |
| spec06 | The canonical form of a destination; the mediator's interface | 10.4 |
| spec08 (`0.1.3.3.8`) | Two write statuses in personal mode and the durable-acknowledgement message | 16.9 rule 8 |
| spec08 | "Moved" followed once; resumption-cache bound; relay keep-alive | 14.5, 14.4 rule Z4, 14.6 |
| spec08 | OE18: should explicit-code stub refusals be indistinguishable | Answered in 16.2.1: they stay distinct, because each goes only to an authenticated sender about its own standing. Needs `0.1.3.3.6` to agree (OA-15) |
| spec09 (`0.1.3.3.9`) | `QUERY_NOT_AVAILABLE_HERE` must not name hosts, and goes only to an entitled caller | 6.2, 16.2 table and a general rule in 16.2 that no refusal names a host, 19, DR-0024 item 5 |
| spec09 | Cross-range query limits | 6.4 cites DR-0005 item 6 as owner |
| spec09 | Stage C gate; the format floor in place of "version 1 stays readable"; classes C1 to C12 and the pass and waiver rules; `HELLO` announces experimental interfaces | 2.1, 16.1, 17.2, DR-0024 items 7 and 8 |

Two wire names differ from the owning documents' names on purpose, to avoid collisions: the held queue of `0.1.3.3.4` (`Held`) is `QUEUED_HELD` because `0.1.3.3.1` uses `HELD` for a legal hold, and the dedup result `Stale` is `STALE_REQUEST` because Stale is a freshness outcome.

## 6. Changes needed elsewhere

None of these was made. Until they are, the objections that depend on them are only partly met.

| Document | Change | Needed for |
|---|---|---|
| `0.1.3.3.0` Overview | Register row DR-0024: "gRPC and REST gateway" becomes REST/JSON and Connect; the picture's gateway label likewise. Row DR-0025: "under a short-lived signed pointer to the current version" becomes the public head tree under one range checkpoint. Section 3.6: "no response is larger than the request" becomes at most 3 times; "nothing expensive happens before authentication" should say that address validation is not authentication and that anonymous work is bounded. Section 3.5: relays "forward bytes they cannot read" should add that they can drop, delay and observe metadata | R14, R1, contradiction 3, R11 |
| `0.1.3.3.3` Storage Engine | The public index (canonical key to version and manifest hash) as range state, maintained in the commit that changes a public version or the public grant; the reserved record holding `public_root`; a storage tag; the tree-node byte format with open item O-3 | R1, R3 (OA-1, OA-2) |
| `0.1.3.3.4` Replication | Section 3.5.7: the per-object `CurrentPointer` is replaced by the head tree and the range freshness file. Section 3.5.2: confirm the proof form can prove one reserved record under the state root without showing other keys. Sections 2.3 and 8: the public index in split, merge and move. Section 3.3 rule D2: store and compare the operations hash; define the `COMMIT_STATUS` read. Section 2.3.6: lineage records kept at least as long as the replay window; split and merge exposed to streams as control events | R1, R4, R5 (OA-2, OA-14) |
| `0.1.3.3.5` Resolution | Section 10.2 and the DR-0025 paragraph of section 17: follow the new items 2 to 5; the anchor proof is published per range. Confirm that static publication requires an `open` range. Section 8.4: adopt or correct air-gap rules A1 to A9 | R1, R13 (OA-8) |
| `0.1.3.3.6` Security | Section 10.7: domain `hn/public-node/v1`. Section 6.6: the decision flow as at most 8 existence-independent policy lookups. INV-14: "a fixed minimum response time" becomes the grid and the distribution requirement. Section 6.2: `cdn.publish` means `publish` from the public index. Section 9.1, relay row: add what a relay can do. Agree or disagree with the answer to OE18. The new-principal definition (30 days, no capability from the target's owner) | R1, R3, R12, R8, R11, R10 (OA-15) |
| `0.1.3.3.8` Efficiency | Budgets for a static read (2 + *d* round trips cold), the freshness file, the hidden-or-absent grid (B-CPU-13), early data, and the calibration of cost units | R1, R12, R6, R10 (OA-5) |
| `0.1.3.3.9` Roadmap | `hn-gateway`: "REST first, then gRPC and Connect" becomes REST then Connect. Coverage matrix: webhook egress, publication equality, the timing distribution, early-data replay and cursor resumption under the classes they belong to. M5 exit: the stage C gate as now written | R14, R2, R8, R12, R6, R5 |
| `0.1.3.3.10` Librarian | Section 9.5: the signed pointer becomes the head tree; publication by `publish(range)`; the refresh policy (`on-read`, `pinned`, `on-change`) | R1 |
| `0.1.3.3.11` Economics | Who pays for a pinned refresh, a longer replay window and webhook deliveries | R1, R5, R2 |
| `0.1.3.3.13` Operations | The air-gap rejoin ceremony; the operator's list of own networks for webhook rule W5 and the running of the egress proxy | R13, R2 |
| `0.1.3.3.2` Link Model | Nothing new from this document. Noted only: `0.1.3.3.2` and `0.1.3.3.6` disagree on whether a sealed stub's type is clear by default; this document follows `0.1.3.3.6` section 9.2 | - |

## 7. Declared open items

These are in `0.1.3.3.7` section 21.1 with the same identifiers.

| ID | Open | Settled by | Blocks | From |
|---|---|---|---|---|
| OA-1 | Head-tree node format and fan-out; round trips of a cold static read | Format chosen with `0.1.3.3.3` O-3; measurement against a CDN with 10^7 public heads | Stage C (M5) | R1 |
| OA-2 | Public index and `public_root` as range state; the proof of one reserved record | Changes in `0.1.3.3.3` and `0.1.3.3.4`; the index added to the split, merge and move model | Stage C (M5); DR-0025 | R1, R3 |
| OA-3 | Whether the 5 ms grid meets the distribution requirement | Load test at three load levels, 10^6 interleaved samples per case | Stage C (M5) | R12 |
| OA-4 | Source budgets, aggregate ceilings, carrier-NAT fairness, tokens and puzzles | Adversarial edge load test with routed IPv6 prefixes, a simulated carrier NAT and 10^4 fresh principals; then a T2 decision | Stage C (M5) | R10 |
| OA-5 | Calibration of cost units | Measurement in `0.1.3.3.8` | Stage C (M5) | R10 |
| OA-6 | How far estimates understate metered work | Simulator and scale tests with power-law degree and stale statistics | Stage E (M6) | R7 |
| OA-7 | Relay transport: a library or our own protocol | Evaluation build of both, outside review of the one chosen | Stage B (M4) | must-settle Q5 |
| OA-8 | Air-gap rules and the rejoin ceremony | Adoption by `0.1.3.3.5` and `0.1.3.3.13`; a tabletop exercise | Any air-gapped deployment | R13 |
| OA-9 | HTTP status for `UNVERIFIABLE` | T2 decision | HTTP freeze (M5) | must-settle Q20 |
| OA-10 | Browser access to private data | Founder decision with a usability test | Stage C (M5) | must-settle Q15 |
| OA-11 | The 24-month support window | T2 decision with the founder | 1.0 | must-settle Q13 |
| OA-12 | Early-data limits and the size of the ticket record | Measurement under replay load | Stage B (M4) | R6 |
| OA-13 | Size profiles (G11) | `0.1.3.3.1` open item O-4 | M2, M4 | contradiction 9 |
| OA-14 | `COMMIT_STATUS` and the operations hash in the dedup entry | A change in `0.1.3.3.4` section 3.3 and its idempotency model | Stage B (M4) | R4 |
| OA-15 | Whether distinct stub-refusal codes disclose too much (OE18) | Agreement of `0.1.3.3.6` | Freezing `LINK_STUB` codes | spec08 record |

## 8. Rebuttals

No objection is rebutted in full. Two points are answered in part.

**1. To reviewer A, R6, on "cluster-wide anti-replay state".** The objection is accepted and the design changed. One of the three routes in the withdrawal condition, anti-replay state shared across replicas, is not taken, and it is not needed. A client authenticates one node by its node key (section 4.2), and a resumption ticket is issued by that node and bound to that key. It is not valid at any other replica, so a captured first flight replayed to another replica is not early data there; it is a new handshake. The record that makes a ticket single-use is therefore per node (14.4 rule Z3). The one place tickets are shared is a group of gateway machines behind one host name, and rule Z3 requires those to share one record or to accept no early data.

**2. To reviewer A, contradiction 3.** The overview's sentence and section 16.5 do not contradict each other on amplification: the 3× limit applies until the source address is validated, and a large public object is served only after validation, to the address that asked. What the objection is right about is that "nothing expensive before authentication" was not bounded for an anonymous caller at a validated address. That is now bounded: 1 MiB per request, charged by size, inside the source-level budgets and the aggregate ceilings. The overview's wording still needs the change listed in section 6.

## 9. Not met, in one place

1. **R1 is met in design only.** The static path as specified needs the public index and its root in range state, which `0.1.3.3.3` and `0.1.3.3.4` do not have (OA-2). It also costs a cold reader 2 + *d* round trips where revision 2 claimed 1 (OA-1). DR-0025 should not be accepted as implementable before OA-2 closes.
2. **R4, server side.** Refusing a reused key with a different payload, and looking up an earlier outcome, need `0.1.3.3.4` rule D2 to store the operations hash (OA-14). Until then only the client detects the mismatch.
3. **R10.** Every budget and ceiling is an unmeasured proposal. Fairness behind carrier NAT is unsolved. Many identities are bounded by shared ceilings and not identified.
4. **R12.** The threshold is a proposal and no measurement exists (OA-3).
5. **R13.** The rules are written in a document that does not own private networks or ceremonies, and nothing has been exercised (OA-8).
6. **Contradiction 9** (size profiles) belongs to other documents and stays open (OA-13).
7. **Must-settle items still open:** the relay transport (OA-7), the GQL profile (`0.1.3.3.9` D-1), tokens and puzzles (OA-4), the support window (OA-11), browser access to private data (OA-10), the HTTP status for `UNVERIFIABLE` (OA-9).
8. **One reviewer.** Reviewer B produced no ballot for this document. Revision 3 has been answered against one vendor's review only.
