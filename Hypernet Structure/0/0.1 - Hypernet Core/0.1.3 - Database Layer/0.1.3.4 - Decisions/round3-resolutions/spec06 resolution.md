---
ha: "0.1.3.4.4.6"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "author's resolution; objections stay open until the reviewer withdraws them"
visibility: "public"
---

# Round 3 resolution: 0.1.3.3.6 Security, Identity and Trust

This is the author's answer to the two round-three ballots on `0.1.3.3.6 Security Identity and Trust`. It records what was changed in revision 3 of that specification and what was not. It is not a ruling: every objection stays open until the reviewer who raised it withdraws it.

- **Reviewer A** = `ballots/round3/openai-spec06.raw.txt` (overall REJECT, confidence 0.98; 13 blocking, 2 major). The file is a valid ballot.
- **Reviewer B** = `ballots/round3/xai-spec06.raw.txt` (overall ACCEPT_WITH_CHANGES, confidence 0.71; 12 blocking, 3 major). The file is not pure JSON: one sentence of prose precedes the object ("The review needs the rest of the decision text that was cut from the message. I will read that section and then answer with the JSON only."). The object that follows is complete and was used as the ballot. The sentence suggests the reviewer's first view of the decision text was cut short; the ballot votes on every decision through DR-0038, so the reviewer appears to have read the rest before answering. This could not be confirmed.
- Only `0.1.3.3.6` was edited. Everything that needs a change in another document is listed in section 5 and has **not** been made.
- **Nothing was measured, no formal model was run, and no primary standard was read during this revision.** Where a reviewer's withdrawal condition includes a model run, a measurement, a reading of a standard, test vectors, an attorney's review or a founder's decision, the objection is marked partly met or not met however complete the text is.
- This record also applies the items that the round-three resolution of `0.1.3.3.2` (`spec02 resolution.md`, section 5) addressed to `0.1.3.3.6`. They are in section 6.

Classes: **a** real defect in the design, design changed; **b** text missing or ambiguous, normative text written; **c** cannot be settled on paper, declared open; **d** reviewer believed wrong, rebuttal given. Where two letters appear, the first is the main one and is the one counted.

Status words: **met in text** (the withdrawal condition is answered by text in this specification alone); **partly met** (answered here, but the condition also needs a model run, a measurement, an outside decision, or a change in another document); **not met**.

Counts by main class: a 18, b 10, c 1, d 1.

## 1. Objections

