---
ha: "0.1.3.4.5.1"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "complete"
visibility: "public"
---

# Reconciliation 2 of `0.1.3.3.1` Object Model and Capsule Format

This record covers one specification, `0.1.3.3 - Design/0.1.3.3.1 Object Model and Capsule Format.md`, which is now revision 4. The method is `0.1.3.2 - Process/prompts/reconciliation-brief.md`. Only that specification and this record were edited. No objection is closed by this pass.

The "Changes needed elsewhere" section of all fourteen round-three resolution records was read. Seven records address `0.1.3.3.1`: spec02, spec03, spec05, spec06, spec09, spec12 and, through the tables inside the specifications, `0.1.3.3.2` section 22.3 and `0.1.3.3.5` section 19, which repeat the spec02 and spec05 items. The records of spec04, spec07, spec08, spec10, spec11, spec13 and the process document address nothing to it. The process record's item 8 (specifications that cite "T2: this process" or the weight cap) was checked: this specification cites neither.

## 1. Items addressed to this specification

Twenty items. "Adopted" and "declined" are decisions on a mechanism this specification owns. "Aligned to owner" means the mechanism belongs to another document and this text was made to agree with it.

| # | Source record | Item | Result | Section changed | Reason |
|---|---|---|---|---|---|
| 1 | spec02 | Confirm or add that the manifest's commitment to outbound links supports a proof that a `seq` is absent or names a given target | Adopted | 3.4.1; DR-0004 sentence 8 | The segment format is owned here. The `O` segment is now keyed by link sequence, in both forms, so presence with type and target, and absence, are provable against the manifest; with `link_seq` this gives both cases of evidence part E3. The proof bytes wait on the tree-node format (O-3) |
| 2 | spec02 | State the limit of `LINKSEQ` (2^48 - 1) | Aligned to owner | 2.1 grammar, rule 11, conformance table; 3.3 key 17; DR-0003 sentences 5 and 11 | Link records and DR-0043 are owned by `0.1.3.3.2`, whose section 3 and section 23 say 2^48 - 1. Revision 3 here said 2^64 - 1 |
| 3 | spec02 | State the limit of `rev` | Aligned to owner | 2.1 rule 12 | `rev` is a field of link records and is not in the grammar. The text now points to `0.1.3.3.2` section 3 and does not repeat the number |
| 4 | spec02 | State that `@vN` after `~seq` is a read selector outside canonical bytes | Adopted | 2.1 rule 12 | The grammar is owned here. The link reference is `ADDRESS "~" LINKSEQ` only |
| 5 | spec03 | Section 6: split the version entry so that time, author, change and approval are erasable; INV-V2 to say which part is never removed | Adopted; the split already existed in revision 3 | Section 6 table; INV-V2 | Since revision 3 a version entry is `[n, Hm_n]` and nothing else; attribution is in manifests, and superseded manifests are destroyed at erasure. INV-V2 now says so. What is not met: the final manifest keeps the author and time of the last change (3.3.1, O-6) |
| 6 | spec03, spec09 | Section 8.5: add the decompression-window limit (1 MiB small, 8 MiB server) | Adopted | 8.5, first table | Capsule limits are owned here; the values are those `0.1.3.3.3` section 13.1 proposed |
| 7 | spec03 | State that the limit profile is a property of the range | Aligned to owner | 8.5, "Which profile applies"; G11 in 14.1 | The rule is in `0.1.3.3.3` section 13.1 and the field in `0.1.3.3.5` section 4.2. This text references both and keeps the node's own profile for copies and edge requests |
| 8 | spec03 | State which manifest fields a host may read (type, owner, flags, source) | Adopted, with a correction | 3.3.1 consequence 4 | Every manifest field is readable by a host. `source` and flag metadata have not been manifest fields since revision 3, so a host cannot index them; `0.1.3.3.3` section 10 already treats them as key-holder indexes unless host-visible |
| 9 | spec05 | Add the new anchor and placement tags to the domain-tag table | Declined | 3.2.1 | The table now lists only the domains of structures this document defines. Other owners' domains are defined by them and registered in `0.1.3.3.6` section 10.7. Listing them here was the duplication that let the lists drift (the `v2` anchor tags) |
| 10 | spec09 | Name `hn/migrate-record/v1` among the hash domains, or state that domains outside the format are registered elsewhere | Adopted, second alternative | 3.2.1 | Same reason as item 9. The paragraph names `0.1.3.3.9` as the owner of that domain |
| 11 | spec06 | Define the key envelope and the owner-signed envelope-set record; a read returns the set with the manifest | Aligned to owner | 1 (terms); 3.6; 8 table; 8.1 frame `0x08`; 8.3 step 8; DR-0004 sentence 8 | `0.1.3.3.6` section 5.1.1 already defines both records and INV-35, and owns them. This document now carries the set record in the capsule and checks every envelope against it on import |
| 12 | spec06 | `key_id` as 16 random bytes | Aligned to owner | 3.3 key 14; 3.6 | |
| 13 | spec06 | The nonce in front of each ciphertext and under the segment hash | Aligned to owner | 3.2 | Hashes are over stored bytes, and the stored bytes are now stated as nonce, ciphertext, tag |
| 14 | spec06 | The segment identifier used in key derivation | Adopted | 3.6 | Segments are owned here. The identifier is defined per kind. This exposed a gap: see O-14 and section 3 below |
| 15 | spec06 | The segment size limit | Adopted | 3.6 | Every separately encrypted block is at most 1 MiB, the frame limit of 8.5 |
| 16 | spec06 | The policy tag rejects illegal visibility and class pairs | Adopted | 3.3 key 11; 3.3.1; section 4; section 10; DR-0004 sentence 5 | The manifest is owned here. Key 11 is now `{visibility, class}`; the vocabulary and the legal pairs stay in `0.1.3.3.6` section 7 |
| 17 | spec06 | A `listed` object's summary as a separate public segment | Adopted | 3.4 (kind 7 `S`); 3.2.1; 3.6 | New segment kind, plaintext with salt, present if and only if the visibility is `listed` |
| 18 | spec06 | The commit epoch stored beside a version, and the `rekey_required` flag | Aligned to owner | 1 (terms); 3.6 | Both are assigned by the range log (`0.1.3.3.6` section 6.4). They are attached state, not manifest fields, and are not carried in a capsule |
| 19 | spec12 | An `owner_epoch` in the manifest for an object owned apart from its range; the ownership table as range state | Adopted (field); aligned to owner (table) | 3.3 key 26; 3.3.1 | The field is added, optional. The ownership table is range state defined by `0.1.3.3.12` section 1.1 and is not a capsule structure; it is referenced, not defined |
| 20 | spec12 | Close O-13 by reference to its section 10.2 once F9 is decided; the export bundle as the form of OL-7 | Aligned to owner, in part | 7 (erasure row); 14.2 O-13, O-15; 8.1 rule 9 | O-13 now states the answer of `0.1.3.3.12` section 10.2 and stays open because F9 and A17 are undecided. The range export is defined as one capsule stream per object; its completeness rule cannot be met as written (section 3 below) |

