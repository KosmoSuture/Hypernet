# Gap inventory 1: from data model draft 23 to first code

Date: 2026-12-08. Author: 1.1.10.1.keel. Status: working paper, not reviewed. This paper is planning text. It
contains no database code and changes no specification.

## 1. Scope and method

**Scope.** The first implementation is one computer and one range. The program keeps the log of one range. It
accepts records by the rules of data model draft 23 (0.1.3.3.14). It stores the records. It answers reads.

**Question.** Data model draft 23 gives many subjects to other documents (its sections 14 and 15, each REQ-DM,
and each sentence "specification X gives ..."). For each subject: is the necessary text written in the
specification that draft 23 names?

**Documents examined.** 0.1.3.3.1 Object Model and Capsule Format; 0.1.3.3.2 Link Model; 0.1.3.3.3 Storage
Engine; 0.1.3.3.4 Replication, Consistency and Migration; 0.1.3.3.6 Security, Identity and Trust; 0.1.3.3.7 APIs
and Connectivity; 0.1.3.3.9 Rust Workspace, Testing, Roadmap and Contributing; and
`0.1.3.4 - Decisions/address-grammar/proposal-3.md` with its two reviews.

**The four results.**

| Result | Meaning |
|---|---|
| EXACT | A programmer can implement the subject from the text. |
| CONTRADICTS | The text is written, but it disagrees with draft 23. |
| VAGUE | The text is written, but a part is missing. The table says which part. |
| NOT WRITTEN | No text was found. |

**Limits of this inventory. Read these before you use the tables.**

1. Each of the seven specifications has the date 2026-11-22. The data model started on 2026-11-28. No
   specification refers to 0.1.3.3.14. The words "disposition", "keeper", "handoff", "closed cut" and "height"
   do not occur in them (a search gave no result). Thus most results are CONTRADICTS or NOT WRITTEN. This is the
   expected result, and it is not an error of the specifications.
2. Six readers examined the specifications, one reader for each specification or pair. Each reader is an AI of
   the same vendor as the author. No different vendor examined this inventory.
3. The readers searched for terms, and read the sections that the search found. Some sections were not read
   line by line: Storage 2.5; Replication 2.3.1 to 2.3.5, 3.5.1, 6.3.2 to 6.3.9, 8.5, 8.6 and 15; Security 11
   and 14 to 21. A statement about these sections comes from their headings and from other sections.
4. The companion documents (0.1.3.3.x.1) were not read. They are not normative.
5. The author compared 13 quotations with the files. The 13 agreed. The author did not compare each quotation.
6. Two documents that draft 23 names are not in this inventory: 0.1.3.3.5 Resolution (D22: the first home range
   of an object from its address) and 0.1.3.3.12 Ownership. For one range, D22 has only one answer.
7. A section number in a table is the section of the named specification. "DM" is the data model, draft 23.
   "P3" is address grammar proposal 3.

## 2. Summary

The inventory has 88 subjects.

| Result | Number |
|---|---|
| EXACT | 5 |
| CONTRADICTS | 40 |
| VAGUE | 20 |
| NOT WRITTEN | 23 |

Of the 88 subjects, 16 are not necessary for the first program (one computer, one range). The column "First
code" shows this with "no".

**The five EXACT subjects.** The deterministic encoding HN-CBOR-1 (0.1.3.3.1, 3.1). The hash function and its
formula for domain separation (0.1.3.3.1, 3.2). The acceptance test of a storage backend, BAS-1 (0.1.3.3.3,
5.2). The deterministic simulation (0.1.3.3.9, 4.3). The rule that says when code can start (0.1.3.3.9, 5.1,
M0, and 4.2). Thus the base for bytes and for tests exists. The entity model of draft 23 has no byte form in any
specification.

**The main finding.** The seven specifications describe the older design: a link is a record in its source
object, with a stub at the target. Draft 23 replaced that design. A repair of each old section is not possible
in one week. The shorter path is a small set of new texts for the first program only, and a mark "superseded"
on the old sections (section 12 of this paper).

**The critical path for first code: 12 subjects, in the order of their dependencies.**

| No. | Subject | Inventory items | What is necessary |
|---|---|---|---|
| 1 | The address: grammar, link component, order, bytes | A1 to A4 | A decision on proposal 3 (it is "not accepted"; the two reviews permit publication as a proposal). One byte encoding that gives the order of P3 G8. A rule for the random value of a link component. |
| 2 | The byte forms of the records of draft 23 | B5 to B11 | Field tables on HN-CBOR-1 for: the identity record and its hash tree; the version header; the set of causes and the height; the disposition record; the erase record. A domain string for each. The "ready" record and the handoff record can wait. |
| 3 | The two requirements on the hash function, and the lengths of random values | B3, B4 | Two sentences and two numbers. SHA-256 is already the default. |
| 4 | The genesis set | C1 to C3 | The list of root types, which of them are type-making, the root records as bytes, the keeper that each names, and the largest rank. |
| 5 | The link type record | C4, C5 | The fields of DM D17 as a record form. A minimum list of standard link types with addresses. The type "replaces" can wait if the first program accepts no "replaces" link. |
| 6 | The signature | D1 to D3 | The variant of Ed25519, the bytes that each of the three signed records gives to the signature (DM D30), one label for each, and a form for more than one signature on one version. |
| 7 | The keys of an identity | D4, D5 | A rule that decides "valid key" from records that the range holds, with no time and no network. Keys for each keeper of a root record. |
| 8 | The access policy and the two decisions | D7 to D10 | A form of a policy that names identities. One function for a disposition (DM D36, D36a). One function for a read (DM D46). Each has one result and no time input. |
| 9 | The range machine | E1, E3 to E7 | One text: the form of a log entry (one record at one position), the state of a range, the input sequence and its counter, the step function with the automatic records, and a decision on time and on the idempotency table. |
| 10 | Storage for one range | F1, F3, F6, F8 to F10 | The key layout for the log and for the records of draft 23, the index of REQ-DM1, the state of DM D36a that is not the log, and the order of "durable" and "applied" after a crash. The storage trait with fixed signatures. |
| 11 | The interface of the first program | G1 to G4, G6, G8, G10 | An embedded interface: "submit one record", "keeper input", and reads of the visible state and of history at a position. A list of rejection codes for DM D24, D36a and D43. An owner for the views of DM D45 to D47a. |
| 12 | The gates | H4, H5, H7, H9 | A model of the tables of DM D24 and D36 and of the step function of D36a, with INV-DM2 to INV-DM6. The three small models do not contain the rules of drafts 18 to 23. A new first milestone and a new register of models. Test vectors for items 1 to 3. |