| Reviewer | ID | Severity | Claim, in one line | Class | What was done | Section changed | Status |
|---|---|---|---|---|---|---|---|
| A | R1 | BLOCKING | The hybrid HPKE construction is not specified well enough to interoperate or to establish its security | b, c | The KEM is named: X-Wing, used unmodified, with no combiner of the project's own. Envelope fields, associated data, `info`, encapsulation length and failure behaviour are specified. Every identifier and size is marked as written from memory and unverified. Vectors are required of two independent implementations before the format freezes | 5.1.1; DR-0022 items 10 to 12 and table | **Not met.** The construction is named and its encodings are written. The primary standards were not read and no vectors exist (O-2) |
| A | R2 | BLOCKING | HPKE is applied to group and subject keys that the text describes as symmetric | a | Recipients are typed. Subject and sealed keys are KEM key pairs wrapped by HPKE. A group recipient is a symmetric key exported from an MLS epoch, wrapped by AES-256-GCM under a key derived per envelope, with a stated nonce, associated data, rotation and identifier | 5.1, 5.1.1; DR-0018 items 3, 5, 9 | Met in text |
| A | R3 | BLOCKING | A delegated placement authority can promote a host into the plaintext boundary | a | Class O exists only under an enrolment record signed by the owner's principal signing keys. The power is not a capability verb and cannot be delegated. A placement record may only cite an enrolment hash; a label without one is treated as class C. Keys reach a node only through an owner device that has verified the enrolment | 3, 3.1 (INV-32); DR-0019 items 3, 4 | Partly met: the placement record format in `0.1.3.3.5` and the Librarian's policy in `0.1.3.3.10` must carry and respect the enrolment hash |
| A | R4 | BLOCKING | Erasure is undefined for a DEK with several independent wraps | a | Erasure enumerates every DEK in scope and every envelope in every revision of its owner-signed envelope set, destroys all of them on controlled stores, and collects host acknowledgements. Erasing a subject erases every DEK that ever had an envelope to that subject key. An owner reads subject-tagged data through the subject key. Envelopes and ciphertext kept by recipients are a named line of the residual schedule | 12.2, 12.2a, 12.3a; DR-0020 items 1, 3, 4, 7; DR-0018 items 10, 11 | Partly met: the envelope-set record must exist in `0.1.3.3.1`. An acknowledgement is a host's statement, not proof of deletion, and the text says so |
| A | R5 | BLOCKING | "Personal data never appears in a clear stub" contradicts the retained public stubs | a, c | INV-21 and INV-4 are narrowed to personal content. Identifiers and link relationships are stated to be potentially personal data. A table gives restriction, erasure and what remains for links from and to an erased object, sealed stubs, and the address and key history | 4.3 (INV-4), 12.3 (INV-21), 12.3a; DR-0020 items 2, 3 | Partly met: whether permanent pseudonymous identifiers and other owners' links are compatible with an erasure right needs an attorney (O-9) |
| A | R6 | BLOCKING | The revocation bound contradicts itself: maxima that an owner may exceed | a | The maxima (15 minutes, 24 hours, 90 days) are absolute and every verifier rejects a longer token. Defaults are separate (15 minutes, 24 hours, 30 days). An owner may lengthen only a standing grant, only up to 90 days. The worst-case bound is stated against the maxima | 6.2 (INV-12), 6.3; DR-0021 items 6 to 8 | Met in text. The overview's sentence on longer offline validity should name the ceiling |
| A | R7 | BLOCKING | The identity root is not implementable and a split key history is not excluded | b, c | A canonical byte format for key events; the PID formula; sequence and predecessor rules; acceptance only with inclusion in a key transparency map that holds one event per principal and number; a deterministic rule for conflicting events | 4.2, 4.2.1 to 4.2.3 (INV-33); DR-0034 items 1 to 3, 12 | **Partly met.** All of it is written. None of it is model-checked (O-1), and the reviewer's condition says "model-checked" |
| A | R8 | BLOCKING | A stolen current device can cancel recovery for ever | a, c | A device may cancel once. A re-asserted recovery is disputed for 14 days and then takes effect unless the pre-committed rotation key ends it or guardians withdraw. The principal is restricted while pending or disputed. Every step is published | 5.5; DR-0034 item 13 | **Partly met.** Written, not model-checked (O-1). An owner with no offline key and colluding guardians loses the account in 17 days; that is stated as residual risk 21 |
| A | R9 | BLOCKING | The outage rule may reject the device removal that contains a stolen key | b | The rule lists everything always accepted while unanchored (device remove, delegation revoke, epoch raise, retiring rotation and seven more), everything refused, and how an unanchored event becomes witnessed without rollback | DR-0035 item 5; 4.2.2, 4.2.3 (INV-34); 10.3 | Partly met: `0.1.3.3.4` section 3.5.1 and `0.1.3.3.5` section 7.9 hold the same rule in the older words |
| A | R10 | MAJOR | Rotating a shared salt at every capability departure is an amplification point | a, c | Rotation is coalesced to one per 24-hour interval and only if a salt-holding capability left; the owner may mark at most 4 urgent revocations per range per day; what a former reader keeps meanwhile is stated; the added anchor work is bounded | 10.3; DR-0035 item 7 | **Partly met.** Not load-tested (O-5), and `0.1.3.3.5` section 4.7.1 still has the earlier rule |
| A | R11 | BLOCKING | The precedence decision contradicts offline-verifiable capabilities | b | INV-13 applies to relationship-derived authorization only. The conflict table now allows a valid capability when relationship state is stale and denies a relationship grant in that case. The flow, section 6.1 and the revocation bound agree | 6.4 (INV-13), 6.6; DR-0021 item 9; DR-0032 | Met in text |
| A | R12 | BLOCKING | Logging every denial in an anchored stream is a storage and signing amplifier | a | Denials by callers that are unauthenticated, fail validity or hold nothing on the range are counted in fixed-size records and cause no object, log entry, anchor or witness work. Audit events begin once the caller holds a valid capability or grant on the range, with an hourly cap | 11 (INV-38); DR-0036 items 1, 7 | Met in text |
| A | R13 | BLOCKING | Human confirmation and gate records are not bound to the exact effect | b | An action authorization record binds the normalized action, destination, payload hash, disclosed objects, purpose, agent and capability, session and read set, nonce and expiry, and is used once. Eight conformance tests are listed | 14, 14.1 (INV-39); DR-0037 items 4, 7, 10 | Met in text. The tests are defined; none can be run before code exists |
| A | R14 | BLOCKING | No sealed-data policy is actually selected | c | The conditional wording is removed and the recommended option is written as unconditional text for the founder's signature, with the migration rule. Until it is signed the engine refuses the `sealed` value and no sealed-class code is released | 8; DR-0033 | **Not met.** The condition is that the founder selects an option. That has not happened (O-7) |
| A | R15 | MAJOR | The post-test wording can outlive the software it describes | b | Each statement names the assessed release, report dates and open findings, expires after 12 months, and falls back on any material security change, which is defined | 1.2 item 8, 18; DR-0038 items 1 to 5 | Met in text |
| B | R1 | BLOCKING | Stolen current keys can deactivate or delegate, which pre-rotation does not stop | a, part d | Deactivation, privileged delegation and recovery-setup changes are delayed 72 hours. A rotation carrying `void_from` voids every widening or delayed event of the superseded keys, deactivation included, and keeps narrowing events. A delegation-revoke event exists. A conflict rule keeps narrowing events and lets the rotation replace a deactivation | 4.2, 4.2.2 to 4.2.4 (INV-34); DR-0034 items 6, 11, 12 | **Partly met.** One difference from the condition: a bounded delegation takes effect at once (rebuttal 2). Not model-checked (O-1) |
| B | R2 | BLOCKING | A principal that chooses its own witnesses can show two key histories | a | A key event counts only with an inclusion proof in the key transparency log under the DR-0035 quorum. Receipts from witnesses the principal chooses are optional and satisfy no policy | 4.2, 4.2.3 (INV-33); DR-0034 item 3; 10.5 | Met in text |
| B | R3 | BLOCKING | The suite tells implementers a per-segment key makes nonce reuse safe | a | A fresh random 96-bit nonce with every ciphertext, covered by the segment hash; a segment key derived per version and segment; a repeated key and nonce with a different ciphertext is rejected; the offending sentence is withdrawn | 5.1.1 (INV-37); DR-0022 item 9; DR-0018 item 4 | Met in text |
| B | R4 | BLOCKING | Key envelopes are outside the signed manifest, so a host can drop them unseen | a, part d | An owner-signed envelope-set record lists the hash of every envelope for a `key_id`. A read that omits a listed envelope, alters one or adds one fails verification | 5.1.1 (INV-35); DR-0018 item 11 | Partly met: the hashes are in a separate owner-signed record, not in the manifest (rebuttal 3), and the record must be defined in `0.1.3.3.1` |
| B | R5 | BLOCKING | A sealed DEK may be wrapped to a group key | a | A sealed DEK has envelopes to the owner's sealed encryption key only. Any other recipient type for a sealed object is rejected by writer, replicas and readers. Nothing releases a sealed DEK | 5.1.1 (INV-36), 8; DR-0018 item 9; DR-0033 item 1 | Met in text |
| B | R6 | BLOCKING | The revocation bound is not implementable, and the new-enemy check trusts a client-signed policy version | a | Lifetimes as A-R6. INV-13 uses a commit epoch assigned by the range log, at least as new as every revocation the range had committed; the client's value is only a lower bound. A version written under a key a removed reader holds is flagged and re-encrypted | 6.2, 6.4 (INV-12, INV-13); DR-0021 items 6 to 9; DR-0018 item 7 | Partly met: the policy epoch, commit epoch and `rekey_required` flag must be carried by `0.1.3.3.4` and `0.1.3.3.1`. Until re-encryption the protection is the hosts' check (residual risk 23) |
| B | R7 | BLOCKING | Any visibility may be paired with any class | b | Legal pairs: `public` with C0 only; `listed`, `granted`, `sealed` with C1 to C4. An illegal pair is malformed and fails closed. Class C may store C3 and C4 ciphertext; plaintext, indexes and key release stay on class O | 7.1 (INV-40); DR-0031 items 1, 3 | Met in text |
| B | R8 | BLOCKING | One request has two legal outcomes; the online check is missing on some allow paths | a | Address-space defaults are written at creation and are not a runtime step. A `granted` object under `2.*` is invisible to other AIs unless it is in the commons locker its account opened by an ordinary grant. The high-impact gate is on every allow path that rests on a capability or grant | 6.6, 7.4; DR-0031 item 8; DR-0032 | Met in text |
| B | R9 | BLOCKING | During a witness outage the owner cannot publish the event that contains a stolen device | b | As A-R9. Device remove, delegation revoke and a retiring rotation are honored unanchored; events that add a key, delegate, grant or placement stay refused | DR-0035 item 5; 4.2.2 | Partly met, for the same reason as A-R9 |
| B | R10 | BLOCKING | Erasure cannot be executed as specified, and a tombstone is an existence oracle | a | The confirmer is a second key of the same owner (another device or the offline recovery key) with a 24-hour cancel window. The three-reviewer gate applies only when the requester does not own the data. A tombstone of a non-public object goes to its owner only; others receive the INV-14 response | 12.2, 12.2a; DR-0020 items 5, 9 | Met in text. One addition the condition does not mention: an owner with one device and no offline key may confirm from that device after 72 hours, because otherwise that owner could not erase |
| B | R11 | BLOCKING | The storage key of a private stub is undefined, and one choice shows the source in clear | b | The key is `(target, sealed class, sealed_id)` with no source address or link reference. The type is hidden by default. Counts are stated as not padded. The blinded-source form is withdrawn | 9, 9.2 (INV-16) | **Partly met.** `0.1.3.3.2` has the type in clear by default and `0.1.3.3.3` has no storage tag for a sealed stub, so the three documents still disagree. The sending zone is visible to the host |
| B | R12 | BLOCKING | One sentence sets two retention outcomes after account erasure | b, c | After erasure only the non-personal skeleton remains; the 7-year period runs only while the account exists or was closed without erasure | 11; DR-0036 item 6 | **Partly met.** The condition also requires an attorney to confirm the sentence. Not done (O-8) |
| B | R13 | MAJOR | Every deny is an anchored object, so sybil principals can grow a victim's range | a, part d | As A-R12 | 11 (INV-38); DR-0036 item 7 | Met in text, with one difference: high-impact attempts by a caller with nothing on the range are counted, not stored (rebuttal 4) |
| B | R14 | MAJOR | A lapsed class O designation leaves plaintext on the node | a | Exit is a five-step transition: stop plaintext service, destroy keys, delete every plaintext derivative, sign a wipe receipt, and only then serve as a lower class. Queries during a lapse return a defined error. A conformance test is required | 3.1; DR-0019 item 6 | Met in text. The test is defined, not run. The wipe is done by the leaving node, and the text says what that cannot guarantee |
| B | R15 | MAJOR | Do not wrap DEKs to group keys at all; share with groups by class O release | d, part a | Group envelopes are removed for `sealed`, C3 and C4 data and kept for C1 and C2 (rebuttal 1) | 5.1.1; DR-0018 item 9 | **Not met as stated.** The proposal is adopted for part of the data and rebutted for the rest |

