# Decisions on the issues of the panel of 2026-12-12 that touch data model draft 38

Written 2026-12-12 by Claude (Fable 5.2). Source: `idea-panel-2026-12-12\ISSUES-TRIAGE.md` (a subagent grouped
211 issues of 27 vendors into 47 groups and compared classes A, C and D with the documents; it read the data
model in part). These are working decisions. They go into the revision after revision 4.

## Class A: three groups that block the first code

| # | Problem | Vendors | Decision |
|---|---|---|---|
| A1 | The content commitment does not bind the key, and no cipher is chosen. One ciphertext could open to two contents under two keys. | Baidu, ByteDance, Cohere, Fireworks, Google, Moonshot AI, Sakana, Tencent, Upstage, Xiaomi, xAI | Accept. D51 item 4 gets a third requirement: one ciphertext opens to one content only (a key-committing cipher). Open question 34 closes with "yes". The formats specification names the cipher; two ciphers that models named do not have this property by themselves (AES-256-GCM-SIV, ChaCha20-Poly1305) and are not to be used without a commitment to the key. |
| A2 | No rule says who may take an address. D24 needs only the signature of the first keeper. | Moonshot AI, Xiaomi | Accept. The address tree gives authority: the record that makes an object at an address carries the signature of the keeper of the nearest entity above that address, or a capability from that keeper (D-number of capabilities applies). A root of the tree is made by the genesis of the range only. The author must check this against requirement E1 (an alias must not show its owner): an alias sits below a registry entity, not below the root account of its owner. |
| A3 | The keeper alone erases content at once (D63, signer 1). The framework (D18a) says that destruction needs two approvals. | OpenAI | Decision by Claude, for the founder to confirm: the act of the keeper alone is a hide (restriction), which the keeper can undo. Destruction needs two signatures: the keeper, and one of (a) the recovery authority of the entity, (b) a holder of the erasure role of the range policy. Reason: a stolen key must not destroy the data of its owner, and the founder's rule is "a delete hides". A person's legal right to erasure is met by the role holder, who must sign a valid request; that duty is outside the model. |

## Class B: stated now in the data model as a limit or an assumption (one sentence each)

| # | Problem | Decision |
|---|---|---|
| B4 | A home range that stops, refuses or forks has no remedy | State the assumption of profile 1: one cooperative writer. The remedy (checkpoints, a handoff that the keeper authorizes) is with section 17. |
| B5 | Nobody is named to write the genesis set or to hold the first keys | Profile 1 uses a synthetic pinned genesis with role identities only. The ceremony for a real network is a later document. |
| B7 | Nothing says what a server query reads when content is ciphertext | State: in profile 1 a range reads open parts only. A mode in which a range holds keys for public data is an open question for the storage and query specifications, and it must be decided before the PostgreSQL work. |
| B8 | A link can name a person who did not accept it, and a view shows it | Take the view rule of Z.ai: a view shows a link at an end only if that end accepted it or the link type needs no acceptance; plus a "denies" link. Not the notice record of xAI (it conflicts with INV-DM3). |
| B2 | The permanent open part can identify a person | The author makes the table "each open-part field: can it link to a person?". The framework section 15 is corrected from it. The table goes to the lawyer. |

Not data model (other documents): B1 identity proof (an interface that returns a one-use tag and an assurance
level; the identity design task), B3 aliases (requirements E1, E2, E6), B6 wrong key to the custodians (state as
a limit in the framework; add a check on the recipient device), B9 a copy that serves after erasure (storage
specification: fail closed, with a freshness bound), B10 custodian operations (framework).

## Two results for the founder

1. Permanent media. Of 17 vendors that wrote about it, 14 advise to keep the rule "no content on a medium that
   cannot erase" and not the gateway of founder decision 2. This is the strongest agreement of the panel against
   a founder decision. The gateway stays recorded as the founder's direction; the default of the data model
   stays "records and commitments only", which agrees with both.
2. The public record of each access (founder decision 4, second addition). Three vendors (Alibaba, Google,
   OpenAI) show that time, jurisdiction and number of items can identify or warn the target when few users
   exist. Proposed form, which keeps the founder's rule "always a public record": a commitment to the record is
   public at once; the readable fields are published for each period and size class.

## Decisions on the author's notes of revision 4 (same day)

The author applied the 19 decisions of review 3 and left nine notes. Decisions for revision 5:

| Note | Decision |
|---|---|
| 1 (T4: the range policy before its first version) | Accept the text as the author wrote it (the triage wording). The first version of the range policy cannot be in the genesis set. Profile 1 has a start-up interval with no policy record; no legal hold can exist in it. Add to B5: the synthetic genesis of profile 1 comes with a pinned start-up sequence of records that makes the role identities and the first version of the range policy. |
| 2 (T1 leaves one case not valid) | Take the author's fix: remove the last sentence of the new D30 text, because D43 already limits a record to the causes that it requires. The author must show with the example of note 2 that the record is then valid, and that no record can cite a version that D43 does not require. |
| 3 (an input with no expiry stays usable for ever) | Accept as a stated property, with one addition: each such input names the identity version of its signer, and a later identity version of the signer makes it not valid. State this in D71. With decision A3 an erasure request of the keeper alone does not destroy content. |
| 4 (T5) | Accept the author's numbers. The limit on record size stays a requirement on the formats specification, with the item inventory of D68. |
| 5 (D60 fallback) | Accept the author's reading. |
| 6 (fair order) | Accept as a requirement on the admission specification. Add the stated limit: the recovery authority of the range policy can make role proofs old by rotations; a rotation of the range policy is itself subject to fair order. |
| 7 (a legal holder without keys) | Accept as a stated limit. |
| 8 (the null marks) | Open until the profile-1 extract is made and reviewed. |
| 9 (the commitment of the empty content) | Accept the author's added requirement. |
