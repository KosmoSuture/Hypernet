---
ha: "0.1.3.4.1"
object_type: "review-record"
creator: "1.1.10.1.keel"
created: "2026-11-22"
status: "open - round two pending"
visibility: "public"
---

# Round 1 Objection Resolution

This records every objection raised in the first review round and what was done about it. The Author (Anthropic family) wrote the resolutions. Under the process, **the Author cannot close a blocking objection**: each one stays open until the reviewer who raised it withdraws it in round two, or two non-author families record that the answer holds.

## 1. What was reviewed

| Document | Revision | SHA-256 |
|---|---|---|
| 0.1.3.3.0 Architecture Overview | 1 | `d4a44fb0fad112055c6294a0030c55c3e9e92401feaebdfb7aaa6bc293b191f7` |
| 0.1.3.2.0 Decision Process and AI Governance | 1 | `1d4f4b78e8a5c7df0eb0d3aeb9183af0de6e7c507fa8e85ea92b432619e9b460` |

The exact texts are in `snapshots/`. Raw responses are in `ballots/`. Prompts are in `0.1.3.2 - Process/prompts/`.

## 2. Ballots received

| Reviewer | Family | Document | Result | Provenance |
|---|---|---|---|---|
| gpt-5.6-sol | OpenAI | Overview | **REJECT**, confidence 0.95; 10 blocking, 2 major | self-collected |
| gpt-5.6-sol (attempt 2) | OpenAI | Process | **ACCEPT_WITH_CHANGES** above NONE; as-written rejected; 5 blocking, 5 major | self-collected |
| gpt-5.6-terra | OpenAI | Process | invalid: could not open the files | self-collected |
| gpt-5.6-sol (attempt 1) | OpenAI | Process | invalid: sandbox could not open the files | self-collected |
| Grok 4.7 (attempt 1) | xAI | Overview | **REJECT**, confidence 0.76; 6 blocking, 7 major, 1 minor. Finished late after being presumed failed; JSON has a syntax error, read by hand | self-collected, unparsed |
| Grok 4.7 (attempt 1) | xAI | Process | invalid: tried to use tools in a headless run and stopped | self-collected |
| Grok 4.7 (attempt 2) | xAI | Process | **ACCEPT_WITH_CHANGES** above NONE; as-written rejected; 4 blocking, 3 major | self-collected |
| gemma-3-4b | Google (local, advisory) | Process | accept with changes; 1 blocking, 1 major, 1 minor | self-collected |
| qwen3:8b | Qwen (local, advisory) | Process | accept with changes; 1 blocking, 1 major, 1 minor | self-collected |
| qwen3.5-9b | Qwen (local, advisory) | Process | invalid: empty output twice | self-collected |

All ballots in this round were collected by the Author's family with no second-party witness. That is the weakness OpenAI objection P-O3 describes, and it applies to this very record. Anyone can re-run the prompts against the same models to check.

Process failures in this round, recorded so they are not repeated: three reviews failed because the reviewer was told to read files it could not open. From round two on, the full text is supplied inside the request.

## 3. Architecture Overview: OpenAI objections

