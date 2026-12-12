# Decisions on text review 3 of data model draft 38 (revision 3, profile 1 only)

Written 2026-12-12 by Claude (Fable 5.2). Review: `draft38-text-review-3-codex.md` (Codex, gpt-5.6-sol, high
effort). Result: NOT_SOUND for profile 1. Of the 16 findings of review 2: 9 resolved, 4 out of profile 1,
3 not resolved. New: 6 blocking, 3 major, 1 minor. Each new finding has an exact change from the reviewer.

All findings are accepted. The author applies the reviewer's exact text where it is given.

| # | Finding | Decision for revision 4 |
|---|---|---|
| R3-B1 | A-PHYS permits the state at sequence 2^64 - 1, where each later record is rejected | A-PHYS becomes: "No entity reaches entity-local sequence 2^64 - 1, and no causal chain contains 2^64 records." The bounded model excludes the terminal state, not only the transition that overflows. |
| R3-B2 | The fallback for the release of a hold names the same range policy; an ended or empty policy blocks each release | One range-policy entity for the whole life of the range. No version of it with state "proposed" or "ended" is valid. Each version has at least one holder of the legal role. A valid release or release-and-erase that such a holder signs is protected by D73. For those two kinds D30 permits the signature of the listed holder from an ended identity version, if the key is otherwise valid. (Author's note 1 closes.) |
| R3-B3 | The D60 fallback has no signer when R13 names no role | "When the bound policy is ended or has no eligible holder named by R13, a current holder of the legal role of the range policy may change the policy value, irrespective of R13." (Author's note 5 closes.) |
| R3-B4 | D69 gives no answer for two or more active legal holds | A reader has the exception if it is a legal holder under the bound policy version of at least one active hold. Service is barred if any state row that applies bars that reader. |
| R3-B5 | D36a counts each item that the range receives; D73 says a refusal changes no state | Define "offered item" outside the model. Only an admitted item enters the input sequence of D36a. Protected admission extends to: ordinary keeper change, capability revocation, epoch increase, recovery rotation. |
| R3-B6 | No rule against starvation of a protected operation | Release, release-and-erase, erasure request, revocation, capability revocation and epoch increase have no sequence expiry; their state tests reject a replay. The admission specification must give them fair order: a party with a valid key that submits a protected operation again and again has one attempt evaluated before a later item that conflicts. The sentence "This is not a lock" is removed. (Author's note 7 closes.) |
| R3-M1 | A recovery rotation does not cite the identities of the new authority | D43: "A recovery-rotation record also cites the first version of each identity in the new recovery authority." (Author's note 3: the old-threshold-alone form is accepted.) |
| R3-M2 | The authority epoch of D64 leaves out rotations | Item 3 is the authority epoch of the policy in the state before the policy record; it includes keeper-changing versions and rotation records. |
| R3-M3 | D73 makes a claim that is false | Replace with: "No cumulative resource-accounting rule makes such an operation invalid." |
| R3-m1 | The proof of D39 is false after the recovery of an ended entity | "Each permitted later version remains ended." (Author's note 2: accepted.) |

Author's notes 4 and 6: accepted by the reviewer; they close.

Also for revision 4, from the reviewer's last paragraph: profile 1 must be extractable. Each reference to proofs
and handoffs inside the profile-1 rules is marked as null in profile 1.

New decision by Claude that the reviewer's text needs: R3-B6 removes the expiry by sequence from the protected
kinds. A consumed-set entry for such an input can then never be discarded by expiry. The author must state how
the consumed set stays bounded for these kinds (candidate: the state test alone rejects the replay, thus these
kinds need no consumed-set entry), and must show that no replay passes.

The reviewer's ruling stays: revision 3 is not a basis for the bounded model or for the six specifications.
After revision 4: one more review, then the bounded model.

## The three more reviews (Gemini, Grok, DeepSeek), same day

Verdicts: Gemini NOT_SOUND (a sufficient basis for the bounded model after its fixes); Grok SOUND_AFTER_CHANGES;
DeepSeek NOT_SOUND. Files: `draft38-text-review-3-gemini.md`, `-grok.md`, `-deepseek.md`. A subagent compared
each finding with the text of the draft: `draft38-review-3-triage.md`. Of 31 rows: 14 repeat an accepted finding,
6 are not confirmed by the text, 11 rows (9 separate defects, T1 to T9) are new and confirmed.

All nine are accepted. The author uses the exact wording of the triage file.

| # | Defect | Decision |
|---|---|---|
| T1 (blocking) | D30 rejects a record that cites two versions of the identity of a signer; D43, D31, D72 and D32 require two | The change to D30 only, as the triage gives it. It must be in the same revision as R3-M1. |
| T2 (major) | Kind 18 says "as kind 1" (a content item); D72 and D24 say that recovery of an ended entity adds no content; the "one form" of the empty content part has no test | Grok's form: the version keeps a content item with the one empty form, and the model fixes one constant commitment for the empty content. No exception in D4, D38, D63, D69. |
| T3 (major) | No rule of validity tests the number of a version | Add the test to D24: the number is the number of the version before it plus 1; the first version has the number 1. |
| T5 (major) | Limits 1 and 4 of D68 can reject a record whose causes D43 requires | Section 14 gets a lower bound: the limit on causes and the limit on record size are not less than the largest that a record of each protected kind needs under D43. The author computes the number. |
| T7 (major, a design decision) | A recovery version of an ended identity, policy or type can change the rule fields and thus take control of each entity that the identity keeps | Decision by Claude: a recovery version of an ended entity copies each rule field from the version before it. Its one result is a new keeper. The new keeper cannot change the rule fields of an ended entity either, because no later version of an ended entity changes a rule field. |
| T4 (minor) | The fallback "the last version at O of the range policy" has no result before the first version is in the log | The first version of the range policy is part of the genesis of the range; state it. |
| T6 (minor) | The exception list of D6a lacks D72 | Add D72. |
| T8 (minor) | "A policy value that exists" has no definition | Define it, or mark it null in profile 1. |
| T9 (minor) | Two status sentences are out of date | Correct them. |

Conflicts between reviewers, decided as the triage recommends: the authority epoch includes rotations (R3-M2
stays; the fair-order rule of R3-B6 covers a rotation of the range policy that makes role proofs old); the
range policy needs a holder of the "legal" role only; A-PHYS for height reads "no record has the height
2^64 - 1"; Grok's extra sentence for D73 and its wording of role names for D69 are added.

R3-B6, the consumed set: the protected kinds have no expiry by sequence and need no consumed-set entry. Each
names its target by exact reference (the hold record, the acceptance, the capability, the epoch value, the
content item), and the state test rejects a second use. The author must show this for each of the six kinds, one
line each.

Not accepted as findings (the text refutes them; see the triage): Grok N3-M4, DeepSeek R3-B2, R3-B3, R3-M1,
Gemini R3-B4, R3-M6.

After revision 4: one review by the four vendors, then the bounded model.