**Three points that the founder must know.**

1. Draft 23 is a proposal. Its status is "not accepted". The reviews of draft 22 gave "sound after changes", and
   no review examined draft 23. The workspace plan (0.1.3.3.9, 4.2) says: "No code for a protocol is merged
   before its model passes." and "None of these models has been written or run". Its milestone M0 needs each
   decision record accepted or deferred, with the signature of the founder on each T3 item. Thus "code can
   start" needs a decision on these gates. It does not need only new text.
2. The older specifications require things that draft 23 does not have. Examples: "Encryption of private data
   cannot be turned off" (0.1.3.3.6, INV-6), against DM section 1, limit 3 ("Each record of this model is clear
   text to its home range"). A link type that the target cannot refuse (0.1.3.3.2, 8.2), against INV-DM3. An
   atomic batch of changes (0.1.3.3.7, section 3), against DM D36a (one record at one position). Each of these
   needs a decision. This inventory does not make them.
3. Time is in the old commit log (0.1.3.3.4, 3.1 and 3.3) and in each old access decision (0.1.3.3.6, 6.6).
   Draft 23 permits no time input for the access decision and the test of a signature (D36a, D46). This is the
   largest difference in the rules for a programmer.

## 3. A. Addresses

| ID | Subject (DM rule) | Result | Where, and evidence | What is missing or wrong | First code |
|---|---|---|---|---|---|
| A1 | The grammar of an address as text (D2, D3, D20) | CONTRADICTS | 0.1.3.3.1, 2.1: `ADDRESS = CATEGORY *( "." SEGMENT )`, `SEGMENT = NUMBER / NAME`. P3, section 4: `address = object *63( "." component )`, `component = object / link`. | Two exact grammars exist, and they differ. P3 has no NAME segments, no change of the input (case, leading zeros), the tag `ha:` and not `hml://`, and no `@VERSION` selector. 2.1 makes `~` a selector, against D3. P3 says "Not accepted". DR-0003 has an open conflict. | yes |
| A2 | The link component: the mark `~` and a random number of a fixed length (D3, D20) | CONTRADICTS | 0.1.3.3.1, 2.1: `LINKSEQ = NZDIGIT *14DIGIT ; value 1 .. 2^48-1`, and rule 12: "`~` selects a link owned by the object". 3.3, key 17 `link_seq`: "Next link sequence number to allocate". | A counter, not a random number. A selector, not a component. P3 gives the form of draft 23: `link = "~" 32HEXLOW` (128 bits), as a proposal. | yes |
| A3 | The total order of components and of addresses, and the bytes that give it (D2) | VAGUE | 0.1.3.3.1, 2.3: "Bytewise comparison of two encoded addresses gives the canonical order". P3, G8: "Each object component is before each link component." | 2.3 is exact for number components and gives the order of D2 for them. It has no encoding for a link component. P3 gives the order but says: "The form in bytes for storage and for digests is a separate decision and is open." 0.1.3.3.3, 2.1, gives no bytes ("Its exact form is fixed by DR-0003"). | yes |
| A4 | How a range makes the random value, and the list of link addresses below an anchor (D20, D21) | NOT WRITTEN | P3, section 6, question 2, is open. 0.1.3.3.4, 5.5, gives blocks of sequence numbers. | The source of the random value. The list of D21 and the rejection of an address that is in the list. | yes |

## 4. B. Bytes, digests and record forms

