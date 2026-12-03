---
ha: "0.1.3.4.4.9"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "author's resolution; objections stay open until the reviewer withdraws them"
visibility: "public"
---

# Round 3 resolution: 0.1.3.3.9 Rust Workspace, Testing, Roadmap and Contributing

Document revised: `0.1.3.3 - Design/0.1.3.3.9 Rust Workspace Testing Roadmap and Contributing.md`, revision 2 to revision 3. Only that file was edited.

Ballots: `ballots/round3/openai-spec09.raw.txt` (reviewer A, REJECT, confidence 0.97, 8 blocking and 5 major objections) and `ballots/round3/xai-spec09.raw.txt` (reviewer B, ACCEPT_WITH_CHANGES, confidence 0.71, 9 blocking and 6 major). Both are valid ballots. The text they reviewed is `snapshots/round3/0.1.3.3.9 Rust Workspace Testing Roadmap and Contributing.md`.

Classes: **a** real defect, design changed; **b** text missing or ambiguous, text written; **c** cannot be settled on paper, declared open; **d** reviewer is wrong, rebutted.

"Met?" is the author's reading of the reviewer's own withdrawal condition. It is not the reviewer's.

## 1. Objections

| Rev. | Id | Sev. | Claim | Class | What was done | Section | Met? |
|---|---|---|---|---|---|---|---|
| A | R1 | BLOCKING | The simulation boundary contradicts itself: every disk use goes through `hn-io`, yet the engines do their own I/O; a real engine can lose an acknowledged write while every seed passes | a | The boundary is the `Store` trait. New crate `hn-store-mem` is the simulated store. The claim of simulation is limited to project code given a store that keeps INV-S1 to INV-S6. Real engines are covered by BAS-1 (owned by `0.1.3.3.3`) and by a new end-to-end crash campaign on the built node | 2, 4.3, DR-0027 items 1 to 6 | Yes |
| A | R2 | BLOCKING | The row-order dependency rule puts `hn-range` above `hn-journal`, whose seal it must coordinate | a | The rule is stated as row order and checked by CI. `hn-journal` moved above `hn-range`. New section 2.1 gives every composed state machine one owning crate; `hn-range` alone owns the move and calls four named journal operations | 2, 2.1 | Yes |
| A | R3 | BLOCKING | The migration has no stable source snapshot and no comparison oracle | b | DR-0029 rewritten: immutable source snapshot with a manifest; total accounting of files and records; canonical projection and a domain-separated hash computed on both sides; migration manifest; rules for malformed, duplicate, colliding and dangling records; delta and cutover against a final snapshot taken after writes stop | DR-0029 items 2 to 8, 12 | Partly. The field mapping itself cannot be written without scanning the store (open item D-2) |
| A | R4 | BLOCKING | The binding GQL language is absent | c | The profile was not written. DR-0005 now says in terms that accepting it does not accept a query contract; lists what a profile must contain; forbids any claim of GQL support, any endpoint and any `hn-query` code until the profile is accepted by its own T2 decision | DR-0005 items 2, 3; 8.1 D-1 | **No.** The condition asks for the complete profile in normative text before DR-0005 is approved |
| A | R5 | BLOCKING | M7 lets a release ship with a disclosed critical defect | a | Severity classes and a release gate: no open Critical or High; independent retest of every fix; Medium and Low only with a named human, reason and deadline | 4.6; M7 exit 1 | Yes |
| A | R6 | BLOCKING | The refusal names key-holding hosts before authorization | a | The refusal names no host to anyone. Without a grant the answer is the fixed-size `NOT_FOUND`; with one it is `QUERY_NOT_AVAILABLE_HERE` with no host list; hosts are found through gated resolution | DR-0005 item 5; M5 exit 4 | Yes here. `0.1.3.3.7` still says the code names hosts (section 3 below) |
| A | R7 | BLOCKING | IOCP is not readiness-based; "saturated" is untestable | a | Item 2 says event-driven, readiness or completion by platform. Item 5 is a policy: off by default, server only, a measured idle fraction, bounded spin after leaving saturation, an energy ceiling with automatic switch-off, telemetry, and a test | DR-0026 items 2, 5 | Yes. Thresholds are proposals |
| A | R8 | BLOCKING | The conformance suite has no coverage or pass contract | b | Coverage matrix of twelve classes, mapped to each surface; pass, waiver and claim rules; no waiver for the security classes | 6.1, 6.2; DR-0030 item 3 | Partly. Class C12 requires an independent implementation of the formats and a verifying client, not a second node (D-11) |
| A | R9 | MAJOR | No link between a passing model and the code | b | Action map, trace events, trace check against the model, action coverage, stated fairness assumptions and bounded liveness checks; merge gate G4 | 4.2.1, 4.7 | Partly. Whether trace checking is affordable for every model is untested (D-10); the text says it is not a proof of refinement |
| A | R10 | MAJOR | "Survives a compromised signing key" has no key hierarchy behind it | b | The claim is replaced by a precise one. Rules U1 to U9: four roles, offline root threshold held by humans, release threshold plus release log plus reproducible build, what online keys can and cannot do, expiry, rollback, replacement, the unrecoverable case, tests | 4.5 | Partly. Key holders and ceremony belong to `0.1.3.3.13` (D-7) |
| A | R11 | MAJOR | Cross-range queries have no binding budget | b | Hard limits for ranges contacted, concurrency, rounds, intermediate bytes, result, deadline, CPU and cost units; concurrent dispatch required; partial-result metadata | DR-0005 item 6 | Partly. A joule limit is not set (D-15); the numbers are proposals |
| A | R12 | MAJOR | A ports-and-adapters boundary would be simpler | a | Adopted: traits in the first row, simulated and real implementations as separate crates (`hn-store-mem`, `hn-sim`, `hn-io-os`, the engine adapters), one owner per transition | 2, 2.1 | Yes |
| A | R13 | MAJOR | Parsing every earlier version forever is a growing attack surface | a | A format floor and the suite floor; the serving path parses nothing below them; old decoders only in an offline conversion tool; owner-signed state converted by the owner | 6.3; DR-0030 item 4 | Yes here. The overview and `0.1.3.3.13` still say read-all (section 3) |
| B | R1 | BLOCKING | M2 and M4 can pass while the real engine loses a write reported durable | a | M2 and M4 exits require a passing BAS-1 result for every shipping backend and the end-to-end crash campaign with a pass mark of zero; M2 requires a test that a single-device node never reports above `local` | M2 exit 4 to 6; M4 exit 4; DR-0027 items 5, 6 | Yes |
| B | R2 | BLOCKING | The refusal is an existence oracle and a map of key-holding nodes | a | As A-R6. The probe of reviewer B's third prediction is the M5 exit test | DR-0005 item 5; M5 exit 4 | Yes here |
| B | R3 | BLOCKING | The simulation rule, the layer rule and the engine exemption cannot hold together; `hn-crypto` cannot reach randomness | a | `hn-io` (traits only) is the first row; `hn-crypto` takes randomness through `Entropy`; the exemption is part of the rule from the first commit and covers only the engines' internal file I/O | 2; DR-0027 items 1, 2 | Yes. The exemption names two engine adapters and the LMDB fallback; the cold tier is project code and is not exempt |
| B | R4 | BLOCKING | No downgrade floor on the serving path | a | As A-R13 | 6.3; DR-0030 item 4 | Yes here |
| B | R5 | BLOCKING | DR-0002 item 2 forbids a host name or region anywhere in a link record | b | Item 2 is limited to the address and to the fields that identify the ends of a link, the link, and where they are held. Properties, evidence, provenance and copied fields are content | DR-0002 item 2 | Yes |
| B | R6 | BLOCKING | The migration hash has no defined bytes; an encrypted capsule cannot hash like the source | b | The canonical projection, the algorithm identifier, the exclusions, the two-sided computation, and a total order for history that drops no snapshot | DR-0029 items 4 to 6 | Partly, as A-R3 |
| B | R7 | BLOCKING | Public resolution at M5, conformance at M7 | a | A release is defined; an interface is stable only with its tests; rule R-B and M5 exit 2 forbid a public endpoint before a release whose suite covers it | DR-0030 item 1; 5 (R-B); M5 exit 2 | Yes |
| B | R8 | BLOCKING | An invariant check is required before merge and also waivable in the release notes | a | No merge without the check. A release-note gap is allowed only for a feature absent from the build | 4.1; 4.7 G3; DR-0027 item 8 | Yes |
| B | R9 | MAJOR | MCP is in the M5 gateway with nothing keeping it off | b | The gateway row makes MCP and GQL compile-time features that are off in every release build until their gates pass; M5 exit asserts no listener | 2 (`hn-gateway`); M5 exit 5 | Yes |
| B | R10 | MAJOR | Stub writes at M4, authorization at M5 | a | `hn-identity` and `hn-authz` delivered from M2 (rule R-A). Merge gate G5 puts the capability check and rate limit in the same change as the path. M4 exit tests reviewer B's first prediction at zero | 5 (R-A); 4.7 G5; M4 exit 5 | Yes |
| B | R11 | BLOCKING | DR-0005 is headed T2 but the register lists it as T3 | d | Kept at T2. See Rebuttals | DR-0005 heading | Rebutted |
| B | R12 | MAJOR | MA, MS and MC are not binding | a | They bind through the merge gate with the same force as M1 to M9; the sentence that said otherwise is withdrawn; MS gains the Librarian takeover properties of `0.1.3.3.10` section 18 | 4.2; 4.7 G2 | Yes. The properties are this document's until the owning specifications adopt them (D-9) |
| B | R13 | MAJOR | M6 exits on a 10^4 simulation; busy-poll has no threshold; no readiness backend for WASM | b | M6 requires a resolution cost model checked by a load test at the overview's miss rate; the 10^4 simulation is stated not to be evidence of the scale targets; busy-poll policy as A-R7; `poll_oneoff` under WASI named | 4.8; M6 exits 3, 4; DR-0026 items 2, 5 | Partly. The cost model is an extrapolation (D-14) |
| B | R14 | MAJOR | zstd in the layer-0 codec can expand untrusted bytes with no cap | b | `hn-codec` has no decompressor. Decompression exists only for authenticated transport frames, with declared length and the 16-to-1 limit of `0.1.3.3.1`, and for node-local storage. Every decoder is bounded and charged to the request. A dictionary used before encryption is named by hash in the authenticated data | 3; 4.4 | Partly. See Rebuttals for the storage dictionary |
| B | R15 | MAJOR | One merge gate would be stricter and simpler | a | Adopted as section 4.7. Open questions 5 and 8 are answered by it. The seed corpus is finite: a fixed list, every seed that ever failed, nightly fresh seeds, each run twice | 4.7; 4.3; DR-0027 item 7 | Yes |

