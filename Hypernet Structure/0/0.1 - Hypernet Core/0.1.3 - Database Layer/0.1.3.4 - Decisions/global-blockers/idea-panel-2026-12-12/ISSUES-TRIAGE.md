# Triage of the 211 issues of the panel of AI models

Written 2026-12-12 by Claude (Fable 5.2), as a subagent. Source: `ISSUES-REPORT.md` in this folder. Planning
only. No code. No other file was changed. This triage is the work of one model. No person and no second model
checked it.

## 1. What I read, and what I only searched

Read fully:
- `ISSUES-REPORT.md`: all 211 rows, and the 27 "before coding" paragraphs.
- `RIGHTS-AND-LAW-FRAMEWORK.md` (draft 6), `SYNTHESIS.md`, `OPEN-ARCHITECTURE-DECISIONS.md`,
  `draft38-design.md` (K1 to K12, M1 to M15), `FOUNDER-DECISIONS.md`.
- Later state that the panel did not see: `draft38-review-3-decisions.md`, `draft38-founder-effects.md`.

Read in part (the full data model, draft 38 revision 3, which a different agent revises now):
- Read: the status text, section 1 (limits, profile 1, A-PHYS, admission), sections 13, 14, 15 and 17, the
  author's notes, and the rules D13, D14, D18, D24, D34, D46, D47, D51, D58, D60, D61, D63, D65, D73, and the
  table of D36a.
- Searched by key word only: all other parts.
- Each citation of the data model below is to revision 3 as it was on 2026-12-12. It can change.

Searched only: the older specification `0.1.3.3.1 Object Model and Capsule Format.md` (for address
allocation); the other files of the parent folder (for three key words, to test if a point is new).

Not read: the guide that the panel got (it is not in this folder), the 27 answer files, `IDEAS-REPORT.md`, the
governance framework `0.3.*`, `LAWYER-BRIEF.md`.

Two facts about the source. The table has 27 vendors, not 26. Writer gave 3 issues; each other vendor gave 8.
The table has 97 BLOCKING, 106 MAJOR and 8 MINOR.

## 2. The classes, and the counts

- **A**: real, and blocks coding of profile 1 (one range). A defect or an open decision in the rules of
  profile 1 that no document has closed.
- **B**: real. Blocks real users or world scale. Does not block the first code.
- **C**: the documents already give the answer, or already order the work, and nothing is left to decide.
- **D**: a misreading, or not a defect.
- **E**: a decision of the founder or of a lawyer, not a design defect.

I made 47 clusters. One issue can be in two clusters, because many rows hold two or three problems.

| Class | Clusters | Issues that touch the class | BLOCKING issues that touch the class |
|---|---|---|---|
| A | 3 | 13 | 11 |
| B | 13 | 86 | 43 |
| C | 19 | 54 | 27 |
| D | 3 | 2 | 1 |
| E | 9 | 56 | 15 |

The two columns at the right count each issue one time, in the first cluster that lists it, in the order
A, B, C, D, E. They are approximate. The main result: 11 of the 97 BLOCKING issues touch a class A cluster, and
10 of these 11 are one problem (A1). The panel did not see profile 1. Most of the BLOCKING marks are about
things that profile 1 leaves out (proofs between ranges, handoff, identity, governance, law).

## 3. Class A: real, and blocks coding of profile 1

### A1. The content commitment does not bind the key, and no cipher is chosen
- Area: security / data model. Known open (question 34 of the data model; SYNTHESIS section 2).
- 11 vendors: Baidu, ByteDance, Cohere, Fireworks, Google, Moonshot AI, Sakana, Tencent, Upstage, Xiaomi, xAI.
  Issues 15, 19, 25, 27, 45, 70, 82, 87, 91, 96, 115.
- Checked: D51 item 4 makes the commitment "over the ciphertext, with a random value". D51 gives two
  requirements on the scheme. Neither requires that one ciphertext opens to one content only. Question 34
  asks: "Does the content commitment also bind the key, so that one ciphertext has one content?" No document
  answers it.
- Why class A: the first encoded record fixes this choice. The range code needs only a hash. But a change to a
  commitment over the plaintext would change D51 item 4, because a range cannot test such a commitment.
- Smallest fix: keep D51 item 4. Add a third requirement to D51: "no party can find one ciphertext and two
  keys that give two different contents." Close question 34 with "yes". The security specification then
  selects a cipher that commits to the key.