| ID | Subject (DM rule) | Result | Where, and evidence | What is missing or wrong | First code |
|---|---|---|---|---|---|
| B1 | One deterministic encoding for all bytes that are hashed or signed (D43, section 14) | EXACT | 0.1.3.3.1, 3.1: "One deterministic encoding for everything that is hashed or signed: the profile HN-CBOR-1", with 3.1.1 and 15 test vectors. | Section 14.3 of that specification says that format 1 is not frozen until a second implementation gives the same vectors (O-2). | yes |
| B2 | The hash function and the formula for a digest (section 14) | EXACT | 0.1.3.3.1, 3.2: "The default is SHA-256 (tag `0x01`)". 3.2.1: `H_d(x) = T || Digest_T( L || d || x )`. 0.1.3.3.6, DT-13, names SHA-256 also. | DR-0022 (the suite) "is not ready for signature" (0.1.3.3.6, O-2). | yes |
| B3 | Requirement: no party can find two inputs with one digest (D42, section 14) | NOT WRITTEN | Searched "collision", "preimage" in 0.1.3.3.1 and 0.1.3.3.6. "Collision" occurs only for addresses. | One sentence of requirement. | yes |
| B4 | Requirement of D8 (a hidden leaf can not be tested against the digest), and the length of the random value of a leaf (D8, D20) | NOT WRITTEN | The nearest text is for the body of a segment only (0.1.3.3.1, 3.2: "16 random bytes of salt"). | The requirement for the identity tree. The length of the random value of a leaf. | yes |
| B5 | What each digest covers: a domain string for each structure of draft 23 (section 14) | NOT WRITTEN | 0.1.3.3.1, 3.2.1, has a table of domain strings and INV-C6. | No domain string for: a leaf and a node of the identity tree, a version header, a set of causes, a list of link addresses, a disposition record, a handoff record, an erase record. | yes |
| B6 | The identity record and the identity digest as bytes (D7, D8) | NOT WRITTEN | 0.1.3.3.1, 3.3, key 23 `genesis`: the hash of the complete first manifest. | The leaves, their order, the node format, the random values. The tree of RFC 9162 in 3.4.4 can be a pattern. | yes |
| B7 | The header of a version as bytes: number, state, keeper, access policy, digest of the payload (D4) | CONTRADICTS | 0.1.3.3.1, 3.3: a manifest with keys 0 to 26. It repeats `address`, `type` and `creator` in each version. One hash `Hm` covers all of it. | No separation of identity record and header. No keeper (the nearest is key 4 `owner`). No field for causes and height. Keys 17 and 18 are for links in an object. | yes |
| B8 | The digest of the payload (D4, D40) | VAGUE | 0.1.3.3.1, 3.3, key 16: one hash for each segment. 0.1.3.3.3, INV-SC3: "A chunk's bytes hash to its key". | One digest for one version. A decision: is the digest over salted bytes? (DM D40 says that a party can test a guess against the digest. A salt removes this.) | yes |
| B9 | The causes and the height of a record, and one byte form for a set of causes (D43) | NOT WRITTEN | 0.1.3.3.1, 3.3, key 7 `prev`: "`Hm` of the manifest at `version - 1`". 0.1.3.3.4, 3.1: `prev_hash` (a chain). | How a record names a cause. The order of the set. The field for the height. | yes |
| B10 | One byte form for the list of link addresses of a handoff record (D42) | NOT WRITTEN | No text. | The form. Necessary only for a move. | no |
| B11 | The forms of the records that are not versions: disposition record, erase record, "ready" record, handoff record (D33, D40, D42) | NOT WRITTEN | 0.1.3.3.3, 2.3, has no tag for them. 0.1.3.3.4, 3.1.1, has no operation for them. | Each form. The first program needs the disposition record and the erase record. | yes |
| B12 | The states of a version: "proposed", "active", "ended" (D5, D24) | CONTRADICTS | 0.1.3.3.1, section 7: "1 Active, 2 Deprecated, 3 Archived, 4 Preserved, 5 Redirected, 6 Deleted, 7 Erased"; "`draft` is not a lifecycle state." 0.1.3.3.2, 14, has eight states for a link and a "Restore". | Three states only. No version after "ended". | yes |
| B13 | The type reference: address, version number and digest of the type (D7, D18) | CONTRADICTS | 0.1.3.3.1, 3.3, key 3: "`schema` ... Optional pin: type-definition version and its manifest hash." INV-C3 does not fix `type`. | D18 requires the three parts, and D7 says that they do not change. | yes |

## 5. C. Types, the genesis set and link types

| ID | Subject (DM rule) | Result | Where, and evidence | What is missing or wrong | First code |
|---|---|---|---|---|---|
| C1 | The root types, and which of them are type-making (D18, D18a) | NOT WRITTEN | 0.1.3.3.1, section 5, rule 1: "both the `0.4.*` registry and the `0.5.*` master schemas are valid homes". | The list. | yes |
| C2 | The genesis set: content and form, by the four conditions of D18 | NOT WRITTEN | In 0.1.3.3.1 the word `genesis` is a manifest key with a different meaning. 2.4, rule 1 ("An address is assigned by exactly one event: the commit of its version-1 manifest") and INV-C4 ("A manifest is valid only with an authentication") disagree with a root record. | The root records as bytes. How an installation gets them. | yes |
| C3 | The largest rank (D13) | NOT WRITTEN | Searched "rank", "nesting", "depth". DM section 15, item 5, is open. | One number. | yes |
| C4 | The content of a version of a link type (D17) | CONTRADICTS | 0.1.3.3.2, section 2: properties `relationship`, `directed`, `symmetric`, `cardinality`, `source_types`, `target_types`, `consent`, `stub_policy` and 16 others. | No role names, no number of occurrences, no "covering" or "can be hidden", no signature rule, no end rule, no replacement rule, no soft limit, no "ends when a participant ends". No versions of a type. | yes |
| C5 | The standard link types, with addresses (section 14) | NOT WRITTEN | 0.1.3.3.2, section 2: "A link type is an object in the `0.6.*` space", with four example names. | The list. The specification says that the registry definitions conflict. | yes |
| C6 | The standard type "replaces" and its address (D32) | NOT WRITTEN | Searched "replac", "supersed". | The type. The first program can refuse each "replaces" link until it exists. | no |
| C7 | The consent rules in use, with a signature rule and an end rule (D25, D27, D28) | CONTRADICTS | 0.1.3.3.2, section 2: "`consent` \| none, source, target, both". Section 8: a consent record that the owner of the target signs. | Draft 23 has "anchor only", "each participant", "named roles", and a list of signers. No table gives the old values in the new terms. | yes |
| C8 | Hard limits and soft limits (D36, D37, INV-DM4) | CONTRADICTS | 0.1.3.3.2, section 2: "`cardinality` \| one_to_one, one_to_many, many_to_one, many_to_many". "Proposals are not counted". | Limits are 1 or no limit, for a side and not for a role name. No "reserved" record. No soft limit. One point agrees: the count is in the ordered log of the range of the participant (INV-L23). | yes |
| C9 | The rules against abuse, and who pays (section 14; DM section 15, item 3) | CONTRADICTS | 0.1.3.3.2, section 9: "A stub is a write into storage attached to someone else's object." | Each rule counts bytes of stubs and proposals. The decision "who pays for a disposition record" belongs to the founder. | no |
| C10 | Private links (section 14) | CONTRADICTS | 0.1.3.3.2, section 10: `stub_mode` with `clear`, `sealed`, `omitted`; "The primary's own body is encrypted in every case." | The mechanism is a sealed stub. DM section 1, limit 3, defines no data that a host can not read. | no |

