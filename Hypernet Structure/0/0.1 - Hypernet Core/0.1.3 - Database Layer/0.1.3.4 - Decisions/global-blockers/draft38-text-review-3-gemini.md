Adversarial Review of DRAFT 38 REVISION 3 (SHA-256 7d4ee304a106fdac78e5874cba656056b872a08f31b658638bb081c321ca613a).
Scope: Profile 1 only (one range).

=== 1. STATUS OF REVISION-2 FINDINGS ===

N-B1 (quota counters vs INV-DM9): RESOLVED.
Identifier: D59, INV-DM9, D73.
Quote: "D59. (Removed in revision 3; see section 16.) This model has no budget, no quota and no reserve." and INV-DM9: "This model has no counter of records or of bytes over time (D73)."

N-B2 (small largest height locks entities): RESOLVED.
Identifier: Section 1 (A-PHYS), D43, D68 (limit 15).
Quote: "The height is a whole number of 64 bits... A range rejects a record when 1 plus the largest height of its causes is larger than 2^64 - 1... With assumption A-PHYS (section 1), no record gets to that value."

N-B3 (terminal reserve exhaustion / entity-local sequence lock): RESOLVED.
Identifier: Section 1 (A-PHYS), D55, D73.
Quote: "The entity-local sequence is a whole number of 64 bits: from 0 to 2^64 - 1... With assumption A-PHYS (section 1), no entity gets to that value, and the rejection locks no entity. The sequence has no quota and no reserve."

N-B4 (policy account exhaustion blocks releases / erasures): RESOLVED.
Identifier: D59, D68 (limit 16 removed), D73.
Quote: "No rule of validity counts the records or the bytes of an entity, of a policy or of a range over time."

N-B5 (admission account / ready record exhaustion): RESOLVED for admission account; OUT OF PROFILE 1 for "ready" records.
Identifier: D68 (limit 17 removed), D73, Section 1, D36a (kind 15), Section 17.
Quote: "In profile 1, a range rejects each item of the input of the kinds 15, 16, 17 and 19 (D36a)." and Section 17, item 5: "A 'ready' record has no limit."

N-B6 (no operational home range between handoff record and D66 test): OUT OF PROFILE 1.
Identifier: Section 1, D36a (kinds 16, 17, 19), Section 17 (item 2).
Quote: "Between the handoff record and the test of the state package, no range can act as the home range... (N-B6)."

N-B7 (failed state package strands entity / contradicts origin trust): OUT OF PROFILE 1.
Identifier: Section 1, Section 17 (item 3).
Quote: "A state package that fails the test of D66 leaves the entity with no home range that can act... (N-B7)."

N-B8 (legal hold expiry / keeper release / unreleasable holds): PARTLY RESOLVED (NOT RESOLVED for ended range policy; see R3-B1).
Identifier: D62, Author's note 1.
Quote: "A legal hold has no expiry in this model... A legal hold ends only by a release record or a release-and-erase record... The keeper never releases a legal hold." AND "If the range policy is ended, no party releases a legal hold of that range (Author's notes, item 1)."

N-B9 (read uses policy at data cut C instead of overlay cut O): RESOLVED.
Identifier: D69.
Quote: "For a row, a reader is 'a holder of a policy role' when field R12 of the version of the policy that the role proof of an effective overlay record of that row names gives that reader (D64). The policy and its version are those that the record binds, as the range holds them at O."

N-M1 (recovery authority misrepresented as loss-only; no rotation): RESOLVED.
Identifier: Section 2, D72, D36a (kind 21).
Quote: "The recovery authority is a standing co-authority over the entity. Its identities, at the threshold, can take the entity from its keeper in each state, with no act of the keeper." and "The signed input 'recovery rotation' (D72) gives the entity a new recovery authority."

N-M2 (recovery blocked after entity ends, stranding erasure): PARTLY RESOLVED (see R3-M1 on properties and D43 causes).
Identifier: D24, D72.
Quote: "active, proposed, or ended | The same state | change of keeper by recovery" and D72: "For an ended entity, the recovery is limited. The version has the state 'ended', it adds no content, and the entity stays ended (D6)."

N-M3 (state package chunks have no canonical form): OUT OF PROFILE 1.
Identifier: Section 1, Section 17 (item 4).
Quote: "The chunks of a state package have no one form... (N-M3)."

N-M4 (cumulative legal-hold limit locks content item): RESOLVED.
Identifier: D62, D68 (limit 12).
Quote: "The limit counts active legal holds only: a release frees a place."

N-M5 (quota / epoch interaction): RESOLVED.
Identifier: D56, D57, D68 (limit 8 removed), D73.
Quote: "Thus an epoch is never larger than the entity-local sequence, and it has no test of its own: the test of D55 is sufficient."

N-M6 (quota / group / byte accounting): RESOLVED.
Identifier: D59 (removed), D73.
Quote: "This model has no quota, no budget and no counter of records or of bytes over time."

N-m1 (optional recovery leaf in D8): RESOLVED.
Identifier: D8.
Quote: "Item 12 has a leaf for each entity: the empty recovery authority has one explicit form of its bytes, and its leaf is never omitted."

Review-1 PARTLY items carried through revision 2:
- Full-prefix proof growth (Review 1): OUT OF PROFILE 1. Identifier: Section 1 (limit 10, Profile 1), Section 17 (item 1). Quote: "In profile 1, a range rejects each item of the input of the kinds 15, 16, 17 and 19 (D36a)."
- End rule waiver for ended keeper on non-"replaces" links (Note 12 / O4): RESOLVED. Identifier: D30. Quote: "One more case is waived: for a link that is not a 'replaces' link, the one signer of the end rule is the keeper (D25), and the signature of that keeper counts for the end rule also when its cited version is 'ended'."
- Policy authority across policy changes on restrictions (O5): PARTLY RESOLVED (not total when policy value is "none"; see R3-B2). Identifier: D60, D64. Quote: "Authority over a policy value that exists does not pass to a later range policy by itself: a holder under the bound policy changes that value."


=== 2. RULINGS ON THE 7 AUTHOR'S NOTES ===

Note 1 (A range policy that ended, D62, D64): REJECT current text; ACCEPT coordinator's proposal with two required additions so it cannot be bypassed at genesis or by empty roles.
Exact rule to put in D64 and D24:
(a) In D64: "The range policy of a range exists before the range takes its first item: it is a root record with class 'policy' (if D18b permits) or its first version is in the genesis set, OR D18 is extended so the genesis set contains the first version of the range policy of the range. A range rejects each version with the state 'ended' of its range policy (D24). Each version of a range policy is valid only if field R12 gives at least one identity for 'legal', at least one for 'moderation', and at least one for 'appeal'." (Without existence at position 0 and non-empty roles, a range can still start with no policy or transition to a policy version with zero 'legal' holders, which in profile 1 has no fallback.) See R3-B1 for the exact genesis/first-version rule.