## 2. Votes with a required change

| Reviewer | Decision | Vote | Required change | Class | What was done | Status |
|---|---|---|---|---|---|---|
| A | DR-0018 | REJECT | Typed recipient keys; a complete envelope format; reconcile the DEK with segment keys | a | A-R2; envelope table; segment-key derivation | Met in text |
| A | DR-0019 | ACCEPT_WITH_CHANGES | A distinct, non-delegable owner signature for class O enrolment and renewal | a | A-R3 | Partly met (other documents) |
| A | DR-0020 | REJECT | Envelope-graph erasure; classify retained links and identifiers; testable completion and residual semantics | a | A-R4, A-R5 | Partly met (O-9; `0.1.3.3.1`) |
| A | DR-0021 | ACCEPT_WITH_CHANGES | Absolute lifetime ceilings; every revocation guarantee stated against them | a | A-R6 | Met in text |
| A | DR-0022 | REJECT | Verify every parameter; select all open algorithms; specify hybrid composition and segment-key and nonce derivation; publish vectors | b, c | Hash choice closed (SHA-256); hybrid named; keys and nonces specified. Parameters not verified, vectors not published | **Not met** (O-2) |
| A | DR-0031 | ACCEPT_WITH_CHANGES | Say whether sealed is permanent or owner-reversible, and define the transition | b | Owner-reversible, by a new version under a new DEK, on an owner device with step-up; earlier versions stay sealed | Met in text |
| A | DR-0032 | REJECT | Choose whether relationship freshness is global, and rewrite flow, examples and DR-0021 to match | b | A-R11 | Met in text |
| A | DR-0033 | REJECT | Select A, B or C and remove the conditional language | c | Conditional language removed; no option selected | **Not met** (O-7) |
| A | DR-0034 | REJECT | Key event wire format; witness state machine; model split histories; a recovery dispute mechanism | b, c | A-R7, A-R8 | Partly met (O-1) |
| A | DR-0035 | REJECT | Enumerate narrowing events accepted in an outage; replace or budget the salt mechanism, load-tested | b, c | A-R9, A-R10 | Partly met (O-5) |
| A | DR-0036 | REJECT | Ratify retention with counsel; separate pre-authentication telemetry from durable audit | a, c | A-R12 done; retention not ratified | Partly met (O-8) |
| A | DR-0037 | ACCEPT_WITH_CHANGES | Bind every confirmation or gate record to the exact action | b | A-R13 | Met in text |
| A | DR-0038 | ACCEPT_WITH_CHANGES | Bind claims to a release and date; disclose findings; expiry; reset on material change | b | A-R15 | Met in text |
| B | DR-0018 | ACCEPT_WITH_CHANGES | Commit every envelope hash in the signed manifest; wrap a sealed DEK only to owner device keys | a | B-R4, B-R5 | Met in substance for the first (rebuttal 3); met in text for the second |
| B | DR-0019 | ACCEPT_WITH_CHANGES (non-blocking) | Wipe keys and plaintext derivatives when a class O designation ends, with a conformance test | a | B-R14 | Met in text |
| B | DR-0020 | ACCEPT_WITH_CHANGES | Define the second confirmer and the cancel window; external gate only for non-owners; owner-only tombstones | a | B-R10 | Met in text |
| B | DR-0021 | ACCEPT_WITH_CHANGES | Hard maxima; a commit-time epoch for INV-13 | a | B-R6 | Met in text; depends on `0.1.3.3.4` |
| B | DR-0022 | ACCEPT_WITH_CHANGES | Fresh nonce covered by the segment hash, reuse rejected; replace every [M] size with a citation | a, c | Nonce rule done. Each [M] now names where it must be checked; none was checked | **Partly met.** The citations are not made (O-2) |
| B | DR-0031 | ACCEPT_WITH_CHANGES | Legal pairs; class C stores C3 and C4 ciphertext only | b | B-R7 | Met in text |
| B | DR-0032 | ACCEPT_WITH_CHANGES | Defaults only as creation-time visibility; online check before every allow | a | B-R8 | Met in text |
| B | DR-0033 | ACCEPT_WITH_CHANGES | A `sealed_recovery` flag, false by default; recovery material unable to unwrap sealed DEKs unless it is set | b | Flag added to the key event format; a separate sealed encryption key that enters R2 and R3 material only when the flag is set; R4 and R5 never | Met in text. The decision itself is unsigned (O-7) |
| B | DR-0034 | ACCEPT_WITH_CHANGES | Delay deactivation and delegation; void both by rotation; delegation-revoke; inclusion proof for every key event; a duplicity rule | a | B-R1, B-R2 | Partly met (rebuttal 2; O-1) |
| B | DR-0035 | ACCEPT_WITH_CHANGES | Honor unanchored device-remove, delegation-revoke and retiring rotation | b | B-R9 | Met in text here |
| B | DR-0036 | ACCEPT_WITH_CHANGES | Skeleton only after erasure; attorney confirmation; no-grant denies as a capped aggregate | a, c | B-R12, B-R13 | Partly met (O-8) |
| B | DR-0038 | ACCEPT_WITH_CHANGES (non-blocking) | Replace section 1.2 item 8 and the end of section 18 with the DR-0038 table | b | Both now refer to the table and state no wording of their own | Met in text |