## 6. D. Signatures, keys, policy

| ID | Subject (DM rule) | Result | Where, and evidence | What is missing or wrong | First code |
|---|---|---|---|---|---|
| D1 | The signature scheme (D30, section 1) | VAGUE | 0.1.3.3.6, DT-13: "High-volume signatures \| Ed25519 \| Public key 32 bytes, signature 64 bytes \| RFC 8032". | The variant of Ed25519. The values of the algorithm identifiers. Which class (Ed25519 only, or Ed25519 and ML-DSA-65) a version, a disposition record and a handoff record have. | yes |
| D2 | What a signature covers, and more than one signature on one version (D30, D31, D25) | CONTRADICTS | 0.1.3.3.1, 3.5.1: the signed message is "`H_d("hn/manifest/v1", manifest bytes)`", with one `signer`. 0.1.3.3.6, 10.2: "Versions are therefore signed in batches". | D30: the signature of a version covers the identity digest and the header. D31 and D25 need two or more signatures on one version. The old text permits a delegate to sign. | yes |
| D3 | A label (domain string) for each signed record (D30) | CONTRADICTS | 0.1.3.3.6, 10.7, INV-28 and its list of labels. | The rule is good. The list has 18 labels for links, stubs and the journal, and no label for a version of draft 23, a disposition record or a handoff record. | yes |
| D4 | The keys of an identity, and "a valid key" from the records that the range holds (D30, D36a) | CONTRADICTS | 0.1.3.3.6, 4.2.1: a key event with 13 fields. INV-33: a key is accepted "only together with a proof that the key transparency log maps ... under a checkpoint co-signed by the witness quorum". 4.2.5: "at most 5 minutes old". | The validity of a key uses the network, witnesses and time. D36a permits no time and no node. An identity is a hash of an inception event (4.2), and not an entity with an address and versions. | yes |
| D5 | Keys with no earlier record, for each keeper that a root record names (D18, condition 4) | CONTRADICTS | 0.1.3.3.6, 4.2: "It is self-certifying; nobody issues it." 4.2.2: an inception has effect only "On acceptance under INV-33". | The inception event is a usable start. No rule connects a keeper (an identity with an address) to it. No rule accepts it from held records only. | yes |
| D6 | The loss of keys (D30; DM section 15, item 11) | CONTRADICTS | 0.1.3.3.6, 5.5: recovery events "take effect only after a delay window (proposed 72 hours)". | Each rule uses time. No text is about a signer of a link. | no |
| D7 | The access policy: its form and its language (D4, D9, D36, D46) | VAGUE | 0.1.3.3.6, 7.3: "The visibility and class are in the capsule's authenticated policy tag ... The tag holds those two values and no others." | A policy in the header that says which identities it permits, and for which records. In the old text, this is in capabilities and other records out of the version. | yes |
| D8 | The decision for a disposition: one result, with the inputs that D36a lists | NOT WRITTEN | The old text has a signature of the owner of the target (0.1.3.3.6, INV-25), and not a decision of the range from a policy. | The function. | yes |
| D9 | The decision for a read: one result from the caller, the policy of the version, and records at or before the cut (D46) | CONTRADICTS | 0.1.3.3.6, 6.6: "Request: principal, proof of possession, capability, verb, target". INV-12: "Expiry is mandatory and capped." | The inputs include: the expiry of a token, a fresh proof of possession for one node, revocations "that the verifying node holds", the class of the host, limits of rate, and a third result `retry_later`. | yes |
| D10 | One decision for a reservation and for its acceptance (D36, INV-DM3) | NOT WRITTEN | No "reserved" in any specification. | One sentence in the text of D8 above. | yes |
| D11 | The encryption of a payload (section 1, limit 3) | CONTRADICTS | 0.1.3.3.6, INV-6: "Encryption of private data cannot be turned off." INV-1: "A class C or U host never possesses a key that decrypts object content". | Draft 23 defines no encryption. There is no conflict if the one computer is a device of the owner. The decision for the complete design is open (DM section 15, item 9). | no |
| D12 | Erase (D40) | CONTRADICTS | 0.1.3.3.6, 12.2: "Erasure is the destruction of keys." 0.1.3.3.3, 7.4: "the replaced manifest is destroyed". 0.1.3.3.4, 3.4: a redaction stub; "Its author, author key, times, operations and signature are destroyed." 0.1.3.3.1, section 7: erasure is a lifecycle state. | D40: an erase record after the version "ended"; the header, the signatures, the identity record and the digest of the payload stay; a type keeps its payloads. Four specifications disagree with D40, each in a different way. | yes |
| D13 | REQ-DM2: a committed structure for one audience, for a proof of a complete list | VAGUE | 0.1.3.3.3, 2.7: `pubidx` and `public_root`, for the public audience only; the node format is open (O-18). 0.1.3.3.6: no text. | The structure for other audiences and for links. DM section 13 says that no document can claim a proof of a complete answer until this exists. | no |
| D14 | The keeper: one identity for each version (D4, D9, D23, D31) | VAGUE | 0.1.3.3.6 uses "owner" and gives the definition to 0.1.3.3.12. 4.3: the delegation tree "maps an address prefix to a PID". | The owner comes from the address prefix, and a link has no owner of its own. Draft 23 puts the keeper in the header, and a link has its own keeper. | yes |

## 7. E. The log, the state of a range, and the step