Counts over the 28 objections: **a** 16, **b** 10, **c** 1, **d** 1.

## 2. Votes with a required change

| Rev. | Decision | Vote | Required change | Disposition |
|---|---|---|---|---|
| A | DR-0002 | ACCEPT | none | Item 2 changed for B-R5; the invariant A accepted is unchanged |
| A | DR-0005 | REJECT, blocking | The complete profile; authorization and indistinguishable failure before any host is named | Second part done. First part **not met** (A-R4) |
| A | DR-0026 | ACCEPT_WITH_CHANGES, blocking | Readiness or completion; measurable busy-poll policy | Done |
| A | DR-0027 | REJECT, blocking | Simulated store at the production boundary; narrowed claim; real-engine tests | Done |
| A | DR-0029 | REJECT, blocking | Snapshot or journal position, delta, canonical manifest, hash domain, counts, error handling | Done, except the field mapping (D-2) |
| A | DR-0030 | REJECT, blocking | Conformance matrix; isolated legacy conversion; downgrade rules | Done, with the limit of D-11 |
| B | DR-0002 | ACCEPT_WITH_CHANGES, blocking | Limit item 2 to endpoint-identity fields | Done |
| B | DR-0005 | ACCEPT_WITH_CHANGES, blocking | Label T3; identical refusal; no host named without a grant | Refusal done, and stricter than asked: no host is named even with a grant. Tier rebutted |
| B | DR-0026 | ACCEPT_WITH_CHANGES, not blocking | Measured idle threshold, default off, inside the joule budget; WASI poll; io_uring must not register buffers holding keys or plaintext | All three done |
| B | DR-0027 | ACCEPT_WITH_CHANGES, blocking | Layer-0 traits; exempt only the engines; no merge without model or check; M2 and M4 tied to a kill campaign; finite corpus | Done |
| B | DR-0029 | ACCEPT_WITH_CHANGES, blocking | Projection, algorithm identifier, exclusions, non-chain history | Done, except the field mapping (D-2) |
| B | DR-0030 | ACCEPT_WITH_CHANGES, blocking | Floor on the serving path; define a release | Done |