Reviewer B's vote on DR-0037 was ACCEPT with no change required. Its item 4 and item 7 were nonetheless changed and item 10 added, to meet reviewer A's R13. Reviewer B has therefore not voted on the text of DR-0037 as it now stands.

## 3. Contradictions listed by the reviewers

| Reviewer | # | Contradiction | Class | What was done |
|---|---|---|---|---|
| A | 1 | One DEK per object against "one key per segment" | b | Segment keys are derived from the DEK (5.1.1; DR-0022 item 9) |
| A | 2 | HPKE to group and subject keys described as symmetric | a | Typed recipients (5.1.1) |
| A | 3 | Lifetimes called maxima, then extendable | a | INV-12; DR-0021 items 6 to 8 |
| A | 4 | DR-0032 against sections 6.1 and 6.6 on stale relationship state | b | INV-13 scoped to step 6; table and flow rewritten |
| A | 5 | "No new key change" against "revocations always accepted" | b | DR-0035 item 5 lists both sets |
| A | 6 | DR-0031 on who moves data out of sealed | b | DR-0031 item 6 is now the whole rule |
| A | 7 | INV-21 against the retained public stubs | a | INV-21 narrowed; table in 12.3 |
| A | 8 | Range authority designates class O, against the overview | a | INV-32 |
| A | 9 | DR-0033 listed as decision text but only options | c | Unconditional text for signature; unsigned (O-7). Not resolved |
| A | 10 | DR-0036 defines retention while its periods are unconfirmed | c | Stated as a proposal that blocks implementation until confirmed (O-8). Not resolved |
| A | 11 | A mandatory suite with an open hash choice and unverified parameters | b, c | Hash choice closed. Parameters remain unverified (O-2). Half resolved |
| B | 1 | Lifetimes, as A-3, and against overview 3.5 | a | Fixed here; overview sentence listed in section 5 |
| B | 2 | Overview 3.3 lists revocations among operations refused during a fork; this document says never | d, change elsewhere | This document is kept (INV-30). The overview's list contradicts its own next sentence and is listed in section 5 |
| B | 3 | The flowchart's online check on the capability path only | a | Flow redrawn |
| B | 4 | Any visibility with any class | b | INV-40 |
| B | 5 | `2.*` default readable and invisible at once | a | Creation-time defaults (7.4) |
| B | 6 | One second reviewer against three reviewers for anything destructive | a | 12.2a: the owner's second key; the gate only for non-owners |
| B | 7 | Group wrap of a sealed DEK | a | INV-36 |
| B | 8 | "A nonce never repeats" against a stable field-group key | a | INV-37 |
| B | 9 | INV-23 against the checker's node key signing `LinkActive` and `LinkFailed` | b | INV-23 now names that one exception and why it does not let a host author owner state |
| B | 10 | 2-of-3 own witnesses against the overview's transparency log | a | INV-33 |
| B | 11 | Outage rule against narrowing key events | b | DR-0035 item 5 |
| B | 12 | Two retention outcomes | b | DR-0036 item 6 |
| B | 13 | Section 18 and section 1.2 item 8 against the DR-0038 table | b | Both refer to the table |
| B | 14 | Section 22 lists as open what section 23 decides | b | Questions 1, 2, 3, 5, 6, 12, 13, 15 and 16 rewritten to say what is decided and what is still open; G8 and G15 updated. Question 7 is in fact still open (O-3) |

