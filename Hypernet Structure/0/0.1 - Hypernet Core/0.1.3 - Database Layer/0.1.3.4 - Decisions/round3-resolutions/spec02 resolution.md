---
ha: "0.1.3.4.4.2"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "author's resolution; objections stay open until the reviewer withdraws them"
visibility: "public"
---

# Round 3 resolution: 0.1.3.3.2 Link Model

This is the author's answer to the two round-three ballots on `0.1.3.3.2 Link Model`. It records what was changed in revision 3 of that specification and what was not. It is not a ruling: every objection stays open until the reviewer who raised it withdraws it.

- **Reviewer A** = `ballots/round3/openai-spec02.raw.txt` (overall REJECT, confidence 0.98; 12 blocking, 3 major).
- **Reviewer B** = `ballots/round3/xai-spec02.raw.txt` (overall ACCEPT_WITH_CHANGES, confidence 0.7; 7 blocking, 8 major).
- Only `0.1.3.3.2` was edited. Everything that needs a change in another document is listed under "Changes needed elsewhere" and has **not** been made.
- No formal model was run and nothing was measured. Where a reviewer's withdrawal condition includes a model run or a measurement, the objection is marked **partly met** however complete the text is.

Classes: **a** real defect in the design, design changed; **b** text missing or ambiguous, normative text written; **c** cannot be settled on paper, declared open; **d** reviewer believed wrong, rebuttal given.

Status words: **met in text** (the withdrawal condition is answered by text in this specification alone); **partly met** (answered in this specification, but the condition also needs a model run, a measurement, or a change in another document); **not met**.

## 1. Objections