## 3. Contradictions listed by the reviewers

| Rev. | Contradiction | Disposition |
|---|---|---|
| A | DR-0027 item 1 against item 5 | Closed: the exemption is in the rule (A-R1, B-R3) |
| A | Section 4.3 "whole database" against item 5 | Closed: 4.3 states what is inside and outside |
| A | `hn-range` above `hn-journal` | Closed (A-R2) |
| A | DR-0005 names hosts; overview 3.5 and M5 say nothing is revealed | Closed here. Open in `0.1.3.3.7` sections 6.2 and 16.2 |
| A | IOCP called readiness-based | Closed here. The overview register and `0.1.3.3.3` section 14 still use the word |
| A | Read every earlier version against the downgrade floor | Closed here. Open in the overview (DR-0062) and `0.1.3.3.13` OP-18 |
| B | DR-0005 T2 against a T3 register | No contradiction exists; see Rebuttals |
| B | DR-0027 item 1, item 5 and "not negotiable" | Closed |
| B | `hn-crypto` layer 0, `hn-io` layer 1; same-layer edges of `hn-journal` | Closed: `hn-io` is the first row; the rule is by row, so the edges from `hn-journal` to `hn-authz` and `hn-identity` are legal and checked |
| B | Check before merge, and waivable | Closed (B-R8) |
| B | DR-0005 refusal against overview 3.5, 3.6 and M5 | Closed here |
| B | DR-0030 item 4 against DR-0022 | Closed here |
| B | DR-0030 item 1 against a roadmap with public access before the suite | Closed (B-R7) |
| B | "Every exit criterion is a test" against signatures at M0 and M7 | Closed: an exit criterion is a test, a published measurement or a signed record; the hand-over is stated not to be an exit criterion |
| B | MCP in the M5 gateway | Closed (B-R9) |
| B | "No code before its model" against MA, MS, MC not accepted, and question 5 open | Closed (B-R12, B-R15) |
| B | DR-0002 item 2 against evidence and provenance | Closed (B-R5) |
| B | M2 single-device personal mode against "cannot promise durability" | Closed: M2 exit 6 |

