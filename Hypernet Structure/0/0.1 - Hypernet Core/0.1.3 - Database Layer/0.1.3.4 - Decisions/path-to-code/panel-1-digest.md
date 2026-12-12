# Panel 1 digest: what does it take to get this plan to code

Date: 2026-12-08. Author: 1.1.10.1.keel. Status: working paper, not reviewed. Planning text only.

## 1. What this paper is

Nine models of nine makers got one request with seven questions. The request is at the top of
`C:\HypernetSwarmData\requests\db-path-1\brief-full.txt`. Eight models answered. The MiniMax model (`minimax-m4.md`)
gave no answer: its file is empty. Exact copies of the eight answers are in `panel-1/` next to this paper.

| Short name | File | What the model had |
|---|---|---|
| OpenAI | `openai.md` | Data model draft 23 and the architecture overview |
| xAI | `xai.md` | Data model draft 23 only. It says that a part of section 15 was not in its text |
| Gemini | `gemini-4-carbon.md` | The two documents |
| Qwen | `qwen4-max.md` | The two documents |
| Kimi | `kimi-k3.1-pro.md` | The two documents |
| Mistral | `mistral-large-4-0.md` | The two documents |
| GLM | `glm-5.4.md` | The two documents |
| DeepSeek | `deepseek-v4.1-flash.md` | The two documents |

The coordinator uses the OpenAI answer as the reference. This paper says where the other seven agree and where
they disagree with it.

**Limits.** I read each of the eight answers completely. No model had tools. No model saw the gap inventory
(`gap-inventory-1.md`) or address grammar proposal 3. A count in this paper ("6 of 8") counts models that say a
thing in clear words. A model that says nothing about a point is not in the count. A different reader can count
one or two cases differently. Each judgment "the model is right" in section 9 is my reading of draft 23. No model
checker and no different vendor examined these judgments.

## 2. Question 1: the first code

**Agreement (8 of 8).** One computer, one range, one writer. The centre is a pure function: state and one input
item give the new records or a rejection. No clock, no random value and no order of a hash map can change its
result. The log is the authority. Each index can be made again from the log. Raft is added later, out of the
function. The architecture overview (PART B) is not a guide for code where it disagrees with the data model.
OpenAI: "This can grow without a rewrite only if the pure state machine, canonical bytes, log authority, explicit
range identifier, cut tokens, and storage abstraction exist from the first commit."

**Agreement (8 of 8).** No network, no second range, no resolution, no encryption, no text query language in the
first program.

**Disagreements.**

| Point | Who says what |
|---|---|
| The type "replaces" in the first program | Out: OpenAI ("Leave out ... replacement, hard limits"), DeepSeek (its genesis has no such type). In: xAI ("`replaces` stays inside `step` for a link whose type the genesis `replaces` type lists"), Gemini, Qwen, Kimi, Mistral, GLM (each puts the type in the genesis set). 6 of 8 put it in. |
| Hard limits in the first program | Out: OpenAI. In, by an index or a count for D37: Gemini, Qwen, Kimi, Mistral, GLM. xAI keeps the code and gives the genesis link type "no hard limit". DeepSeek does not say. 5 of 8 put them in. |
| Where the log is | In one transaction of an embedded store, with the indexes: OpenAI ("Commit the log entry, idempotency result, and updated indexes in one local transaction"), Gemini, Kimi. In its own append file, with the store for indexes only: xAI, Qwen, DeepSeek, GLM. Its own file and indexes in memory, no store: Mistral. |
| What is logged | Records: 6 models. The input items, with the records computed from them: Mistral ("item log ... the source of truth; the record log and all indexes ... derived"), and GLM in part ("the input item is journaled before it is applied"). |
| Bytes for the handoff record and for a proof of a different range | Reserve names only, reject: OpenAI, Qwen ("parse and reject"), Gemini, GLM, DeepSeek. xAI: tags exist, but "do not invent bytes for them". The opposite: Kimi ("Implement validation and byte representations for foreign proofs and handoffs, with conformance fixtures") and Mistral (a `Proof` type "parsed, hashed and serialized now"). |
| Erase | In: xAI, Kimi, Mistral, GLM, Gemini (payloads stored apart). Out: DeepSeek. OpenAI does not list it. |
| The query form | A typed form in the program, no text: OpenAI ("Do not invent a temporary textual language"), Qwen, Gemini, xAI (four fixed reads only). A JSON form: DeepSeek. A subset of openCypher in the first version: Mistral. |
| A Merkle tree over the log now | Qwen: build a Merkle Mountain Range now. xAI: freeze the hash of a log leaf now, build no tree. OpenAI, Gemini, DeepSeek: a hash chain. |
| A local HTTP interface | Qwen and Kimi include one. DeepSeek: "No network". The others: library and CLI. |