## 4. "Must settle before code" items

| Reviewer | Item | Outcome |
|---|---|---|
| A | Q1 location and format of wrapped DEKs | Closed as proposal: envelopes with the object, owner-signed envelope set (5.1.1). Whether that reading of REQ-094 is acceptable stays with the panel |
| A | Q2 unanchored limits, with modelled results | **Not settled.** Values are proposals (O-6) |
| A | Q3, G15 private stubs: omit or encrypt, key, count leakage, padding, storage format | Closed as proposal here (9.2). Storage format and the type default differ in other documents. Partly settled |
| A | Q6 absolute lifetime ceilings | Closed as rule; the numbers are proposals |
| A | Q7 per-access key release for C3 and C4, and whether it can be waived | **Not settled** (O-3) |
| A | Q8 witness bootstrap and independence evidence | **Not settled** (O-12). The provisional label is defined |
| A | Q9 capability token format | **Not settled** (O-10) |
| A | Q11 measurable leakage threshold for INV-14 | **Not settled.** A test is proposed and unmeasured (O-11) |
| A | Q12 read-and-send confirmation semantics | Closed as proposal (14.1) |
| A | Q13 retention, erasure, legal-hold periods | **Not settled** (O-8) |
| A | Q15 key-transparency entry format, sharding, volume, witness load, failure behaviour | Format and structure given, with a first estimate. Sharding, load and failure behaviour **not settled** (O-4) |
| A | Q16 fork resolution latency and a safe path for a one-device owner | Rule kept as proposed; cost accepted and stated. No faster safe path found |
| A | Q17 anchor writer-key custody and reset | **Not settled**; belongs to `0.1.3.3.5` (O-13) |
| A | G8 retry control for host refusals; G9 stub-journal model | G8 closed as proposal by `0.1.3.3.2` and 9.3 here. G9 **not settled** (O-13) |
| A | Hybrid KEM identifier, combiner, format, failure behaviour, vectors | Named and specified; unverified and without vectors. **Not settled** (O-2) |
| A | Segment-key derivation and nonce rule across retries, restores, forks, concurrent writers | Closed as proposal (INV-37) |
| A | Non-delegable owner authorization for class O | Closed as proposal (INV-32) |
| A | Key event anti-equivocation, split-view recovery, serialization, ordering | Closed as text; unmodelled (O-1) |
| A | Recovery when a compromised device repeatedly cancels | Closed as text; unmodelled (O-1) |
| A | Which narrowing key events remain valid in a witness outage | Closed as proposal |
| A | Erasure across owner, group, subject and recipient envelopes | Closed as proposal (12.2a) |
| A | Whether sealed data can be returned to a non-sealed class | Closed as proposal (DR-0031 item 6) |
| A | Boundary between pre-authentication telemetry and audit | Closed as proposal (INV-38) |
| A | Binding of confirmations and gate records | Closed as proposal (INV-39) |
| A | When an audit claim expires or is invalidated | Closed as proposal (DR-0038) |
| B | Q15 and which event wins at one number | As above; the log's event wins, a narrowing loser is still honored |
| B | G15 | As above |
| B | Q3 | As above: omit or seal; counts not padded |
| B | G8 | Closed as proposal |
| B | Q5 chunk hash | Closed as proposal: SHA-256 only in HN-1 |
| B | Q2 | **Not settled** (O-6) |
| B | Q11 | **Not settled** (O-11) |
| B | Q13 with DR-0036 item 6 | Outcome after erasure fixed; periods and attorney confirmation **not settled** (O-8) |
| B | Q16 | Rule kept; no longer listed as an undecided design choice |
| B | Nonce construction; second erasure confirmer; legal pairs; `sealed_recovery` flag | Each has text: INV-37; 12.2a; INV-40; section 8 and 4.2.1 |