## 4. "Must settle before code"

| Rev. | Item | Class | Disposition |
|---|---|---|---|
| A, B | Question 1: `hn-graph` and `hn-range` | b | Proposed answer: separate, joined by one trait bound in `hn-core`. Confirmed by the vote on this document |
| A | Question 2: first server backend | c | No server backend is needed before M6; fjall only on a BAS-1 pass and the 24-hour run. D-5 |
| A | Question 3: Raft library | c | D-3: a spike under the simulator. Blocks the first cluster-mode code |
| A | Question 4: QUIC, relay, NAT boundary | c | D-4. Blocks `hn-net` |
| A, B | Question 5: models before M2 | b | Answered: sections 4.2 and 5.1 bind each model to code, formats and a milestone exit |
| A, B | Question 6: position of M3 | b | Kept before M4; a rehearsal on the existing data is added to M1 so the formats meet real data before the freeze |
| A, B | Question 7: crates or modules, and the range and journal dependency | a | Separate crates; dependency resolved (2, 2.1) |
| A, B | Question 8: MA, MS, MC | a | Binding (4.2, 4.7). Adoption of the properties by their owners is D-9 |
| A, B | Question 9: the `hn-gql/1` profile | c | **Not settled.** D-1 |
| B | Section 7.4: licence and contributor agreement before outside code | c | Rule added to 7.4; founder decision; D-8 |
| A | Simulated against real storage boundary | a | Done (A-R1) |
| A, B | Migration snapshot, hashes, accounting, source errors, unordered history | b | Done; field mapping is D-2 |
| A | Conformance matrix, pass criteria, waivers, independent-implementation gate | b | Done; D-11 limits the last |
| A | Audit severity gates and independent retest | a | Done (4.6) |
| A | Model-to-code traceability; fairness and liveness assumptions | b | Done (4.2.1); D-10 |
| A | Update-key roles, thresholds, rollback, recovery | b | Done as requirements (4.5); ceremony is D-7 |
| A | Legacy-format isolation, limits, downgrade and retirement | a | Done (6.3) |
| B | Layer-0 home of the traits; same-layer edges | a | Done |
| B | Finite double-run seed budget; definition of saturated; decoder expansion cap | b | Done (4.3, DR-0026 item 5, 4.4) |
| B | Capability check with the first stub write; MCP off; no public M5 endpoint before its tests | a | Done (G5, `hn-gateway` row, R-B) |
| B | Restore DR-0005 to T3 | d | Rebutted |