- Do the fixes agree? Yes on the main point: each vendor asks for a cipher that commits to the key.
  Differences: Xiaomi wants a salted commitment to the plaintext in addition; Google wants a proof of correct
  wrapping to the custodians (see B6). Two proposed ciphers do not satisfy the requirement and must not be
  used as given: ByteDance names AES-256-GCM-SIV, and Cohere names ChaCha20-Poly1305. Neither commits to the
  key (SYNTHESIS section 2 already says this for the second).

### A2. No rule says who may take an address
- Area: data model / identity.
- 2 vendors: Moonshot AI (45), Xiaomi (193). Three more name the address grammar in their last paragraph
  (Mistral AI, Upstage, Z.ai); the grammar is assigned work (C4).
- Checked: D24, row "make an object": "The first keeper signs. The type reference names a type whose made
  class is not 'link' (D18b). Each exact reference of the identity record obeys D50." No condition reads the
  parent address. The data model has no rule of allocation. The older Object Model specification (section
  2.4, rule 2, draft 37 time) has one: "the writer is authorized to allocate under the parent". Draft 38 does
  not repeat it, and section 14 does not ask a specification for it.
- Effect: in profile 1 as written, each identity can make an object at each free object address, also below a
  node that a different person keeps. D73, requirement 3, says that two ranges agree on validity. Thus a rule
  of admission cannot be the place for this rule.
- Smallest fix: one sentence in D24, row "make an object", and one in section 14. Choice 1: the keeper of the
  nearest entity above the address signs, or a holder of a capability from that keeper; for an address
  directly below a root, the range policy names the role that signs. Choice 2: state that the address tree
  gives no authority, and that allocation is admission only. Choice 1 agrees with "path = schema" and with
  the one-account rule.
- Do the fixes agree? Xiaomi asks for a deterministic allocation algorithm in the object model. Moonshot AI
  asks only that the rule exists. No conflict.
- Confidence: medium. I searched the data model for the rule by key word and read D24. I did not read
  each part.

### A3. The keeper alone erases content at once; the framework says that destruction is gated
- Area: law / data model.
- 1 vendor: OpenAI (64, first part).
- Checked: D63, signer 1: "the keeper of the entity, for the content of the entity that it keeps". Table of
  D63: state "present" with an empty legal-hold set goes to "erased" by that one record. Framework D18a:
  "Gated, two approvals, hold check first". SYNTHESIS section 3: "A delete hides. ... Content is destroyed
  only when the law requires it or a person's safety requires it, by a gated, recorded act". No document
  says that the request of the keeper is the exception.
- Effect: the two documents give two different tables for one kind of input (kind 14). A keeper can also
  destroy content before a legal hold comes (D62: the home log order decides).
- Smallest fix: a decision, then one sentence. Choice 1: keep D63, and add to D18a that a request of the
  keeper for the keeper's own content needs one signature (it is the keeper's erasure right). Choice 2: the
  keeper's act is a hide (the keeper value of D60), and destruction needs one more signature of a policy
  role. OpenAI proposes choice 2. Choice 2 agrees more with the founder's words. Choice 1 agrees more with
  erasure rights of a person.
- The other two parts of issue 64 are class C (C12).

## 4. Class B: real, blocks real users or world scale

The first ten are the ten that I judge most important. Each has the smallest sound fix.

### B1. No mechanism proves one account for each person
- Area: identity. Known (FOUNDER-DECISIONS, decision 6, P-A to P-F).
- 23 vendors: Aion Labs, Amazon, Baidu, ByteDance, Cohere, DeepSeek, Fireworks, InclusionAI, KT, Meta, Mistral
  AI, Moonshot AI, NVIDIA, Nous Research, OpenAI, Reflection, Sakana, StepFun, Tencent, Thinking Machines,
  Upstage, Writer, xAI. 27 issues, 19 BLOCKING.
- Why not class A: decision 6 says: "It does not block the single-range data model. It blocks real users."
  Profile 1 has no rule about a person.
- Smallest fix: keep identity out of the database. Define one interface that gives a scoped one-use tag and
  an assurance level. Build the check as a separate prototype. Publish measured error rates. Make no
  absolute claim.
- Do the fixes agree? Mostly. About 13 vendors propose anonymous credentials from issuers, with a one-use
  tag (nullifier). Different: Baidu and Google (a multi-party computation over fuzzy biometric data), Writer
  (zero-knowledge proofs over biometric hashes), Cohere (an attestation by a custodian), Nous Research
  (vouching only). Mistral AI, Tencent and xAI say: no biometric data.