## 5. Changes needed elsewhere

None of these was made. Until they are, the objections that depend on them are only partly met.

| Document | Change | Needed for |
|---|---|---|
| `0.1.3.3.0` Architecture Overview | Section 3.3: take revocations out of the list of operations refused during a fork, which contradicts the sentence after it. Section 3.5: say that longer offline validity has a hard ceiling; say "personal content" where it says no personal data is placed in addresses and logs, and that identifiers remain. Section 3.7: a Librarian's policy on host classes cannot confer class O. Section 3.4: key events are accepted only from the transparency log, one per number | A-R3, A-R5, A-R6, B-C2, B-R2 |
| `0.1.3.3.1` Object Model | Define the key envelope and the owner-signed envelope-set record, and that a read returns the set with the manifest. `key_id` as 16 random bytes. The nonce in front of each ciphertext and under the segment hash; the segment identifier used in key derivation; the segment size limit. The policy tag rejects illegal visibility and class pairs. A `listed` object's summary as a separate public segment. The commit epoch stored beside a version, and the `rekey_required` flag | A-R4, B-R3, B-R4, B-R6, B-R7 |
| `0.1.3.3.2` Link Model | Make a sealed stub's type hidden by default, or record the disagreement for a vote. Confirm the signature domain of the "target saturated" record. Remove the blinded-source form from section 10 until an alias design exists. Point section 4.4 at section 4.2.5 here for the freshness bound and section 14 at section 4.2.6 here. State that an erased object's attached inbound stubs are deleted with it | B-R11; section 6 below |
| `0.1.3.3.3` Storage Engine | A storage tag for sealed stubs that is never keyed by source (G15). Storage for envelopes, envelope-set records and the fixed-size counter records. The purge manifest of a class O node | B-R11, B-R4, A-R12, B-R14 |
| `0.1.3.3.4` Replication | Section 3.5.1: the unanchored rule with the words "that adds or widens" and the two lists. The policy epoch as a log counter and the commit epoch per version. Checks at commit: an enrolment record's signer; envelope types against the policy tag; a repeated key and nonce; the legal-pair rule. `DeviceRevoke` carries `reason` and `suspect_from`. INV-RL7 and the lease takeover rule say "accepted under INV-33" in place of "witness receipts". Erasure waits for a fork to be resolved. Add the key event rules and the recovery dispute path to the protocols to be modelled | A-R9, B-R9, B-R6, A-R3, B-R5, B-R3, O-1 |
| `0.1.3.3.5` Control Plane | Section 4.7.1: the coalesced salt-rotation rule. Section 7.9: the unanchored rule as above. The placement record carries the hash of a class O enrolment and cannot label class O without it. The key transparency log as a map with one entry per principal and number: structure, sharding, witness load, and the sizing in section 11.4. Delegation records signed under a voided event are void | A-R10, A-R9, A-R3, A-R7, B-R1 |
| `0.1.3.3.7` APIs | `unavailable(class_o_lapsed)`; `retry_later` for a stale key-history view; the INV-14 response for a non-owner asking for a non-public tombstone; reads that return the envelope set; the counter records in place of per-request denial events; the canonical form of a destination for an action authorization; the mediator's interface | B-R14, B-R10, A-R12, A-R13 |
| `0.1.3.3.8` Efficiency | About 1.2 kB per envelope per recipient, the envelope-set record, 12 bytes of nonce per segment, key event sizes of 3.5 to 5.5 kB, and the bounded counter records | A-R1, A-R7 |
| `0.1.3.3.9` Testing | Invariant tests for INV-32 to INV-40; the exit-transition test; the eight action-authorization tests; the models of O-1 | B-R14, A-R13, O-1 |
| `0.1.3.3.10` Librarian | A Librarian cannot create, renew or transfer class O status, and "permitted host classes" in an owner's policy refers to enrolled nodes | A-R3 |
| `0.1.3.3.12` Lifecycle and Legal | The recovery dispute path and its windows; the erasure confirmation rule; the new lines of the residual schedule; the single retention outcome after erasure; succession by delayed key events | A-R8, B-R10, A-R4, B-R12 |
| `0.1.3.3.13` Operations | The named human security owner who decides whether a release contains a material security change; the release-bound claim process | A-R15 |