## 5. Reviewers' predictions

Kept as tests, not argued with.

| Rev. | Prediction | Where it is now a test |
|---|---|---|
| A | The first full migration needs at least one reconciliation rerun | DR-0029 item 8: a rerun is recorded with its cause. The author expects the reviewer to be right |
| A | A real storage crash test finds a state the simulator cannot reproduce | BAS-1 and the end-to-end crash campaign (DR-0027 items 5, 6). The pass mark is zero; if the prediction holds, the backend fails on that platform |
| A | Two implementations pass the recorded suite and still disagree | Class C12 (6.1), run before M7 |
| B | An M4 build acknowledges a stub write with no capability | M4 exit 5, threshold zero |
| B | A shipping backend loses or duplicates an acknowledged write the simulator called durable | As A's second prediction |
| B | An unauthorized query for a live address is distinguishable from one for an address never issued | M5 exit 4, 1,000 pairs, threshold zero |

## 6. Items applied from other round-three records

The task asked that the "Changes needed elsewhere" of the records already present be applied where they are addressed to `0.1.3.3.9`. Records present: spec01, spec02, spec03, spec04.

| From | Item addressed to `0.1.3.3.9` | Applied |
|---|---|---|
| spec01 | M1 exit criteria name the vector list of O-2 | M1 exit 1 lists it; exit 2 requires a second implementation with no shared codec code to reproduce every vector, encoding and decoding |
| spec01 | M1 exit names the format decisions O-3, O-7, O-12 | M1 exit 3, with O-6a and the M1-blocking items of `0.1.3.3.3` and `0.1.3.3.4` |
| spec01 | The model list includes O-8 (capsule import never makes a refused link effective) and O-9 (INV-A3 with block grants across split, merge and move) | 4.2: O-8 in M3 and M4; O-9 in M2 and M8; ownership of the grant partition in 2.1 |
| spec03 | Models M2, M3, M4 and M7 extended as O-13 states (and O-5 for the sealed form) | 4.2, third column |
| spec03 | The tests of its section 19 | Placed at M2 exit 7, M4 exit 7 and M6 exit 2 |
| spec03 | BAS-1 in the release checklist | DR-0027 item 5; DR-0030 item 1 (the test report); M2 exit 4, M4 exit 4, M6 exit 2, M7 exit 5 |
| spec04 | Nothing in its record is addressed to `0.1.3.3.9` by name. From `0.1.3.3.4` revision 3 section 13: model M9 (idempotency and replay) added; M10 reserved; M2 and M3 renamed to match; the reviewer predictions it adopts as tests; the verification of 13.2; the measurements behind OI-1 to OI-8 and OI-14 | 4.2; 4.8; M4 exit 6; section 5.2 |
| spec02 | Nothing addressed to `0.1.3.3.9` by name. From its open items: O1 (the cases and properties the link model must cover), the checker tests of 7.4, the sealed-quarantine budget test, O8 and O9 | 4.2 (M4); M4 exit 7; 4.8 |
| all four | Each specification's open items say which milestone they block | New section 5.2 places every one |