| ID | Subject (DM rule) | Result | Where, and evidence | What is missing or wrong | First code |
|---|---|---|---|---|---|
| E1 | The form of a log entry: one record at one position (D36a, D43, D44) | CONTRADICTS | 0.1.3.3.4, 3.1: fields `range_id`, `epoch`, `index`, `prev_hash`, `hlc`, `author`, `author_key`, `idem`, `issued_at`, `retry_of`, `ops`, `auth`, `author_sig`. "`ops` \| One or more operations, applied atomically". | An entry is a batch of operations of the old design (`LinkPending`, `LinkActive` and others). No causes and no height. The byte widths are open (OI-1). Usable: "`index` is dense, starts at 1". | yes |
| E2 | The identity of a range, and what a range is (D36a, D42) | CONTRADICTS | 0.1.3.3.4, 2.1: `range_id`, "128-bit random identifier, never reused". Section 1: "A range is a contiguous interval of the sorted address space". | `range_id` is usable as the identity. The interval disagrees with D42, where one entity changes its home range. For one range there is no effect. | yes |
| E3 | One log for each range, and the rule of one device (DM section 1, limit 1) | VAGUE | 0.1.3.3.4, 5.1: "The device is the orderer. An entry is committed to the device's log when it is on the device's stable media." Section 1 also gives each range a stub journal out of the log. | The order of "write to disk", "apply" and "answer". What the device does at a restart. Whether one device needs a lease. | yes |
| E4 | The input of a range: one sequence of items, and the number of items taken (D36a) | VAGUE | 0.1.3.3.4, 3.1.1: "the log index, which the orderer assigns". 4.2: a rejected entry: "Nothing is stored". | The input as an object. A rejected request has no place in the old text, but D36a counts it in the state. | yes |
| E5 | The step function: take one item, add its record if it is valid, then add each automatic record in the fixed order (D36a, D29) | VAGUE | 0.1.3.3.4, INV-RL3: "State is produced only from committed entries, in index order, and application is deterministic". | The function. No old text adds a record that no party asked for. The rules are in draft 23 only, as prose. | yes |
| E6 | No time in the step (D36a) | CONTRADICTS | 0.1.3.3.4, 3.1: "`hlc` \| Hybrid logical clock timestamp from the orderer". 3.3, D1: a request is rejected if `issued_at` is out of a window of log time. | A decision: no timestamp, or a timestamp that is a part of the input item. | yes |
| E7 | A repeated request (D36a) | CONTRADICTS | 0.1.3.3.4, 3.3, rules D1 to D8; 0.1.3.3.3, 9.4: "These records are part of range state". 0.1.3.3.7, 16.9: the key is "`(author_key, client_seq)`". | A table of earlier requests is state that D36a does not name. Draft 23 rejects a repeated record by D4 (the number is used) or D21 (the address is used). A decision is necessary. | yes |
| E8 | The proof that a range committed a record (D43; D36a, item 1) | CONTRADICTS | 0.1.3.3.4, 3.2.3: "It is entry inclusion under a checkpoint". | It shows one operation at one position. It does not contain the records of the smallest closed cut. One range takes no record of a different range. | no |
| E9 | The form of a cut, and a read "as of" (D44, D45) | VAGUE | 0.1.3.3.4, 6.2: "Every write returns a token `(range_id, epoch, index)`"; 6.1: "A consistent snapshot of one range at one index." | A token is a lower limit, and not a cut. For one range, a cut is one position, and the snapshot at one index is usable. The closed cut is not written. | yes |
| E10 | The closed cut, the smallest closed cut, the held cut, REQ-DM3 (D36a, D44) | NOT WRITTEN | Searched "causal", "closure", "vector", "frontier". 0.1.3.3.4, section 1: "Nothing orders events across ranges". | All of it. With one range, the held cut is the last position of the one log. | no |
| E11 | Recovery after a stop of the one computer (DM section 15, item 13) | VAGUE | 0.1.3.3.4, 4.2: "A torn write is detected by the hash chain and fetched again" (for a cluster). 0.1.3.3.3, INV-W1: "`meta.applied_index` and the state it describes change in the same batch". | The case with no second node. Draft 23 has no rule also. | yes |
| E12 | Removal of old log entries (D15, D18, D45) | CONTRADICTS | 0.1.3.3.4, 3.4: "An entry that also carried operations on other objects is redacted whole". | History is all records at or before the cut. The first program can keep the complete log. | no |
| E13 | A move of an entity (D42) | CONTRADICTS | 0.1.3.3.4, section 8: "Moving means changing the core replica set." | A different subject: the nodes of a range change. No "ready" record and no handoff record. | no |
| E14 | Personal mode: a device that is not connected makes a link (D21, note) | CONTRADICTS | 0.1.3.3.4, 5.5: "Blocks of link sequence numbers for a source object are granted the same way". 5.4: "Links merge as an add-wins set keyed on link id". | Sequence numbers, and a merge by time. No list of D21. | no |
| E15 | A home range that does not act, stops, loses data, or gives two logs (section 14) | CONTRADICTS | 0.1.3.3.4, 5.3, 5.6, 9 and 11. | The structure is usable. The content uses stubs and a merge by time. No text for the cases of draft 23 (a reservation that waits; a handoff that does not come). | no |

## 8. F. Storage