## 6. Items applied from the round-three resolution of 0.1.3.3.2

The record `spec02 resolution.md`, section 5, addressed five changes to this document. All five are made. Two further items that the task named are answered as well.

| Item | What was done | Section |
|---|---|---|
| New domain strings `hn/link-stmt/v1`, `hn/recon/v1`, `hn/sealed-id/v1`, `hn/sealed-stub/v1`, `hn/sealed-verdict/v1`, `hn/link-reply/v1`, `hn/link-object/v1` | Added to the domain table, each with its signer or the note that it is a hash domain, and what it covers. The owner's "may sign" row lists replies, verdicts and object-level records; the host's row lists reconciliation answers | 10.7, 9.1 |
| The freshness bound on a key-history view used to accept a statement | Defined: a verified view under a witnessed log checkpoint at most 5 minutes old (proposed), usable for 1 hour if the log is unreachable, `retry_later` otherwise; narrowing decisions need only a verified view | 4.2.5 |
| "Revoked as compromised" as a distinct key event | A `reason` on the device-remove event (`retired`, `lost`, `compromised`), with `suspect_from` for the last. A rotation carrying `void_from` has the same effect on the superseded signing keys | 4.2, 4.2.4, 10.9 |
| Verifying an object-level record after the signer's key history has ended | The deactivation event carries `final`, a Merkle root over the last narrowing records; a record is accepted if it is narrowing, signed before the deactivation by a key valid then, and under that root | 4.2.6; DR-0034 item 14 |
| What a host learns from a sealed stub | The sending zone, the count, arrival times and padded size, in the table of section 9 and in 9.2 | 9, 9.2 |
| The checker capability | Already defined in section 4.2 by Gap Closure 1. Its evidence is updated to the quorum certificate of `0.1.3.3.2` section 6.2: one replica's receipt is not evidence, and a `conflict` result is not acceptance. INV-23 now names it as the one exception to "signed by a device key" | 4.2, 3 (INV-23) |
| The narrow host-delegated refusal key | **Not defined, on purpose.** `spec02 resolution.md` does not ask for one: revision 3 of `0.1.3.3.2` (section 8.1) withdraws the delegated refusal key and keeps host refusals temporary and signed with the host's own node key. Section 9.3 here states that there is no such key, and defines the whole of a host's authority to refuse instead: which key, which five records, that all are temporary, and that none can be a decline, withdrawal or consent. If a narrow delegated key was intended after all, that is a design change to `0.1.3.3.2` that this record does not make | 9.3, 10.6, 10.7 |

One disagreement with `0.1.3.3.2` was found while doing this and is not resolved: this document hides the type of a sealed stub by default (as it has since revision 1), and `0.1.3.3.2` revision 3 shows it by default.

## 7. Declared open items

The full table, with what settles each item and what it blocks, is in the specification, section 22, "Declared open items (revision 3)". In short:

| ID | Open item | Settled by | Blocks |
|---|---|---|---|
| O-1 | Key event rules and the recovery dispute path are not model-checked | A published TLA+ or P model; reviewer B's first prediction is the pass condition | Freezing the key event format; first identity code |
| O-2 | HN-1 sizes, the X-Wing identifiers and combiner were not read at the source; no vectors exist | Reading FIPS 203, 204, 205, RFC 9106, RFC 9180 and the X-Wing text; vectors from two implementations | The founder's signature on DR-0022; freezing the envelope format |
| O-3 | Per-access key release for C3 and C4 may be unusable from a home class O node | The fault-injection test of both reviewers' third predictions, then a founder decision on a waiver | Any promise about reading health or financial data |
| O-4 | Shards, witness load and failure behaviour of the key transparency log | Sizing, then a load test | Operating the log beyond a pilot |
| O-5 | Salt-rotation interval and urgent limit | Simulation and load test against reviewer A's first prediction | Opening gated ranges to many resolvers |
| O-6 | The time values: unanchored limits, freshness bound, identity and erasure windows, enrolment life | Measured availability, a usability study, ratification | Fixing them as constants |
| O-7 | DR-0033 is unsigned | The founder's choice | Any sealed-class code |
| O-8 | Retention periods and the lawfulness of the single outcome after erasure | An attorney, then the founder | Implementing retention |
| O-9 | Whether permanent pseudonymous identifiers, and other owners' links to an erased address, are compatible with a right to erasure | An attorney | Any public statement about satisfying an erasure right |
| O-10 | Capability token byte format | A panel vote, then a field table | First authorization code |
| O-11 | The threshold for INV-14 | Measurement of the proposed test | Any claim that existence is hidden at the API |
| O-12 | Witness recruitment and independence evidence | Named organizations and agreements | Removing the provisional label |
| O-13 | Anchor writer-key custody; the stub-journal model and the equal-revision rule against the overview | Decisions in `0.1.3.3.5` and `0.1.3.3.2`, and a panel vote | As those documents state |