| Reviewer | ID | Severity | Claim, in one line | Class | What was done | Section changed | Status |
|---|---|---|---|---|---|---|---|
| A | R1 | BLOCKING | Highest-revision merge is not deterministic when two valid statements share a revision | a | One statement per revision (INV-L21). A statement hash decides equal-revision cases: same hash is idempotent, different hashes become a `conflict` record that keeps the two lowest hashes as evidence, hides the link, and yields only to a higher revision. The merge table is a function of the set received | 4.4, 4.5, 6.3, 6.6 (S8a to S8c, P8a) | Partly met: the rule is written and deterministic; "included in the formal model" is open item O1, not done |
| A | R2 | BLOCKING | The primary table has no acknowledgement transition for updates, deletions or most lazy links; P8 could reactivate a tombstoned link | a | Ack rows now apply to any state with `sync` pending or stalled. New P4a: outside `pending`, an acknowledgement never changes lifecycle. P8 selects its row by current lifecycle. Added P4b, P4c, P6b, P7a, P8a, P17a, P20a, P28, P29 | 6.6 | Partly met: table completed; "exhaustive model tests" is O1, not done |
| A | R3 | BLOCKING | A sealed stub defeats the proof and accountability used against storage abuse | a, part c | Sealed design replaced. The host authenticates the sending range, binds the sealed identifier to that sender's charge principal (owner of its delegated zone), charges a hard quarantine budget, and serves and counts nothing until the target's owner signs a `valid` verdict on the inner proof. Envelope, key derivation, checks Z1 to Z5 and the state table are given; INV-L3 and INV-L14 rescoped; INV-L25 added | 10, 9, 4.2, 4.4 | **Partly met.** The credential is accountable and quota-stable and hides the source object. It does **not** hide the sending zone. A credential that hides the sender entirely is declared open (O5) and is not designed |
| A | R4 | BLOCKING | Target-side cardinality cannot be enforced by independently ordered journal replicas | a | The journal no longer checks it. A target-capped type must have target consent (rule T3); the cap is counted in the target range's ordered commit log when the owner's consent decision commits (S14, S14a; INV-L23). A capped type without target consent is unsupported across ranges and refused. Capped types are never detached | 2, 8, 6.4, 6.6, 11.4 | Partly met: needs the `LinkDecision` commit guard in `0.1.3.3.4`, and the model (O1) |
| A | R5 | BLOCKING | The receiver cannot establish that the signing key was authorized when the statement was signed | a | The statement now carries `signed_at`, a key-history position `kh` and, for a delegate, the capability chain hash and policy epoch. Acceptance requires a fresh, verified view of the key history at or after `kh` and a key that is valid **now**, which is stricter than "valid when signed" and needs no trusted signing time. A key revoked as compromised makes its stored stubs `unverified` until re-signed | 4.4, 6.6 (S20a, P17a), 6.5 case 28 | Met in text. Uses "valid at acceptance" in place of the reviewer's "valid at that position"; see rebuttal note 4 |
| A | R6 | BLOCKING | One range-signed receipt is not evidence of majority durability | a | `StubAck` carries a quorum certificate: receipts from a majority of the epoch's journal set over the same range, epoch, link, revision, statement hash and result. Checks C1 to C5; a failing or single-signer answer is no answer (P4c). `min_journal_replicas` lets a type refuse to activate on a one-host journal set | 6.2, 4.5 (INV-L16), 6.4 (INV-L7), 6.6 | Met in text |
| A | R7 | BLOCKING | Universal refusal and withdrawal lets a reviewed party suppress link types the overview requires to be non-vetoable | b | Type property `target_veto` (full, none) with `reply_type` and `max_replies`. For `none`: decline, withdraw and hide are refused (S17n), target admission policy is ignored in favour of type-defined limits, and the target's owner may always attach a signed reply that is returned with the link (INV-L26). Declared as an extension point; the reputation system is not designed | 2, 8.2, 6.6, 23 | Met in text. Registering any such type is blocked on O6 (legal and founder decisions) |
| A | R8 | BLOCKING | Over-budget refusal records are an unbounded storage path; the "source blocked" record has no format | a | Per-reference refusal records withdrawn: a refusal is returned to and stored by the sender. The target stores at most 200 "source blocked" records and one "target saturated" record, 16 KiB in all. Format, key, escalation, merge, expiry and sealed-stub behaviour specified. INV-L24 bounds all unaccepted, unpaid inbound bytes per object | 9, 8.1 | Met in text; storage tag and wire form are changes in `0.1.3.3.3` and `0.1.3.3.7` |
| A | R9 | BLOCKING | A source host can censor an owner-authored link by two host-signed absence reports | a | Withdrawn. A host's answer removes nothing. Removal needs an owner-signed tombstone or object-level record, or non-membership evidence E1 to E3: a fresh quorum-signed checkpoint, the owner-signed manifest current at it, and a proof against the manifest's outbound commitment. A rolled-back source yields no evidence and the stub stays `unverified` | 7.3 (INV-L18), 6.5 case 10, 6.6 (S19) | Partly met: evidence part E3 depends on `0.1.3.3.1` confirming that the outbound commitment supports proofs of absence |
| A | R10 | BLOCKING | Target consent with an omitted stub has no valid transition | a | Forbidden. Rule T4: a `strict` type cannot use `stub_mode: omitted`; P1 guards it | 2, 5, 10, 6.6 | Met in text |
| A | R11 | BLOCKING | Expiry and tombstone collection rely on time that is not enforced | a | Deadlines judged against quorum-signed range time; a replica outside Δ, or behind a checkpoint it stored, refuses (`retry_later(clock)`); future-dated statements refused; tombstones kept H + Δ and collected only on checkpoint time. Case 15 corrected | 6.3 (INV-L17), 6.5 cases 15 and 27, 6.6 (S0, S21) | Partly met: "the model includes skew and rollback" is O1; the values of H and Δ are O3 |
| A | R12 | BLOCKING | The exactly-one-shard invariant lacks a publication protocol for parent and detached-range records | b | Two-phase table change: prepare, seal, transfer and confirm, one signature on the parent record as the only switch; rollback before that signature only; client behaviour for each record seen alone; read completeness under one table version. INV-L27 | 11.4, 6.2 (`parent_epoch`), 6.5 case 29 | Partly met: must also be carried by `0.1.3.3.4` section 2.4 and `0.1.3.3.5` section 4.2, and modelled |
| A | R13 | MAJOR | Author-controlled `order` makes newest-N gameable and a permanent hot region | a, part d | Inbound recency is keyed by the target-assigned `accepted` mark; the author's `order` is kept, signed and shown, and orders only the outbound list | 11.2, 4.2, 4.5 | Met in text for gaming. The hot-region half is rebutted (note 2) |
| A | R14 | MAJOR | Checker peer identity and reconciliation algorithm are contradictory across documents | b | One key (delegated zone) and one method (range-based set reconciliation, `hn/recon/v1`), which is what `0.1.3.3.3` and `0.1.3.3.4` already say. XOR buckets by owner prefix withdrawn. Delegation-change rule and the operator metrics given | 7.2 | Met in text |
| A | R15 | MAJOR | The per-link checker index should not be frozen before direct set reconciliation is measured | c | Not frozen. Declared open item O2 with the experiment and the rule for keeping the index | 7.2, 7.4, 22.2 | **Not met**: the withdrawal condition is a measurement that has not been made |
| B | R1 | BLOCKING | Re-signing at the same revision makes two statements that never converge | a | Every new signature takes `rev + 1`, including a new deadline (P17a, case 23). A same-revision message is idempotent only if the statement hash matches; otherwise `conflict`, which the primary does not treat as accepted (P8a) | 4.4, 6.1, 6.3, 6.5, 6.6 | Met in text |
| B | R2 | BLOCKING | One journal replica can satisfy `StubAck` and activate a strict link | a | As A-R6. P4, P5 and P8 act only on a verified quorum certificate | 6.2, 6.6 | Met in substance. The certificate signs the entry, not the journal digest; see rebuttal note 1 |
| B | R3 | BLOCKING | A sealed stub is stored before its proof is verified, under a key the host cannot tie to a source | a | As A-R3: bound to the authenticated sender, hard sealed-byte budget charged to that sender, not served or counted until the owner checks the inner proof | 10, 9 | Met in text |
| B | R4 | BLOCKING | Proposal expiry has three different next states | a | One outcome: the proposal is removed, the notice is replica-signed `refused(proposal_expired)`, the primary becomes `rejected(expired)` from `pending` or `proposed` alike (P6b), it is not an owner's refusal, and only the writer may propose again at a new revision (P20a). Reason renamed so it cannot be confused with the statement deadline | 8, 8.1, 6.6 (P6b, P20a, S16), 6.5 case 25 | Met in text |
| B | R5 | BLOCKING | A target that echoes the source's fingerprint suppresses repair forever | a | The target answers first, under a signature, to a nonce; the source reveals nothing before. Audit reads ask for the stub through the ordinary read path with a membership proof against the checkpointed journal digest. INV-L8 restated: convergence against an honest majority, detection with signed evidence otherwise | 7.1, 7.2, 6.5 case 13 | **Partly met.** The echo is closed in this text. The membership proof needs `journal_digest` in `0.1.3.3.4` to become a commitment that supports it; today it is a set fingerprint |
| B | R6 | BLOCKING | The protocol both denies and depends on clocks | a | As A-R11. Numeric bound Δ (proposed 10 minutes) is part of INV-L17; tombstones kept H + Δ; an unsynchronized replica refuses | 6.3, 6.5 | Met in text; values are O3 |
| B | R7 | MAJOR | A checker-authored tombstone occupies the revision and blocks a valid re-put | a | Checker removal writes an `absent` marker, not a tombstone. It consumes no revision and is replaced by an equal-revision statement committed at a later source position, or any higher revision (S19a). Evidence is checkpoint-bound | 4.5, 7.3, 6.6 | Met in text (same dependency on `0.1.3.3.1` as A-R9) |
| B | R8 | MAJOR | Open admission stores accepted stubs outside the proposal budget | a | Hard byte budget on open-admission stubs per object and type, a share per charge principal, the same temporary signed refusal on overflow, and default admission `consent`. The sybil residual is stated | 9 | Met in text; numbers are O3 |
| B | R9 | MAJOR | The stub key uses a host-range type-table index | a | The key uses the canonical type address. A dictionary is allowed only if assigned in the ordered commit log before use | 4.2 (INV-L4), 23 | Met in text |
| B | R10 | MAJOR | While the writer is offline after consent, one rule hides the link and another activates it | a | The link stays hidden and non-granting on both sides until the primary's own statement is active and names the consent hash. The contrary sentence in 6.4 is withdrawn; INV-L9 rewritten; the same-range path keeps the consent guard | 6.1, 6.4, 8 | Met in text |
| B | R11 | MAJOR | A batched stub cannot be checked from the source key history alone | a | The source keeps the batch record and tree; the target keeps them as replicated journal state; a stub served without a verifying path is `unverified`; the false sentence is withdrawn | 4.4, 6.6 (S20a) | Partly met: sizing packed blocks for the reference is O4 |
| B | R12 | MAJOR | Checker work grows with peer count and the budget silently breaks INV-L8 | a | INV-L8 carries the budget term ⌈D / R⌉. Rounds are driven by a dirty flag, so idle peers cost only a slow audit. The traffic test adds a many-peer workload. The weekly sweep is spread | 7.1, 7.2, 7.4 | Partly met: the test has not been run |
| B | R13 | MAJOR | Newest-N should use the host acceptance mark | a | Adopted, as A-R13. Question 14 closed that way | 11.2 | Met in text |
| B | R14 | MAJOR | Erasure and soft-delete tell the checker to tombstone stubs it cannot sign | a | One owner-signed object-level record covers all links of an object; it is signed and committed before any key is destroyed; the engine refuses key destruction otherwise; what remains is listed in the residual schedule and "purged" is withdrawn | 14, 6.6 (P29, S24) | Met in text; verification after a principal's key history ends is a change in `0.1.3.3.6` |
| B | R15 | BLOCKING | `@vN` is inside the link reference and undefined, so consent has no canonical bytes | b | The canonical binary form is the encoded address and the sequence only. `@vN` is a read selector, excluded from signed bytes and refused where a reference is required. Overflow errors `link_seq_exhausted` and `link_rev_exhausted` | 3, 23 | Met in text |