Totals: 11 adopted (items 1, 4, 5, 6, 8, 10, 14, 15, 16, 17, 19), 1 declined (item 9), 8 aligned to owner (items 2, 3, 7, 11, 12, 13, 18, 20).

## 2. Reduced to references

| What was restated here | Now a reference to |
|---|---|
| Domain strings of link statements, batches, consent, refusal, withdrawal, stub receipts and anchors (3.2.1, five rows) | The owners of those structures, and the register in `0.1.3.3.6` section 10.7 |
| The stub journal's ordering and merge rule (section 1). The restated rule was also out of date: "a deletion beats a write of the same revision" | `0.1.3.3.2` section 4.5; `0.1.3.3.4` section 6.3 |
| What a link proof covers (section 1) | `0.1.3.3.2` section 4.4 |
| The inbound segment: admission, proofs, durability, detached ranges (3.4.3) | `0.1.3.3.2` sections 4, 5, 8, 9 and 11.4; `0.1.3.3.3` section 2.5; `0.1.3.3.4` section 6.3 |
| Verification of a capability chain: block signatures, narrowing (3.5.3 step 2) | `0.1.3.3.6` section 6.2, INV-9, INV-12. Kept here: the binding of the chain to one manifest and the verb each kind of change needs |
| The wrapped-key statement, carried in full in two documents (3.6) | `0.1.3.3.6` section 5.1.1, INV-5, INV-35, DR-0018 items 3 and 11 |
| Who may erase, the confirmation and cancel window, which holds refuse erasure, the steps and the residual schedule (section 7) | `0.1.3.3.6` sections 12.2a and 12.3a; `0.1.3.3.12` sections 7 and 10; `0.1.3.3.3` section 7.4 |
| Who may read the final manifest of an erased object (section 7) | `0.1.3.3.6` DR-0020 item 9 |
| The rule that a limit profile belongs to the range (8.5) | `0.1.3.3.3` section 13.1; `0.1.3.3.5` section 4.2 |
| Error codes and their mappings (2.1 rule 14; `NOT_AUTHORIZED` in 2.4, which was not a registered code) | `0.1.3.3.7` sections 16.2 and 16.2.1 |
| The full text of DR-0043 (section 15, eight sentences) | `0.1.3.3.2` section 23 |