Also applied from the crate responsibilities the revised specifications imply: the seal mark and extent rows (`0.1.3.3.3` 2.5.3) in `hn-journal`; the idempotency table and barrier entry in `hn-log`; `hn-store-mem` as the model of BAS-1 Part A; the cold tier as simulated project code.

One reading to flag. `0.1.3.3.2` item O1 and overview DR-0007 say the link protocol is modelled before the format freeze, and `0.1.3.3.1` O-8 blocks the "M1 freeze". Taken together they put models M3 and M4, and one joint run with M2, **before M1 exits**. Revision 3 follows that. It moves a large piece of work to the front of the roadmap; if the panel thinks that is too strict, the alternative is to let M1 exit with the link formats marked not frozen, and that would need the other specifications to say so.

## 7. Changes needed elsewhere

None of these was made.

| Document | Change | For |
|---|---|---|
| `0.1.3.3.0` Overview, register | DR-0026: "readiness-based I/O by default" should read "event-driven I/O, readiness or completion by platform" | A-R7 |
| `0.1.3.3.0`, register | DR-0062: "read-all-earlier formats" should read: formats at or above a published floor on the serving path; lower formats by offline conversion | A-R13, B-R4 |
| `0.1.3.3.0`, register | A new decision record for the `hn-gql/1` profile, T2 (or T3 if the panel prefers), so that DR-0005 item 2 has something to point at | A-R4 |
| `0.1.3.3.0`, section 6 | Optionally: say that the scale targets are checked by a cost model and staged operation, not by simulation | B-R13 |
| `0.1.3.3.2` INV-L12 | "No link record or stub contains a node identifier, endpoint or range identifier" has the same over-breadth as the old DR-0002 item 2. Limit it to the identifying fields | B-R5 |
| `0.1.3.3.3` section 14 | The backend table says "Readiness-based (epoll, kqueue, IOCP)"; name the simulated store `hn-store-mem`; cite the end-to-end crash campaign beside BAS-1; INV-SD1 to cite the corpus of `0.1.3.3.9` section 4.3 | A-R1, A-R7, B-R15 |
| `0.1.3.3.3` section 13.1, `0.1.3.3.1` section 8.5 | The decompression-window limit is proposed in the spec03 record and is not yet in `0.1.3.3.1`. Section 4.4 here cites it as a proposal | B-R14 |
| `0.1.3.3.4` section 12 | Still says "a file export of the result matches the source by content hash". Replace with a reference to DR-0029 items 2 to 8 | A-R3, B-R6 |
| `0.1.3.3.4` section 13.1 | Add to its own table the extensions the other specifications asked for and section 4.2 here lists (O-8, O-9, O-13, O-5 of the other documents), so the owner of M1 to M9 states them | spec01, spec03 |
| `0.1.3.3.5` | Adopt or correct model MA and its properties; make gated resolution (4.8) the stated way to find a node that can run a query; publish the resolution cost model that M6 checks | B-R12, A-R6, B-R13 |
| `0.1.3.3.6` | Adopt or correct model MC; state a format floor beside the suite floor of DR-0022 item 3; state the conformance test for the agent mediator that the MCP feature waits for | B-R12, B-R4, B-R9 |
| `0.1.3.3.7` sections 6.2 and 16.2 | `QUERY_NOT_AVAILABLE_HERE` "names hosts that can" and "naming replicas that can answer": remove. The code goes only to a caller entitled to know the object exists, and names no host. Until this is changed the two documents disagree and A-R6 and B-R2 are met in one of them only | A-R6, B-R2 |
| `0.1.3.3.7` section 6.4 | Add the cross-range limits of DR-0005 item 6, or own them and have DR-0005 cite them | A-R11 |
| `0.1.3.3.7` sections 2.1, 16.1, 17.2 | Stage C gate: a release whose suite covers the surface. 16.1: "an object written under version 1 stays readable" becomes the floor rule. 17.2: adopt classes C1 to C12 and the pass and waiver rules. `HELLO` announces experimental interfaces | B-R7, A-R8, A-R13 |
| `0.1.3.3.8` E3, INV-E2, section 5.4 | Adopt the busy-poll policy of DR-0026 item 5 and give the energy ceiling a budget figure | A-R7, B-R13 |
| `0.1.3.3.10` section 18 | Adopt or correct model MS, which now includes takeover and term handling | B-R12 |
| `0.1.3.3.13` OP-18 | "A node reads every earlier capsule and log format version" becomes the floor rule of section 6.3 | A-R13, B-R4 |
| `0.1.3.3.13` OP-24 and ceremonies | Carry rules U1 to U9: key holders, thresholds, the replacement drill, the unrecoverable case. Map the audit severity classes of 4.6 to its incident severities. Add the busy-poll fields to the telemetry allow-list | A-R10, A-R5, A-R7 |
| `0.1.3.3.1` | Name the domain `hn/migrate-record/v1` among the hash domains, or state that domains outside the format are registered elsewhere | A-R3, B-R6 |

