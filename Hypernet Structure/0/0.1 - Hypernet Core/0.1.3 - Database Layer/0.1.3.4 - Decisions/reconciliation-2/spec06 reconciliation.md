---
ha: "0.1.3.4.5.6"
object_type: "review-record"
creator: "1.1.10.1.keel (delegated agent)"
created: "2026-11-22"
status: "complete"
visibility: "public"
---

# Reconciliation 2: `0.1.3.3.6` Security, Identity and Trust

This record covers the reconciliation of `0.1.3.3.6 Security, Identity and Trust` with the other thirteen design documents after the round-three revisions, following `0.1.3.2 - Process/prompts/reconciliation-brief.md`. Only `0.1.3.3.6` was edited. It is now revision 4.

**How it was done, and its limits.**

- The specification was read in full. The "Changes needed elsewhere" section of all fourteen round-three resolution records was read. Twelve address this specification: spec01, spec02, spec03, spec04, spec05, spec07, spec08, spec09, spec10, spec11, spec12 and spec13. The process record addresses nothing to it, and spec06 is its own.
- The other specifications were read by section and by search, not in full.
- **The other specifications were being reconciled by other agents at the same time.** All but `0.1.3.3.3` and the overview changed while this work was in progress, and `0.1.3.3.2`, `0.1.3.3.4` and `0.1.3.3.5` changed in ways that reversed three findings of this work part way through (the default for a sealed stub's type, the class O enrolment hash in the placement record, and the rule for rotating an anchor binding). The specification was corrected to their later text. Every statement below about another document describes it as it stood at about 02:12 on 2026-11-22. `0.1.3.3.4`, `0.1.3.3.5` and `0.1.3.3.12` were still being written then and had no record of their own.
- Nothing was measured and no model was run. **Everything this revision adds is unreviewed** and is collected in the specification's open item O-15.
- The specification grew. The reason is in section 5.

## 1. Items addressed to this specification

"Adopted" and "declined" are decisions on a mechanism this document owns. "Aligned to owner" means the mechanism is another document's and this text was changed to agree with it and to refer to it.

| # | Source record | Item | Outcome | Section changed | Reason |
|---|---|---|---|---|---|
| 1 | spec01 | INV-28: state the `H_d` formula with the length byte | Aligned to owner | 10.7; 4.2.1 | The formula is `0.1.3.3.1` section 3.2.1. This text now gives it once, by reference, and says every `H("hn/..." \|\| x)` here means it |
| 2 | spec01 | List or reference the new domains of `0.1.3.3.1` | Adopted | 10.7 | The table is now a registry in two parts: tags defined here, and tags defined elsewhere with the one role that may sign each. All domains of `0.1.3.3.1` are in it |
| 3 | spec01 | 6.2: the encoded form of a capability block as carried in an authentication record | Declined for now | 6.2 | The byte format of a token is open item O-10 (a panel vote between two formats). The text says the block is carried exactly as signed and that `0.1.3.3.1` O-7 waits on O-10 |
| 4 | spec01 | Confirm the verb needed for each kind of commit | Adopted | 6.2 | Confirmed as `0.1.3.3.1` section 3.5.3 step 2f has them |
| 5 | spec01 | Confirm that a key-history delegation event is not write authority | Adopted | 6.2 | A `dlg+` event bounds what a sub-principal may be issued. Only a capability chain from the owner authorizes a write |
| 6 | spec01 | 10.1: a version may be signed by a delegate's key with a chain | Aligned to owner | 10.1; INV-23 | Authentication of a version is `0.1.3.3.1` section 3.5. INV-23 said "by a device key" and now admits a delegate under a chain that begins at the owner |
| 7 | spec01 | Adopt the disclosure table of its section 3.3.1; residual schedule lists the final manifest's metadata, names and file identifiers | Adopted | 9; 12.3a; DR-0020 items 2 and 3; residual risk 31 | What a host may learn is owned here. The manifest's metadata is now a row of the leak table and two rows of the residual schedule |
| 8 | spec01 | The stored-byte form of an encrypted segment body | Adopted | 5.1.1; DR-0022 item 14 | Nonce, ciphertext, tag, in that order, and nothing else |
| 9 | spec01 | Section 22: the sealed-manifest question | Adopted | 22, question 18 | Put to the panel. Not proposed as a design |
| 10 | spec02 | New domain strings for links | Adopted in revision 3, kept | 10.7 | Now rows of the registry, by reference to `0.1.3.3.2` |
| 11 | spec02 | The freshness bound on a key-history view | Adopted in revision 3, kept | 4.2.5 | Unchanged |
| 12 | spec02 | "Revoked as compromised" as a key event | Adopted in revision 3, kept | 4.2, 10.9 | Unchanged |
| 13 | spec02 | Verifying an object-level record after the key history ends | Adopted in revision 3, kept | 4.2.6 | Unchanged |
| 14 | spec02 | A sealed stub shows the host the sending zone | Adopted in revision 3, kept | 9, 9.2 | Unchanged |
| 15 | spec03 | The alias design for blinded stubs | Declined | 9.2 item 1 | No alias design exists and none is offered. The form stays withdrawn. `0.1.3.3.2` revision 4 removed it |
| 16 | spec03 | The erasure order that its section 7.4 applies | Adopted | 12.2a step E6 | The log entry that commits the last envelope-set records is that order (its state E0) |
| 17 | spec03 | Confirm that destroying the wrapped-key records of tag `0x40` is the key destruction specified | Adopted, with a limit | 12.2a step E6 | It is the destruction of envelopes on that node. It is not the whole step: unwrapped copies and the root key are destroyed on key-holding nodes and devices |
| 18 | spec04 | The key that signs a cluster-mode `ForkResolve`, and the case where it is implicated | Adopted | 4.2; DR-0034 item 10 | The range authority's principal signing key, under the same rotation-first rule as a personal owner |
| 19 | spec04 | A lease-assignment event for a personal range with no follower | Adopted | 4.2 (`lsa`), 4.2.1, 4.2.2; DR-0034 item 17 | A new key event. The first one in the history for a range and lease number is the only one; never accepted while the log is unreachable |
| 20 | spec04 | The idempotency key is the device or delegate key | Adopted | 6.2 | The signer identity of a write is the device key or the holder key of the last block, never the PID |
| 21 | spec04 | A grant from a personal range takes effect only under a quorum-receipted checkpoint (INV-P12) | Aligned to owner | 6.2; DR-0021 item 10 | Referenced. How a token carries the evidence is part of O-10 |
| 22 | spec04 | Authorization inputs as INV-F3 | Aligned to owner | 6.6; DR-0021 item 10 | Referenced |
| 23 | spec05 | Rotation event: one `cut` in place of `void_after` | Adopted | 4.2, 4.2.4; DR-0034 item 11 | A bounded value in place of a list that grew with the number of ranges. The rule that uses it stays in `0.1.3.3.5` section 3.6 |
| 24 | spec05 | Two activation rules in place of "takes effect at once" | Adopted | 4.2.2; DR-0034 item 6 | Revoking effect at once with no log; authorizing effect on acceptance under INV-33. It agrees with the retiring rotation already in DR-0035 item 5 |
| 25 | spec05 | A new `anchor-binding` event | Adopted | 4.2 (`anb`), 4.2.1; DR-0034 item 16 | Without it the uniqueness of a zone's binding rests on the authority's signature alone |
| 26 | spec05 | A byte format for key events | Adopted in revision 3, extended | 4.2.1 | Kinds 12 to 14 added |
| 27 | spec05 | The salt becomes the `blind` of a zone's anchor binding; three writer roles | Aligned to owner | 10.3, 10.5, 9.1; DR-0035 item 7 | The description of the anchor map is removed and referenced |
| 28 | spec05 | Binding rotation in place of salt rotation | Aligned to owner | 10.3; DR-0035 item 7; O-5 | `0.1.3.3.5` revision 4 took the coalesced rule that revision 3 of this document proposed, applied to a binding. It is referenced there and the numbers are not restated in the body |
| 29 | spec05 | The unanchored rule gains "other than a repair replacement" | Aligned to owner | 10.3; DR-0035 item 5 | The rule is now in the same words in the three documents |
| 30 | spec05 | Seven new domain tags | Adopted | 10.7 | Registered; the `v1` forms they replace are listed as superseded |
| 31 | spec05 | DR-0035 gains the log-time rule and the witness check of every map update | Aligned to owner | DR-0035 item 8 | By reference to its sections 7.2 and 4.7.1 rule A6 |
| 32 | spec05 | Question 17 (anchor writer keys) | Aligned to owner | 22, question 17 | Closed by reference to the three writer roles |
| 33 | spec05 | Section 17: the recovery set and the `resolve` record in a release | Aligned to owner | 17; residual risk 28 | Referenced to `0.1.3.3.5` section 8.5 and `0.1.3.3.13` OP-58 |
| 34 | spec07 | Domain `hn/public-node/v1` | Adopted | 10.7 | Registered |
| 35 | spec07 | The decision flow as at most 8 existence-independent policy lookups | Aligned to owner | 6.6 | Referenced to its section 16.5 rule 2 |
| 36 | spec07 | INV-14: the grid and the distribution requirement | Aligned to owner | 6.5; O-11 | The weaker test this document proposed (55% over 10^5 pairs) is withdrawn in favour of its section 16.6 |
| 37 | spec07 | `cdn.publish` means `publish` from the public index | Aligned to owner | 6.2 | Stated in the verb table by reference |
| 38 | spec07 | 9.1, relay row: what a relay can do | Adopted | 9.1 | Drop, delay, reorder, duplicate, replay, discriminate |
| 39 | spec07 | Agree or disagree with its answer to OE18 | Adopted (agreed) | 6.5 | The distinct stub refusal codes go only to an authenticated sender about its own standing and disclose no existence |
| 40 | spec07 | The new-principal definition (30 days) | Adopted | 4.2.3 | The evidence of age is an inclusion proof of the inception entry under an old witnessed checkpoint. Nothing is added to the log |
| 41 | spec08 | Whether an aggregate or threshold post-quantum signature is adopted | Declined | 13; DR-0022 item 13 | None is standardized as far as this document knows, and home-made cryptography is excluded. The byte cost stays its open item OE7 |
| 42 | spec08 | The padding rule that B-REST-03 defers to | Adopted | new 9.4; DR-0022 item 14; O-14 | A rule is proposed. It is recalled from memory and unmeasured |
| 43 | spec08 | Confirm the list of security mechanisms that get ledger lines | Adopted | 18 | Confirmed, with two more lines asked for: envelope wrapping per recipient, and audit events at key release |
| 44 | spec09 | Adopt or correct model MC | Adopted | 18 | Adopted as written there |
| 45 | spec09 | A format floor beside the suite floor | Aligned to owner | 13; DR-0022 item 3 | Referenced to its section 6.3 |
| 46 | spec09 | The conformance test for the agent mediator | Adopted | 14; DR-0037 item 9 | The eight tests of 14.1 and eight more |
| 47 | spec10 | `cdn.publish` is origins only; `core.rehome` needs evidence; no verb is added | Aligned to owner | 6.2 | The table no longer restates what each stewardship verb permits |
| 48 | spec10 | Retention of the steward log under DR-0036 | Adopted | 11; DR-0036 item 6 | Accepted placement actions are permission events of the branch owner's account |
| 49 | spec11 | Eight domain tags | Adopted, in part | 10.7 | Registered. This document has not reviewed a signer rule for them, and says so |
| 50 | spec11 | Section 9: metering creates no per-reader state | Adopted | 9 | A row of the leak table |
| 51 | spec12 | Domain tags for the control records | Adopted | 10.7 | Registered by reference to its section 1.2 |
| 52 | spec12 | A succession claim as a delayed key-event kind, or admission of claim records to the key transparency log | Adopted | new 4.2.7 (`scl`); DR-0034 item 19 | A key event, because the log then needs no second kind of entry and a claim gets one position in the history. This is the witnessed claim record the task named |
| 53 | spec12 | A plan revocation classed as narrowing | Adopted, with one exception | 4.2.7; DR-0034 item 18 | Narrowing, except while a claim under the plan is pending or disputed, when it would be a cancel without limit |
| 54 | spec12 | A rule for transfer envelopes of class C3 and C4 | Adopted, with a condition | 5.1.1; DR-0018 item 12 | Staged only on the previous owner's devices and class O nodes and released at commit as a logged key release |
| 55 | spec12 | A recipient type for succession envelopes | Adopted | 5.1.1 (type 5); DR-0018 item 13 | For C3 and C4 only by the owner's explicit choice, and stated as an exception to INV-20 |
| 56 | spec12 | Who signs the envelope-set record across a change of owner | Adopted | 5.1.1; DR-0018 item 14 | The owner at the ownership epoch in force |
| 57 | spec12 | The succession machine added to the model of O-1 | Adopted | 18; O-1 | Added to the list. No model exists |
| 58 | spec12 | DR-0034 item 8 can now point to it | Adopted | DR-0034 item 8 | Points to DR-0052 to DR-0054 |
| 59 | spec12 | Section 16: "Removal is a signed tombstone" corrected to the restriction record | Aligned to owner | 16 | The sentence is withdrawn and the section refers to `0.1.3.3.12` |
| 60 | spec13 | Operator roles as capabilities | Adopted | 6.2 | Capabilities issued by the operating organization's principal, with the role in the conditions |
| 61 | spec13 | The approver's device key and its history as what OP-54 verifies | Adopted | 6.2 | Stated |
| 62 | spec13 | A domain tag for the approval object | Adopted | 6.2; 10.7 | `hn/op-approval/v1` |
| 63 | spec13 | AI operator identity suspension as a time-limited, self-expiring event | Declined as a key event | 6.3; DR-0021 item 11 | A key event is permanent, public and signed by the principal's own keys. A suspension is an explicit deny with an expiry, in the new domain `hn/revocation/v1` |
| 64 | spec13 | Section 18: cite OP-50 | Adopted | 18; DR-0038 item 3 | Cited |

Totals: 44 adopted, 4 declined, 16 aligned to owner.

**Items that came from the other reconciliation records, not from round three.** Four reconciliation records named a disagreement with this document that was not in any round-three list.

| Source | Item | Outcome | Section |
|---|---|---|---|
| spec01 reconciliation, item 2 | Per-version segment keys against blocks shared between versions | Adopted: the version in the key derivation and the associated data is the block's origin version | 5.1.1; DR-0018 item 16 |
| spec01 reconciliation, item 9 | Fields of the policy tag | Adopted: the tag is visibility and class only. The C-32 resolution is corrected | 7.3; 21.2 |
| spec02 reconciliation, item 4 | `hn/stub-receipt/v1` against `hn/journal-receipt/v1` | Both registered, with a note that the two owners must settle on one | 10.7 |
| `0.1.3.3.5` open item OI-16 | Dual signatures on delegation and placement records | Not decided. Section 3 below | 22, question 20 |

## 2. Reduced to references

| Was in this specification | Now | Reference |
|---|---|---|
| What each of the thirteen stewardship verbs permits (6.2) | The names, and three rules this document owns | `0.1.3.3.10` section 5.1 |
| The evidence a checker attaches to `LinkActive` and `LinkFailed` (4.2) | One clause | `0.1.3.3.2` sections 6.2 and 6.6 |
| A follower's check of a lease takeover (4.2) | One clause | `0.1.3.3.4` section 5.2 |
| The five host-issued refusal records, their fields and effects (9.3) | Their names; the authority rule stays | `0.1.3.3.2` sections 8.1, 9 and 10 |
| The derivation of a sealed stub's identifier (9.2) | The security rule it must meet | `0.1.3.3.2` section 10 |
| Batch trees and inclusion paths (10.2) | Two sentences | `0.1.3.3.1` section 3.5.2; `0.1.3.3.4` section 3 |
| The anchor map: its diagram, the commitment formula, who may update an entry, the salt and its five rotation rules (10.3) | What the logs reveal, who may hold the blind, what a former reader keeps | `0.1.3.3.5` section 4.7 |
| Witness stages and numbers (10.4) | Two statements | `0.1.3.3.5` section 7.7 |
| The link proof, the stub rule, stub and proof sizes (10.6) | The three invariants stay | `0.1.3.3.2` sections 4.4, 4.5 and 6.3; `0.1.3.3.8` |
| The "covers" column for the domain tags that other documents define (10.7) | Tag, signer role, owning section | The owners named in the table |
| The checkpoint structure and all freshness numbers (10.8) | INV-29 and two statements | `0.1.3.3.4` sections 3.2 and 3.5; `0.1.3.3.5` section 4.7.1 |
| The list of writes refused in a forked range (10.9) | One sentence | `0.1.3.3.4` section 5.6 |
| The erasure flowchart (12.2) | Removed; the step table 12.2a says the same | |
| The suite table in the body (13) | A paragraph | DR-0022, in section 23 of this document |
| Edge rules: quotas, amplification, relays, filtering (15) | INV-22 and five requirements | `0.1.3.3.7` section 16; DR-0040 |
| Lawful-request routing, transparency reports, notice and action, the abuse protocol (16) | What an operator can produce and what cannot be scanned | `0.1.3.3.12` sections 7, 9 and 11 |
| The supply-chain control table (17) | Four requirements | `0.1.3.3.9` sections 4.4 and 4.5; `0.1.3.3.13` sections 6 and 7 |
| Early-data rule (5.3) | One sentence | `0.1.3.3.7` section 14.4 |

**Numbers removed because their owner states them:** checkpoint validity, clock tolerance, anchor interval and anchor bound (`0.1.3.3.4`); stub and proof sizes (this document said 90 to 110 bytes for a clear stub, `0.1.3.3.2` says 100 to 125); the sentence that no anonymous response is larger than its request (`0.1.3.3.7` now says at most 3 times). **Numbers changed to the owner's:** the INV-14 test, to `0.1.3.3.7` section 16.6.

Not reduced, on purpose: section 23. The brief requires the decision text to stay exact, so the decisions still state in full what several body sections also say.

## 3. Still disagrees

| # | Subject | This specification | The other document | Who decides |
|---|---|---|---|---|
| 1 | Dual signatures on delegation and placement records | DR-0022 (suite table and item 7): Ed25519 and ML-DSA-65 on every long-lived record, delegations and placement included, from launch | `0.1.3.3.5` section 3.2 and OI-16: one Ed25519 signature per record, with post-quantum protection from the hybrid-signed checkpoint that commits to it; dual signatures would add 33 TB and take a placement record to about 3.9 kB | The panel, under DR-0022. This document's view (question 20): sound for a delegation, which is always checked with its inclusion proof; not shown for a placement record accepted without an anchor proof |
| 2 | Suspension of an AI operator's identity | An explicit deny with an expiry (`hn/revocation/v1`), not a key event (6.3) | `0.1.3.3.13` sections 9.2 and 9.5 speak of suspending an identity and asked for a self-expiring key event | `0.1.3.3.13` to accept the deny or argue for the event |
| 3 | The succession claim | The claim is the `scl` key event, signed in `hn/key-event/v1` and published in the key transparency log (4.2.7) | `0.1.3.3.12` section 1.2 signs it in its own domain `hn/succession-claim/v1`; its sections 4.1 and 4.2, items D13 and D15 and open items LO-3 and LO-5 still say this document provides no claim kind, no narrowing revocation and no envelope rules | `0.1.3.3.12` to take up or reject 4.2.7 and 5.1.1. Its text was written against revision 3 |
| 4 | Succession envelopes for class C3 and C4 | Allowed by the owner's explicit choice; an exception to INV-20 (5.1.1, DR-0018 item 13) | `0.1.3.3.12` section 4.3 does not distinguish classes | The panel (question 19) and the founder |
| 5 | Where a shared block's origin version is carried | The key and associated data use the origin version, so a reference to a shared block must carry it (5.1.1) | `0.1.3.3.1` and `0.1.3.3.3` section 7.1 share blocks by hash and carry no origin version (`0.1.3.3.1` O-14) | `0.1.3.3.1`, for the format |
| 6 | One name for the stub receipt | Registers both | `0.1.3.3.2` section 6.2: `hn/stub-receipt/v1`. `0.1.3.3.4` section 6.3.4: `hn/journal-receipt/v1` | Those two owners |
| 7 | The blinded-source stub | Withdrawn | `0.1.3.3.3` section 2.5.5 still has a row for it and waits on an alias design from this document | `0.1.3.3.3` to remove the row |
| 8 | The lease-assignment event | Defined (`lsa`) | `0.1.3.3.4` section 5.2 and OI-11 still say it is not defined here | `0.1.3.3.4` to update; a lag, not a disagreement of substance |
| 9 | Operator roles | Defined in 6.2 | The spec13 reconciliation record says section 4.5 here does not define them | `0.1.3.3.13` to update; a lag |
| 10 | The node certificate | Signature rule only; fields open (4.6, O-16) | `0.1.3.3.5` section 5.2 says the certificate is specified here and that the per-feature attestations of `0.1.3.3.13` belong in it | This document owes the field table |
| 11 | The principal identifier as a bare 32-byte digest | 4.2.1: the digest without the algorithm tag byte; the suite of the inception event names the algorithm | `0.1.3.3.1` section 3.2 writes every hash as a tag byte and a digest, 33 bytes. `0.1.3.3.5` sizes `child_pid` at 32 | Not decided. Listed in O-13 only by implication; it should be put to the authors of `0.1.3.3.1` and `0.1.3.3.5` |
| 12 | Signer rules for the eight tags of `0.1.3.3.11` | Registered without a signer rule | `0.1.3.3.11` states them | This document to review them |

Closed during this work, and listed so that nobody reopens them from the revision 3 text: the default for a sealed stub's type (`0.1.3.3.2` revision 4 hides it by default, as 9.2 rules); the class O enrolment hash in the placement record (`0.1.3.3.5` revision 4 carries it in `standing_refs`); the coalesced rotation rule (`0.1.3.3.5` revision 4 has it for the binding); the lists of what is accepted and refused while unanchored (`0.1.3.3.4` revision 4 adopts DR-0035 item 5 by reference); the domain of the "target saturated" record (`0.1.3.3.2` confirms it); `cut` and the `anb` event (`0.1.3.3.5` revision 4 refers to them here).

## 4. Changes for the overview

`0.1.3.3.0` was not edited. These are the sentences it should change. Items 1 to 3 were also asked by other records.

1. Section 3.2. "for one link the highest revision wins, and a deletion beats a write of the same revision" should read: "for one link the highest revision wins; there is one statement per revision, and two different statements at one revision are a conflict that hides the link until a higher revision arrives."
2. Section 3.3. In "operations that cannot be merged afterwards, which are grants, revocations, consent, deletions and ownership changes, are refused" remove "revocations," so that it reads "which are grants, new consent, deletions and ownership changes". A revocation is honored at once on both branches.
3. Section 3.3. "Only the range's current placement signer can update its entry." should read: "Each zone has one entry with a leaf per range, and only the keys that entry commits as its writers can update it."
4. Section 3.4. After "Delegation and key changes are published in append-only transparency logs that independent witnesses co-sign." add: "A key event counts only from the key transparency log, which holds one event per principal and number."
5. Section 3.4, diagram. The label "prefix to authority key" should read "prefix to principal identifier".
6. Section 3.5. "Longer offline validity is available only where the owner chooses it, and the trade-off is shown to them." should read: "Longer offline validity is available only where the owner chooses it and only up to a hard maximum that no setting raises, and the trade-off is shown to them."
7. Section 3.5. "No personal data is placed in addresses, logs or unsalted hashes, so nothing guessable survives the key." should read: "No personal content is placed in addresses, logs or unsalted hashes, so nothing guessable survives the key. Addresses, principal identifiers, link references and the metadata of a manifest are identifiers; they remain after erasure and can be personal data."
8. Section 3.5. Add: "A succession claim, like a recovery, is an event in the owner's key history: public, delayed, and cancellable once."
9. Section 3.7. After "permitted regions and host classes, spending limit)" add: "A Librarian's policy on host classes cannot make a host a key-holding node. Only an enrolment signed by the owner's principal does."
10. Register, DR-0018. Add: "wrapped keys are typed envelopes covered by an owner-signed envelope-set record".
11. Register, DR-0019. "scoped and time-limited" should read: "enrolled by the owner's principal for named ranges and at most 90 days".
12. Register, DR-0020. "no personal data in addresses, logs or unsalted hashes" should read "no personal content in addresses, logs or unsalted hashes; identifiers and manifest metadata remain".
13. Register, DR-0034. Should read: "Principal identifiers with a key history that counts only from the key transparency log; recovery defaults, a delay window, and a dispute that no party can prolong for ever".
14. Register, DR-0036. Add: "denials to strangers are counted, not stored".
15. Register, DR-0038. "before external audit" should read "at each stage, tied to a named release and expiring".

## 5. Size of the specification

| | Bytes |
|---|---|
| Before (revision 3) | 228,880 |
| After (revision 4) | 254,643 |

The specification grew by 25,763 bytes. Restatement of other documents' mechanisms was cut by roughly 9,000 bytes, in the sections listed in section 2. Against that, the 44 adopted items and the four later ones added roughly 35,000 bytes. The figures that follow are estimates from a per-section comparison. The largest additions are: three key events and section 4.2.7 (about 5,700); the envelope rules for transfer, succession and shared blocks (about 3,500); the decision-text items that record all of these (about 5,200); the registry of tags that other documents introduced (about 1,800 net of what was removed); the padding rule (about 1,200); and the revision note, new questions and new open items (about 5,500). Almost all of the additions are in mechanisms this document owns, where the brief requires a decision and not a reference.

The largest restatement that remains is inside this document: section 23 states each decision in full and the body states most of it again. That was left, because the brief requires the decision text to stay exact and other documents cite both the body sections and the decision items by number. Removing one or the other is a change for a revision in which the citing documents can be updated together.

## 6. What a reviewer should look at first

Everything below is new, owned by this document, and reviewed by nobody (specification open item O-15).

1. The `scl` event lets a group that is not the principal append to the principal's key history (4.2.7). The recovery event already does. The claim group is committed by a salted hash, so the log can check the signers without the plan being public.
2. A plan revocation is narrowing except during a claim. A holder of stolen signing keys can therefore revoke a plan at once.
3. Succession envelopes for class C3 and C4 are the one case in which such data can be read with no logged key release.
4. Staged transfer envelopes for C3 and C4 never leave the previous owner's key-holding nodes before the commit, which makes the transfer of such data depend on those nodes being reachable afterwards.
5. The origin-version rule for shared blocks needs a field that `0.1.3.3.1` does not have.
6. The padding rule in 9.4 was written from memory.