## 2. Votes with a required change

| Reviewer | Decision | Vote | Required change | Class | What was done | Status |
|---|---|---|---|---|---|---|
| A | DR-0006 | ACCEPT_WITH_CHANGES | Bind statements to a source commit and key-policy position; handle equal-revision forks | a | A-R5, A-R1 | Met in text |
| A | DR-0007 | REJECT | Exhaustive model-checked table; constrained-write serialization; authenticated expiry; per-type veto | a | A-R2, A-R4, A-R11, A-R7 | Partly met: not model-checked (O1) |
| A | DR-0008 | REJECT | Accountable private admission; hard bound on proposals plus all refusal state | a | A-R3, A-R8, INV-L24 | Partly met (O5) |
| A | DR-0009 | REJECT | Anonymous-but-accountable credential; reconcile sealed mode with INV-L14, quotas, consent and the key | a, c | Section 10 rewritten; consent on sealed links specified | Partly met: accountable, not anonymous at zone level |
| A | DR-0041 | ACCEPT_WITH_CHANGES | Versioned atomic publication protocol | b | A-R12 | Partly met |
| A | DR-0042 | REJECT | Deterministic fork handling; quorum certificate | a | A-R1, A-R6 | Met in text; overview wording is O7 |
| B | DR-0006 | ACCEPT_WITH_CHANGES | Say the field list is the clear form; canonical type address in the key | b | Decision text and 4.2 | Met in text |
| B | DR-0007 | ACCEPT_WITH_CHANGES | One expiry outcome; new revision per signature; quorum attestation; case 15 | a | B-R4, B-R1, B-R2, B-R6 | Met in text |
| B | DR-0008 | ACCEPT_WITH_CHANGES | Cap accepted stub bytes; charge sealed stubs to the sender; sealed not proof-verified until checked | a | B-R8, B-R3 | Met in text |
| B | DR-0009 | ACCEPT_WITH_CHANGES | Sealed key bound to the authenticated sender; never keyed by clear source | a | Section 10; decision text | Met in text; storage tag is a change in `0.1.3.3.3` |
| B | DR-0014 | ACCEPT_WITH_CHANGES (non-blocking) | Thresholds are parameters of `0.1.3.3.3`; an over-budget filtered count returns unavailable | b | 11, 11.1 (`count_unavailable`), decision text | Met in text |
| B | DR-0041 | ACCEPT_WITH_CHANGES (non-blocking) | Close G4 on key intervals with a median split; capped types stay on the parent | b | 11.4, 22.1, decision text | Met in text |
| B | DR-0042 | ACCEPT_WITH_CHANGES | Same-revision rules; checker removal must not block a re-put; quorum receipts | a | B-R1, B-R7, B-R2 | Met in substance; see rebuttal notes 1 and 3 |
| B | DR-0043 | ACCEPT_WITH_CHANGES | Canonical bytes; `@vN`; overflow | b | B-R15 | Met in text |