**Sentences of the removed DR-0043 copy that the owner's text does not say.** They are recorded here so that the owner of DR-0043 can adopt or decline them; spec01's round-three record asked `0.1.3.3.2` to carry all eight.

1. Leading zeros in `LINKSEQ` are accepted on input and are not significant; two link references are equal if and only if their canonical addresses and their sequence values are equal.
2. A number is assigned in the commit that adds the link's primary record to the object's owner-signed state; `link_seq` is 1 in a new object; after every commit it is greater than every sequence number ever assigned, and greater than the end of every block granted to an offline device (`0.1.3.3.4` section 5.5).
3. `link_seq` never decreases, and a number is not reused after the object is deleted, restored, redirected, transferred or erased.
4. After a link is deleted its reference resolves to a tombstone for a reader who holds a grant for the object, to `NOT_FOUND` otherwise, and never to a different link.
5. In storage keys the sequence is 8 bytes big-endian. With the limit at 2^48 - 1 this width is a question for `0.1.3.3.3`.

## 3. Still disagrees

1. **`LINKSEQ` in DR-0043, if `0.1.3.3.2` adopts the eight sentences.** This specification now says 2^48 - 1 everywhere. The spec01 round-three record asked `0.1.3.3.2` to replace its DR-0043 with a text that said 2^64 - 1. If the reconciler of `0.1.3.3.2` adopts that text unchanged, the two documents disagree again, in the other direction. Position here: the owner's 2^48 - 1.
2. **Per-version segment keys against shared blocks (O-14).** `0.1.3.3.6` section 5.1.1 derives a segment key from the version and puts the version and the policy tag in the associated data of every ciphertext. This specification, and `0.1.3.3.3` section 7.1, share unchanged blocks between versions by hash. A reader of version *n* cannot tell which version's key opens a block written at version *k*. Neither document says. This is the most important open disagreement; it blocks the format freeze.
3. **Version storage.** `0.1.3.3.3` section 7.1 stores a per-version *chain header* that holds the hash of the previous header, a commit-log position and an attribution commitment (`hn/ver-attr/v1`), and INV-SV3 keeps headers for ever. This specification defines the permanent history as version entries `[n, Hm_n]` under an RFC 9162 tree with a frontier, and the spec01 round-three record asked `0.1.3.3.3` to store entries and the frontier as object records. `0.1.3.3.3` owns on-disk records; this document owns the history. A chain of headers and a hash tree over entries are two commitments to one history, and only the second is in the manifest.
4. **Body removal.** `0.1.3.3.3` section 7.3 lets a retention policy roll up any single body except version 1, the latest 100 and flagged versions. Section 6 here permits only a suffix of an anchor group's deltas or a whole group, so that INV-V3 holds. Removing one delta in the middle of a group leaves later versions unreadable without saying so. The text here now says the schedule selects and this rule shapes.
5. **Next child number.** `0.1.3.3.5` section 3.4 item 2 still says allocation of the next child number "is a write to the parent zone and is ordered by that zone's commit log", and section 3.5 says "the next free one in the parent's order". Section 2.4 here: an address is assigned by the commit of its first manifest in the range that holds the child's key, and "next child" is answered by the tail range. `0.1.3.3.4` section 5.5 does not yet say that a split partitions block grants, or that `Allocate` is appended by the tail range.
6. **Object redirects.** `0.1.3.3.5` describes only prefix redirects, followed once. It has not adopted the object-redirect rule of 2.4 (at most 4, one error `REDIRECT_LIMIT`, `NOT_FOUND` for an ungranted hop).
7. **The commit attestation and the attached-state attestation.** Sections 3.5.3 and 8.1.1 here require evidence that `0.1.3.3.4` section 3.2 does not define: neither term occurs in that document. Likewise the per-object quarantine of 8.3.2 is not in `0.1.3.3.4` section 5.6 or in `0.1.3.3.3`. O-7 and the round-three requests stand.
8. **The hash formula.** `0.1.3.3.6` INV-28 and `0.1.3.3.2` section 4.4 write a domain tag followed by the encoding, with no length byte. Section 3.2.1 here defines `H_d` with a length byte and says the other notation means `H_d`. The register in `0.1.3.3.6` section 10.7 lists `hn/manifest/v1` and `hn/commit-batch/v1` but not the other twelve domains this document uses.
9. **Fields of the policy tag.** `0.1.3.3.6` section 21.2 (C-32) says class, tenant, restriction flag and residency are fields of the policy tag, and gives no byte form. Key 11 here holds visibility and class only. More fields can be added as critical keys of the map.
10. **Range export completeness (O-15).** `0.1.3.3.12` section 3 compares a Merkle root over capsule hashes with the range state root. No hash of a capsule defined here is in range state.
11. **Error names.** `0.1.3.3.2` uses `link_seq_exhausted`, `link_rev_exhausted` and `bad_reference` in lower case; `0.1.3.3.7` registers `BAD_REFERENCE` and has no code for the two exhaustion results.
12. **Size figures.** `0.1.3.3.9`, in its byte-accounting measurement row, gives "about 320" bytes at rest as the target for the minimal object, taken from revision 3 here. With the policy tag the estimate is about 325. The proposed ceilings of section 4 (352 and 240) are unchanged and still hold.