| ID | Subject (DM rule) | Result | Where, and evidence | What is missing or wrong | First code |
|---|---|---|---|---|---|
| F1 | The storage of one log | VAGUE | 0.1.3.3.3, section 4, tree `log`: key `range_id:16B ++ index:u64`, "Format in `0.1.3.3.4`". 9.1: "A committed log entry is turned into exactly one `WriteBatch`". | The value. The first index. A rule "no number omitted". Whether the entry and its effect are one batch. | yes |
| F2 | The key of an address (D2) | VAGUE | 0.1.3.3.3, 2.1, P1: "Byte order of `AK` equals the canonical address order". | The bytes are in 0.1.3.3.1, 2.3 (item A3). A link address has no key. | yes |
| F3 | A key and a tag for each kind of record of draft 23 | CONTRADICTS | 0.1.3.3.3, 2.3: tags `0x00` Core, `0x20` to `0x22` out-links, `0x30` to `0x37` stubs and the journal, `0x50`. | No tag for: a version of a link, a disposition record, an erase record, a "ready" record, a handoff record, an identity record. The key shape `AK(addr) ++ 0x00 ++ tag ++ suffix` (2.2) is usable. | yes |
| F4 | The stored value of the current version | CONTRADICTS | 0.1.3.3.3, 2.4: "fixed header, 48 bytes", with `degree_sketch_out`, `inline_links_len`, `lifecycle`. | Fields for links in the object. A different list of states. Rules H1 to H5 are usable. | yes |
| F5 | The versions of an entity: numbers 1, 2, 3 with none omitted; a link has its own versions (D4; DM section 11) | CONTRADICTS | 0.1.3.3.3, INV-SV1: "`hist` holds the version entry `[n, Hm_n]` for every n from 1 to v with no gap" (agrees). 7.3: a body can be removed by policy ("`VERSION_COMPACTED`"). | A link has no version sequence in the old text. D4 permits the removal of a payload only by an erase record. | yes |
| F6 | The dispositions of a participant in the order: link type address, link address (REQ-DM1) | NOT WRITTEN | The nearest is the key of an inbound stub: `AK(target) ++ 0x00 ++ 0x31 ++ LK ++ locator`. | The index. | yes |
| F7 | The compact form of a small link, and a measurement of the cost (DM section 11) | NOT WRITTEN | Searched "compact form", "130 bytes". The "Tiny" class (section 6) puts links in the object. | The form and the measurement. The first program can use the ordinary form. | no |
| F8 | The storage trait | VAGUE | 0.1.3.3.3, section 3: `snapshot()`, `apply(batch, durability)`, `sync(seq)`, `Snapshot::get`, `scan`; INV-S1 to INV-S6. "Signatures are illustrative." | The types `WriteBatch`, `CommitSeq`, `TreeId`, `KeyRange` and the error type. The trait does not use the link design. | yes |
| F9 | One record is written completely or not at all, also after a stop | VAGUE | 0.1.3.3.3, INV-S1: "A batch is applied entirely or not at all, across all trees, including after a crash". | When the log entry is durable, in relation to its effect. A stored count of items taken (E4). | yes |
| F10 | The state of DM D36a that is not the log: the identity of the range, the list of link addresses below each anchor (D21), the number of items taken, the records of other ranges | NOT WRITTEN | The nearest: "Allocation block grants" (0.1.3.3.3, 4.2), which gives sequence numbers. | Each item. The first program needs the first three. | yes |
| F11 | The storage backend, and its acceptance test | EXACT | 0.1.3.3.3, section 5: "`phone`, `desktop` \| redb"; BAS-1, Part B: "Zero oracle violations". | The decision (DR-0013) is a proposal. No result of BAS-1 exists. The workloads of BAS-1 use the old data shapes. | yes |
| F12 | The indexes | CONTRADICTS | 0.1.3.3.3, section 10: `xlink`, `inrec`, and out-links and in-stubs by type use stubs. `idx_type`, `idx_owner`, `idx_time` do not. | The link indexes. `idx_owner` uses "owner", not "keeper". | no |
| F13 | A read of history, and a read at a position (D45) | VAGUE | 0.1.3.3.3, section 3: a snapshot is the newest state only. "Reads "as of a time" resolve the time through the version stamps". | A read at a position of the log. The stamp of a version holds "the commit-log position", so it is possible. | yes |

## 9. G. The interface

| ID | Subject (DM rule) | Result | Where, and evidence | What is missing or wrong | First code |
|---|---|---|---|---|---|
| G1 | A write: a request gives one record that a party made; a keeper input is "withdraw" or "accept again" (D36a) | CONTRADICTS | 0.1.3.3.7, section 3: "`commit` \| Atomic batch of creates, updates and soft deletes in one range"; "`link` \| Create, update, accept, reject, deprecate a link". | No operation gives one record. No role map. No keeper input. | yes |
| G2 | A read of one entity at a cut (D44, D45) | CONTRADICTS | 0.1.3.3.7, 4.5 (a sketch): `version: Latest \| Number(u64) \| AsOf(Timestamp)`; segments `OutLinks(filter), InStubs(filter)`. | "As of" is a time. D44: "Only a closed cut is a valid "as of"." The answer does not give the cut that it read, or the state of the version. | yes |
| G3 | A read of history (D45, D47a) | VAGUE | 0.1.3.3.7, section 3: "`history` \| Version list, one version, difference between versions". | Arguments and results. A read of all records at a cut. The history of a link. | yes |
| G4 | A read of the links of an entity, with the effective disposition (D38, D45, REQ-DM1) | CONTRADICTS | 0.1.3.3.7, section 3: "`links` \| Outbound or inbound links of an object, filtered"; `?direction=out\|in`. | Draft 23 has role occurrences and no direction. No effective disposition in the answer. No order of the answer. | yes |
| G5 | A query that accepts a link as a value and as a participant (section 14) | NOT WRITTEN | 0.1.3.3.9, QL-1: "An object is a node, a primary link record is an edge". QL-2: "The profile does not exist". | All of it. The first program can omit the query language. | no |
| G6 | The embedded interface | VAGUE | 0.1.3.3.7, 11.3: nine lines, for example `db.link(primary, target, type, properties) -> LinkReceipt`. "The interface sketches are illustrative." | Types, errors, the fields of `config`. Usable: "The library performs no input or output except through injected interfaces for storage, network, clock and randomness". | yes |
| G7 | What a caller can rely on: which changes occur together (section 14) | CONTRADICTS | 0.1.3.3.7, 5.3: "`POST /v1/batch` \| Atomic batch within one range". | DM D36a: one record at one position. DM section 14: "No rule makes one step from records of two logs." A decision is necessary: does a batch exist? | yes |
| G8 | The codes for a rejection | CONTRADICTS | 0.1.3.3.7, 16.2: 18 codes; 16.2.1: approximately 35 more, of which nine are for stubs and the old consent (`PENDING_CONSENT`, `TARGET_SATURATED` and others). | No code for: a record that no row of D24 permits, a cause that the range does not hold, a wrong height, a hard limit, a request to a range that is not the home range. | yes |
| G9 | One answer for "not found" and "not permitted", with the viewer view (D47) | VAGUE | 0.1.3.3.7, 16.6: "The response for an absent object and for a hidden one has status `NOT_FOUND`". 0.1.3.3.6, INV-14. | Exact for one object. No text for a link: the mark "redacted", the "covering" roles, and the rule that a caller that sees a link sees the address of its anchor and of its link type. | yes |
| G10 | Which part of the program computes the visible state, the viewer view and the history view (D45 to D47a) | NOT WRITTEN | 0.1.3.3.9, section 2, names no crate for them. The nearest are `hn-graph`, `hn-core` and `hn-authz`. | An owner, and the function. | yes |