### B2. The permanent open part can identify a person; the framework says person-linked parts are erasable
- Area: privacy / law / data model. Known (data model questions 4, 9 and 31; K2.3).
- 12 vendors: Amazon, DeepSeek, Fireworks, KT, Meta, Mistral AI, Moonshot AI, Sakana, StepFun, Tencent,
  Thinking Machines, Xiaomi.
- The conflict is real. Framework section 15: "every person-linked field is erasable". Data model D51:
  "The open part is clear and permanent." Section 14 already asks the framework for "a plain statement that
  the list of D54 is permanent metadata".
- Smallest fix: one table that gives, for each field of D54, who can connect it to a person and by what
  means (OPEN-ARCHITECTURE-DECISIONS A11 orders such a table). Correct section 15 of the framework. Give the
  table to the lawyer. Profile 1 can go on, because no data of a real person enters it and draft 38 is a
  format with a new genesis set.
- Do the fixes agree? In direction, yes: a small non-personal core, and person-linked fields that can be
  erased. They differ in size. Tencent and StepFun want only counts and commitments in the public chain.
  Fireworks wants one invariant: no permanent open field can be connected to a root account without the
  keys of the owner.

### B3. Aliases and verified fields cannot be made unlinkable with the records that exist
- Area: identity / privacy / data model. Known in part (`draft38-founder-effects.md` E1, E2, E6, which the
  panel did not see).
- 7 vendors: Alibaba, Google, InclusionAI, Meta, Nous Research, OpenAI, Z.ai.
- The panel found the same gap as E1 and E6, without contact. One point is new: OpenAI (61). A public item
  of an alias that cites a private original names that original in its identity record, for ever (D65: "The
  identity record of the new entity can give a citation"). The citation is optional, thus this is a choice
  of the user. The interface must warn.
- Smallest fix: (1) an alias is its own entity with its own keys, not below `1.*`; (2) a verified field is a
  credential proof inside content, not a link; (3) a citation from a wider scope to a narrower scope is
  either refused by the client or put in the content part. None of these changes a rule of profile 1.
- Do the fixes agree? Yes. Alibaba, Google, Meta and Z.ai each propose credentials with selective
  disclosure and one key pair for each alias. Z.ai adds a new record kind "proof-presentation".

### B4. A home range that stops, refuses or forks has no remedy
- Area: data model / storage. Known (data model section 1, limit 1; section 14, row 0.1.3.3.4).
- 15 vendors: Amazon, ByteDance, DeepSeek, Fireworks, Meta, Moonshot AI, NVIDIA, Reflection, Sakana, StepFun,
  Tencent, Thinking Machines, Xiaomi, Z.ai, xAI.
- Sharpest form (Z.ai 194, Moonshot AI 153): a range that writes nothing holds an erasure request as a
  hostage.
- Smallest fix now: one written sentence that profile 1 assumes one writer that obeys the rules. Later, in
  the replication specification: signed checkpoints, and a handoff that the keeper authorizes and that takes
  effect after a period with no answer from the old range.
- Do the fixes agree? On the direction, yes. The mechanisms differ: a lease with a heartbeat (DeepSeek),
  witness ranges that count missed checkpoints (Fireworks, Xiaomi, Z.ai), a quorum (Moonshot AI, NVIDIA,
  Tencent). A period needs time, and the model has no time (question 20). Z.ai gives a fix for that: a signed
  time-checkpoint record.

### B5. No document says who writes the genesis set and who holds the first keys
- Area: governance / security / data model.
- 11 vendors: Alibaba, Baidu, Fireworks, Meta, Mistral AI, Moonshot AI, NVIDIA, Reflection, StepFun, Thinking
  Machines, Xiaomi. 9 of 11 issues are BLOCKING.
- Checked: D18: "This model takes the genesis set as given, and does not test it." "This model does not say
  how that identity gets its keys." Section 14 assigns the set to specification 0.1.3.3.1.
  `draft38-founder-effects.md` E4 says "Check ... the genesis records"; that check is not done.
- Why class B and not A: profile 1 with synthetic data needs only a test genesis set, and that work is
  assigned. The trusted network needs the ceremony.
- Smallest fix: for profile 1, a synthetic genesis set with a pinned digest in the build. Each keeper
  address in it is the identity of a role, never of a named person. For the trusted network: a ceremony with
  more than one party, and a public digest.
- Do the fixes agree? Yes.

### B6. A sender can give the custodians a wrong key
- Area: security / law. New (see section 8).
- 1 vendor: Google (27).
- A range never reads keys or content. Thus a sender can wrap the true key for the recipient and a random
  value for the threshold recovery system. Ordinary use works; a lawful recovery fails.
- Smallest fix: state it as an honest limit in D2 item 3d. The framework already says: "a user can always
  encrypt a file before upload." Add a cheap check: the device of each recipient tests that the recovery
  wrap is correct, and reports a failure. Decide later if a proof at admission is worth its cost.
- Do the fixes agree? One proposal only. Google's fix (a zero-knowledge proof of correct threshold
  encryption, tested at admission) is sound but large, and it does not stop encryption before upload.