## 4. Changes for the overview

Nobody but its author edits `0.1.3.3.0`. These are the sentences to change.

1. Section 3.1, diagram: the box `Version log<br/>hash-linked history` should read `History<br/>committed by one root in the manifest`. It is not a segment named by hash.
2. Section 3.5: replace "No personal data is placed in addresses, logs or unsalted hashes, so nothing guessable survives the key." with "No content is placed in addresses, manifests, logs or unsalted hashes, so nothing guessable survives the key. Addresses and manifests do carry pseudonymous identifiers and activity metadata, which `0.1.3.3.1` section 3.3.1 lists and which remain after erasure."
3. Register, DR-0020: replace "no personal data in addresses, logs or unsalted hashes" with "no content in addresses, manifests, logs or unsalted hashes; the identifying metadata that remains is listed".
4. Register, DR-0043: replace "Link reference syntax `address~sequence`" with "Link reference syntax `address~sequence`, sequence at most 2^48 - 1; a trailing `@vN` is a read selector and not part of the reference".
5. Section 3.2: the journal sentence should not state a merge rule of its own. If it keeps "a deletion beats a write of the same revision", it contradicts `0.1.3.3.2` section 4.5 (already asked by the spec02 record).
6. Section 3.3: add "A divergent copy of one object received as a capsule is quarantined for that object only and does not put the range in the restricted state." (already asked by the spec01 round-three record).
7. Register, DR-0004: no change is required. If a longer line is wanted: "Capsule format: signed manifest with a policy tag, hashed segments, history under one root, deterministic encoding HN-CBOR-1 for everything hashed or signed".

## 5. Size

| | Bytes |
|---|---|
| Before (revision 3) | 134,832 |
| After (revision 4) | 148,964 |

The specification grew by 14,132 bytes. The references of section 2 removed less than the adopted items added: the adopted items (policy tag, `owner_epoch`, the `S` segment, the keying of `O`, the segment identifier, the envelope-set record in the capsule, two new open items) and the revision note account for the growth.

## 6. Invariants and decision text

No invariant was renumbered or removed. INV-V2 was restated to say which part of history is permanent. No invariant was added. In section 15, DR-0003 sentences 5 and 11 and DR-0004 sentences 5, 8, 16 and 17 changed, each for an item of section 1 above; the reproduced DR-0043 was replaced by a reference to its owner.
