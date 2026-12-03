---
ha: "0.1.3.4.4.1"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "author's resolution; objections stay open until the reviewer withdraws them"
visibility: "public"
---

# Round 3 resolution: 0.1.3.3.1 Object Model and Capsule Format

This is the author's answer to the two round-three ballots on `0.1.3.3.1`. It records what was changed in revision 3 of that specification and what was not. It closes nothing. An objection is closed only when the reviewer who raised it withdraws it.

- **Reviewer A**: `ballots/round3/openai-spec01.raw.txt`. Overall REJECT. 14 objections (10 blocking, 4 major).
- **Reviewer B**: `ballots/round3/xai-spec01.raw.txt`. Overall ACCEPT_WITH_CHANGES. 15 objections (8 blocking, 7 major).
- **Specification edited**: `0.1.3.3 - Design/0.1.3.3.1 Object Model and Capsule Format.md`, now revision 3. No other specification was edited.

**Classes.** (a) real defect in the design, design changed. (b) text missing or ambiguous, normative text written. (c) cannot be settled on paper; declared open with what settles it. (d) the author believes the reviewer is wrong; design kept, rebuttal given.

**"Met?" column.** *Yes* means the author believes the reviewer's stated withdrawal condition is satisfied by text now in the specification. *Partly* means some of the condition is satisfied and the rest is named. *No* means it is not satisfied. No code exists and none may be written in this phase, so every condition that asks for test vectors reproduced by a second implementation is at best *Partly*.

## Summary