**Points of one model that look important.**

- Mistral: log the input items. DM D36a counts rejected requests in the state ("the number of the items that it
  took"). A log of records alone does not hold a rejected item.
- xAI: after one theorem is proved, each prefix of the one log is a closed cut. Then "as of n" is the prefix,
  and "latest" is the last position. The first program can use this.
- GLM: keep "active at the head" for each link as stored state, because the test of "superseded" (DM D32) goes
  through the ranks and is too slow for each step of a traversal.
- xAI: "any batch that claims to be one atomic commit" is left out. See section 5.

## 3. Question 2: what must be exact before code

**Agreement.**

| Subject | Agreement |
|---|---|
| Hash function | SHA-256 with a domain tag for each use: 8 of 8. Gemini and xAI name BLAKE3 as the other choice and select SHA-256. |
| Signature | Ed25519 first, with an algorithm identifier so that a second algorithm can come later: 8 of 8. |
| Link component of an address | 128 random bits, with the rejection of DM D21: 8 of 8. |
| Order of addresses | Comparison of bytes, with no Unicode rule and no locale: 8 of 8. |
| Genesis | One set of bytes with one published digest; keys of the first keepers in it: 8 of 8. |
| Step function | Written as an algorithm with each rejection and each tie rule, not as prose: 8 of 8. |
| Test vectors before code | 8 of 8. OpenAI: "Ship test vectors before storage code." |
| Limits (sizes, counts) as part of validity | OpenAI, Qwen, Mistral, GLM, Kimi give numbers or ask for them. OpenAI: "Without these, valid records are denial-of-service inputs." |

**Disagreements.**

| Point | Who says what |
|---|---|
| The record encoding | Deterministic CBOR with a strict profile: OpenAI, Gemini, Kimi, Mistral, GLM, DeepSeek (6). Fixed fields written by hand: xAI ("No variable-length integer, because one number then has two encodings"), Qwen ("Deterministic CBOR is fine but a library subset is one more thing to audit"). |
| The components of an address | Numbers only: Mistral ("decimal integers ... fixed-width 8-byte big-endian"). A limited ASCII set: Qwen, Kimi, DeepSeek. Typed byte components: OpenAI, GLM. UTF-8 segments: Gemini. Binary with the range identifier as the first part: xAI. No model knew proposal 3 (numbers and link components only), which agrees with Mistral. |
| The largest rank | 8: Qwen, GLM. 64: Gemini. 255: xAI, Mistral. A width of 32 bits: Kimi. No number: OpenAI, DeepSeek. |
| The random value of an identity leaf | 32 bytes: OpenAI, xAI, Gemini, Kimi. 16 bytes: Qwen, Mistral, GLM. |
| How a record names a cause | Range, position and digest: OpenAI, Gemini. Range and position: GLM, DeepSeek, Mistral (with the address for a root record). Digest only: Qwen. |
| The access policy of the first version | Two fixed values: xAI. A small list form (public, keeper, list of identities): Gemini, Mistral, GLM, Kimi, Qwen. A list of public keys: DeepSeek. A bounded rule language: OpenAI ("a finite, versioned ABAC bytecode or stratified Datalog subset"). |

**Points of one model that look important.**

- xAI: name one strict rule for the test of an Ed25519 signature. "A signature that verifies under one library
  release and fails under the next will split a range."
- Kimi: the identifier of a record must contain the digest of the payload, and not a field "payload present".
  "Erasure deletes the blob without changing record bytes, identifiers, causes, or signatures. Otherwise D40 can
  silently invalidate historical hashes."
- OpenAI: the inputs of the policy decision must be a limited projection. "all records held" is "too broad and
  makes performance and security analysis unbounded."
- OpenAI: "A content digest used before commit must not accidentally depend on its future position."
- xAI: put the range identifier in each object address. I judge this wrong: an address does not change, and an
  entity can change its home range (DM D42). No other model proposes it.

## 4. Question 3: the state of the art

**Agreement.**

- The step function of D36a is deterministic execution, and this is current practice: OpenAI, xAI, Gemini,
  Qwen, Mistral, GLM, DeepSeek (7). Qwen: "this is the plan's best feature".
- Raft for one range fits with no change: 8 of 8.
- No clock in the step. A hybrid logical clock is not necessary: each model that speaks about it.
- CRDTs are not for the authority (limits, home range, states): OpenAI, xAI, Gemini, Qwen, Kimi, Mistral, GLM (7).
- No query design exists: 8 of 8. Worst-case optimal joins, factorized and vectorized execution are permitted
  above the model: 8 of 8.
- No model checker examined draft 23: 8 of 8.
- A proof that contains the complete smallest closed cut (DM D36a, item 1) costs too much: OpenAI, xAI, Gemini,
  Qwen, Kimi, GLM (6). See section 9, C2.

**Disagreements.**

| Point | Who says what |
|---|---|
| What to do about the complete-cut proof | Change the rule before the formats are fixed: Qwen ("the change I would make first"). Change it before a second range; freeze only the hash of a log leaf now: xAI. Decide this week if it stays: OpenAI. Keep it in the first version: Kimi ("use complete log-prefix proofs: simple and auditable"). Mistral makes it the exchange format and gives a limit of 1 MiB. |
| Cost of one link | Gemini: a traversal is "10-100x slower than native CSR" without a cache. Qwen: one edge costs 4 to 6 log records. xAI: the estimate of 130 bytes "cannot be used. One signature and two SHA-256 digests already come to 128 bytes". GLM: measure it. The others do not give a number. No number is a measurement. |
| B-tree or LSM tree | No real disagreement. A copy-on-write B-tree (redb) first: OpenAI, Qwen, Kimi, Gemini. The two behind one interface: DeepSeek, GLM. |

**Points of one model.** Mistral: headers and signatures are never removed (DM D15, D40), thus storage has no
upper limit; a removal "is not permitted as written and needs a decision". Kimi: REQ-DM2 needs evidence of
absence and of the policy decision, not only a Merkle root.

## 5. Question 4: the aim of replacing a relational server

**Agreement (8 of 8): the aim is not reachable with this model as written.** The sentences:

- OpenAI: "As written, this model cannot replace SQL Server for general orders, accounts, inventory, or ledgers."
- xAI: "I judge the aim of taking the place of Microsoft SQL Server, or of hosting existing order, account, and
  stock applications unchanged, not reachable with this model."
- Qwen: "'drop-in replacement for SQL Server' is not reachable with this model."
- Kimi: "A general SQL Server replacement requires a explicit transaction redesign, followed by years of query,
  reliability and operational engineering."
- Gemini, Mistral, GLM, DeepSeek say the same in their words.

**Agreement on the nearest aim (8 of 8).** A graph store with versions and proofs, with a strict order of steps
in one range, and with work between ranges by explicit steps and compensation (sagas). OpenAI: "It could replace
a relational database for deliberately partitioned applications, not for arbitrary relational workloads."

**The largest disagreement of the panel: a change of two entities together in ONE range.**

| Position | Who |
|---|---|
| It can be added above the data model | OpenAI ("MVCC, single-range serializability, constraints whose affected data is colocated in one range ... can be added above Part A"). DeepSeek ("Single-range ACID: yes, because one range has one log"). |
| It needs a change of the data model | xAI ("The same holds inside one range. A cut may sit between the stock version and the order version, and D44 makes every closed cut a legal 'as of'"). Qwen ("D36a permits one record per item. There is therefore no atomic two-record step even inside one range"). Gemini (a `BatchRequest`). Mistral ("an intra-range batch request ... changes D36a item 2"). GLM ("a small but real change to D36a"). Kimi ("Atomic batches affecting several entities, including their visibility in D45-D47a"). |

My judgment against the text: the six are right. DM D36a says "A range adds one record at one position of its
log." In one range, each prefix of the log is a closed cut, and DM D44 says that a closed cut is a valid "as
of". Thus a reader can read between the two records. The reference answer is not exact on this point. Without a
change, the only atomic unit is one version of one entity. Kimi, Mistral and GLM give the way that needs no
change: put the things that must change together in one entity. Mistral adds: the rule that a version cites the
version before it (DM D4, D43) is a compare-and-set, because a second writer with the same number is rejected.

**Other disagreements.**

| Point | Who says what |
|---|---|
| Constraints (not negative, unique) in one range | Above the model: OpenAI, DeepSeek, Gemini (a "range-scoped constraint type"). Needs the model: xAI ("A home range that rejects a version for a reason D24 does not list has diverged from one that accepts it"), Mistral, Kimi. I judge xAI right: DM D36a says that the range adds the record "if that record is valid". A rule that makes a record not valid is a rule of validity, and only the model or a document that the model names can give it. |
| A reservation that waits with no limit | Needs a change of the model for an automatic end: OpenAI, Gemini, Qwen ("D29 needs a fourth cause"), Kimi, GLM ("the one change I would make now"), DeepSeek. A program out of the log that sends a withdrawal is sufficient for now: xAI, Mistral. |
| Change between two ranges together | Needs a change of the model: OpenAI, xAI, Qwen, Kimi, Gemini, DeepSeek. Do not add it at all: Gemini ("architectural suicide if added"), Mistral ("a different model ... not a patch"). |

**Points of one or two models.** Qwen and DeepSeek: the type reference of an entity does not change (DM D7), so
each change of a schema needs a "replaces" link for each entity; "That is not workable for an ordinary
application" (Qwen). Qwen: an "anchor only" link needs no agreement of the target, so a link is not a foreign
key. xAI: a stranger can cause "refused" records with no limit on the range of a participant; a rule that the
range can store nothing is a change of the model.

## 6. Question 5: the mathematics

**Agreement.** TLA+ for the step and for the protocols: 8 of 8. Alloy for the structure (ranks, cuts): 7; xAI
says optional. Deterministic simulation after the function is code: 8 of 8. Bounds are small in each answer: 1 to
4 ranges, ranks to 3 or 4, 3 to 8 entities, logs of 6 to 20 records, one or two handoffs.

**What the models judge most doubtful.**

| Property | Models |
|---|---|
| REQ-DM3 (finite cut) is an assumption, not a result | 8 of 8 |
| INV-DM5 (one home range) needs the protocol; two logs of one range break it | OpenAI, xAI (its "Conjecture E"), Kimi, GLM, DeepSeek, Qwen |
| INV-DM4 (hard limit) with two versions of a type, or with a move | OpenAI, xAI, Gemini, DeepSeek, Qwen, Kimi |
| The induction for "superseded" (DM D32, D29 case 3) | xAI, Gemini, Mistral, GLM, DeepSeek, Qwen ask for a check. No model shows a fault. |
| INV-DM3 and the determinism of the two decisions depend on a policy text that does not exist | OpenAI, Qwen, Kimi, GLM, DeepSeek, Mistral |
| The limit of automatic records ("3 for each sequence") | Each model asks for a check. xAI: count the possible pairs of participant and link, not only the sequences that have a record. |
| DM D30: a signature of a version does not cover the causes and the height | OpenAI, xAI, Qwen |

**Disagreements.** A proof assistant now (Lean or Isabelle for rank and height): OpenAI, Gemini. Not now: xAI ("A
proof assistant will not pay for itself while the model is still moving"). The tool for this week: TLA+ and Alloy
(7 models); xAI: extend the existing program that makes each state, and write a short TLA+ text for the fork
case only.

**Points of one model.**

- xAI gives four statements to prove for one range (A: each prefix is closed; B: one result; C: the step stops
  after at most L + 3S records; D: rank). These are usable as the pass list of the model.
- xAI: DM D37 counts dispositions "reserved" or "accepted". INV-DM4 counts links that are active. "Name which
  count a future constraint uses."
- Gemini: check that the range rejects a handoff record that omits a disposition sequence. My reading: DM D43
  already makes such a record not valid ("Causes that it must cite"). A check in the model is still correct.
- Qwen: a link whose "covering" role names an address with no entity can never be in a viewer view (DM D47).
  "Probably intended; nobody has stated it."
- Kimi: "Stable verification: erasure does not change record identifiers".
- GLM: the cut of all last positions is always closed. This is the base of a read "now".

## 7. Question 6: the three largest risks

| Risk | Models |
|---|---|
| The design does not stop; no scope is frozen | 8 of 8. GLM: "Twenty-three drafts, dozens of AI reviews, zero model checks, zero measurements". Qwen: "the review loop has become the product." |
| The aim (a relational server) and the model disagree, and this is found too late | OpenAI, xAI, Gemini, Kimi, Mistral, GLM, DeepSeek (7) |
| The proof between ranges costs too much and forces a rewrite | OpenAI, xAI, Gemini, Qwen, Kimi, GLM (6) |
| Bytes are not fixed, and two documents describe two systems | Qwen, Mistral, DeepSeek as a risk of their three; the others say it in question 2 |

**Disagreement on the action.** Start code this week: GLM ("code starts by day 4-5 regardless"), Qwen ("ship 1-5
and 9 and start code"). Do not start before the formats and a model: Mistral ("block coding on both"), OpenAI
(after ten documents), Gemini (day 8). xAI: if the founder keeps the sentence "replaces SQL Server", "do not
start the codec. Start the transaction design." Kimi: "name one human technical owner". Qwen and GLM: make a
measurement this week (records and bytes for each link, size of a proof).

## 8. Question 7: the order of work

**Agreement.** A scope page that the founder signs comes first or near first: 8 of 8. Then the bytes with test
vectors, the step function, the security rules, storage and recovery, the interface, a model check, and a list
of the old text that is not in force. OpenAI names ten documents; the other lists have 7 to 12 and the same
content.

**Disagreements.**

| Point | Who says what |
|---|---|
| A new draft of the data model this week | Yes, small: Gemini ("Draft 24 Micro-Patch": the mark "any link", a batch), Qwen (four changes), GLM (timer item, batch). Only the header fields and one sentence on rank: xAI ("none of them is a draft 24"). A list of errata: Kimi. A decision record: Mistral, DeepSeek. OpenAI recommends the change of D30 and a decision on the proof. |
| New documents or old numbers | New small texts for the first program: all 8. With the old numbers and a suffix (`-core`, `-k`, `v0.1`): Gemini, Qwen, Mistral, DeepSeek, xAI. Under a new name: OpenAI, Kimi, GLM. |
| The link model and replication in this week | DeepSeek: rewrite the link model and write "Replication v1". Gemini: a link type text on day 5. OpenAI and GLM: only a page on the future boundary. xAI: "Do not spend the week on a link-type catalog, a GQL grammar, encryption, legal deletion, or a cost model." |

**What one author can finish.** xAI: five of its seven items; the model check "may slip". OpenAI: "The
distributed architecture, global resolution system, and relational replacement claim cannot responsibly be
declared designed after one additional week."

## 9. Where a model says that the data model must change

For each candidate: who raises it, and my judgment against the text of draft 23. I do not change the data model
in this paper.

| ID | Candidate | Raised by | Is the model right? My judgment |
|---|---|---|---|
| C1 | DM D30: the signature of a version covers the identity digest and the header. The header (D4) has no causes and no height. | OpenAI, xAI, Qwen (3) | Right as a fact. D30 says the same about a disposition record in clear words ("It does not cover the causes"). The damage is smaller than the models say: for a later version, the only cause is "the version before it", and the number in the signed header fixes it; the list of signers of a link is in the signed identity record. What stays free is which named version of a participant or of a new keeper the record cites. The bytes of the header and of the signed message depend on this decision. Decide before the formats are fixed. |
| C2 | DM D36a, item 1: a proof contains each record of the smallest closed cut. The cost has no limit. | OpenAI, xAI, Gemini, Qwen, Kimi, GLM (6). Mistral and DeepSeek do not object. | Right. Draft 23 says it (section 1, limit 3; section 15, items 8 and 9), and the rule came in draft 20 with a note that a smaller rule is possible. The first program takes no record of a different range. A change is necessary before a second range. If the rule changes, the sentence "the held cut is a closed cut" needs a new form (xAI and Qwen say this). |
| C3 | Change of two ranges together, with one visible result. DM D45 makes each active version visible alone. | OpenAI, xAI, Gemini, Qwen, Kimi, DeepSeek (6). Mistral: out of scope. | Right. DM section 14 says: "No rule makes one step from records of two logs." |
| C4 | A change of two entities together in ONE range (a batch). | xAI, Gemini, Qwen, Kimi, Mistral, GLM (6). OpenAI and DeepSeek say that it is possible above the model. | The six are right (section 5 of this paper). This candidate is not in the list of the coordinator. It is the most important one for the aim, because it is also true for one computer. |
| C5 | An end of a reservation by time. DM D36a permits no time, and D36 has no such row. | OpenAI, Gemini, Qwen, Kimi, GLM, DeepSeek (6). xAI and Mistral: an outside program is sufficient. | Right as a fact: from "reserved", DM D36 has only "accepted" and "released", and "released" needs an ended link, a withdrawal, or an ended participant. One form keeps the determinism: time as an item of the input (GLM, Gemini). That is a new kind of item, thus a change of D36a. |
| C6 | INV-DM4 uses "the largest hard limit" of the versions of a type. A writer can name an old version with a larger limit. | OpenAI, xAI, Gemini, DeepSeek (4). Qwen and Kimi ask for a check. | Right as a fact, and the invariant is not false: it is weaker than a reader expects. DM D37 compares with the limit of the version that the new link names, and D18 permits an old version. The case of Gemini (version 1 with limit 2, version 2 with limit 1, a new link names version 1) is permitted. |
| C7 | DM D1 is absolute ("No address is given two times"). The digest of a handoff list holds it only if the hash has no collision. | OpenAI, xAI, Kimi (3) | Right in form. Draft 23 says in D42 that "D1 can be false" without the requirement, and section 14 says that each comparison of digests depends on it. D1 and section 13 do not repeat this condition. A change of words only; no byte depends on it. |
| C8 | DM D17 has no mark "any link". The type "replaces" can not permit a link type that is made later. | Gemini ("CRITICAL DEFECT 1"), Qwen ("Open question 14 is real"), xAI (3) | Right. It is open question 14 of draft 23, which the author found. The encoding of D17, item 3, depends on it. |
| C9 | The rank: the writer selects it. Make it exactly 1 plus the largest rank of a participant. | xAI. Kimi and Mistral name the open question. | Right that it is cheap only before a log exists. It is open question 16. The first program can accept only this rank without a change of the model, because a profile can refuse a record. |
| C10 | A rule of validity for an object: a condition on the payload, or one name only one time. | xAI, Mistral, Kimi (3). Gemini in part. | Right (section 5). Hard limits are the only constraint of draft 23. |
| C11 | The type reference does not change; a new schema needs a "replaces" link for each entity. | Qwen, DeepSeek (2) | Right. It is open question 12. |
| C12 | The range can refuse to store a "refused" record for a stranger. | xAI (1) | Right as a fact: DM D36, row "not known to refused", and D36a, item 6, add the record. It belongs to the rules against abuse and to the question "who pays" (section 15, item 3). |
| C13 | Headers and signatures stay for ever; storage has no upper limit. | Mistral (1) | Right as a fact (DM D15, D40). It is a part of open question 4. |
| C14 | A link whose "covering" role names an address with no entity is in no viewer view. | Qwen (1) | Right as a reading of DM D47, item 2. Possibly intended. One sentence can say so. |

**Candidates that are not a change of the data model, in my judgment.** The erase and the identifier of a record
(Kimi): a rule for the formats. The check of a complete handoff (Gemini): DM D43 has it. The order "automatic
records before the next item" (xAI): open question 15, a decision, no new rule.

## 10. Where the panel and the reference answer disagree, in short

1. One range, two entities, one step: OpenAI and DeepSeek say "above the model". Six say "a change of the
   model". The text supports the six.
2. "replaces" and hard limits: OpenAI leaves the two out. Six keep "replaces" and five keep hard limits.
3. The log: OpenAI puts it in the embedded store. Four models use an append file, and Mistral logs the input.
4. The record encoding: OpenAI and five others select deterministic CBOR. xAI and Qwen select fixed fields.
5. The policy: OpenAI wants a bounded rule language. Six want a fixed small form first.
6. The time of first code: OpenAI wants ten documents first. GLM and Qwen want code in this week.
7. The proof rule: OpenAI wants a decision this week. Kimi keeps the rule in the first version. xAI defers it.