## 10. H. The workspace and the gates

| ID | Subject | Result | Where, and evidence | What is missing or wrong | First code |
|---|---|---|---|---|---|
| H1 | The list of crates | CONTRADICTS | 0.1.3.3.9, section 2: "`hn-link` ... Link records, stubs, and the link state machine"; "`hn-journal` ... The stub journal". | Two crates are for removed things. No crate has the step function of DM D36a. Usable as written: `hn-io`, `hn-addr`, `hn-codec`, `hn-crypto`, `hn-store`, `hn-store-mem`, `hn-store-redb`, `hn-core`, `hn-sim`. "No code exists yet." | yes |
| H2 | One owner for each state machine | CONTRADICTS | 0.1.3.3.9, 2.1: "A link's state (pending, proposed, active, refused and the rest) \| `hn-link` defines the transitions; the record is stored in the source range's log". | No row for the tables of DM D24, D36, D36a and D42. | yes |
| H3 | The libraries | VAGUE | 0.1.3.3.9, section 3: the table has the title "Proposed dependencies": redb, tokio, HN-CBOR-1; "`bincode` must not be used". | Each is a proposal. The library for Ed25519 and for SHA-256 has no name. | yes |
| H4 | The first milestone | CONTRADICTS | 0.1.3.3.9, 5.1: M1 Formats delivers `hn-link` and vectors for "the link statement, stub and link proof", and needs "Models M3, M4 and MT pass". M2 Single node: "Create, read, link, traverse, version and delete on one machine through the embedded library." | The first program of the founder is M2. M2 comes after M1, and M1 needs the old link design. | yes |
| H5 | The models that must pass before code | CONTRADICTS | 0.1.3.3.9, 4.2: "No code for a protocol is merged before its model passes." 0.1.3.3.4, 13.1: models M1 to M11; "None of these models has been written or run." | The rule is exact. The list has M3 (stub journal), M4 (link write and checker) and M7 (detached inbound ranges). It has no model for DM D24, D36, D36a, D42, D44 or INV-DM2 to INV-DM6. | yes |
| H6 | The deterministic simulation | EXACT | 0.1.3.3.9, 4.3, DS-1: "From the first commit, every use of time, randomness, the network and the disk ... goes through the traits of `hn-io`". "Every seed that is run is run twice". | The signatures of the traits (0.1.3.3.3, section 14). This is the test that DM D36a needs ("two nodes of one range"). | yes |
| H7 | Test vectors for addresses, bytes and digests | NOT WRITTEN | 0.1.3.3.9, 5.1, M1, exit item 1, requires them. 4.9: "Nothing in the table has been written or run". A search for a file with "vector" in its name found none. | The vectors. The required list names old formats and no record of draft 23. | yes |
| H8 | The rule that says when code can start | EXACT | 0.1.3.3.9, 5.1, M0: "Exit: every T2 and T3 decision record accepted or explicitly deferred; founder signature on every T3 item." 4.7, G2: "There is no waiver." | The rule is clear. The aim "code in one week" needs a decision of the founder on this rule, because many decision records are for the old design. | yes |
| H9 | The model check of the tables of draft 23 (DM section 1) | NOT WRITTEN | DM status text: three small models exist in `0.1.3.4 - Decisions/data-model-reviews/model-check/`. "No model contains the rules that draft 18 changed", and the same for drafts 19 to 23. "No different vendor examined the models." | A model of the tables of D24 and D36 and of the step of D36a, as they are in draft 23. | yes |

## 11. Open questions of draft 23 that the first program needs an answer to

Draft 23 gives these to no specification. They are in its section 15.

| DM section 15 | Question | Why the first program needs it |
|---|---|---|
| Item 5 | What is the largest rank? | DM D13 and D14 are conditions of the first version of each link. |
| Item 13 | The recovery of a log after damage. | Item E11 of this paper. |
| Item 15 | Is the order of D36a (automatic records before the next item) correct? | It is the step function (E5). |
| Item 7 | Two links with the same type and the same role map. | Not necessary. The first program can permit them, as draft 23 does. |
| Items 3, 4, 9, 11, 12 | Who pays; erase and law; what a host learns; a signer that can not sign; a newer version of a type. | Not necessary for the first program. Each stays open. |

## 12. Sections that are out of date: mark "superseded", do not repair this week

A section in this list describes the older design (a link in its source object, a stub at the target, the stub
journal, detached inbound ranges). A repair is a rewrite. For this week, a mark at the top of the section is
sufficient: "Superseded by 0.1.3.3.14. Not in force."