The reviewers' predictions are kept as tests: A-1 under O-5; A-2 as the conformance test of INV-38 (one unauthenticated request must cause no persistent object and no witness submission); A-3 and B-3 under O-3; B-1 under O-1; B-2 as the conformance test of INV-37 (no repeated key and nonce in 10^6 segment updates).

## 8. Rebuttals

One objection is declined in part (B-R15). Three more are met in substance by a different mechanism from the one the reviewer named.

**1. Reviewer B, R15: wrap DEKs only to principal keys and share with groups by class O release.** Adopted for `sealed`, C3 and C4 data, where a member now never holds a wrap of the DEK. Not adopted for C1 and C2. Two parts of the evidence do not hold. First, the host that stores a group envelope does not hold "a decrypting secret": it holds ciphertext it cannot open, the same as any other envelope. Second, a group member who can unwrap a DEK is a granted reader, and a granted reader keeps what they read under either design, so release-only sharing does not reduce what a removed member retains. What release-only sharing does cost is availability: an individual or a family with no always-on class O node could not read shared data at all while that node was off, and for ordinary shared data that is most of the time. Reviewer B's own third prediction says per-access release is not operable from a home device. The remaining cost the reviewer names, re-wrapping on membership change, is real and is bounded by writing new versions under a new DEK and leaving old envelopes alone. If the fault-injection test of O-3 shows that release from a home node is in fact dependable, this should be reopened.

**2. Reviewer B, R1: put every delegation under the 72-hour window.** Deactivation and privileged delegation are delayed as asked. A bounded delegation (no `grant`, `admin`, `lease`, stewardship verb or onward delegation; at most 30 days) takes effect at once. Delaying those would make every new agent wait three days, and agents are created far more often than keys are stolen. The attack the reviewer describes is still closed for them: a compromise rotation voids every delegation the stolen keys signed, bounded or not, and everything issued under it; a delegation-revoke event exists; and what a bounded delegate can do in the meantime excludes exactly the powers in the reviewer's schedule (lease and grant). The reviewer's prediction asks whether the owner is the only party with authority after the theft. Between the theft and the rotation a bounded delegate has bounded authority, as the stolen signing key itself does. That window exists with or without the delay, and it is why the model of O-1 must be run before this is accepted.

**3. Reviewer B, R4 and the DR-0018 vote: commit each envelope hash in the signed manifest.** The hashes are committed in an owner-signed record beside the manifest, not in it. The set of envelopes changes when the content does not: rotating the encryption key each year, adding one reader, or erasing, would each write a new version of every object affected and move its version history. The manifest binds the `key_id`; the envelope-set record binds the envelopes to that `key_id` under the same owner signature and in the same log. A read that omits, alters or adds an envelope fails verification, which is the reviewer's stated condition. What neither design does is bring back envelopes that every host has dropped; the text says so.

**4. Reviewer B, R13: keep a full audit object for high-impact attempts.** Kept when the caller holds a valid capability or grant on the range. When the caller holds nothing there, the attempt is counted. A caller who chooses the verb chooses whether the request is "high-impact", so a rule that stored every such attempt would hand the storage amplifier back to exactly the cheap principals the objection is about, and would contradict reviewer A's R12, whose condition is that durable audit begins only after a principal or capability is established.

## 9. Not met, in one place

- **A-R1 and reviewer A's DR-0022 vote; reviewer B's DR-0022 vote (citations):** the hybrid KEM is named and specified, but no primary standard was read and no test vectors exist (O-2). Every size and identifier in DR-0022 marked [M] is unverified, including the X-Wing draft's name, status, combiner order and KEM identifier.
- **A-R14 and reviewer A's DR-0033 vote:** the founder has not chosen (O-7).
- **B-R15:** declined for C1 and C2 data (rebuttal 1).
- **A-R7, A-R8, B-R1 and both DR-0034 votes:** written, not model-checked (O-1).
- **A-R10 and reviewer A's DR-0035 vote:** not load-tested (O-5); `0.1.3.3.5` unchanged.
- **A-R5, B-R12 and both DR-0036 votes:** the legal questions are open (O-8, O-9). No attorney has reviewed anything.
- **B-R11:** the three documents still disagree on the storage tag and on whether the type is hidden.
- **A-R3, A-R4, A-R9, B-R4, B-R6, B-R9:** each depends on a change in another document listed in section 5.
- **Questions 2, 7, 8, 9, 11, 13 and 17, and gap G9,** are not settled by this revision.
- Reviewer B has not seen the changed text of DR-0037, which it accepted in its earlier form.
- Every time value, byte budget and count introduced in revision 3 is a proposal without measurement.