## 8. Declared open items

These are section 8.1 of the specification, with the same identifiers.

| # | Open | Settled by | Blocks |
|---|---|---|---|
| D-1 | The `hn-gql/1` profile does not exist | An author with ISO/IEC 39075:2024 in hand; a T2 decision | Any GQL claim; `hn-query`; stage E |
| D-2 | Migration field mapping; derived-file patterns; address collisions | Read-only scan of the existing store; T2 acceptance of the table | M1 rehearsal; start of M3 |
| D-3 | Raft library under the simulator with joint configuration | Spike; T1 | First cluster-mode code |
| D-4 | QUIC library and relay over the `Net` trait | Spike and traversal measurement; T1 | `hn-net` |
| D-5 | fjall on server profiles | BAS-1 and the 24-hour W3 and W4 run | M6 |
| D-6 | Every number first stated in revision 3 | First runs; T1 parameters | Quoting any of them as a result |
| D-7 | Update key holders, ceremony, thresholds | `0.1.3.3.13` under DR-0062 | First network update (M5) |
| D-8 | Licence and contributor agreement | Founder | Outside code contributions |
| D-9 | Properties of MA, MS, MC not yet adopted by their owners | `0.1.3.3.5`, `0.1.3.3.6`, `0.1.3.3.10` | Nothing; they bind meanwhile |
| D-10 | Whether trace checking is affordable per model | Prototype on M9 before M2 | Merge gate G4 as written |
| D-11 | Scope and builder of the independent implementation for class C12 | Decision on scope and funding | M7 exit 3 |
| D-12 | Mapping of an auditor's scale to the severity classes | Agreed in writing at engagement | M7 gate |
| D-13 | No model has been written or run | The models | All gated code |
| D-14 | Whether the design reaches the scale targets | Cost model (an extrapolation) and staged operation | Any statement that the targets are met |
| D-15 | A joule limit per query | Measurement at M6 | Nothing in the first version |