A's votes on DR-0014 and DR-0043 were ACCEPT with no change required.

## 3. Contradictions listed by the reviewers

| Reviewer | # | Contradiction | Class | What was done |
|---|---|---|---|---|
| A | 1 | INV-L14 against sealed storage | a | INV-L14 rescoped; quarantine (INV-L25) |
| A | 2 | INV-L3 against sealed ciphertext | b | INV-L3 scoped to clear stubs; the owner's client discards any plaintext that is not exactly statement, proof and zero padding |
| A | 3 | Case 15 against 6.3 on clocks | a | Case 15 rewritten |
| A | 4 | Expiry: section 8 against P6a | a | One outcome (B-R4) |
| A | 5 | Overview "a deletion beats a write of the same revision" against 6.3 | d, with a change elsewhere | See rebuttal note 3 |
| A | 6 | Overview non-vetoable types against terminal withdrawal | b | 8.2 |
| A | 7 | Consent requires strict; section 10 allowed omitted | a | Rule T4 |
| A | 8 | Decision text calls the primary rule settled while question 7 is open | b | Question 7 closed: the writer's object is primary, no per-type override; direction of awkward types is registry work (22.1, DR-0006 text) |
| A | 9 | INV-L20 with no atomic publication | b | 11.4 protocol, INV-L27 |
| B | 1 | 6.3 step 6 against overview 3.2 on equal revisions | d, with a change elsewhere | Rebuttal note 3 |
| B | 2 | Case 15 against 6.3 | a | Fixed |
| B | 3 | Expiry in section 8, P6a, P16, S16 | a | Fixed |
| B | 4 | INV-L14 against sealed | a | Fixed |
| B | 5 | DR-0006 "stub contains the source address" against sealed | b | DR-0006 text names the clear form and the sealed exception |
| B | 6 | INV-L4 against the type-table index and the random sealed key | a | Type address in the key; sealed identifier is a function of the one-time key recorded in the primary |
| B | 7 | DR-0042 "hosts cannot author stub state" against S19 | a | S19 now stores evidence checkable against owner-signed state, not a host's assertion |
| B | 8 | INV-L8 against the budget and the echoed fingerprint | a | INV-L8 restated; target answers first |
| B | 9 | 6.1 against 6.4 and INV-L9; same-range shortcut | a | Fixed (B-R10) |
| B | 10 | Question 4 and G4 open while the DR-0041 text already requires key intervals | b | Closed on key intervals with a median split |
| B | 11 | Section 14 "purged" against overview 3.5 residual schedule | a | Section 14 rewritten |
| B | 12 | G9: journal model against overview wording | c | Open item O7; needs a vote and an overview amendment. Not resolved here |
| B | 13 | G13: checker key and method | b | Closed in 7.2 |