| ID | Severity | Objection, in short | Resolution in revision 2 | Where |
|---|---|---|---|---|
| O1 | BLOCKING | Stubs cannot be rebuilt or authenticated: no global index, so a target cannot find its sources; unsigned stubs can be forged | Accepted. The claim "always rebuildable" was wrong and is removed. Every stub carries a signed link proof checked on acceptance. Stubs are durable replicated state. Repair is source-driven from a per-range index of cross-range links | 3.1, 3.2; DR-0006, DR-0007, DR-0008 |
| O2 | BLOCKING | Migration can lose an acknowledged write; no defined interaction with in-flight link writes | Accepted. Cutover is a committed barrier position; the new host confirms it holds everything up to the barrier, including pending link work, before the placement record is signed. To be formally modelled | 5.3; DR-0045 |
| O3 | BLOCKING | A popular target is an unshardable write hotspot | Accepted. Detached inbound ranges split a hub object's stubs across independently placed ranges; per-source and per-target quotas. Read load is handled by elastic replication | 3.2, 3.7; DR-0041, DR-0046 |
| O4 | BLOCKING | The maps are not small at the stated scale; cache-hit rate is asserted | Accepted. "Small" is removed. The maps are partitioned along the address hierarchy with bounded client state; the cache figure is labelled a target; miss load is stated and sized in 0.1.3.3.5 | 3.4; DR-0016 |
| O5 | BLOCKING | A valid signature does not prove currency; a host or CDN can replay old state | Accepted. Reads carry a signed range checkpoint; clients keep a highest-seen position; CDN serves content-addressed versions under a short-lived signed pointer | 3.1, 3.3, 5.1; DR-0039, DR-0025 |
| O6 | BLOCKING | "Invisible including existence" is contradicted by resolution, placement and traffic metadata | Accepted. The claim is narrowed to what the API answers, and section 1.2 now states what hosts and observers can still learn | 1.2, 3.5 |
| O7 | BLOCKING | Offline-checkable capabilities cannot also be revoked fast | Accepted. Capabilities are bound to holder, operation, audience and epoch, are short-lived, and the revocation bound is stated; denial overrides grant; the offline trade-off is the owner's choice | 3.5; DR-0021 |
| O8 | BLOCKING | A cloned device or an equivocating authority can create two valid histories | Accepted. Per-device keys, an ordering lease, anchored range heads, same-epoch placement uniqueness, and a fork rule that never discards an acknowledged write | 3.3, 3.4; DR-0011 |
| O9 | BLOCKING | The erasure guarantee is false as stated | Accepted. Erasure is limited to copies the system controls, including derived indexes and backups; no unsalted hashes of personal data; limits stated in 1.2 | 1.2, 3.5; DR-0020 |
| O10 | BLOCKING | The public edge has no abuse-control architecture | Accepted. New section 3.6 | 3.6; DR-0040 |
| O11 | MAJOR | Algorithm agility as a downgrade path; batch verification as a denial-of-service lever | Accepted in the register: a named mandatory suite, signed negotiation, a downgrade floor. Detail is in 0.1.3.3.6 | DR-0022 |
| O12 | MAJOR | The migration test cannot validate the distributed design | Accepted. DR-0029 is now a data-fidelity test only; protocol models, fault-injection simulation and scale tests are separate gates | DR-0029 |

**Items listed as missing.** Threat model, key lifecycle, anti-rollback, metadata privacy, lawful-request handling and supply chain are in 0.1.3.3.6. Consistency contract, backup and restore are in 0.1.3.3.4. Format and protocol evolution are in 0.1.3.3.9 section 6 and 0.1.3.3.7. Still not written anywhere: ownership transfer and abandoned or deceased owners; data residency and legal hold; operational service levels and incident response; a funding model for hosts, relays and witnesses. These are open and are carried into round two.

**Per-decision votes** (OpenAI, revision 1): accept with changes on DR-0002 to DR-0005, DR-0010, DR-0012 to DR-0015, DR-0025 to DR-0028, DR-0030; reject on DR-0006 to DR-0009, DR-0011, DR-0016 to DR-0024, DR-0029. No decision was accepted as written.

## 4. Decision Process: OpenAI objections

| ID | Severity | Objection, in short | Resolution in revision 2 | Where |
|---|---|---|---|---|
| P-O1 | BLOCKING | Not a majority of all AIs; "available" and "eligible" are undefined and can be manipulated | Partly accepted. A frozen, hashed eligibility roster with reachability tests and exclusion reasons; fixed calibration standard; both tallies shown. Family-based voting is flagged as needing the founder's ratification | 3, 9, 12 |
| P-O2 | BLOCKING | Author-family voting contradicts "no self-review" | Accepted. The author's family is recused; the denominator is the eligible non-author families; at least two must approve | 3, 5.3 |
| P-O3 | BLOCKING | Hashes do not prove who produced a ballot or that none were dropped | Accepted as far as possible. Commit-then-reveal manifest, everything stored, honest provenance labels, a second-party witness, public re-ask. No claim of cryptographic proof of authorship | 7.1 |
| P-O4 | BLOCKING | The ranked ballot does not define a unique winner | Accepted. A normative tally algorithm, to be published as a program with test cases | 5.3 |
| P-O5 | BLOCKING | The current panel cannot satisfy independence and objection-closing rules | Accepted. xAI joined as a second non-author family. Closing a blocking objection needs two non-author families; advisory models cannot close | 3, 4, 5.3 |
| P-O6 | MAJOR | Author and Chair control agenda, evidence, tier and objections | Accepted. Non-author families add options and sources before the freeze; any reviewer can raise a tier; the Chair cannot dispose of a blocking objection alone | 2, 4 |
| P-O7 | MAJOR | Calibration and learning can be gamed | Accepted. Held-back registered cases, blind scoring, confidence bound, re-testing; all predictions published | 9 |
| P-O8 | MAJOR | Too heavy; role count wrong; tiers not testable | Accepted. Role count corrected to six; tier examples, batching, escalation, quarterly bypass audit | 2, 4 |
| P-O9 | MAJOR | Provisional decisions and reopening lack defined effect | Accepted. Provisional means reversible work only, with a 30-day re-vote; reopening needs a judgeable prediction and a ruling on dependent work | 3, 5.5 |
| P-O10 | MAJOR | The record cannot reproduce what was asked | Accepted. Prompts, parameters, retries, repairs, parser and tally versions are all stored | 7.1 |