## 9. Rebuttals

**To reviewer B, R11 and the vote on DR-0005 (the tier).** The objection says the overview's register lists DR-0005 as T3. It lists T2. The row reads: "DR-0005 | T2 | Property-graph data model; ISO GQL as the query language; RDF export", at line 315 of `0.1.3.3.0 Architecture Overview.md` and at the same line of the round-three snapshot `snapshots/round3/0.1.3.3.0 Architecture Overview.md`, which is the text the ballot was cast against. Section 9 of the specification therefore matches the register, and M0's founder signature on T3 items is not bypassed, because this is not a T3 item. If the reviewer's point is that a query language with security limits *should* be T3, that is a proposal to change the register, which this task may not edit; it is a reasonable proposal and is noted under "Changes needed elsewhere" as an option for the profile's own decision record. The underlying worry is also smaller after revision 3, because DR-0005 no longer adopts a query contract at all.

**To reviewer B, R14 (dictionary bytes in the hashed content), in part.** The condition asks that dictionary bytes be "authenticated and included in the hashed content". For a dictionary used before encryption that is now the rule (4.4). For the storage engine's own dictionaries it is deliberately not: `0.1.3.3.3` rule D1 makes them node-local, never part of a capsule and never hashed, precisely so that a sample of one owner's records is not turned into something stored, addressed and copied. The attack in the objection (a dictionary that changes the decoded bytes) does not succeed against them: every hash is over canonical uncompressed bytes, and a value is checked against its hash or checksum after decompression and before use, so a wrong dictionary yields an error. The expansion half of the objection is accepted in full.

**To reviewer B, R3 (three named engine crates).** The condition exempts "the three named engine crates". Revision 3 exempts two, plus the LMDB fallback if it is ever used. `hn-store-cold` is the project's own code; `0.1.3.3.3` section 14 says it goes through the traits and is simulated, and exempting it would shrink what simulation covers. This is stricter than the condition, not a refusal of it.

**To reviewer A, R8 and the vote on DR-0030 (differential tests between independent implementations).** Accepted as class C12, with a stated limit: the independent implementation that M7 requires covers the formats and a verifying client, not a second node. A second full node before 1.0 is not something this plan can promise, and saying otherwise would be a claim without a builder behind it. The limit and what it leaves unseen are declared (D-11).

## 10. Not met

Stated once, plainly.

1. **A-R4 and A's vote on DR-0005 are not met.** The `hn-gql/1` profile was not written. Writing it needs the text of the ISO standard; a feature list from memory would be an invention. What was done instead is to stop DR-0005 from reading as approval of a query language: it now approves the data model and the limits, and forbids any GQL claim, endpoint or code until the profile is accepted separately. The reviewer asked for more than that.
2. **A-R3, B-R6 and the DR-0029 votes are met in rule and not in data.** The field mapping does not exist (D-2), so nobody can yet compute a projection.
3. **A-R6, B-R2, A-R13 and B-R4 are met in this document only.** `0.1.3.3.7` still says the refusal names hosts, and the overview and `0.1.3.3.13` still say a node reads every earlier format.
4. **A-R8 is met short of a second node** (D-11).
5. **A-R9 depends on an untested technique** (D-10), and is honest that trace checking is not a proof.
6. **A-R10's ceremony is not here.** The requirements are; the key holders and procedure are owed by `0.1.3.3.13` (D-7).
7. **B-R12 is met by this document's gate**, while the specifications that own the three protocols have not adopted the model properties (D-9).
8. **B-R13's scale half rests on an extrapolation** (D-14).
9. **B-R11 is rebutted, not met.**
10. **Every threshold introduced in revision 3 is an unmeasured proposal** (D-6): seed counts, kill counts, fuzzing hours, busy-poll figures, query caps, metadata lifetimes, deadlines and notice periods.
11. **No model, test, vector or measurement named in the revision exists.** The revision says what must pass. Nothing has.