## 4. "Must settle before code" items

| Reviewer | Item | Outcome |
|---|---|---|
| A | Q4/G4 detached partitioning | Closed as proposal: key intervals, median split (11.4) |
| A | Q6, G15 sealed type visibility and physical key | Default decided (type in clear); logical key defined; storage tag is a change in `0.1.3.3.3`. Partly met |
| A | Q7 primary selection | Closed as proposal (22.1) |
| A | Q8 evidence of primary absence | Closed as proposal (7.3) |
| A | Q9 horizon, lifetime, skew model | Rules fixed (6.3); values are O3 |
| A | Q10/G8, G16 host refusals and block records | Closed as proposal (8.1, 9) |
| A | Q12 relay protocol for private delivery | **Not settled.** O5. Section 10 states the leak and names `omitted` as the only mode that hides the relation |
| A | Q14/G3 inbound ordering key, future-time defence, maintenance, rebuild | Closed as proposal (11.2) |
| A | G9 journal ordering and overview amendment | **Not settled.** O7 |
| A | G12 packed-block proof reference | **Not settled.** O4 |
| A | G13 checker peer key and algorithm | Closed for key and method; index is O2 |
| A | Seven undeclared items (equal revisions, cardinality, durability proof, veto per type, publication protocol, consent with omitted stub, statement binding) | Each has text: 4.4/4.5, 8, 6.2, 8.2, 11.4, rule T4, 4.4 |
| B | Equal-rev merge | Closed (4.5) |
| B | Canonical bytes of a link reference | Closed (3) |
| B | Sealed key, quota principal, when the inner proof is checked | Closed in this document (10); storage tag elsewhere |
| B | StubAck verification | Closed (6.2) |
| B | One expiry outcome | Closed |
| B | Skew bound, refusal when unsynchronized, retention H + Δ | Closed as rules; values O3 |
| B | Default admission and caps for accepted stubs | Closed as proposal (9); values O3 |
| B | G3/Q14 | Closed as proposal (11.2) |
| B | G4 | Closed as proposal |
| B | G8/Q10, G16 | Closed as proposal |
| B | G13 | Closed for key and method |
| B | G12 | **Not settled.** O4 |
| B | Section 16 not implementable | Marked informative; normative text is `0.1.3.3.4` section 6.4. The missing details (prepare retention, visibility of prepared keys, promise when a participant never commits) are still missing there |
| B | Filtered counts at the scan limit | Closed (11.1) |
| B | Order of erasure and the residual list | Closed (14) |
| B | Personal devices offline longer than H/2 | Closed: re-sign at the next revision (6.3, P17a) |