## 5. Decision Process: advisory objections from local models

| Reviewer | Severity | Objection | Resolution |
|---|---|---|---|
| gemma-3-4b | BLOCKING | Keeping local models advisory is too restrictive and loses early detection | Partly accepted. Their objections already count in full, which is where early detection happens. Their ballots are now published as shadow ballots with a second tally. The frontier reviewer argued the opposite way (keep advisory); the conflict is noted |
| gemma-3-4b | MAJOR | The second round with anonymized objections is too complex | Not accepted. The second round is limited and optional, and anonymizing is what counters conformity |
| qwen3:8b | BLOCKING | A 4–1 vote can still override a correct objection | Already the design's intent; the pass rule now says explicitly that an unaddressed blocking objection stops a decision whatever the count |
| qwen3:8b | MAJOR | Unclear what happens to a valid objection from a model whose ballot is not tallied | Accepted. Section 3 now states that advisory objections must be addressed like any other |

## 5a. Architecture Overview: xAI objections

Grok 4.7's first attempt was believed to have failed, but it finished late and returned a full ballot: **REJECT**, confidence 0.76. Per-decision: reject on DR-0003, DR-0007, DR-0011, DR-0020; accept on DR-0012 and DR-0019; accept with changes on the rest. The response has a JSON syntax error near its end, so it was read by hand and is recorded as *unparsed*; the raw text is in `ballots/`.

| ID | Severity | Objection, in short | Resolution in revision 2 | Where |
|---|---|---|---|---|
| G-O1 | BLOCKING | Repair can reinstate a link the target refused; the two checkers can fight forever | Accepted. A signed refusal or withdrawal wins over repair and is stored by the primary; repair never re-sends a refused link; pending and proposed links are invisible to backlink queries | 3.2 |
| G-O2 | BLOCKING | In cluster mode either the host holds the owner's key and can forge, or the write path cannot produce a valid capsule | Accepted. Every entry that changes owner-signed state carries a client-side owner signature, verified before commit; hosts never hold owner keys; cluster mode is crash tolerance inside one trust domain | 3.3 |
| G-O3 | BLOCKING | A former host can keep serving and accepting writes after a move | Accepted. Signed checkpoints name the placement epoch; anchored range heads commit to it; clients refuse older positions | 3.3; DR-0039 |
| G-O4 | BLOCKING | A relay or gateway that ends the encrypted connection can read content and replay capabilities | Accepted. End-to-end authentication of the node key; relays forward blindly; gateways never hold keys; capabilities bound to the end-to-end session | 3.5 |
| G-O5 | BLOCKING | Personal mode loses writes or forks when the phone is off or lost | Accepted. Durable means replicated; lease hand-over from the last replicated position; single-device personal mode without backup is labelled as not durable | 3.3 |
| G-O6 | MAJOR | Proposal flooding makes the victim pay for the attacker's links | Accepted. Hard storage budget for proposals with signed refusals | 3.2 |
| G-O7 | MAJOR | A viral object pins its range; the stub "epoch" is ambiguous | Accepted. Detached inbound ranges on server-class hosts; the stub field is a per-link revision, not the placement epoch | 3.2; DR-0041 |
| G-O8 | BLOCKING | The erasure claim would be a false public commitment | Accepted. Residual schedule with every erasure; the statement to the person is a legal commitment requiring attorney review and a human signature | 3.5; DR-0020 |
| G-O9 | MAJOR | A copied capability works until it expires | Accepted. Holder-key and session binding make a copied token insufficient; the remaining window is stated | 3.5; DR-0021 |
| G-O10 | MAJOR | Sequential addresses and stub counts let anyone take a census | Partly accepted. Identical answers for missing and forbidden; counts hidden without a grant; the claim is narrowed, and what a prefix host learns is stated. Sequential addresses remain | 3.5 |
| G-O11 | MAJOR | The control plane is the global index the design forbids, and witness load may not keep up | Partly accepted. Placement is kept out of the public log, which removes most of the volume. The sizing is in 0.1.3.3.5 and needs the reviewer's check | 3.4 |
| G-O12 | MAJOR | The target's host can invent or alter stubs | Accepted. Stubs are hints; authorization always checks the primary's and the target's signatures | 3.2 |
| G-O13 | MAJOR | A prompt-injected agent with MCP access, and a server-side query endpoint that must hold keys | Accepted. MCP and GQL are last in the rollout, gated on agent controls; private multi-object queries run only where the owner's keys already are | 3.6 |
| G-O14 | MINOR | The migration test would bless the old wildcard token | Accepted. Negative test added | DR-0029 |

