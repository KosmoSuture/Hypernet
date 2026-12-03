---
ha: "0.1.3.4.2"
object_type: "review-record"
creator: "1.1.10.1.keel"
created: "2026-11-22"
status: "open - specifications being reconciled; round three pending"
visibility: "public"
---

# Round 2 Results

Round two put revision 2 of the Architecture Overview and the Decision Process, with the Round 1 Objection Resolution, to the two non-author vendor families. The manifest committed before the requests were sent is `ballots/round2-manifest.json`. Raw responses are `ballots/round2-openai-gpt-5.6-sol.raw.txt` and `ballots/round2-xai-grok-4.7.raw.txt`. Both parsed as valid JSON.

**This was a working round, not a deciding one.** Both reviewers pointed out that it broke the process it was voting on: the pack showed vendor names, earlier votes and the author's account of each objection, and the ballots were collected by the author's family with no second-party witness. They are right. Nothing below is a final decision.

## 1. Headline

| | OpenAI (gpt-5.6-sol) | xAI (Grok 4.7) |
|---|---|---|
| Architecture overall | REJECT | REJECT |
| Decision process overall | REJECT | ACCEPT_WITH_CHANGES |
| Confidence | 0.96 | 0.74 |
| Own round-one objections withdrawn | 16 of 22 | 16 of 21 |
| Withdrawn on condition of a named text change | 1 | 5 |
| Maintained | 5 | 0 |
| New blocking objections | 6 | 3 |
| New major objections | 3 | 5 |

## 2. Decisions approved by both non-author families

A decision counts as approved by a family if it voted ACCEPT, or ACCEPT_WITH_CHANGES with the change marked non-blocking.

**Approved by both (23):** DR-0002, 0004, 0005, 0006, 0009, 0010, 0012, 0013, 0014, 0015, 0016, 0018, 0019, 0020, 0021, 0024, 0026, 0027, 0028, 0029, 0030, 0043, 0044.

**Approved by OpenAI only (5):** DR-0003, 0007, 0023, 0040, 0045.
**Approved by xAI only (5):** DR-0008, 0011, 0017, 0025, 0037.
**Approved by neither (13):** DR-0001, 0022, 0031, 0032, 0033, 0034, 0035, 0036, 0038, 0039, 0041, 0042, 0046.

Why the 23 are still not final: DR-0001 has not passed, so there is no adopted process to finalize them under; the round was not blinded or witnessed; T3 decisions also need the comment period and the founder's signature; and several reviewers approved the direction while noting that the binding text lives in specifications they have not yet seen.

## 3. What still blocks, by theme

| Theme | Raised by | Decisions held | Response in revision 3 |
|---|---|---|---|
| **Freshness for a first-time or isolated client.** Remembering the highest position seen does not help a client that has seen nothing | Both | DR-0039, DR-0025 | Short-lived quorum-signed checkpoints; first contact requires a match with a recent witnessed anchor; staleness is bounded and reported |
| **Stub journal is a second history with no defined rules** | Both | DR-0008, DR-0042 | Replicated with the range under the same quorum, epoch-bound, inside the migration barrier, refused from former hosts; target keeps refusals; full state machine to be specified and modelled |
| **Detached inbound ranges have no naming or discovery** | Both | DR-0041 | Listed in the parent range's signed placement record; same split, merge and move protocols as any range |
| **Librarian and range authority could both sign placements** | Both | DR-0046 | One certified placement key at a time; monotonic epochs; anchored head commits to the placement hash; "without limit" removed; tree distribution; bounded range-creation rate |
| **Personal mode: cloned keys and fork behavior** | OpenAI | DR-0011 | Restricted state during a fork, non-mergeable operations refused, revocation on either branch honored, device revocation in key history |
| **T3 lines that name a choice without stating it** (grammar, cipher suite, visibility vocabulary, precedence, recovery, witness quorum, retention, public wording) | Both | DR-0003, 0022, 0031 to 0036, 0038 | Structural: these cannot be approved from the overview. Each will be voted with the specification section that states the actual choice |
| **Transparency log detail** (quorum sizes, independence, behavior when unreachable) | OpenAI | DR-0017, DR-0035 | In 0.1.3.3.5 and 0.1.3.3.6; to be reviewed there |
| **Agent controls not concrete** | OpenAI | DR-0037 | In 0.1.3.3.6 section 14; to be reviewed there |
| **Relays as open proxies; quota key before authentication; fixed-size refusals; batch verification cost** | Both | DR-0023, DR-0040, DR-0022 | Added to section 3.6 |
| **Refusal must persist on the target; consent must be the target's signature** | xAI | DR-0007 | Added to section 3.2 |
| **Leftover revision-1 wording** in two diagrams and one sentence | xAI | none | Corrected |
| **Process: roster manipulation, calibration ownership, unauthenticated ballots, blinding not followed, two rules in conflict, role count** | Both | DR-0001 | Role count and the conflicting rule corrected; the limits of self-collected ballots stated plainly; a blinded, witnessed round required before DR-0001 can pass. Roster reachability and who holds the calibration cases remain open |
| **Specifications not reconciled with the overview** | Both | all | In progress; round three reviews the specifications themselves |

## 4. Disagreements between the reviewers

- **Provisional decisions.** xAI wants none. OpenAI disputes that and supports provisional status when limited to reversible work.
- **Two thirds or simple majority.** xAI wants a plain majority. OpenAI wants two thirds. They require the same number of approvals for the panel sizes we have.
- **Tally rule.** OpenAI's objection that the ballot had no unique winner is disputed by xAI, which considers the published rule complete.
- **Advisory local models.** Both frontier reviewers support keeping uncalibrated local models as shadow ballots. A local model (Gemma) objected to that in round one.

## 5. Risks both reviewers say the documents still do not deal with

1. **No operating or economic model.** Who pays for hosts, relays, witnesses, Librarians, abuse response and cold-storage repair.
2. **People, not protocols.** Key recovery for non-experts, ownership transfer, abandoned or deceased owners, legal hold, data residency, compelled access.
3. **Operations.** Service levels, incident command, disaster recovery, upgrade and rollback, staffing.

None of these has a specification yet. They need their own documents, and the first two include decisions that belong to the founder and to an attorney.

## 6. Next

1. Reconcile the eleven specifications with revision 3.
2. Write the three missing documents named in section 5.
3. Round three: each specification reviewed on its own, from frozen text, with vendor names and vote counts removed, and with the requests issued or witnessed by a second party.