## 5. Changes needed elsewhere

None of these was made. Until they are, the objections that depend on them are only partly met.

| Document | Change | Needed for |
|---|---|---|
| `0.1.3.3.0` Architecture Overview, section 3.2 | Replace "a deletion beats a write of the same revision" with: one statement per revision; two different statements at one revision are a conflict that hides the link until a higher revision. Say that the link proof also covers a signing time and a key-history position, that the acknowledgement returns a majority's signatures, and that the stub names the type by its canonical address. Reconcile "host-ordered" and "its position is part of the migration barrier" with the merged, sealed journal (amendment A3, gap G9) | A-R1, A-R6, A-C5, B-C1, B-C12 |
| `0.1.3.3.1` Object Model | Confirm or add that the manifest's commitment to outbound links supports a proof that a `seq` is absent or names a given target. State the limits of `LINKSEQ` and `rev`. State that `@vN` after `~seq` is a read selector outside canonical bytes | A-R9, B-R7, B-R15 |
| `0.1.3.3.3` Storage Engine | Type address in the stub key (or a log-assigned dictionary). Withdraw tag `0x34`. Add tags for the block records, the object-level record, replies and sealed stubs (never keyed by source). Store `stmt_hash`, `accepted`, `src_pos`; record kinds `conflict` and `absent`. Key `inrec` by `accepted`. Batch records and trees as journal state. Checker index pending O2 | A-R3, A-R8, A-R13, B-R9, B-R11, G15, G16 |
| `0.1.3.3.4` Replication | 6.3.3: add clock, block and object-record checks; compare statement hashes at A6. 6.3.4: adopt the merge rule of `0.1.3.3.2` section 4.5 in place of "at equal `rev` a tombstone beats a stub"; `Accepted` returns the majority's receipts. 3.2: make `journal_digest` a commitment supporting membership and non-membership proofs for a link key. 6.3.6: retention H + Δ by checkpoint time; no per-link `BudgetRefuse` stored. 6.3.7: remove deletion on two host-signed answers; add non-membership evidence and the `absent` marker. `LinkDecision` commit enforces the target-side cap. 2.4 and 8: the table-change protocol. 6.4: the details reviewer B found missing in atomic visibility. 13.1: add all of this to the protocols to be modelled | A-R1, A-R4, A-R6, A-R9, A-R11, A-R12, B-R5, B-R7 |
| `0.1.3.3.5` Control Plane, section 4.2 | Version of the `detached` table; a prepared range activates only on the parent record that lists it; the delegated zone as the checker's peer key | A-R12, A-R14 |
| `0.1.3.3.6` Security | New domain strings (`hn/link-stmt/v1`, `hn/recon/v1`, `hn/sealed-id/v1`, `hn/sealed-stub/v1`, `hn/sealed-verdict/v1`, `hn/link-reply/v1`, `hn/link-object/v1`). The freshness bound on a key-history view used to accept a statement. "Revoked as compromised" as a distinct key event. Verification of an object-level record after a principal's key history ends. Section 9: a sealed stub shows the host the sending zone | A-R5, A-R3, B-R14 |
| `0.1.3.3.7` APIs | Results `conflict` and `retry_later(clock)`; the certificate; `parent_epoch`; wire forms of the block records, sealed envelope, reply, verdict and object-level records; `count_unavailable`; reads naming the table version | several |
| `0.1.3.3.8` Efficiency | Stub 100 to 125 bytes; recency index 20 to 28 bytes; certificate bytes per acknowledgement; the many-peer checker workload | B-R12, O9 |
| `0.1.3.3.11` Economics | Charging linkers beyond the free budgets, and for the reserved reply room of a non-vetoable link | B-R8, A-R7 |
| `0.1.3.3.12` Lifecycle and Legal | Residual-schedule entries for links; takedown stated as distinct from a target veto | B-R14, A-R7 |
| `0.6.*` type registry | Every type declares the new properties and satisfies rules T1 to T5; direction of types such as `employed_by` | A-R4, A-R7, A-R10, A-C8 |