### B7. Nothing says what a query on a server reads when all content is ciphertext
- Area: data model / storage-economics. New (see section 8).
- 2 vendors: Z.ai (93), Tencent (82, last part). Alibaba names a SQL profile in its last paragraph.
- Checked: INV-DM8: no rule "decrypts, parses or interprets a content part". OPEN-ARCHITECTURE-DECISIONS,
  part B, switches off server-side indexes on private and shared content. A18 gives public content
  "service-held keys". No document says where a filter or a join on content runs.
- Smallest fix: one paragraph in the plan. A server query reads open parts only. A query on content runs at
  a party that holds the keys. Then decide if public databases get a mode in which the range holds the keys
  (the proposal of Z.ai), before the storage engine is chosen.
- Do the fixes agree? Yes in substance. Tencent adds the choice of no SQL in the first version.

### B8. A link can name a person who did not accept it, and the views show it
- Area: privacy / data model. Known in part (framework section 14 lists doxxing rules as missing).
- 3 vendors: Alibaba (104), Z.ai (199), xAI (201).
- Checked: D47 item 2: a link is in the view "when the caller can see it and each participant in a
  'covering' role is in the view". No acceptance is necessary.
- Smallest fix (Z.ai): a rule of the standard link types and of the view, not of the step function. A view
  about a person shows a link that names the person in a covering role only after an acceptance. Without
  one, the link is a mention on the side of its maker. Add a free "denies" link.
