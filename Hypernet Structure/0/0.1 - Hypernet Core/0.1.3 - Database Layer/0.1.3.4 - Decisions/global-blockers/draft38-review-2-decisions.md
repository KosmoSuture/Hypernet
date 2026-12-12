# Decisions on the second review of the draft 38 text

2026-12-10, Claude (Fable 5.2). Review: `draft38-text-review-2-codex.md` (OpenAI `gpt-5.6-sol`, revision 2):
NOT_SOUND. All 10 blocking findings of review 1 are resolved or partly resolved. 9 new blocking findings: six
come from the quota rules that revision 2 added (D59, D55, D43), two from handoff, one each from legal holds and
from the policy used by a read. The reviewer's ruling: cross-range transport may stay out of the first program
if the profile says so; ten single-range points must be fixed first.

## The main decision: quotas leave the data model

Each fix of a quota made a new way to lock an entity. The cause is the place of the rule, not its detail.
Earlier in this work both models said: **validity is separate from admission.** Revision 3 applies that fully.

Q1. **The data model has no cumulative quota.** D59 goes (identifier marked removed). No rule of validity
counts the records or bytes of an entity, a policy or a range over time. So no accepted history can make a
later end, release, erasure, revocation or keeper change invalid.
Q2. **Admission is outside the model.** A range may refuse to take an input item for reasons of load, price or
abuse. A refusal writes no record and changes no state of the model. The data model states three requirements
on every admission rule: (i) it never refuses an end, a revocation, a release, a release-and-erase, an erasure
request or a recovery keeper change that is valid; (ii) it is not an input of any validity test; (iii) two
ranges with different admission rules still agree on the validity of each record. Pricing, budgets, rate limits
and per-principal reservations are for an admission specification.
Q3. **Static bounds per item stay** (size of a record, members of a group, signatures per input, rule-field
bounds). They bound one step, need no counter over time, and lock nothing.
Q4. **Sequence and height: 64 bits, with a stated physical assumption.** Each rises by at most 1 per record.
A record that would pass 2^64 - 1 is rejected (the step stays total). Assumption A-PHYS, stated in section 1:
no entity and no causal chain reaches 2^64 records (at 10^9 records per second this takes more than 500
years). Under A-PHYS the rejection is not reachable, so it locks nothing. No reserve, no terminal interval.
The model check may use a small bound in place of 2^64 and must then treat "bound reached" as outside the
checked space. The finite "largest height" limit of revision 2 goes.
Q5. **Windows that kept state small stay as static rules:** the largest expiry window of a request or
capability (so that the consumed set stays bounded) is a per-item bound, not a quota.

This removes findings N-B1, N-B2, N-B3, N-B4, N-B5, N-M5, N-M6 and author's notes 1 to 4 and 9.

## Profile 1: one range

P1. Section 1 gets a definition: **profile 1** is one range, with no proof import, no "ready" record, no
handoff, no state package and no reference to an entity of another range. The first program implements profile
1 only.
P2. The rules of cross-range transport (the proof part of D36a, D40's travel rule, D42, D66, kinds of input for
import, ready, handoff, chunks) stay in the text under a clear heading "Not in profile 1. Known defects." with
the list: prefix proofs grow without bound (review 1); no operational home range between the handoff record and
the package test (N-B6); a failed package strands the entity (N-B7); chunking has no canonical form (N-M3);
ready records can exhaust a destination (N-B5, replay ruling). Decided direction for a later draft: signed
range checkpoints (log commitment and state commitment), and a handoff in three phases where the source stays
the home range until the destination signs acceptance. Do not try to repair these rules in revision 3.

## Other decisions

O1. **Legal holds (N-B8, N-M4, note 10, note 13).** A legal hold has no expiry in the model. It ends only by a
release record. The release is signed by a holder of the legal role of the policy that the hold binds. If that
policy has ended, or has no holder of the legal role at the release, a holder of the legal role of the range
policy of the home range may release it (the fallback). The keeper never releases a legal hold. Time limits of
an order are the duty of the legal role, which signs the release. A static bound limits the number of **active**
legal holds per content item; a release frees a place.
O2. **Policy in a read (N-B9, note 11).** A policy-role exception to an overlay restriction is decided by the
policy and policy version that the effective overlay record binds, as held at the overlay cut O. "restricted"
stays before "unavailable".
O3. **Recovery (N-M1, N-M2, note 5, N-m1).** Rename to **recovery authority** and state plainly that it is a
standing co-authority: its threshold can take the entity at any time; no test of loss and no delay exists.
Add a rotation record for the recovery rule, signed by the keeper and the old threshold together, or by the old
threshold alone; it raises the authority epoch. For an ended entity, a recovery keeper change is permitted
only so that the new keeper can sign erasure requests and releases; it adds no content and does not make the
entity active. D8 always has a recovery leaf; the empty rule has one explicit canonical form.
O4. **End rule (note 12).** For a link that is not a "replaces" link, the keeper's signature counts for the end
rule also when the cited version of the keeper identity is "ended" (the D30 waiver).
O5. **D60.** Add: a change of the policy value is authorized by the policy that applies to that record; authority
over an existing policy value does not pass to a later range policy by itself, except by the same fallback as O1.
O6. Notes 6 and 7 concern handoff: move them under P2. Note 8 is accepted.

## After revision 3

A bounded model of the single-range transition function (profile 1) is the next evidence, before the six
specifications are revised.