## 6. Declared open items

| ID | Open item | What settles it | Blocks |
|---|---|---|---|
| O1 | The protocol has not been model-checked | A TLA+ or P model of the transition tables, merge rule, clock condition, consent count, table change and migration barrier, covering equal-revision statements, clock skew and rollback, a lone replica answering, expiry racing a lost acknowledgement, and two sources proposing to one capped target; published with its configuration and bounds | Freezing the statement, stub and receipt formats; the first link-protocol code |
| O2 | Separate checker index or direct reconciliation over primary and journal keys | Both behind one interface, measured on workload W3 and a many-peer workload: bytes per link, joules per reconciled difference, convergence after 1% loss | Freezing the checker's storage layout |
| O3 | Parameter values: H, Δ, byte budgets and shares, block escalation, detach threshold, quarantine and proposal lifetimes | Measured clock error by node class; measured offline durations of personal devices; an abuse simulation against the budgets | Opening the network to unknown principals |
| O4 | Packed-block proof reference (G12): 12 bytes budgeted, 17 to 20 needed | Measure batch sharing among neighbouring stubs on W3; fix or drop packing for proof references | Freezing the packed-block format |
| O5 | Sealed mode does not hide the sending zone | A reviewed design for an anonymous, rate-limited admission credential and relayed delivery, and a decision on whether it is worth its cost | Any claim that a sealed link hides who is linking beyond the object. Does not block sealed mode as specified |
| O6 | Whether any type may be registered with `target_veto: none` | The reputation system's own decision record; an attorney's review (defamation, harassment, erasure); a founder decision; a stated limit on flooding by many accounts | Registering any such type |
| O7 | Journal model and equal-revision rule differ from overview sentences (G9) | Panel vote on DR-0042 with the overview amendment | Acceptance of DR-0042 |
| O8 | Newest-N fan-out across many detached ranges | Hub benchmark with traced fan-out (reviewer A's third prediction is the threshold) | The hub scale gate |
| O9 | Durable bytes per cross-range link, everything counted | Storage benchmark on W3 (reviewer A's first prediction is the threshold). Revision 3 adds bytes: about 10 to 15 per stub, and the certificate held until confirmed | The byte budget in `0.1.3.3.8` |
| O10 | Panel questions left as they stood: Q1 (`lazy` as default), Q2 (proof cost), Q11 (pre-authorized activation) | Panel vote | Nothing in the format |

The reviewers' predictions are kept as tests: A-1 under O9, A-2 and B-1 under the checker tests of 7.4, A-3 and B-3 under O8, B-2 as a conformance test of the sealed quarantine budget.

## 7. Rebuttals

No objection is rejected outright. Four points are answered in part.

**1. Reviewer B, R2 and the DR-0042 vote: "quorum signatures over the journal digest".** The substance is adopted: a single replica's signature is defined as insufficient and a majority must sign. The form is not. The journal has no single order, so at the moment of an acknowledgement each replica's digest covers a different set of other entries, and no common digest exists for a majority to sign. Each replica instead signs the entry itself (range, epoch, link, revision, statement hash, result). That proves the same thing, that a majority holds this entry, and can be checked without any journal state. The digest is used where it does fit: in the audit read, as the commitment a membership proof is checked against (7.2).

**2. Reviewer A, R13, second half: a recency index keyed by a monotonically increasing value is "a permanent hot region".** The gaming half is accepted and fixed. The hot-region half is not: the index is a derived structure inside each replica's storage engine, not a range with its own placement, so inserts at one end are an append pattern for an LSM or B-tree and do not concentrate load on one machine beyond the range that already receives the stubs. For a hub, the stubs and their index entries are spread over the detached ranges by source key. If the storage benchmark shows otherwise this should be reopened.

**3. Reviewer A, contradiction 5, and reviewer B, contradiction 1: the overview says a deletion beats a write of the same revision.** The specification does not adopt "tombstone wins at equal revision", and reviewer B's own required change ("a tombstone wins only at a higher rev") agrees. Once every signature takes a new revision, an honest source never produces two statements at one revision, so a put and a tombstone at one revision are evidence of a forked source range or a faulty signer, and a replica cannot tell which statement the owner means. Storing the tombstone would let either branch of a fork delete the other's link with no record of the disagreement. The conflict record has the same visible effect the overview asks for (the link is not shown) and keeps both statements as evidence. This is a departure from the overview's words and is listed as a change needed there.

**4. Reviewer A, R5: validity "at that position".** The reviewer asks that acceptance prove the key and capability were valid at the position the statement is bound to. The specification binds the statement to a key-history position but judges validity at acceptance, against a view at or after that position. Proving validity at a past position requires knowing that the statement was really signed then, which is the thing the reviewer showed cannot be known. Requiring the key to be valid now closes the attack described (a revoked key signing later and back-dating) at the cost of re-signing statements still in flight when a key is rotated. If the reviewer holds that validity at the bound position is also required, a source-log inclusion proof under an anchored checkpoint is the mechanism, and `sender_proof` already carries the position; that would be an addition, not a replacement.

## 8. Not met, in one place

- **A-R15**: the index-versus-direct measurement has not been made (O2).
- **A-R3 / A's DR-0009 vote**: sealed admission is accountable but not anonymous at the level of the sending zone (O5).
- **A-R1, A-R2, A-R11, A's DR-0007 vote**: the text is written; the formal model those conditions name has not been run (O1).
- **A-R9, B-R7**: non-membership evidence depends on `0.1.3.3.1`.
- **A-R4, A-R12, B-R5**: depend on changes in `0.1.3.3.4` and `0.1.3.3.5`.
- **B-R11**: packed-block sizing is open (O4). **B-R12**: the many-peer test has not been run.
- **G9, G12, Q12** and the gaps in atomic visibility (`0.1.3.3.4` section 6.4) are not settled by this revision.
- All byte budgets, H and Δ are proposals without measurement (O3).