- Do the fixes agree? In part. Alibaba also proposes a right of reply. xAI proposes a notice record at the
  home of the named person; that conflicts with INV-DM3 ("No link causes a record in the home range of a
  participant") and brings back the flood that draft 38 removed. Do not take it.

### B9. A conforming copy can serve content after the home range erased or restricted it
- Area: privacy / storage. Known (data model question 32; K10.6).
- 3 vendors: OpenAI (160), Sakana (169), ByteDance (205).
- Not in profile 1 (one range). It blocks the first replica.
- Smallest fix: a rule for the serving layer. A copy serves content only with a proof from the home range
  that is not older than a bound. If it cannot get one, it gives the mark "unavailable". The bound needs a
  measure of time.
- Do the fixes agree? Yes. ByteDance adds signed deletion receipts in 72 hours; A13 already requires that
  each store reports.

### B10. The custodian system has no operations design
- Area: security / storage-economics. Known in part (decision 7; OPEN-ARCHITECTURE-DECISIONS part C,
  "custodian failure cases").
- 6 vendors: Aion Labs, Amazon, Cohere, Fireworks, KT, StepFun.
- Two points are specific. StepFun (174) and Amazon (108): D20 item 4 gives each item its own recovery
  object in attested hardware, thus each shared write can depend on custodian equipment. Fireworks (130):
  D20 item 8 requires "the existing threshold" for a replacement, thus custodians that stop can block their
  own replacement.
- Smallest fix: measure the cost for each item on synthetic load before D20 is fixed. Compare with one
  recovery key for each audience and period that wraps the item keys. Add a rule for replacement when a
  custodian does not answer.
- Do the fixes agree? StepFun and Amazon agree. Aion Labs proposes keys held by the provider first; that is
  against D20 item 7 and the founder's decision. KT proposes a market with bonds; no other vendor does.

### B11. Vouching is weak, and its penalty can be used as a weapon
- Area: identity. Known in part (decision 6, second addition, notes).
- 9 vendors: Aion Labs, Alibaba, Fireworks, Google, Meta, Moonshot AI, StepFun, Xiaomi, Z.ai.
- New points: a bribed or forced person can make a duplicate on purpose to damage each member above in
  the chain (Google 136); a penalty that grows makes members refuse honest newcomers (Meta 33, Fireworks
  127); two groups do not know that they vouched for one person (Z.ai 198).

### B12. A stolen key takes an entity with no delay
- Area: security. Known (data model question 49). 2 vendors: Alibaba (6), Amazon (10).

### B13. The screening pipeline and the human roles are not specified as records and stores
- Area: law. Known (framework sections 14 and 16). 1 vendor: Upstage (185, 186).

## 5. Class C: the documents already answer it

The panel saw the design note and not the full text. Most of these are correct observations about the note.

| # | Cluster | Vendors | Area | Where it is answered |
|---|---|---|---|---|
| C1 | Draft 38 is only a note; the transition tables are not written | 10: Aion Labs, Amazon, ByteDance, Fireworks, Moonshot AI, Reflection, Sakana, Tencent, Upstage, xAI | data model | The full text exists (draft 38 revision 3). The table of D36a has one row for each of 21 kinds of input. Review 3 found it not sound; revision 4 is in work. |
| C2 | The guide describes draft 23 | 3: Aion Labs, Mistral AI, NVIDIA | other | Data model, status: "The six specifications of the first program follow draft 37 and do not follow this draft." Action: mark the guide as history in the next pack. |
| C3 | No model check, no review by a human expert | 7: Cohere, Fireworks, Moonshot AI, Reflection, Tencent, Thinking Machines, Upstage | other | Data model section 1: "A model checker must check the tables of sections 5, 7 and 8 ... before a person approves this document." Review-3 decisions: "one review by the four vendors, then the bounded model." The launch rule requires a lawyer. A human expert for the database is not named anywhere; that part stays open. |
| C4 | Byte formats, algorithms, numbers of the limits, address grammar are not fixed | 7: Amazon, ByteDance, Fireworks, Moonshot AI, Sakana, Tencent, Upstage | data model | Data model section 14, row 0.1.3.3.1, lists each of them as work for that specification. The one open decision is A1. |
| C5 | No durable log format, no rule for a crash | 3: ByteDance, Reflection, xAI | storage | Section 14, row 0.1.3.3.3: "A group is written completely or not at all (D36b)." Section 1, limit 1. Assigned work. |
| C6 | A proof between ranges grows with no bound and shows records of other persons | 19: Alibaba, Amazon, Baidu, Cohere, DeepSeek, Fireworks, Google, KT, Meta, Mistral AI, Moonshot AI, OpenAI, Reflection, Sakana, StepFun, Tencent, Thinking Machines, Xiaomi, Z.ai | data model | Section 1, limit 10: "a proof grows with no bound". Profile 1: "no import of a proof ... and no reference to an entity of a different range". Section 17: "The decided direction for a later draft: signed checkpoints of a range". The panel's fix is the same fix. 19 vendors found it alone; that confirms the decision. |
| C7 | A budget or a bounded package can block a necessary act | 3: Google, Moonshot AI, OpenAI | data model | D73: "no history that a range accepted makes a later end, release, erasure, revocation or change of keeper not valid." The model has no budget. The state package is not in profile 1 (section 17, defect 4). |
| C8 | An expiry by sequence is not a legal time limit | 2: OpenAI, Z.ai | law / data model | Question 35, closed in revision 3: "A legal hold has no expiry. It ends only by a release of a release authority, and the keeper never releases it (D62)." This is the fix of OpenAI. Time in general stays open and known (question 20). |
| C9 | "In force" has two meanings | 1: OpenAI | data model | D34: "Whether a grant is in force depends on the records of the participant only." D58 counts keys in the grant map. D39 reads the version that the grant names. |
| C10 | The read function must compute views from a policy that does not exist | 1: Google | data model | D46: scope "named" needs "evidence that it is a member of the set that the recipient-set commitment binds"; "It reads no content part". No policy language. |
| C11 | Money and quotas are inside the step function | 3: Alibaba, Upstage, Xiaomi | storage-economics | D73: "This model has no quota, no budget and no counter of records or of bytes over time." |
| C12 | A keeper lifts a restriction of a role; no order of hold and erasure; no change from "clear" | 2: OpenAI, Upstage | data model | D60: two values; "Thus the keeper can not lift a restriction that a holder of a policy role set." K10.3: "Order is the home log." D61: "No change is permitted from 'clear'"; a moderation role can still bar service by the policy value of D60. Question 36 asks if that is correct. |
| C13 | An erasure does not reach copies outside | 3: Baidu, Cohere, NVIDIA | law | Design note, non-promises: "No guaranteed erasure of an unknown or disconnected copy." SYNTHESIS A12. |
| C14 | Recovery of a private key: contradiction, or no design | 7: Baidu, NVIDIA, Reflection, Sakana, StepFun, Tencent, Writer | security | Decision 3: "Option 2 (trusted contacts that the user names ...) is a planned addition; it is not designed." The contacts are named by the user, not by Hypernet. Sakana's point stays useful: design the key envelope so that it does not exclude option 2. |
| C15 | PostgreSQL or T-SQL is not decided | 1: NVIDIA | other | SYNTHESIS section 2: "PostgreSQL wire protocol first". |
| C16 | No rules for copies made by quote or forward | 1: Upstage | data model | D65: "A citation is an assertion. ... The range enforces no rule on copying." Framework D2 item 3d. |
| C17 | The launch rule blocks all work until custodians exist | 1: Aion Labs | other | Decision 7: "The prototype uses placeholder custodians and synthetic data." Decision 9: two levels. |
| C18 | No reproducible builds | 1: Cohere | security | Decision 4, reading, point 2: "open source, reproducible builds, and a public log of every released client and server build". Stated as a requirement; not built. |
| C19 | No contract for the user about order and delay | 1: Upstage | data model | Section 14, row 0.1.3.3.7: "What a caller can rely on: which changes occur together, what two writers see". Assigned work. |

## 6. Class D: misreading, or not a defect

| # | Cluster | Vendor | Why |
|---|---|---|---|
| D1 | A cycle of citations makes the proofs not end, because the rank is not restated | xAI (94, last part) | The rank stays. D13: "The rank of a link is larger than the rank that it gives for each participant link." INV-DM6: "Each record has a finite past". The note did not repeat it; the full text has it. |
| D2 | One append-only log cannot destroy bytes | xAI (95, first part) | Content parts are not in the log. Section 14, row 0.1.3.3.3: "A store for content parts that is outside the log, from which a range removes one content part and its keys with no change of the log". The fix that xAI proposes is the design. |
| D3 | The trusted contacts are the 3-of-5 custodians | InclusionAI (138) | Two different mechanisms. Framework D20 item 7: "Account recovery does not use this system." |

Smaller misreadings inside other issues: xAI (200) says that the rule "an address is a number, the name is
payload" was never adopted; decision 6 adopted it. Cohere (119) asks for a legal hold; D62 has it.

## 7. Class E: a decision of the founder or of a lawyer

| # | Cluster | Vendors | Area | State |
|---|---|---|---|---|
| E1 | The gateway for permanent media (decision 2) against framework D5; check B cannot be proved | 17: Alibaba, Amazon, Baidu, ByteDance, Fireworks, Google, Meta, Mistral AI, Moonshot AI, Nous Research, Sakana, StepFun, Thinking Machines, Upstage, Xiaomi, Z.ai, xAI | law | Decision 2 is later than D5 and says: "Open: the design of check B". 14 of the 17 give the same advice: keep D5, no payload on a medium that cannot erase. ByteDance and Upstage ask for a defined gateway with a review board. Nous Research only repeats the text. This is the strongest agreement of the panel against a founder decision. The founder and the lawyer decide. |
| E2 | "A public record of each access, always" against secrecy orders | 10: Alibaba, DeepSeek, Fireworks, Google, Meta, Mistral AI, Moonshot AI, OpenAI, Tencent, xAI | law | Decision 4, addition: "Open for the lawyer: some laws limit the publication of counts". The ten agree on the main point: write the record at once, never omit it, and publish the detail when the law permits. Four of them (Alibaba, DeepSeek, Google, Tencent) add a public commitment at once. One part is new (section 8). |
| E3 | Shared space that the provider can recover is too weak | 7: Amazon, DeepSeek, InclusionAI, Meta, Mistral AI, Tencent, Thinking Machines | privacy | The founder decided it on 2026-12-10. Framework D2 item 3d states the limit: "less protective than a service whose provider holds no recovery capability." Amazon, Tencent and Thinking Machines ask for end-to-end encryption as the default and recovery as a labelled choice. |
| E4 | The democratic path has no entity, no electorate, no measured end of the founder's veto | 16: Aion Labs, Amazon, ByteDance, Cohere, DeepSeek, InclusionAI, KT, Mistral AI, Nous Research, Reflection, Sakana, StepFun, Tencent, Thinking Machines, Upstage, Writer | governance | Framework D16d and D16e say it. Decision 5 says that the existing governance framework has graduation criteria; the panel did not see that framework, and I did not read it. |
| E5 | The penalty of 10 years; due process; a person under force | 11: Aion Labs, Alibaba, Amazon, Fireworks, Meta, OpenAI, StepFun, Tencent, Xiaomi, Z.ai, xAI | identity / law | Rule R4 of the founder. The founder accepted P-D (a finding by persons and an appeal). New cases from the panel: a person whose first account a violent partner took (Z.ai 198); the record of the penalty as a permanent public conviction (Alibaba 104); the banned person is the one who can make a new account (Fireworks 132). |
| E6 | An address below `1.*` marks a person and is permanent personal data | 8: Aion Labs, Baidu, DeepSeek, NVIDIA, Reflection, Thinking Machines, Xiaomi, xAI | identity / privacy | Decision 6 decided: the address is permanent, the name is content, the root is private, access is by aliases. Data model question 4 gives the rest to "the founder and the advice of an attorney". |
| E7 | No prices, no preservation fund, no funding | 11: Aion Labs, Baidu, ByteDance, InclusionAI, KT, Meta, Mistral AI, Moonshot AI, Nous Research, StepFun, Thinking Machines | storage-economics | Decision 10: deferred by the founder. Moonshot AI's point is worth keeping: income from prepaid writes can be spent while the duty to store stays. |
| E8 | No mechanism for the rights of AI | 3: InclusionAI, Nous Research, Tencent | AI rights | Founder direction. No document of this pack designs it. |
| E9 | No legal entity, no lawyer, no impact assessment yet | 2: InclusionAI, KT | law | The launch rule and framework section 14 say it. |

## 8. The three most valuable clusters that the project did not have

I searched FOUNDER-DECISIONS, framework section 14, OPEN-ARCHITECTURE-DECISIONS, the review-3 decisions, the
founder-effects file and the data model for each. I found none of the three.

1. **B6, a sender can give the custodians a wrong key (Google, 27).** The founder's promise for shared space
   is "legally accessible with a legitimate warrant". The design cannot keep that promise against a sender
   who wants to break it, because no range tests the recovery wrap. The public text must say so, or the
   design must add a test.
2. **B7, a query on a server cannot read content (Z.ai, 93; Tencent, 82).** The plan names the PostgreSQL
   protocol as the first target and also says that a range never reads content. No document joins the two.
   The answer decides the storage engine and the honest scope of "replace SQL Server".
3. **The public access record is a side channel (Alibaba 105, Google 133, OpenAI 161; part of E2).** The
   record of decision 4 gives the time, the jurisdiction, the class of legal basis and the number of items.
   In a small population that identifies the target, and it tells a target that just sent that number of
   items. The fix does not need the lawyer: publish a commitment at once, publish counts in fixed periods and
   in size classes, and open the detail later.

Also new, and smaller: A2 (who may take an address); A3 (the keeper erases at once); the citation that
connects a private original to an alias (OpenAI 61, in B3); the vouching penalty as a weapon (Google 136, in
B11); the custodian replacement that custodians can block (Fireworks 130, in B10).

## 9. Where I could not decide

1. **A1, class A or C.** The work is assigned and the question is known. I chose A because one sentence in D51
   is missing and the first encoded record fixes the choice.
2. **A2, class A or an intended rule of admission.** The author may intend allocation as admission. If so, the
   text must say it, and it must say that the address tree gives no authority.
3. **A3, class A or E.** The data model is clear by itself. The conflict is with the framework. The founder
   or the author of the framework must select one of the two choices before the table of kind 14 is coded.
4. **B5 (genesis), class B or A.** Eleven vendors marked it BLOCKING. Profile 1 needs a concrete genesis set
   before the first run, and review 3 still changes it (T4: the first version of the range policy is part of
   the genesis). I chose B because a synthetic set is assigned work and has no open decision that I found.
5. **E6 and B2, design or law.** If the lawyer says that an open-part field must be erasable, the record
   format changes. That is possible while no real data exists.
6. **The governance criteria (E4).** I did not read the governance framework `0.3.*`. I cannot say if the
   graduation criteria there are measurable.
7. **The number of vendors.** The task said 26. The table has 27.