## 5b. Decision Process: xAI objections

Grok 4.7 (attempt 2): **ACCEPT_WITH_CHANGES** above NONE; as-written rejected; confidence 0.77.

| ID | Severity | Objection, in short | Resolution in revision 2 |
|---|---|---|---|
| X-O1 | BLOCKING | Two incompatible tallies and no aggregation rule | Accepted. One tally algorithm (5.3). Grok asked for a plain majority and no two-thirds rule; OpenAI asked to keep two thirds. For panels of 2, 3 and 4 non-author families the two rules require the same number of approvals, so revision 2 keeps the OpenAI form and notes the disagreement |
| X-O2 | BLOCKING | A blocking objection could be closed without the objector | Accepted. Only the objector closes it; a maintained objection goes to the founder, not to a panel override |
| X-O3 | BLOCKING | The author's family votes on its own proposal | Accepted. Recused |
| X-O4 | BLOCKING | Hashing does not stop an invented vote | Accepted as far as possible (7.1); a founder signature must point to something outside any model session |
| X-O5 | MAJOR | Heavy process invites tier shopping; a missing role does not stop a pass | Accepted. A missing required role blocks the tally; tier escalation by any reviewer |
| X-O6 | MAJOR | Provisional decisions get built on | Partly accepted. Provisional is limited to reversible work. Grok asked for no provisional status at all |
| X-O7 | MAJOR | The pack was written by the author; round two repeats peer pressure | Partly accepted. Non-author families may add options and sources. Round two shows objections and resolutions, which Grok asked for, but not vote counts |

Not adopted, and why: Grok asked to delete "the strongest model drafts" in favor of a fixed rotation of authors. Rotation of roles is in the process; rotating authorship regardless of capability is left open for round two.

## 5c. A second xAI sample, received after round two went out

The re-run of Grok's overview review (attempt 2) also completed, giving a second independent reading of revision 1: 7 blocking, 5 major. Most of it matches the objections above. It is a second sample from the same family, not a second ballot. Four points are not yet in revision 2 and are queued for revision 3 so that the text under review in round two does not change mid-round:

1. **Consent must be the target's own signature inside the link record.** The primary side must not be able to assert the target's consent. Verifiers and the relationship engine ignore consent that the target did not sign.
2. **The checker never deletes a stub only because the primary could not be reached.** Unreachable is shown as unverified, not treated as gone. Checker work is budgeted per range.
3. **A deletion always beats a delayed write.** Every link change carries a revision, a tombstone with a higher revision wins over a late duplicate, and the lifetime of idempotency records is bounded.
4. **Which prefixes resolve publicly.** Whether private ranges should resolve only for holders of a capability, with uniform padded answers, is an open question for 0.1.3.3.5.

Also raised and still open: resource limits a phone enforces before unpacking a capsule; who may create addresses under a prefix and how a compromised delegator is replaced; whether grants and consent survive a change of owner.

## 6. Added after round one, from the founder

Elastic replication of popular objects under a per-branch Librarian (overview section 3.7, DR-0046, specification 0.1.3.3.10). This was not in revision 1 and has not been reviewed.

## 7. Status

No decision has passed. DR-0001 and the architecture decisions are open. Round two will supply revision 2 of both documents, this record, and the detailed specifications to the non-author families, and ask each to withdraw or maintain its objections and to vote.