| | (a) | (b) | (c) | (d) |
|---|---|---|---|---|
| Objections, by primary class (29) | 22 | 7 | 0 | 0 |
| Of which also carry a declared open part (c) | 4 | 2 | | |
| Of which also carry a partial rebuttal (d) | 1 | 0 | | |
| "Must settle before code" items (21 after merging the two reviewers' duplicates), by primary class | 10 | 9 | 2 | 0 |

Withdrawal conditions believed fully met: 15 of 29 objections. Partly met: 14. None is wholly unmet, but see "Not met" at the end, which lists every part that is not. Thirteen open items are declared (O-1 to O-13), one of them found by the author.

## Objections

| Rev. | ID | Sev. | Claim | Class | What was done | Section changed | Met? |
|---|---|---|---|---|---|---|---|
| A | R1 | BLOCKING | The version log is circular: the manifest hashes `V`, and `V` holds that manifest's hash | a | The `V` segment is removed from the manifest. A version entry is `[n, Hm_n]`; manifest *n* carries `history`, the root of a hash tree over entries 1 to *n*-1; per-commit facts moved into a `commit` record inside the manifest. The order of computation for versions 1 and 2 is written out and shows no field depends on its own manifest's hash | 3.3, 3.4.4, 6, INV-C1, INV-C8, INV-V1 | **Partly.** The construction is acyclic and demonstrated step by step. Byte-level version-1 and version-2 vectors are not supplied (open item O-2, M1) |
| A | R2 | BLOCKING | "The manifest contains no personal data" is false and unsafe | a, c | The claim is withdrawn. 3.3.1 replaces it with: the manifest holds no content, and it does disclose identifying metadata, listed field by field with what a host learns and what survives erasure. Inline data (key 15), `source` (key 20) and flag metadata left the manifest. INV-C5 is restated. No sealed form is defined | 3.3, 3.3.1, 3.6, INV-C5, DR-0004 item 5 | **Partly.** The reviewer's second alternative (precise classification and stated leakage model) is taken. "Explicitly accepted" can only be done by the panel's vote. Whether a sealed form is needed, and whether the retained final manifest is lawful, is O-6 |
| A | R3 | BLOCKING | The trailer hashes itself; framing is unspecified | b | Every byte is specified: magic, 1-byte type, 4-byte big-endian length, one HN-CBOR-1 item; a frame-type table; ordering rules; the trailer root is a SHA-256 chain over the frames before the trailer only; the streaming marker is the absence of header key 2 | 8.1 | **Partly.** One fixture (header frame and two chain values) is given. Complete capsule vectors are O-2 |
| A | R4 | BLOCKING | A standalone capsule cannot authenticate a delegate | a, c | The authentication record now carries the capability chain and a commit attestation. 3.5.3 gives the verification steps: chain, narrowing, scope, verb, and time validity from the attestation. A delegate-signed manifest without an attestation is rejected outside its range. The residual trust (the range's checkpoint signers attest the time) is stated, with the owner's countersignature as the way to remove it | 3.5.1, 3.5.3, 8 item 1 | **Partly.** Structure and rules are here. The byte formats of the attestation and of an encoded capability block belong to `0.1.3.3.4` and `0.1.3.3.6` (O-7). "Policy epoch" is checked through the revocation epoch in each block |
| A | R5 | BLOCKING | Two definitions of the signature preimage | a | It was an error in 3.5. One formula `H_d(x) = T ‖ Digest_T(L ‖ d ‖ x)` is normative everywhere, signatures are over the complete `H_d` value, and two SHA-256 fixtures are given | 3.2.1, 3.5.1, INV-C6 | **Partly.** One byte-level formula and fixtures: yes. Cross-implementation vectors: O-2 |
| A | R6 | BLOCKING | Grammar: uppercase scheme against lowercase canon; "never mixed" against `a1`; no ranges for selectors | b | `hml://` is canonical and any case is accepted; a segment's kind is decided by its first character and `a1` is a valid name; VERSION and LINKSEQ are 1 to 2^64-1, numeric FILE-ID 0 to 2^64-1; leading zeros accepted on input and removed; four folding steps and no others; a table of conformance cases | 2.1, DR-0003 items 2, 3, 5, 11 | Yes |
| A | R7 | BLOCKING | Unknown hash handling contradicts verify-before-store | a | Unknown suite or hash tag anywhere: the capsule is rejected with `UNSUPPORTED_ALGORITHM`; nothing is stored or relayed as an object. The reviewer's first alternative (reject) is taken, not the quarantine alternative | 3.2, 8.4, INV-X3, DR-0004 item 4 | Yes |
| A | R8 | BLOCKING | Import commits attached state before verifying it | a | Import is an ordered procedure in which every check precedes one atomic commit; failed records are left out; nothing is observable before the commit | 8.3 steps 5 to 9, 8.3.1, INV-X5 | Yes |
| A | R9 | BLOCKING | dCBOR document and revision not pinned | a | The dependency on the draft is removed, not pinned. The encoding is the profile HN-CBOR-1: RFC 8949 (STD 94) section 4.2.1 plus restrictions written out in full, with three accept and twelve reject vectors | 3.1, 3.1.1, DR-0004 item 2, question 9 closed | Yes (an immutable document is named; positive and rejection vectors are supplied; more are added under O-2) |
| A | R10 | MAJOR | No critical-extension rule | b | Keys 0 to 127 are critical (unknown means reject); 128 and above are ignorable (preserved and hashed, may not affect serving, disclosure or validity). The same split for frame types. New critical keys go through two-phase activation | 3.1.2, INV-C7, 8.1 rule 3, DR-0004 item 3 | Yes |
| A | R11 | MAJOR | Mandatory version entries make every capsule grow with age | a | Follows from the R1 fix. An ordinary capsule carries no entries. Verifying the current version uses the manifest and authentication only; continuing the history needs a frontier of at most 64 hashes; full history is optional | 3.4.4, 6, 8, INV-V4, DR-0004 item 11 | Yes |
| A | R12 | MAJOR | Per-peer limits do not bound aggregate memory or work | b, c | Node-wide, per-source and per-principal limits on transfers, staging, unauthenticated bytes and signature-check rate; admission before allocation; a reserved share for the owner. One revision 2 inconsistency (16 MiB staging against a 64 MiB unrequested capsule) is corrected | 8.5, INV-X7, DR-0004 item 10 | **Partly.** The limits are normative. The numbers are unmeasured proposals (O-4) |
| A | R13 | MAJOR | Simplify by separating the manifest commitment from the version record | a | Adopted as the fix for R1 | 3.3, 3.4.4, 6 | **Partly.** The construction is specified. The condition also asks for an independent implementation, which cannot exist before M1 |
| A | R14 | BLOCKING | DR-0043 has no complete text in this document | b | The complete decision is reproduced in section 15: grammar, range, canonical form, per-object allocation, permanence, non-reuse, behavior after deletion, binary form | 15 (DR-0043), 2.1 rules 11 and 12 | **Partly.** The text is here. `0.1.3.3.2` section 23 owns the decision and must carry the same sentences; that edit was not made (see "Changes needed elsewhere"). Reviewer B asked for the opposite placement; see Rebuttals 4 |
| B | R1 | BLOCKING | 3.2.1 and 3.5 disagree; no domain for a non-tree `D`, `O`, `V` payload | a | Same fix as A-R5. A single-block segment body is hashed under the new domain `hn/segment-body/v1`; the descriptor has a `form` element that says which domain its hash is in; `V` no longer has a payload hash | 3.2.1, 3.4 | Yes |
| B | R2 | BLOCKING | A host stores and relays bytes under a hash tag it cannot check | a | Same fix as A-R7 | 3.2, 8.4 | Yes |
| B | R3 | BLOCKING | Clear inline data and `source_id` survive key destruction | a | Inline data is removed from the manifest (key 15 retired and rejected); `source` is removed (key 20); flag metadata moved to the data segment; plaintext bodies are stored with a 16-byte salt so the retained hash cannot be tested against a guess. Test `T-ERASE-1` is defined | 3.2, 3.3, 3.3.1, 7, section 4 (cost stated) | **Partly.** Design conditions met. The condition also asks for a test vector showing the name absent after erasure; the test is defined, the vector is O-2 |
| B | R4 | BLOCKING | A capsule can carry a stub without the refusal that voids it | a, c | Attached-state frames now carry consent, refusal and withdrawal records and the list of envelope key ids. A stub is materialized from a capsule only when the capsule carries the complete decision set under an attestation signed as a checkpoint is signed, and no refusal or withdrawal applies; otherwise stubs are only hints to the checker. A capsule is never how a node joins a journal set | 8.1.1, 8.3.1, INV-X5, DR-0004 item 13 | **Partly.** See Rebuttals 2 for two deliberate differences from the reviewer's wording. The attestation's production by the range is a duty `0.1.3.3.4` must add, and the property needs the link-protocol model (O-8) |
| B | R5 | BLOCKING | One divergent import restricts the whole range and blocks the revocation that would contain it | a, d | Scope fixed: a divergent capsule is quarantined for its own address only; the range does not enter the restricted state; no operation on the range is refused. The claim that a revocation would have been refused is rebutted (Rebuttals 1) | 8.3.2, INV-X6, DR-0004 item 14 | Yes |
| B | R6 | BLOCKING | INV-A2 fails when a split separates the `N.0` counter from the child | a, c | The counter in `N.0` is removed. An address is assigned by the commit of its version-1 manifest in the range that holds the child. "Next child" is computed by the tail range from its own keys and lower bound. A split partitions outstanding block grants | 2.4, INV-A3, DR-0003 items 8 and 9 | **Partly.** See Rebuttals 3: block grants for offline devices are reserved ahead of the first manifest, which the reviewer's wording excludes. The property under split, merge and move needs the DR-0010 model (O-9) |
| B | R7 | BLOCKING | The encoding is not pinned | a | Same fix as A-R9 | 3.1.1, DR-0004 item 2 | Yes |
| B | R8 | BLOCKING | The batch tree is not reproducible | b | Leaf order (ascending binary address, one manifest per address), leaf and node hashes with their own domains, RFC 9162 tree shape, the signed header `[count, root]`, path encoding and verification, and a three-leaf example | 3.5.2 | **Partly.** Specified to leaf order, node encoding and domain. The byte-level vector a second decoder must match is O-2 |
| B | R9 | MAJOR | A field is both overridable and immutable | a | The override record is withdrawn. Both inheritance axes are additive only; a conflicting definition is rejected at the commit of the definition, in every validation mode | 5 rules 3, 6, 7 | Yes |
| B | R10 | MAJOR | Compaction breaks the 31-delta read bound; INV-V1 leaves the head unchecked | a | Only two removals are allowed (a suffix of a group's deltas, or a whole group), so every version is readable within the bound or reported `VERSION_COMPACTED`. INV-V1 now says entry *n* is `[n, H_d(manifest n)]` for every *n* including the head | 6, INV-V1, INV-V3 | Yes |
| B | R11 | MAJOR | Stubs are durable before their proofs are checked | a | Same fix as A-R8 | 8.3 | Yes |
| B | R12 | MAJOR | Nothing bounds the sum across peers | b, c | Same fix as A-R12; the small-node cap on unauthenticated bytes is 512 KiB node-wide | 8.5, INV-X7 | **Partly.** The cap is normative; the many-peer test is defined in O-4 and not yet run |
| B | R13 | MAJOR | Every move copies the whole version-entry chain | a | Same fix as A-R11 | 3.4.4, 6, 8 | Yes |
| B | R14 | MAJOR | `Preserved` is a sink; no path to erasure | a | A transition table with who may commit each transition. Preserved can be released; erasure is available from every state, and is refused with `HELD` while a legal hold names the object | 7 | Yes |
| B | R15 | MAJOR | Use a checkpoint digest of attached state and object-scoped quarantine | a | Adopted in substance: an attestation by the checkpoint's signers over per-object set digests, and per-object quarantine | 8.1.1, 8.3.2 | **Partly.** Quarantine: yes. The digest is in a separate statement by the same signers, not inside the checkpoint structure, because the checkpoint's `journal_digest` is a range-wide fingerprint that cannot prove one object's subset (Rebuttals 2) |

## Votes with a required change

| Rev. | Decision | Vote | Required change | Done? |
|---|---|---|---|---|
| A | DR-0003 | ACCEPT_WITH_CHANGES, blocking | Canonical `hml://`, case-insensitive scheme; letter-leading alphanumeric names; ranges, leading-zero rules and canonical forms for VERSION, LINKSEQ, FILE-ID | Yes (2.1, DR-0003 items 2, 3, 5) |
| A | DR-0004 | REJECT, blocking | Acyclic history; pin the encoding; every wire and signature byte; delegate evidence; manifest privacy; validate attachments before commit; independent vectors | All except the last, with the limits stated above. Independent vectors: not done, O-2 |
| A | DR-0043 | REJECT, blocking | State the complete decision here | Yes here; the owning document still has to match |
| B | DR-0003 | ACCEPT_WITH_CHANGES, blocking | Child number reserved in the child's range with its first manifest, split partitions the counter; LINKSEQ 1 to 2^64-1; one error on redirect cycle or after 4 hops that does not reveal the target | Yes, with the block-grant difference of Rebuttals 3 (2.4, DR-0003 items 8 to 10) |
| B | DR-0004 | ACCEPT_WITH_CHANGES, blocking | Pin the encoding; `H_d` with payload domain and batch tree; reject unknown suites and tags; no personal plaintext in the manifest; authenticate the refusal set, envelope ids and journal digest; verify stubs before commit; per-object quarantine | Yes, with the differences of Rebuttals 2 |
| B | DR-0043 | ACCEPT_WITH_CHANGES, not blocking | Define LINKSEQ here as an integer 1 to 2^64-1; leave the rest in `0.1.3.3.2` | First part yes. Second part not followed, because reviewer A's blocking objection asks the opposite (Rebuttals 4) |

## Contradictions listed by the reviewers

| Rev. | Contradiction | Resolution | Section |
|---|---|---|---|
| A | Manifest commits to `V`, `V` commits to the manifest | Removed (A-R1) | 3.4.4 |
| A, B | Length byte in 3.2.1, none in 3.5 | One formula | 3.2.1 |
| A, B | 8.4 stores unknown hash; item 7 forbids | Reject | 8.4 |
| A, B | Import step 5 before step 7 | Ordered procedure | 8.3 |
| A, B | "No personal data" against the field list | Claim withdrawn; 3.3.1 | 3.3.1 |
| A | Lowercase canon, uppercase `HML://` | `hml://` | 2.1 |
| A | "Manifest alone" against "type table and entries always" | Type table only when used; entries optional | 3, 8 |
| A | INV-V1 undefined for the latest version | Restated | 6 |
| A | Owner key history "suffices" against delegate signatures | Evidence in the authentication record | 3.5.3, 8 |
| B | DR-0004 chooses BLAKE3 while question 2 asks the panel | Default is SHA-256, as suite HN-1 and REQ-036; question 2 closed | 3.2, 14.1 |
| B | DR-0004 says "pinned", names only a candidate | No draft is used | 3.1.1 |
| B | Section 5 rule 3 against rule 6 | Override withdrawn | 5 |
| B | 31-delta bound against compaction | Compaction rule | 6 |
| B | "Erased at any time" against the diagram | Transition table | 7 |
| B | 8.3 applies the range-wide restricted state to one object | Per-object quarantine | 8.3.2 |
| B | Overview keeps refusals; 8.1 and 8.3 omit them | Decision records carried and attested | 8.1.1, 8.3.1 |
| B | Deleted objects shown with `include_deleted`, no grant stated | Requires `read-history`; otherwise `NOT_FOUND` | 7 |
| B | Terms say "ordered journal"; overview says no single order | Term corrected | 1 |

## "Must settle before code"

| Rev. | Item | Class | Outcome |
|---|---|---|---|
| A, B | Pin the dCBOR document and revision (question 9) | a | Settled in text: HN-CBOR-1 on RFC 8949; question closed |
| A, B | Migration collision check for integer segments (question 1) | c | Not run. Open item O-1; blocks DR-0003 at M0 |
| A, B | Default hash (question 2) | a | Settled in text: SHA-256. Subject to the vote |
| A, B | `-` and `_` (question 4) | a, c | Settled in text: `_` folds to `-`. Depends on the same scan, O-1 |
| A, B | Clear manifest metadata; sealed manifest (question 6) | b, c | Disclosure stated in 3.3.1. The decision and the legal question are O-6 |
| A, B | Fork restricted state and import (question 8) | a | Settled here as per-object quarantine. `0.1.3.3.4` must agree |
| A, B | Service and delegate writers (question 10) | a | Settled in text: delegate with chain and attestation; no second form. Formats O-7 |
| A, B | Small-node, desktop, server profiles (question 11, G11) | c | Three named profiles for conformance; numbers O-4; G11 still undecided |
| A | Complete DR-0043 text | b | In section 15 |
| A | Eliminate the hash cycle | a | Done |
| A | Frame encoding, trailer coverage, batch tree, inclusion path, all preimages | b | Done; vectors O-2 |
| A | Critical against ignorable extensions | b | Done |
| A | One rule for unknown hash algorithms and suites | a | Done: reject |
| A, B | Aggregate concurrency, staging and verification limits; node-wide pre-authentication cap | b, c | Done; numbers O-4 |
| A | Whether version entries are mandatory in ordinary capsules | a | Done: they are not |
| B | Inline and blob thresholds (question 5) | b, c | Inline limit no longer exists. 64 KiB and chunk sizes are normative defaults; measurement O-10 |
| B | Batch tree, non-tree payload domain, canonical CBOR for a segment kind | b | Done: 3.5.2, `hn/segment-body/v1`, integer kind codes |
| B | Allocation when `N.0` and the child are in different ranges | a | Done; model O-9 |
| B | LINKSEQ canonical form; error on redirect cycle or fifth hop | b | Done: 2.1, `REDIRECT_LIMIT` in 2.4 |
| B | How refusals, withdrawals, proposals and counts are carried and authenticated; who may set `include_deleted` | a, b | Done: 8.1.1, 7 |
| B | Compression framing for the 16:1 limit | b | Format 1 defines no compressed frame; the limit binds transports (8.1 rule 7) |

## Changes needed elsewhere

None of these was made. Each is required for revision 3 of `0.1.3.3.1` to be consistent with the set.

**`0.1.3.3.0` Architecture Overview**

1. Section 3.3, fork bullet: it lists "revocations" among the operations refused in the restricted state and then says a revocation "is honored at once". `0.1.3.3.4` section 5.6 and `0.1.3.3.6` INV-30 say honored. Remove "revocations" from the refused list. This sentence is the source of reviewer B's R5.
2. Section 3.3: say that the restricted state is entered on evidence of two histories of a range's log, and that a divergent copy of one object received as a capsule is quarantined per object.
3. Section 3.5 and DR-0020: "No personal data is placed in addresses, logs or unsalted hashes" is too strong. Addresses and manifests carry pseudonymous identifiers and activity metadata. Reword to "no content", and point to `0.1.3.3.1` section 3.3.1.
4. Section 3.1: "One root hash and one signature" stays true. The diagram's "Version log" box should read as history committed by a root, not as a segment named by hash.
5. DR-0004 row: no change needed. DR-0003 row: no change needed.

**`0.1.3.3.2` Link Model**

1. Section 23, DR-0043: replace with the eight sentences in `0.1.3.3.1` section 15, so both documents carry identical text.
2. Sections 4.4 and 8: the signature formulas are written `H("hn/…" ‖ …)` with no length byte and, for consent, refusal and withdrawal, as a concatenation of fields with no encoding. State them as `H_d` over one HN-CBOR-1 item with a field table.
3. Section 4.5 and INV-L19: add the capsule path. A stub from a capsule is materialized only under `0.1.3.3.1` section 8.3.1; loose stubs are hints to the checker.
4. Section 7: the checker accepts hints from an import and asks the source to re-send.
5. References to "the deterministic encoding, `0.1.3.3.1` section 3.1" now mean HN-CBOR-1.

**`0.1.3.3.3` Storage Engine**

1. Key layout: there is no `V` segment. Store version entries `[n, Hm_n]` and the history frontier as object records; keep a small body in the manifest's record where that saves a read.
2. No "next child" counter record under `N.0`. Retired manifests stay in the ordered key space in every tier, including cold.
3. Section 7.1: adopt the compaction rule of `0.1.3.3.1` section 6, and decide open item O-12 (deltas for encrypted segments).
4. Fix the byte format of tree nodes (O-3).
5. Section 13.1: add the new rows of `0.1.3.3.1` section 8.5 and change "capsule accepted without an explicit request" to 16 MiB on the small-node profile.
6. A quarantine store keyed by `(address, Hm)`, outside range state and checkpoints.

**`0.1.3.3.4` Replication, Consistency and Migration**

1. Section 2.3 (split) and merge: partition and union of outstanding `Allocate` block grants by key interval.
2. Section 5.5: `Allocate` entries are appended by the tail range of the parent; state link-sequence blocks explicitly as well as child-number blocks (section 5.4 already assumes them).
3. Section 5.6: a divergent capsule does not trigger `Restricted`; describe folding a quarantined branch by the rules of 5.4.
4. Section 3.2: define the commit attestation (entry inclusion under a checkpoint) byte format; define the duty of checkpoint signers to sign an attached-state attestation (`hn/attached-attest/v1`) on export. Consider making `journal_digest` a structure that can prove one object's subset, which would let the attestation be a proof instead of a second signature.
5. Section 11 (restore): after a restore from a capsule, attached state is `incomplete` until the checker has run.
6. Section 13.1: add INV-A3 to the split, merge and move model, and capsule export and import to the link and journal model.

**`0.1.3.3.5` Resolution and Control Plane**

1. Section 3.4 item 2: "Allocation of the next child number is a write to the parent zone" becomes the first-manifest rule and the tail range.
2. Resolver behavior on redirects: at most 4, single error `REDIRECT_LIMIT`, `NOT_FOUND` for ungranted hops.
3. Scheme: canonical `hml://`.

**`0.1.3.3.6` Security, Identity and Trust**

1. INV-28 and section 10.7: state the `H_d` formula with the length byte; list or reference the new domains (`hn/segment-body/v1`, `hn/history-node/v1`, `hn/version-body/v1`, `hn/batch-leaf/v1`, `hn/batch-node/v1`, `hn/attached-item/v1`, `hn/attached-set/v1`, `hn/attached-attest/v1`).
2. Section 6.2: the encoded form of a capability block as carried in an authentication record (O-7); confirm the verb needed for each kind of commit (`0.1.3.3.1` section 3.5.3 step 2f); confirm that a key-history Delegation event is not by itself write authority.
3. Section 10.1: a version may be signed by a delegate's key with a chain, not only by an owner device key.
4. Sections 9, 12.3a and DR-0020: adopt the disclosure table of `0.1.3.3.1` section 3.3.1; the residual schedule lists the final manifest's metadata, NAME segments and FILE-IDs.
5. Define the stored-byte form of an encrypted segment body per suite, since hashes are taken over it.
6. Section 22: add the sealed-manifest question (O-6a) if it is not there.

**`0.1.3.3.7` APIs and Connectivity**

1. Section 16.7: same limit changes as `0.1.3.3.3` section 13.1.
2. Error codes introduced: `BAD_REFERENCE`, `REDIRECT_LIMIT`, `ADDRESS_TAKEN`, `ADDRESS_SPACE_EXHAUSTED`, `UNSUPPORTED_ALGORITHM`, `UNSUPPORTED_FIELD`, `HISTORY_PROOF_REQUIRED`, `QUARANTINE_FULL`, `BUSY`, `HELD`, `VERSION_COMPACTED`, `KEY_REVOKED`, `DELEGATE_UNTIMED`, `SCHEMA_CONFLICT`.
3. `include_deleted` requires `read-history`. `allocate` routes to the tail range.
4. Any transport compression of capsule frames declares the expanded length first.

**`0.1.3.3.8` Efficiency and Energy**: the per-object byte figures (section 3.1 there) change with section 4 here: about 320 bytes at rest for the minimal object from version 2.

**`0.1.3.3.9` Roadmap**: M1 exit criteria should name the vector list of O-2 and the format decisions O-3, O-7, O-12; the model list should include O-8 and O-9.

**`0.1.3.3.12` Ownership, Lifecycle, Recovery and Legal**: how erasure is recorded when the owner does not sign (O-13); who a "curator" is; that a legal hold answers `HELD` and queues the erasure; that superseded manifests are destroyed at erasure unless a hold or retention rule applies.

**`0.0.*` addressing documents (including 0.0.7)**: the `~` selector, canonical `hml://`, integer identity of numeric segments, `_` folding, FILE-ID ranges.

## Declared open items

These are in `0.1.3.3.1` section 14.2 with the same identifiers.

| ID | Open | Settled by | Blocks |
|---|---|---|---|
| O-1 | Collisions in existing data under integer identity, `_` folding, case folding | Read-only scan of the existing store, grouped by canonical segment per parent | DR-0003 at M0; M3 exit |
| O-2 | Byte-level vectors for encoding, hashes, manifests v1 and v2, batch trees, capsules, `T-ERASE-1` | Two implementations with no shared codec code reproduce every vector | M1 exit; format freeze |
| O-3 | Tree-node byte format | Benchmark and choice in `0.1.3.3.3` | M1 format freeze |
| O-4 | Limit numbers, node-wide caps, `desktop` profile (G11) | Adversarial load test: 64 authenticated peers and 256 unauthenticated sources against the phone profile while an owner import runs | M2 and M4 |
| O-5 | Size targets (about 320 bytes at rest; revision 2's 256 is not met) | Byte accounting in CI; ratio at version 10,000 below 20 | M1, M3 |
| O-6 | Clear manifest: (a) sealed form for some host classes; (b) lawfulness of the retained final manifest | (a) panel decision in `0.1.3.3.6`; (b) attorney opinion and founder decision | (a) M1 freeze; (b) M5 |
| O-7 | Byte formats of commit attestation and capability chain | `0.1.3.3.4` and `0.1.3.3.6` | M1; M4 for exchange |
| O-8 | No export, import, repair or re-send materializes a refused link | Add capsule import to the link and journal formal model | M1 freeze; M4 simulation |
| O-9 | INV-A3 across split, merge, move with block grants | Add assignment to the DR-0010 model | M2; M6 |
| O-10 | 64 KiB blob threshold, chunk sizes, co-location size | Measurement | M2 |
| O-11 | Whether the type table earns its place | Byte accounting | M3 |
| O-12 | Deltas for encrypted segments (found by the author, not raised by a reviewer) | Design decision in `0.1.3.3.3` and `0.1.3.3.6` | M1 freeze |
| O-13 | Recording an erasure the owner does not sign | `0.1.3.3.12`, founder and attorney | M5 |

## Rebuttals

Short, and each concerns only part of an objection. No objection is rebutted in full.

**1. To reviewer B, R5 (the revocation half).** The objection says an import "refuses the revocation that would contain the stolen key". Under the documents as they stood that would not have happened, for two reasons. First, `0.1.3.3.4` section 5.6 lists "Revocation, consent withdrawal" as "Honored immediately" in the restricted state, and INV-P9 and `0.1.3.3.6` INV-30 say the same; the overview sentence that lists revocations among refused operations is the one that is out of line, and it is reported under "Changes needed elsewhere". Second, device revocation is `DeviceRevoke` in the owner's key history (`0.1.3.3.4` section 5.7), which is not a range-log entry and is not subject to the restricted state. The scope half of the objection is accepted in full: one object must not restrict a range, and the design was changed (8.3.2).

**2. To reviewer B, R4 and R15 (how the refusal set is authenticated).** Two differences from the wording asked for, both deliberate.
(i) *Not a signed trailer.* The trailer would be signed by whoever assembled the capsule, and in the reviewer's own schedule the exporter is the party that strips the refusal. A signature by the exporter binds nothing about completeness. What binds it is a statement by the range's checkpoint signers over the set digest, which is what 8.1.1 requires.
(ii) *Not inside the range checkpoint.* The checkpoint's `journal_digest` is a fingerprint of the whole range's journal (`0.1.3.3.4` section 3.2). It cannot prove which records belong to one object, so a capsule for one object cannot be checked against it. The same signers therefore sign a per-object attestation. If `0.1.3.3.4` makes `journal_digest` a structure with subset proofs, the attestation becomes a proof and the second signature disappears; that is proposed there.
Also: when the carried records do not match the attested digest, the specification rejects the attached state and imports the owner-signed part with attached state marked `incomplete`, where the reviewer asked that the capsule be rejected. The owner-signed part is independently authenticated and losing it protects nobody; no stub from the capsule is stored in either case.

**3. To reviewer B, R6 (the "same commit" wording).** The withdrawal condition says a child number is reserved "only ... in the same commit as its first manifest". The specification does that for every allocation made online. It keeps one exception that `0.1.3.3.4` section 5.5 already depends on: a block of numbers granted to a device so it can create children while offline, which is reserved before any manifest exists. The failure the reviewer describes cannot occur with blocks as specified: a grant is a durable log entry in the range that holds those numbers, the high-water mark counts granted blocks, and a split partitions grants by key interval so each child range enforces its part. Without blocks an offline device could create nothing, which founder requirement 3 and personal mode rule out.

**4. To reviewer B, vote on DR-0043 ("leave the rest in `0.1.3.3.2`").** Reviewer A's R14 is blocking and asks that the complete decision be in the document being voted on; reviewer B's vote is not blocking and asks that it stay in `0.1.3.3.2`. Both cannot be done. The full text is reproduced here and `0.1.3.3.2` remains the owner; the cost is two copies that must be kept identical, which is recorded as a required change there.

**5. To reviewer A, R9, and reviewer B, R7 (pin against replace).** Both asked that a dCBOR revision be pinned. It was not; the draft was dropped. An individual Internet-Draft has no immutable form that a project can rely on for a T3 format, and with floating point forbidden the format used nothing from it that RFC 8949 section 4.2.1 and a short list of restrictions do not give. This is offered as meeting the stated condition ("an immutable specification revision"), not as a refusal of it.

## Not met

Stated plainly, so that nothing above reads as more than it is.

1. **No vectors from a second implementation exist.** A-R1, A-R3, A-R5, A-R13, B-R3 and B-R8 each make such vectors, or an independent implementation, part of the withdrawal condition. The specification gives fifteen encoding vectors, two hash fixtures, two frame-chain fixtures, and structural examples. Everything else is O-2 and cannot be done before M1.
2. **A-R4 is met only as far as this document reaches.** The byte formats of the commit attestation and the capability block are in other specifications that were not edited (O-7). A standalone verifier of a delegate signature also trusts the committing range's checkpoint signers for the time of the commit; that is stated, not removed.
3. **A-R2: no sealed manifest.** The false claim is gone and the disclosure is specified, but hosts still see owner, creator, type, timestamps and link counts, and the final manifest keeps them after erasure. Whether that is acceptable is a panel, founder and attorney matter (O-6).
4. **B-R4: the attestation is new and unmodelled.** It depends on a duty `0.1.3.3.4` has not yet taken on, and the property it protects has not been model-checked (O-8).
5. **A-R14: only one of the two copies of DR-0043 was written.**
6. **A-R12 and B-R12: the limits are numbers nobody has measured.**
7. **The collision scan (O-1) was not run**, so `_` folding and integer identity are proposals that existing data could still contradict.
8. **G11 (desktop profile) is still undecided.**
9. **The size target of revision 2 is missed.** The minimal object is about 320 bytes at rest from version 2, against about 205 before. The increase buys the acyclic history, erasable content and salted plaintext, and is put to the panel in section 4.
10. **O-12 is a new gap** in the version-body design for encrypted segments, found during this revision and not resolved.