Note 2 (Recovery of an ended entity, D72, D24): ACCEPT WITH CHANGE.
Representing recovery of an ended entity as an "ended" -> "ended" version with the empty content part is clean, PROVIDED two defects are fixed: (i) D39 Property 1 says "no version comes after a version 'ended' (D24)", which is now false; (ii) an "ended" -> "ended" version creates a new content item in D36a kind 18 with moderation "pending" and erasure state "present" (even though empty), and invalidates any grant on a "replaces" link or similar if not careful (grants aren't active for ended links anyway, so D39(a) still holds). Fix D39 Property 1 and D43 causes (see R3-M1, R3-M5).

Note 3 (The rotation record, D72): REJECT the omission of the keeper-plus-threshold path's distinction only if keeper consent was meant, wait: O3 said "signed by the keeper and the old threshold together, or by the old threshold alone". Logically, "(A and B) or B" is equivalent to "B". The author is right that requiring B alone accepts every input where B signed, and if the keeper also wants to rotate when recovery is EMPTY, wait: CAN a keeper rotate an empty recovery authority?
LOOK AT D72: "An empty recovery authority has no rotation, because it has no threshold."
Wait: if an entity starts with an empty recovery authority, the keeper can NEVER add a recovery authority! And if a keeper discovers one recovery identity is compromised (below threshold), the keeper CANNOT rotate the recovery authority without the old recovery threshold signing! That is fine if intended by O3 ("signed by the keeper and the old threshold together, or by the old threshold alone"), because both branches in O3 required the old threshold. Therefore, logically `(keeper AND old_threshold) OR old_threshold` === `old_threshold`. ACCEPT Note 3 as written (and note in Section 15 item 49 that keeper alone cannot rotate).

Note 4 (A row with no policy record in D69): ACCEPT.
Using the last version at O of the range policy of the home range when no effective overlay record exists (e.g., keeper-only global restriction, or quarantined/disabled? Wait: quarantined and disabled always have a moderation record; keeper-only global restriction has no policy restriction record) is deterministic and sound—once R3-B1 guarantees the range policy exists at O, or D69 specifies "no holder" if the range policy is absent at O. Add: "If that range policy is absent at O, no reader is a holder of a policy role for that row."

Note 5 (The fallback for a restriction, D60): ACCEPT WITH FIX (see R3-B2).
The condition ("the named version of the bound policy is 'ended', or it gives no holder of a policy role that its field R13 names") is right when a bound policy exists, EXCEPT D60 never defines whether a policy value of "none" has a bound policy! See R3-B2.

Note 6 (The epochs, D56): ACCEPT.
Every rise of `authority_epoch` (kind 3, kind 18, kind 21) and every rise of `acceptance_epoch` (kind 3, kind 8, kind 18) is a record of the entity in D22a, which raises `entity-local sequence` by 1 from 1 (while epochs start at 0). By induction, `0 <= epoch < entity-local sequence <= 2^64 - 1` for every existing entity. No separate 64-bit overflow check on epochs is needed.

Note 7 (A request that is old, D30, D43): ACCEPT WITH CAUTION (see Section 3 below on live-lock / staleness). In the state machine, staleness is not a reachable dead-end state; from every reachable state a valid end/release/erasure input exists. Protocol/admission scheduling handles concurrency.


=== 3. JUDGMENT ON THE ADMISSION DECISION (Q1-Q5), A-PHYS, AND CHECK (l) ===

1. Is it coherent to have no cumulative quota in the model (Q1-Q5)?
YES. Separating deterministic state-transition validity from operational admission/pricing is the right architectural cut. Every cumulative validity quota inside the transition function turns resource exhaustion into permanent state lockouts or cross-node consensus hazards. Static per-item bounds (D68) suffice to keep each single step finite and total, and the expiry window (limit 9) bounds the consumed set and capability table in active state. Requirement D73 (1)-(3) cleanly states what the admission layer must preserve.

2. Does A-PHYS hold as stated?
PARTLY — there is one subtle arithmetic hole in A-PHYS for `height` if groups are large, though still physically unreachable:
In D36b, a group of M members at one position can have member k cite member k-1, raising `height` by M in a single input item (and raising one entity's `entity-local sequence` by M if all M members are versions of the same entity). Even for M = 10^6, 2^64 / 10^6 is 1.8 * 10^13 groups per second-equivalent, still physically unreachable. HOWEVER, wording in Section 1 says: "Each rises by no more than 1 for one record: the sequence for one record of the entity, and the height for one record in a chain of causes." That wording is true per *record* (since each member is a record, D36b), so A-PHYS holds as stated! And for bounded model checking, Section 1 explicitly states: "A bounded model can use a small number in the place of 2^64. It must then treat 'the bound is reached' as outside the checked states." That is exact and sound.

3. Is any lockout still reachable in Profile 1? Check (l) walk-through of every rejection reason for:
- End / cancel (D24)
- Release / release-and-erase (D62)
- Erasure request (D63)
- Revocation / capability revocation / epoch increase (D57, D36)
- Keeper change / recovery keeper change (D31, D72)

Let us test whether ANY rejection reason can become PERMANENT for a party holding valid keys:

Case A — Ended or empty Range Policy (PERMANENT LOCKOUT FOUND -> R3-B1):
If the range policy entity ends (via D24 "end" signed by the range policy's keeper — currently permitted!), then D64 condition 2 ("and it is not 'ended'") is permanently false for the range policy. In Profile 1, the bound policy and fallback policy are both that one range policy. Result:
- NO legal hold can EVER be released (`release` and `release-and-erase` permanently rejected).
- Consequently, any content item with an active legal hold can NEVER be erased (permanently stuck in `present` or `erasure pending`).
- NO dual-role `erasure request` (when keeper keys are lost) can ever succeed.
- NO policy restriction can ever be lifted (stuck at `global`, etc.).
- NO moderation item stuck in `pending`, `quarantined`, or `disabled` can ever reach `clear`.
Even if the range policy is NOT ended, if its keeper publishes a version where R12 has `[]` (empty list) for `legal`, then until the range policy keeper publishes a new version, no legal hold can be released; and if the range policy keeper's keys are lost (with empty recovery), it is permanent!

Case B — Cause count limit `D68 limit 1` on `end`, `cancel`, `change of keeper`, or single records (POTENTIAL PERMANENT LOCKOUT FOUND -> R3-M2):
Look at D68: "No limit of this table stops an end, a release, a release-and-erase, an erasure request, a revocation or a change of keeper of a valid signer, other than a bound on the form of the one item (limits 1 and 4)..."
Wait: for a version or a single record, the party does NOT choose the number of causes — D43 forces the exact set of causes!
Let `MAX_CAUSES` be D68 limit 1. Suppose `MAX_CAUSES` is small (say 4, or in a bounded model 3):
- A `release-and-erase` record (with fallback) MUST cite up to 6 causes by D43: (1) named version of entity, (2) legal-hold record, (3) erasure record, (4) named version of signer identity, (5) named version of bound policy, (6) cited version of range policy (in profile 1 (5)=(6), so 5 causes; if target version != named version? Wait: row "release record" does not list target version, legal-hold record already cites it, so 5 causes). If `MAX_CAUSES < 5`, `release-and-erase` is ALWAYS rejected!
- Worse: a `change of keeper by recovery` (D72) must cite: (1) version before it, (2) first version of new keeper, (3) named version of new keeper, PLUS the named version of EACH recovery identity that signs (up to `threshold`, which can be `MAX_RECOVERY_IDENTITIES`, D68 limit 18). If `threshold + 3 > MAX_CAUSES`, recovery is PERMANENTLY IMPOSSIBLE for that entity!
- Worse: for a "replaces" link, `end` (D28) requires R7 signers (up to `MAX_SIGNERS`). It must cite `1 + R7` causes. If `1 + MAX_SIGNERS > MAX_CAUSES`, ending that link is PERMANENTLY IMPOSSIBLE!
Section 14 mentions bounding role occurrences, R3, R8, R12, and conditions by `MAX_CAUSES`, but FORGETS `MAX_RECOVERY_IDENTITIES + 3 <= MAX_CAUSES` and `MAX_SIGNERS + 2 <= MAX_CAUSES` and `6 <= MAX_CAUSES`!

Case C — Open-part byte limit `D68 limit 4` on `end` or `recovery` (POTENTIAL PERMANENT LOCKOUT -> R3-M2):
Similarly, a version `ended` or a recovery version has no rule fields (Wait: what if the entity being ended IS a link type, a policy, or an identity?!).
LOOK AT D4 and D52:
- R1 (role names of a link type): "Each version of a link type | A list of 1 to the largest number of role names." Even a version with state `"ended"` of a link type MUST carry rule fields R1..R8!
- What if a recovery version (`kind 18`) is made for an identity, policy, or link type? It is a version, so by D4 and D52 it carries rule fields and `threshold + 1` signatures! If `MAX_OPEN_BYTES` (limit 4) can be exceeded by valid rule fields + `threshold + 1` signatures + causes, recovery or `end` of a multi-signer link can be rejected by limit 4! Requiring `MAX_OPEN_BYTES` in 0.1.3.3.1 to be strictly at least the maximum size of any header + identity record + bounded rule fields + `MAX_CAUSES` causes + `MAX_SIGNATURES` signatures eliminates limit 4 as a post-creation lockout completely.

Case D — Keeper's identity has version "ended" with R11 = empty keys `[]` (KNOWN BY DESIGN, check D30):
D52 R11 allows `0` keys! If an identity keeper publishes an `"ended"` version (or `"active"` version!) of its own identity with R11 = `0` keys, D30 waiver says "The key must still be a key in the cited version of the identity of that keeper." With 0 keys in R11, that identity can never sign again (equivalent to key destruction; Section 15 item 11 notes this explicitly). Recovery authority (if non-empty) can still take the entity, and 2 policy holders (`legal`/`safety`) can still erase content. Coherent.

Case E — "Stale request, sign again" loop (Note 7 / adversary interference):
Can an adversary keep a victim's `end`, `release`, `erasure`, `revocation`, or `recovery` request stale forever?
Let us check every actor who can advance causes of a victim's record:
1. For a **single record** signed by the keeper (`erasure request`, `revocation`, `capability revocation`, `epoch increase`):
   - Signatures on single records DO NOT cover causes or height (D30)!
   - The signed input becomes invalid ONLY if:
     (a) `authority_epoch` changes -> only the keeper or the recovery threshold can change `authority_epoch` (D56). An adversary cannot.
     (b) `entity-local sequence` passes `expiry` -> the keeper chooses `expiry = s + W` (`W` = largest window). Who can raise `s`? Capabilities (bounded by capability uses/revocation), policy holders (moderation/restriction/legal hold), or recovery authority. Policy holders and recovery authority are trusted/co-authority roles, not unprivileged adversaries. Even an active capability holder can at most consume `max_uses` before stopping, or if `W >= 1` and admission obeys D73(1) (never refuses valid revocation/erasure/end), the keeper's input enters the log.
     (c) `key-version digest` of the keeper's identity changes -> only the keeper of the keeper-identity (or its recovery authority) can add a version of that identity! No external party can add a version to an identity! (Wait: single records on the keeper's identity do NOT change its named version D6a or its `key-version digest`! Only a *version* of the identity changes D6a!)
2. For a **version** (`end`, `cancel`, `change of keeper by recovery`):
   - Signature covers exact causes (D43): the named version of the entity, and the named version of each signing identity (and for recovery, first+named version of new keeper).
   - Can an external party change the named version of the entity? NO! Only a *version* changes the named version (D6a)! A single record (acceptance, legal hold, moderation, restriction, rotation) does NOT change the named version of the entity!
   - WAIT A SECOND! Check D43 for a version: does a version cite the last single record? NO! "A later version | The version before it".
   - Thus, neither capability holders nor policy holders (adding legal holds, moderations, restrictions) change the causes of an `end`, `cancel`, or `recovery` version! Only someone who can already add a *version* of the entity (the keeper itself, or the recovery authority via kind 18) or a *version* of the signer's identity can make a signed `end` or `recovery` version stale!
   - What about `release` / `release-and-erase`? They are single records! Their signatures do NOT cover causes (D30)! They contain a `role proof` naming a version of the range policy. They become stale ONLY if a new *version* of the range policy is committed (changing D6a of the range policy), or `s` of the target entity exceeds `expiry` (`s + W`), or the signer's identity gets a new *version*. If the target's keeper spams versions of the target entity to push `s > expiry` before `release` lands, `W` (if reasonably sized, e.g. >= 64, plus D73(1) prioritising/never refusing `release`) prevents starvation unless the log sequencer actively censors `release` while admitting `W` keeper versions in between—which is a replication/fairness property for 0.1.3.3.4, not a data-model lockout.
Conclusion on staleness: Remarkably strong! Because single records do not change named versions (D6a) and single-record signatures do not cover causes (D30), unprivileged parties (and even capability holders!) CANNOT invalidate a keeper's signed `end` version, and keeper-spamming of single records/versions only races against the window `W` on policy single records.


=== 4. NEW DEFECTS IN PROFILE 1 ===

---
R3-B1 [BLOCKING] — Range policy can end, be absent at genesis, or drop all role holders, permanently locking legal holds, pending erasures, restrictions, and moderation in Profile 1.
Identifiers: D64, D62, D60, D61, D24, D18, Author's note 1.
Problem:
1. D64 says "The identity of a range gives the exact reference to one entity with the class 'policy' (D18b)." If that policy is not a root record, before its first version is committed in the log, it has NO named version (D6a). Worse, if it IS an ordinary policy entity, its keeper can commit a version with state `"ended"` (D24 row "end"), or a version whose R12 has 0 holders for `"legal"`, `"moderation"`, or `"appeal"` (D52 R12 permits 0 entries).
2. In Profile 1, the bound policy and the fallback policy are the same single range policy. Once that range policy is `"ended"` (or its keeper loses keys while R12 `"legal"` is empty), D64 condition 2 ("and it is not 'ended'") and condition 3 fail forever. Every active legal hold on the range becomes permanently unreleasable, permanently blocking erasure of held content (violating the core right-to-erasure / hold-release liveness invariant).
Exact change:
1. Adopt the coordinator's rule in D64 and D24: "A range has one range policy for its whole life. A range rejects each version of its range policy that has the state 'ended' (D24)."
2. Ensure existence from position 0 and non-emptiness of mandatory roles:
   - Either allow a root record to have class `"policy"` in D18/D18b (currently D18b says "The class of a root type is 'object'" and D18 says "The root records are the first versions of the root types"), OR state in D18 and D64 that the genesis set also contains the version-1 record of each range's range policy (or a root policy record with class `"policy"`, R12, R13).
   - Require in D64 (and D18 for the genesis range policy): "Each version of a range policy is valid only if field R12 of that version gives at least one identity for 'legal' (and, if moderation is used, 'moderation' and 'appeal'), or else state explicitly that R12 of a range policy never has 0 entries for 'legal'." (At minimum, `'legal'` must be non-empty, or holds cannot be released when the policy keeper loses keys.)

---
R3-B2 [BLOCKING] — D60 / D64 policy restriction transition is non-deterministic / ill-defined when changing the policy value from `"none"`, or after setting `"none"`.
Identifiers: D60, D64 (condition 1).
Problem:
Look at D64 condition 1:
"the policy of item 2 is the range policy of the range that adds the record (D50). One exception: ... for a restriction record that changes a policy value that exists, it is the policy that D60 gives"
Now look at D60:
"Each content item has two restriction values: the keeper value and the policy value. Each value is one of 'none', 'local', 'regional' and 'global'... A new content item has the value 'none' for the two."
"A change of the policy value is authorized by the policy that applies to that record: the range policy of the home range at that step, by the role proof (D64). A restriction record that sets the policy value binds that policy. Authority over a policy value that exists does not pass to a later range policy by itself: a holder under the bound policy changes that value."
Two ambiguities break totality/clarity:
1. Every content item ALWAYS has a policy value (initially `"none"`). What does "a policy value that exists" mean? Does `"none"` "exist", or does it mean "a policy value other than 'none'"?
2. Suppose holder H1 sets the policy value from `"none"` -> `"global"` (binding policy P1), and later sets `"global"` -> `"none"`. Does setting `"none"` CLEAR the bound policy, or does `"none"` stay bound to P1? D38 item 8 ("for each content item: the two restriction values (D60)") does NOT even include "the bound policy of the policy restriction value" in the entity state! (Compare D66 item 7 for legal holds, which stores the bound policy, whereas D38 item 8 and D66 item 7 omit the bound policy of a restriction!)
3. In Profile 1, the bound policy is always the one range policy, so the identity of the policy happens to coincide, EXCEPT D38 item 8 is still missing the bound policy if D60 references it, and "a policy value that exists" is undefined English!
Exact change:
1. Replace "a policy value that exists" in D60 and D64 with exact state:
   - In D38 item 8: "the keeper restriction value, the policy restriction value, and, when the policy restriction value is not 'none', the exact reference to the policy that bound it (D60)".
   - In D60 and D64 condition 1: when the policy value before the step is `"none"`, no policy is bound, and the role proof must name the range policy of the home range; setting a value other than `"none"` binds that policy; setting the policy value to `"none"` clears the bound policy; when the policy value before the step is not `"none"`, the role proof must name the bound policy (or the range policy under the fallback).

---
R3-B3 [BLOCKING] — D64 role proof item 3 ("authority epoch of the policy at that version") contradicts D56 / INV-DM9 after any `recovery rotation` on the policy!
Identifiers: D64 (item 3 and condition 4), D56 (item 1), D72, INV-DM9 (item 2).
Problem:
In Revision 3, D56 item 1 and INV-DM9 item 2 were updated so that `authority_epoch` rises BOTH on keeper-change versions AND on `rotation records` (D72, single records):
- D56 item 1: "The authority epoch rises by exactly 1 at each version that changes the keeper (D31, D72), and at each rotation record (D72)."
- INV-DM9 item 2: "the authority epoch is the number of the versions of the policy/entity that change the keeper plus the number of its rotation records."
Now read D64 item 3 and condition 4 (unchanged from Revision 2!):
- D64 item 3: "the authority epoch of the policy at that version: the number of the versions of the policy that change the keeper and whose number is not larger than the number of item 2 (D56)."
- D64 condition 4: "the value of item 3 is the number that item 3 defines, computed from the versions of the policy that the range holds;"
Two defects:
1. Naming/semantic contradiction: D64 calls this number "the authority epoch of the policy at that version (D56)", which is FALSE whenever the policy has had a recovery rotation record (D72)! A signer who reads `authority_epoch` from the policy's state (D38 item 3) and puts it into item 3 of the role proof will have EVERY policy record (release, moderation, erasure, legal hold) REJECTED by D64 condition 4!
2. Even worse: if a policy's recovery authority rotates (or if D64 item 3 was meant to invalidate stale role proofs upon authority epoch rise), counting only versions ignores rotation records; conversely, if item 3 is only counting keeper-change versions up to version V (which is completely redundant once V's `version digest` is already fixed in item 2, because all versions 1..V of the policy are immutable!), item 3 does nothing that item 2's version digest doesn't already fix, EXCEPT confuse implementers into passing `state.authority_epoch` and breaking policy records!
Exact change:
Choose one and make D64 unambiguous:
- Option A (simplest, works in Profile 1 and cross-range): In Profile 1 (and in home range), either remove item 3 from the role proof, OR define it in D64 as `keeper_change_count(V)` (do NOT call it "the authority epoch (D56)"), OR in Profile 1 define it as the actual `authority_epoch` of the policy before the step (D56) — note that cross-range in a later draft, a remote range doesn't hold single records of the policy, which is why Revision 2 counted versions; Section 17 already flags "the authority epoch of a policy in a role proof (D64)" as open for cross-range! If you keep the version-count formula for item 3, rename it "the version-keeper counter of the policy at that version" and explicitly state: "It does not count rotation records, and it is not the authority epoch of D56."

---
R3-B4 [BLOCKING] — Recovery of an entity whose keeper is an unmaterialized root-keeper address fails D72 condition 2 / D6a / D50, OR D6a is undefined when the root-keeper identity has no version.
Identifiers: D6a, D18, D72, D31.
Problem:
Look at D18:
- A root record has an empty recovery authority, and names its keeper as an *address only* `K_addr`, where the identity at `K_addr` initially has NO version in the log.
- Suppose the holder of `K_addr`'s genesis keys creates `K_addr` (version 1 of that identity, with recovery authority `RA` and keeper `K_addr`). That is fine; `K_addr` now has version 1.
- What if `K_addr` has NOT yet created its version 1, and someone tries to act on the root type? Root types have empty recovery authority (D18 condition 3), so D72 condition 1 rejects recovery on the root type before condition 2 is tested. Good!
- NOW check D6a for ANY record on that root type before `K_addr` has version 1:
  D6a says: "If the named version is a root record, the keeper is the identity at the address that the root record gives (D18)."
  What if `K_addr` has NO version yet, and someone submits a version 2 of the root type, or a change of keeper (D31), or a signed input for the root type?
  In D31: "The new keeper is a different identity from the keeper of the entity for this record (D6a)." How is "different identity" tested? By address, or by exact reference (identity digest)? A root record has NO identity digest for its keeper!
  And in D71 test 5: "the signature is a valid signature (D30) of the keeper of the entity for the record (D6a)." D30 says: "An identity with no version gives no valid signature, other than by case 2 [version 1 of `K_addr` itself]." That cleanly rejects signatures when `K_addr` has no version.
  WAIT: what once `K_addr` DOES have version 1, and now someone submits version 2 of the root type (or a single record on the root type, e.g. capability issue or restriction)?
  LOOK AT D6a + D4 + D50:
  - The root type is STILL at version 1 (the root record!).
  - Its named version is the root record, whose header gives the keeper as an ADDRESS ONLY `K_addr` (no identity digest!).
  - Suppose an adversary tried to squat `K_addr`? D18 prevents squatting because only `K_addr`'s genesis keys can make version 1 at `K_addr`.
  - Now `K_addr` (legitimately created, with identity digest `ID_K`) signs version 2 of the root type (`change`, D24)!
  - LOOK AT D24 row "change": "The header names the keeper of the version before it."
  - AND LOOK AT D4: "The keeper in a header is an exact reference (D50). One exception: the header of a root record gives its keeper as an address only (D18)."
  - AND LOOK AT D50: "A second record of the same entity that repeats a reference need not cite the first version of the referenced entity again. An example is a later version whose header names the keeper of the version before it. The first record that made the reference is at or before each closed cut that contains the second record (D38). Thus each range that holds the second record holds the creation proof."
  BOOM! Look at what happens on version 2 of a root type (when keeping the same keeper `K_addr`):
  1. Version 1 of the root type is the root record. It did NOT contain an exact reference to `K_addr`, and it did NOT cite version 1 of `K_addr` (because `K_addr` didn't exist at genesis)!
  2. Version 2 of the root type is NOT a root record, so by D4 its header MUST give `K_addr` as an **exact reference** `(K_addr, ID_K)`!
  3. By D43, what causes MUST version 2 of the root type cite?
     - Row "A later version": the version before it (the root record).
     - Row "A record that has a signature": the named version of `K_addr` (say version 3 of `K_addr`). (In Profile 1, holding version 3 in the log implies version 1 is in the log, so D50 condition 1 holds, PROVIDED D50 condition 4 is satisfied—citing version 3 of `K_addr` satisfies "cites, as a cause, a version of the referenced entity"!)
     - BUT look at D24 row "change": "The header names the keeper of the version before it." And D31: "A version whose header names the keeper of the version before it does not change the keeper." In version 1 (the root record), the header had ONLY an address `K_addr`, NOT `(K_addr, ID_K)`! If "names the keeper of the version before it" compares exact references, it FAILS because the root record has no identity digest `ID_K`!
Exact change:
In D6a, D24 ("change"), and D31: state explicitly: "When the named version (or the version before it) is a root record, its keeper is the entity with class 'identity' at the keeper address in the root record, if a version of that entity exists in the range (and no entity if none exists). In a later version of a root type that does not change the keeper, the header gives the exact reference to that identity, and 'same keeper' / 'different identity' compares against that identity."

---
R3-M1 [MAJOR] — Recovery of an ended entity (`ended` -> `ended`, kind 18) violates D39 Property 1, creates a spurious `"pending"`/`"present"` content item, and has missing/awkward D43 / D63 interactions.
Identifiers: D24, D36a (kind 18), D39 (Property 1), D63, D72.
Problem:
1. D39 Property 1 states: "Reason for (a): no version comes after a version 'ended' (D24). Thus the last version of L at the larger cut is the same version." This is now FALSE because D24 permits `ended -> ended` by recovery! Condition (a) ("does not have the state 'ended'") still stays false because the new version also has state `"ended"`, NOT because the last version is the same version!
2. In D36a, kind 18 says: "As kind 1. Also: the authority epoch rises by 1..." Kind 1 says: "and there is a new content item with the restriction 'none', the moderation 'pending', no legal hold and the erasure state 'present'."
   Wait: D72 condition 6 says that for an ended entity, the recovery version has "the empty content part, in the one form that specification 0.1.3.3.1 gives", and D72 prose claims "it adds no content". Yet kind 18 creates a new content item (say version 5) in state `"present"` with moderation `"pending"`! Then if the new keeper submits an erasure request `"all versions" with N = 5` (or `N = 4`), version 5 is `"present"` so an erasure request is even accepted for version 5 alone, removing "the empty content part"! Worse, in a read (D69), version 5 has moderation `"pending"`, or after erasure `"erased"`. Is "the empty content part" a stored ciphertext with a random value and keys, or a sentinel with zero ciphertext? If it has a fixed "one form" (zero randomness!), then D51 item 4 ("made with a random value that it makes for that content item") and D51's hiding requirement ("a party that holds the content commitment... can not test a guess of the content against it") are VIOLATED by "one form of the empty content part"!
Exact change:
1. Fix D39 Property 1: "Reason for (a): each version that comes after a version 'ended' also has the state 'ended' (D24, D72)."
2. Fix D72 condition 6 and D51: Do NOT say "the one form of the empty content part" (which breaks commitment hiding if deterministic, or contradicts D51 item 4). Either:
   - Option A (cleanest, truly adds no content): For a recovery version when the version before it is `"ended"` (or for ALL keeper-change / recovery versions if desired, or specifically `ended -> ended`), give it a sentinel `no-content` mark in the content-commitment slot, store NO content part, and give it initial erasure state `"erased"` (or no content item); OR
   - Option B: Keep a normal commitment over empty plaintext (encrypted with a fresh per-item key and fresh random value per D51 items 3-4 — NOT "one form of the bytes"!) or else exempt the `empty-content commitment` constant in D51/INV-DM8 and set its initial erasure state in D36a kind 18 (when `ended -> ended`) to `"erased"` and moderation to `"clear"` so no empty content part is stored or moderated. Option A/B2 (constant empty-commitment mark + no stored content part + initial state `"erased"` / `"clear"` when `ended -> ended`) is completely clean and matches D72's statement "adds no content".

---
R3-M2 [MAJOR] — Static bounds `D68 limit 1` (max causes) and `limit 4` (max open-part bytes) can permanently block `end`, `release-and-erase`, and `change of keeper by recovery` unless 0.1.3.3.1 bounds are coupled.
Identifiers: D68 (limits 1, 3, 4, 18), D43, D73, Section 14 (0.1.3.3.1).
Problem:
D68 admits that limits 1 and 4 apply to `end`, `release-and-erase`, `erasure`, `revocation`, and `recovery`. Unlike user-chosen payload size, the causes of a version or single record (D43), the required signatures (D28, D72), and the mandatory rule fields on each version of a link type / policy / identity (D52) are FORCED by the entity's existing state!
- A recovery version (`kind 18`) of an entity with `K` recovery signers requires `K + 3` causes (previous version + first & named version of new keeper + `K` signer versions). If `limit 18 (MAX_RECOVERY) + 3 > limit 1 (MAX_CAUSES)`, recovery is permanently impossible!
- An `end` version of a `"replaces"` link requires up to `R7 + 1` causes (`MAX_SIGNERS + 1`).
- A `release-and-erase` single record requires up to 6 causes (D43).
- An `end` version or `recovery` version of a link type, policy, or identity MUST include rule fields in its open part (D4, D52) plus causes and signatures; if `limit 4 (MAX_OPEN_BYTES)` is smaller than the worst-case valid combination of the per-field bounds (limit 3, limit 18, limit 1), the entity can be created (with 1 cause and 1 signature) and later be UNABLE to `end` or recover (when needing `R7` or `threshold + 1` signatures and causes)!
Exact change:
Add an explicit parameter-consistency requirement to D68 and Section 14 (0.1.3.3.1):
1. `MAX_CAUSES >= max(6, MAX_RECOVERY_IDENTITIES + 3, MAX_SIGNERS + 2)` (in addition to the creation bounds already in Section 14).
2. `MAX_OPEN_BYTES` must be at least the byte length of the largest valid open part constructible within the bounds of D52, `MAX_CAUSES`, and `max(MAX_SIGNERS + 1, MAX_RECOVERY_IDENTITIES + 1)` signatures.
(Also option: on a version with state `"ended"`, allow omitting rule fields R1..R13 since no rule reads R1..R10 or R12..R13 of an ended type/policy, and R11 of an ended identity is only needed if that ended version is used under the D30 waiver.)

---
R3-M3 [MAJOR] — Residual dependencies of Profile-1 rules on Section 17 ("Not in profile 1") and undefined references to D42.
Identifiers: Section 1 (Profile 1), D1, D6a, D21, D30, D36a, D68, INV-DM9, Section 14.
Problem:
Task (4) asks to check whether any Profile-1 rule depends on a rule under Section 17 ("Not in profile 1"). Section 1 lists five phrase-stripping overrides for Profile 1, which catches most cases, but misses several direct dependencies or broken cross-references:
1. **D6a exceptions**: D6a says: "A rule that uses the keeper of the entity for this record (D24, D31, D35, D36, D71, and a signature of a keeper) is satisfied only if the named version is not 'ended'. D42 and D71 give the exceptions." It OMITS **D72**! Both D72 recovery (`kind 18`, `ended -> ended`, which reads "the keeper of the entity for this record (D6a)" in condition 2!) and D72 `recovery rotation` (which explicitly allows an ended entity!) read D6a when the named version IS `"ended"`! As written, D6a makes D72 condition 2 ("the new keeper is a different identity from the keeper of the entity for this record (D6a)") UNSATISFIABLE when the entity is `"ended"`, contradicting D72!
2. **D36a input item 2**: "A request asks the range to add one record that a party made: a version, a 'ready' record, or a handoff record." That is fine because kinds 15 and 16 reject them in Profile 1, BUT look at **D36a state of a range**: "the set of the records, of the envelopes of groups (D36b), of the lists of D42 and of the chunks of the state packages of D66 that it holds". In Profile 1, those sets of D42 lists and D66 chunks are always empty, AND look at **D36c (`absent` condition)**: "the test of a condition uses the state of the range before the group: the records that the range holds, and, for the kind 'absent', each list of D21 and D42 that it holds." Section 1 did not strip "and D42" (empty in Profile 1, harmless if noted).
3. **D22 (first home range of an object)**: "The first home range of an object comes from its address by the rules of specification 0.1.3.3.5. Only that range commits the first version." In Profile 1 ("one range... no reference to an entity of a different range"), what does D22 return? If 0.1.3.3.5 maps some addresses to a *different* range, D22 rejects them; if Profile 1 assumes either 0.1.3.3.5 maps valid local addresses to the one range (and rejects foreign addresses), that works, and is deterministic because "the identity of the range" is part of the range state (D36a). Worth one sentence in Section 1 Profile 1: "In profile 1, specification 0.1.3.3.5 maps an object address to the one range or rejects it."
Exact change:
1. CRITICAL FIX in D6a: Add **D72** to the exceptions in D6a: "D42, D71 and D72 give the exceptions" (specifically, D72 condition 2 reads the keeper of an ended entity to check `new_keeper != old_keeper`, and D72 rotation allows an ended entity).
2. In Section 1 (Profile 1 paragraph): add that in profile 1 the sets of D42 lists and D66 chunks in the state of D36a are empty, and D22 admits only object addresses that resolve to the one range.

---
R3-M4 [MAJOR] — `recovery rotation` (D72 / D71 / D43) can cite duplicate causes or fail D30's "two versions of the identity" rule? Wait — check D43 causes for `recovery rotation`!
Identifiers: D72, D71, D43.
Problem:
Check the causes of a `recovery rotation` single record in D43!
Look at the D43 table for `A single record (each kind)`:
- "The named version of the entity (D6a), and the handoff record... It cites no other cause, other than by the rows below and the row 'A record that has a signature'."
- Look at all rows below `A single record (each kind)` in D43:
  - Acceptance record
  - Capability record
  - Capability-revocation record
  - Revocation record
  - Single record that a holder of a policy role signs
  - Restriction / moderation / legal-hold / erasure record
  - Release record
  - Release-and-erase record
THERE IS NO ROW IN D43 FOR A `ROTATION RECORD`!
Now check D50!
- D50 says: "Each reference that a rule of validity reads is an exact reference. The list is: ... and each identity of a recovery authority (D72)."
- D50 condition 4 says: "A record that gives an exact reference is valid only if all these conditions are true: ... 4. the record cites, as a cause, a version of the referenced entity: its first version, or the version that the row of D43 for that record names."
- A `recovery rotation` record contains the exact references to the **NEW** list of recovery identities! Those new identities do NOT sign the rotation record (the *old* recovery identities sign it)!
- Because D43 has NO row for a rotation record, and D43 says a single record "cites no other cause, other than by the rows below and the row 'A record that has a signature'", the range does NOT cite the first version of each identity in the new recovery authority!
- RESULT: Direct contradiction between D43 ("cites no other cause") and D50 condition 4 ("the record cites, as a cause, a version of the referenced entity")! Every `recovery rotation` that adds a new identity violates either D43 or D50! (And in cross-range later, a closed cut containing the rotation record wouldn't even contain the creation proofs of the new recovery identities!)
Exact change:
Add a row to the table in D43 under `A single record (each kind)`:
`| A rotation record (D72) | Also the first version of each identity of the new recovery authority (D50) |`
(Note: since causes in D43 are a *set*, if a new recovery identity is also one of the old signing recovery identities whose named version is v1, the set contains v1 once; if its named version is v2 > v1, wait: D30 says "A record that cites two versions of the identity of a signature is not valid"!!
HOLD EVERYTHING! LOOK AT THAT INTERACTION IN D30!
Read D30 line by line:
"A record that has a signature cites, as a cause, the named version (D6a) of the identity of each signature (D43). The cited version is the cause that is a version of the entity at the address of that identity. **A record that cites two versions of the identity of a signature is not valid.**"
STOP AND CHECK THIS ACROSS THE ENTIRE DOCUMENT!
What happens when a record BOTH has a signature by identity `I` (at version 2, so it cites `v2` of `I` by D30/D43) AND cites the **first version** (`v1` of `I`) by D50/D43?!
LET US CHECK EVERY SUCH RECORD IN D43:
1. **Change of keeper (D31 / D43)**:
   - D31: The **new keeper** `I` signs the version! Suppose `I` is currently at version 2 (`v2`).
   - D43 row "A change of keeper": "Also **the first version AND the named version** of the new keeper (D6a, D50)"!
   - If the new keeper `I` is at version 2 (`v1 != v2`), D43 REQUIRES the record to cite BOTH `v1` and `v2` of `I`!
   - AND D30 says: **"A record that cites two versions of the identity of a signature is not valid."**
   - CATASTROPHIC CONTRADICTION! Every `change of keeper` (D31) AND every `change of keeper by recovery` (D72) to ANY identity whose current version is >= 2 is **100% INVALID**!
2. **First version of an object or link (D24 / D43)**:
   - The first keeper `I` signs version 1 of the new object! Suppose `I` is at version 2 (`v2`).
   - D43 row "First version of an object": "**The first version** of the first keeper..."
   - D43 row "A record that has a signature": "Also **the named version** of the identity of each signature (`v2`)".
   - The record MUST cite BOTH `v1` and `v2` of `I`!
   - D30 REJECTS IT! **An identity at version >= 2 can NEVER create an object or a link, NEVER become a new keeper, NEVER be in R8 or R12 of a type/policy version it signs, NEVER be in a recovery authority of an entity it creates or rotates!**
WHAT A CATCH! Let me verify this in the text of D30, D43, and D50!
Let's re-read D30:
"A record that has a signature cites, as a cause, the named version (D6a) of the identity of each signature (D43). The cited version is the cause that is a version of the entity at the address of that identity. A record that cites two versions of the identity of a signature is not valid."
Let's re-read D43:
- Row `First version of an object`: "The first version of the first keeper, if the first keeper is not the new entity itself (D50). The first version of each identity of the recovery authority (D72)."
- Row `A change of keeper`: "Also the first version and the named version of the new keeper (D6a, D50)..."
- Row `A change of keeper by recovery`: "Also the first version and the named version of the new keeper (D6a, D50)."
- Row `The first version of a "replaces" link`: "Also ... the first version and the named version of each identity in the list of signers of D32."
- Row `A version whose rule fields give exact references (R3, R8, R12)`: "Also the first version of each entity that such a field names (D50)" — if the keeper of a policy puts itself in R12 and is at v2, it cites v1 (for R12) and v2 (for its signature)!
YES! Every single one of those rows requires citing BOTH `v1` and `v2` whenever `I` is at version `v2 >= 2`, and D30 flatly declares any record citing two versions of a signing identity INVALID!

Promote this to **R3-B5 [BLOCKING]** immediately!

---
R3-B5 [BLOCKING] — Fatal contradiction between D30 ("A record that cites two versions of the identity of a signature is not valid") and D43 / D50 (which require citing BOTH the first version and the named version of a signing identity whenever that identity is at version >= 2).
Identifiers: D30, D43, D50, D31, D32, D72.
Problem:
1. D30 defines "the cited version" of a signature as "the cause that is a version of the entity at the address of that identity. A record that cites two versions of the identity of a signature is not valid."
2. Whenever an identity `I` is at version `k >= 2` (for example after rotating its keys once), its named version is `v_k != v_1`.
3. D43 requires citing `v_k` (row "A record that has a signature") AND ALSO requires citing `v_1` in all of the following cases:
   - `First version of an object` / `First version of a link` where `I` is the first keeper or in the first recovery authority or a participant;
   - `A change of keeper` (D31) and `A change of keeper by recovery` (D72), which explicitly say: "Also the first version and the named version of the new keeper";
   - `The first version of a "replaces" link`, which explicitly says: "the first version and the named version of each identity in the list of signers of D32" (when activated in a group or if a signer is also keeper);
   - Any version of a link type or policy signed by `I` whose R3, R8, or R12 names `I`;
   - A `recovery rotation` (once its missing D43 row is added; see R3-M4) where `I` both signs as an old recovery identity and remains in the new recovery list.
4. Note WHY citing `v_1` in addition to `v_k` is completely unnecessary in D50 anyway! Look at D50's own proof:
   "A range that holds a version of an entity holds the first version of that entity. Reason: the range holds the version with its proof, or the version is in its log. Each later version cites the version before it (D43)."
   And D50 condition 4 already says: "the record cites, as a cause, a version of the referenced entity: its first version, **or the version that the row of D43 for that record names**."
   Citing `v_k` ALREADY transitively includes `v_1` in every closed cut AND uniquely determines `v_k` as the cited version of `I`! And if two roles on the same record cite `v_1` (e.g. R12) and `v_k` (signature), either D43 should cite ONLY `v_k` (since `v_k` already satisfies D50), OR D30 must identify the cited version of a signature by its `key-version digest` (or take the highest-numbered cited version of `I`) instead of forbidding two versions of `I`!
Exact change (do BOTH for defence in depth):
1. In D30: Replace "The cited version is the cause that is a version of the entity at the address of that identity. A record that cites two versions of the identity of a signature is not valid." with:
   "The cited version for a signature is the cause that is a version of the entity at the address of that identity and has the largest version number (which must be the named version of that identity, D6a). A record cites no other version of that identity, except its first version when another row of D43 requires the first version." (Or even simpler: in D43, whenever a record already cites the named version of an entity `E`, omit `v_1` of `E`—and STILL in D30 identify the signature's cited version as the cited version of `I` with the largest number, or matching `key-version digest`, so citing both `v_1` and `v_k` never breaks D30!)
2. In D43:
   - Remove "the first version and" from `A change of keeper`, `A change of keeper by recovery`, and `The first version of a "replaces" link` (citing the named version of an identity already satisfies D50 because every version >= 1 has `v_1` in its causal chain; only when an identity has NO named version in the record—e.g. a non-signing recovery identity or R8/R12 entry—is `v_1` needed).
   - Add the missing row for `A rotation record (D72)`: "Also the first version of each identity of the new recovery authority (D50)."

---
R3-M5 [MAJOR] — Group sequential state (D36b) vs `entity-local sequence` and `height` limits, and D72 recovery / D31 keeper change on self-keeping identities.
Identifiers: D36b, D55, D43, D30.
Problem:
Check two edge cases:
1. In D36b, "The state for the test of member k is the state of the range before the group, with the members 1 to k-1 in its log at the position of the group." When testing member k, its `entity-local sequence` before member k includes any earlier members of the same group for the same entity, so D55 (2^64 - 1 check) is tested per member in sequence. That is total and deterministic.
2. Self-keeping identity ending itself or changing its own keys:
   Suppose identity `I` is its own keeper (`keeper(I) = I`).
   - `I` is at version 1 (active, with key `K1`).
   - `I` submits version 2 of `I` with state `"ended"` (row `end` of D24).
   - What version of `I` is the named version before the step? Version 1 (`active`, key `K1`).
   - `I` cites version 1 (both as "the version before it" and as "the named version of the identity of each signature"). Causes is a set, so `{v1}` is cited once! Its key `K1` signs version 2. Version 1 is `"active"`, so D30 condition 5 passes even without the waiver.
   - Now `I` is `"ended"` at version 2 (assume version 2 kept `K1` in R11). `I` submits an `erasure request` for `I`'s own content (versions 1 and 2). D71 test 5 waives `"the named version of the entity is not 'ended'"` for `erasure request`, and D30 waives `"the cited version is not 'ended'"` for `erasure request` signed by the keeper! Both waivers fire together cleanly, so a self-keeping ended identity CAN erase its own content!
   - What if `I` (ended, self-keeping, with empty R11 in v2, or lost `K1`, and non-empty recovery authority `RA`) uses **recovery (`kind 18`)** to change `I`'s keeper to `J` so `J` can erase `I`'s content?
     Check D72 on `I` when `I` is `"ended"`:
     - Version 3 of `I` has state `"ended"`, header keeper = `J`, recovery mark, acceptance-epoch mark `"raise"`.
     - WAIT A SECOND! `I` is an **identity**! By D4 and D52, EVERY version of an identity has rule field **R11 (keys)**! That is allowed (R11 can be `[]`, empty list of keys, in version 3). D72 says "the content part is the empty content part" (it says nothing forbidding mandatory open-part rule fields R1..R13!). However, D72 prose says: "For an ended entity, the recovery is limited. The version has the state 'ended', it adds no content, and the entity stays ended (D6). Its one result is a new keeper..."
     WAIT: What if `I` is a policy or link type or identity, and during an `ended -> ended` recovery version, the recovery signers change **R11** (giving the ended identity `I` NEW public keys so `I` can now sign under the D30 waiver as keeper of OTHER entities!), or change **R12** of an ended policy?!
     LOOK AT THAT ATTACK / LOOPHOLE!
     1. Identity `I` ended itself at v2 and wiped its keys (`R11 = []`) so `I` could never sign again.
     2. `I` had recovery authority `RA`. `RA` executes `ended -> ended` recovery (`kind 18`) creating version 3 of `I`, AND puts a brand-new public key `K_evil` into R11 of version 3 of `I`!
     3. Now `v3` is the named version of `I`, with state `"ended"` and key `K_evil` in R11! By the D30 waiver, `K_evil` can now transfer keeper (`D31`), cancel, end, or erase EVERY OTHER ENTITY that `I` still kept!
     4. Similarly, on an ended link type or policy, what should R1..R13 be in an `ended -> ended` recovery version (or in ANY keeper-change version D31 / D72)? D31 and D72 never restrict rule fields from being mutated during a keeper change! For active entities, maybe keeper change shouldn't silently mutate type/policy/identity rule fields (or maybe it can, though for a link type with signature rule, keeper + signers sign D31, whereas in D72 recovery of a link type, recovery signers bypass D27!). On an **ended** entity in D72, mutating R1..R13 contradicts "Its one result is a new keeper"!
Exact change:
In D72 condition 6 (for `ended -> ended`, and optionally for all D72 recovery versions): add "and, if the entity has rule fields (D52), the rule fields of the version are equal to the rule fields of the version before it."

---
R3-M6 [MAJOR] — D62 `release-and-erase` cause citation ("and the erasure record that made the erasure state 'erasure pending'") can be ambiguous if two erasure records touched different versions, or let's check if two erasure records can touch the SAME content item!
Identifiers: D62, D63, D43.
Problem:
Let us check whether a single content item `V` can be covered by MORE THAN ONE erasure record!
Suppose entity `E` has versions 1 and 2:
1. Version 1 has a legal hold `H1`. Version 2 has NO legal hold (or also has a legal hold, wait: suppose Version 1 has `H1`, Version 2 is `"present"`).
2. Keeper submits `erasure request` #1 for `"all versions"` up to `N = 1` (or target = Version 1).
   - Version 1 goes from `"present"` -> `"erasure pending"`!
3. Now Keeper submits `erasure request` #2 for `"all versions"` up to `N = 2`!
   - Look at D63's test for `erasure request`: "and one content item of the target or more has the erasure state 'present'."
   - Target of #2 is `{Version 1, Version 2}`! Version 2 has state `"present"`, so `erasure request` #2 IS ACCEPTED!
   - Look at D63's effect table for `erasure request` #2 on Version 1:
     `erasure pending, or erased | Each value | No change | An erasure record does not change this content item`.
   Good! Only `erasure request` #1 actually *changed* Version 1's state to `"erasure pending"`! So "the erasure record that made the erasure state 'erasure pending'" for Version 1 is uniquely `erasure request` #1!
   Verify: Can Version 1 ever leave `"erasure pending"` and re-enter `"erasure pending"`? D63: "No record changes 'erasure pending' back to 'present'." No!
   So there is AT MOST ONE erasure record in the log that transitioned that specific content item from `"present"` to `"erasure pending"`!
   Wait — is this obvious to an implementer of D38 / D66? Look at **D38 item 8**:
   "8. for each content item: the two restriction values (D60), the moderation (D61), the legal-hold set (D62) and the erasure state (D63);"
   D38 item 8 (and D66 item 7) does NOT store the record identifier/position of the erasure record that made the content item `"erasure pending"`, nor the effective overlay records for D69! In Profile 1, D38 says "The state of an entity is not a separate part of the state of its home range: it is a result of the records that the range holds (INV-DM9)", so the home range has the full log and can find that unique erasure record from the log. Still, stating in D62/D43 "the unique erasure record that changed the erasure state of that content item from 'present' to 'erasure pending'" makes it 100% unambiguous (downgrade this to MINOR -> R3-m1).

---
R3-m1 [MINOR] — Clarify unique erasure cause in D62/D43 and clean up stale review-count prose in Section 15 item 44 and Section 16.
Identifiers: D62, D43, Section 15 (item 44), Section 16 intro & 16.1.
Problem:
1. In D62 and D43 row "A release-and-erase record", clarify "the erasure record that changed the erasure state of that content item from 'present' to 'erasure pending'" (since a later `"all versions"` erasure record can cover the same version number without changing its state).
2. Section 15 item 44 and Section 16 intro / 16.1 still say "One review examined revision 1, and no review examined revision 2" (contradicting Front matter / Status and Section 16.5, which correctly note that reviews of revisions 1 and 2 were both completed).
Exact change:
Update "made the erasure state 'erasure pending'" to "changed the erasure state of the content item to 'erasure pending'" in D62 and D43, and update the stale "no review examined revision 2" sentences in Section 15 item 44 and Section 16.


=== 5. SUFFICIENCY FOR (i) BOUNDED MODEL AND (ii) FIRST-PROGRAM SPECIFICATIONS ===

Plain ruling:
Revision 3 is NOT YET SOUND as written (primarily because **R3-B5** makes every identity at version >= 2 unable to create entities or become a keeper due to the D30/D43 two-version cause contradiction, **R3-B3** breaks policy role proofs after any policy recovery rotation, **R3-B1** leaves range-policy ending able to permanently lock all holds/erasures, **R3-B2** leaves restriction `"none"` policy-binding undefined, and **R3-B4**/`R3-M3` leave D6a root-keeper / D72-ended-entity exceptions incomplete).

HOWEVER, every one of these defects is small, local, and surgical — the structural design of Profile 1 (quotas out / D73 admission separation, A-PHYS 64-bit sequence and height, single-range isolation, hold release without expiry, overlay-cut policy binding, standing recovery authority with rotation) IS coherent and closes the quota/handoff rabbit holes of Revisions 1 and 2.

Therefore:
(i) **Bounded state-machine model (Profile 1):** You MAY start building the bounded state-machine model immediately AFTER applying the exact fixes for **R3-B1, R3-B2, R3-B3, R3-B4, R3-B5, R3-M1, R3-M2, R3-M3 (D6a), R3-M4 (D43 rotation row), and R3-M5** (ten local text edits; no architectural redesign). In fact, a bounded model with identity version 2 would immediately have hit R3-B5 and R3-B3!
(ii) **Revising the six first-program specifications (0.1.3.7):** Do NOT rewrite the six specifications before those ten edits are applied to Draft 38 AND the bounded single-range state-machine model has run cleanly on Profile 1 (matching the coordinator's plan in Decisions section "After revision 3").


=== SUMMARY OF FINDINGS (PROFILE 1) ===

- **R3-B1 [BLOCKING]** (D64, D24, D18): Range policy can end, be absent before its first log record, or have zero `"legal"` holders, permanently locking legal holds and erasures in Profile 1. Fix: put the range policy's first version in genesis (or as a root policy record), forbid state `"ended"` on a range policy in D24/D64, and require >= 1 `"legal"` holder in R12 of each version of a range policy.
- **R3-B2 [BLOCKING]** (D60, D64, D38): "a policy value that exists" is undefined when the policy restriction value is `"none"` or reset to `"none"`, and D38 item 8 omits the bound policy of a restriction. Fix: define `"none"` as having no bound policy, setting non-`"none"` binds the policy, setting `"none"` clears it, and include the bound policy in D38 item 8 (and D69 fallback when absent).
- **R3-B3 [BLOCKING]** (D64, D56, D72, INV-DM9): D64 item 3 calls the count of keeper-change versions "the authority epoch of the policy (D56)", contradicting D56/INV-DM9 once `recovery rotation` also increments `authority_epoch`. Fix: either remove item 3 or rename it "the keeper-change version count" and state explicitly it is not D56's authority epoch.
- **R3-B4 [BLOCKING]** (D6a, D18, D24, D31): Version 2 of a root type must put an exact reference in its header (D4), whereas version 1 (the root record) has only a keeper address; D24 ("names the keeper of the version before it") and D31 fail unless D6a defines the keeper of a root record via the identity entity at that address. Fix: add explicit root-record keeper resolution in D6a/D24/D31.
- **R3-B5 [BLOCKING]** (D30, D43, D50, D31, D32, D72): D30 invalidates any record citing two versions of a signing identity, while D43 forces citing both `v_1` and `v_k` whenever a signing identity is at version `k >= 2` (on object/link creation, keeper change, recovery keeper change, `"replaces"` links, R8/R12 self-inclusion, and recovery rotation). Fix: in D30, identify a signature's cited version as the highest-numbered cited version of that identity (matching `key-version digest`) and allow `v_1` alongside `v_k`; in D43, omit redundant `v_1` where the named version is already cited.
- **R3-M1 [MAJOR]** (D39, D72, D51, D36a): `ended -> ended` recovery falsifies D39 Property 1's wording, creates a `"pending"`/`"present"` content item, and "one form of the empty content part" violates D51's per-item randomness/hiding requirement. Fix: update D39 Property 1; use a no-content commitment mark with no stored content part and initial state `"erased"` / `"clear"` for `ended -> ended` recovery (or encrypt empty bytes with fresh key/randomness per D51).
- **R3-M2 [MAJOR]** (D68, D43, Section 14): `MAX_CAUSES` (limit 1) and `MAX_OPEN_BYTES` (limit 4) can lock out `end`, `release-and-erase`, or `recovery` after creation unless coupled to `MAX_RECOVERY_IDENTITIES`, `MAX_SIGNERS`, and rule-field bounds. Fix: state the required inequalities in D68 and Section 14.
- **R3-M3 [MAJOR]** (D6a, D72, Section 1): D6a omits D72 from the list of rules permitted to use the keeper of an `"ended"` entity, making D72 condition 2 fail on ended entities; Section 1 Profile 1 omits noting empty D42/D66 sets in D36a and single-range D22 address resolution. Fix: add D72 to D6a's exceptions and add one clarifying sentence in Section 1.
- **R3-M4 [MAJOR]** (D43, D50, D72): D43 has no cause row for `recovery rotation`, violating D50 condition 4 for new recovery identities. Fix: add the `rotation record` row to D43 citing the first version of each identity in the new recovery authority.
- **R3-M5 [MAJOR]** (D72, D52, D30): `ended -> ended` recovery on an ended identity/policy/type allows mutating rule fields (e.g. injecting new R11 keys into an ended identity to exploit the D30 waiver on other entities). Fix: require rule fields in an `ended -> ended` recovery version to equal those of the version before it.
- **R3-m1 [MINOR]** (D62, D43, Section 15, Section 16): Clarify "changed the erasure state of the content item to 'erasure pending'" in D62/D43, and fix stale "no review examined revision 2" text in Sections 15 and 16.

OVERALL: NOT_SOUND (for profile 1; becomes a sufficient basis for the bounded model immediately after the fixes above).