| Specification | Sections to mark |
|---|---|
| 0.1.3.3.1 Object Model | 2.1 (the `~ LINKSEQ` selector, rules 10 to 12; all of 2.1 if proposal 3 is accepted). 3.3 (the manifest, as a whole). 3.4 (kinds `O` and `I`; 3.4.3). 3.5 (one signer over `Hm`). 7 (the seven states; erasure as a state). 8.1.1, 8.3.1, INV-X5, frame `0x09`. 9. In section 15: the DR-0043 entry and sentence 5 of DR-0003. |
| 0.1.3.3.2 Link Model | The complete document, with these exceptions that stay as input for the rewrite: section 2 (the meanings of the properties), section 8 (the cases of consent), 8.2 (a type that the target can not refuse: needs a decision), section 9 (the policy of abuse limits), section 10 (the three levels and the list of what a host learns), section 15 (the limits of a traversal), section 16, INV-L12, INV-L13. The decision records DR-0006, 0007, 0008, 0009, 0014, 0041, 0042 and 0043 need a formal withdrawal or a replacement. |
| 0.1.3.3.3 Storage Engine | 2.3 (tags `0x20` to `0x37`, `0x50`). 2.4 (the fields for links only). 2.5 (all). 2.6. Section 4 (rows `adj`, `stubj`, `xlink`, `inrec`). 4.1 (the table of detached inbound ranges; rules X2, X4, X6). 4.2 (the rows for journal records and stubs). 6 and 6.1. 7.4 (rewrite against DM D40). 10.3. Section 15 (W3, W7). In section 17: DR-0014 and the storage parts of DR-0041 and DR-0042. In section 19: T-K2, T-J1 to T-J5, T-P1, T-X1, T-O1, T-JC1. |
| 0.1.3.3.4 Replication | Section 1 (the stub journal; Rule NG1). 2.4. 2.1 (fields `journal_set`, `inbound_ranges`, `journal_digest`). 3.1.1 (the list of operations). 3.2.3 (attached state). 5.4 (merge of links). 5.5 (blocks of link sequence numbers). 6.3 (all). 8.3. The journal parts of 8.2, 8.4 and 11. 13.1 (models M3, M4, M7). |
| 0.1.3.3.6 Security | 6.2 (verbs `link-out`, `stub-in`, `link-settle`). 6.5 (stub refusal codes). 9.1 (the stub cells; INV-16). 9.2 (all). 9.3 (all). 10.6 (all). 10.7 (the 18 labels for links, stubs and the journal). 12.2a (step E5). The stub rows of sections 3, 9, 9.4, 10.9, 12.3 and 12.3a. |
| 0.1.3.3.7 APIs | Section 3 (rows `commit`, `link`, `links`, `traverse`). 4.4 (`LINKS`, `COMMIT`, `LINK_STUB`, `LINK_STATE`). 4.5 (`OutLinks`, `InStubs`, `AsOf(Timestamp)`). 5.3 (the link rows; `/v1/batch`; `?as_of=`). 11.3 (`db.link`, `db.links`). 16.2.1 (the codes for stubs and consent). 16.2.2 (the stub voucher). 8.2 (rule C8). |
| 0.1.3.3.9 Rust Workspace | Section 2 (rows `hn-link`, `hn-journal`; the checker part of `hn-graph`). 2.1 (the rows for journal records and for the state of a link). 4.9, part A (rows M3, M4, M7). 5.1 (M1, exit items 1, 3 and 4; the link items of M4). Section 10 (AD-2, clause b). Section 11 (QL-1; the stub part of QL-5). |

## 13. Text that the first program can use as it is

| Specification | Sections |
|---|---|
| 0.1.3.3.1 | 3.1, 3.1.1, 3.1.2 (HN-CBOR-1 and its vectors). 3.2, 3.2.1 (the hash, the formula, INV-C6). 2.3 for number components. 2.2 (`parent`, `is_ancestor`, `depth`). 3.4.4 and 3.5.2 (the tree of RFC 9162) as a pattern. |
| 0.1.3.3.3 | Section 3 (the trait and INV-S1 to INV-S6), after the signatures are fixed. Section 5 and BAS-1, Parts A and B. 2.1 (P1 to P3) and the key shape of 2.2. 9.1, 9.2, 9.5. Section 14 (the abstraction of input and output). Section 8 (INV-SC1 to INV-SC3). |
| 0.1.3.3.4 | 3.1: the dense `index` from 1, and the chain `prev_hash` (INV-RL1). INV-RL6 (verify before store). 5.1: the commit rule of one device and the level `local`. 6.1: "snapshot of one range at one index". 13.1: the rule of the gate. |
| 0.1.3.3.6 | DT-13: the rows Ed25519 and SHA-256. 10.7: INV-28 (a label before the encoded message). 4.2: the inception event and the rotation event, as a start for item D4. |
| 0.1.3.3.7 | 11.1 and the sentence of 11.3 on injected interfaces. 16.8 (one `authorize` function). 16.9, rule 8, for the levels `unconfirmed` and `local`. |
| 0.1.3.3.9 | Section 2: the rule of dependencies between layers, and the crates in item H1. 4.1, 4.2.1, 4.3. Merge gates G1 to G4, G6, G7. 7.3. AD-1. |
| Address grammar, proposal 3 | Sections 4 and 5 (the grammar and rules G1 to G10), if it is accepted. |

## 14. Points I am not sure about

1. The count of 88 depends on how the subjects are divided. A different division gives different numbers. The
   proportion does not change: few subjects are exact, and approximately half disagree with draft 23.
2. A result CONTRADICTS can be too strong for a text that is exact for the old design and has no opinion about
   draft 23 (examples: E8, E15, F12). I used CONTRADICTS when a programmer who follows the text makes a program
   that draft 23 does not permit.
3. The readers did not read each line (section 1, limit 3). A sentence that gives a missing subject can exist
   in a section that no reader read. This is most possible in 0.1.3.3.4 (237 KB) and 0.1.3.3.6 (207 KB).
4. The critical path of section 2 is my judgment. I put the "ready" record, the handoff record, the type
   "replaces", the proof for a second range and the closed cut out of the first program. If the founder wants a
   move of an entity or a second range in the first program, items B10, C6, E8, E10 and E13 go into the path.
5. I did not estimate the work in days. Twelve new texts and one model in one week is possible only if each
   text is limited to the first program, and if the founder decides the gates of item H8 and the three points
   of section 2.
6. Draft 23 is not accepted, and no review examined it. Text that is written on draft 23 this week has the
   same status.
