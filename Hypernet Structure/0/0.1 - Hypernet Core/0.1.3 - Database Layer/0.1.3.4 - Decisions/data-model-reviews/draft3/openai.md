## Findings

1. **BLOCKING — INV-DM6 does not follow from D42.**  
   D42 says each record has finitely many causes committed earlier. INV-DM6 concludes: “Thus the set of all records that a record depends on…is finite.” Finite branching plus “earlier” does not imply a finite transitive past. For example, across infinitely many ranges, `r0` can cite `r1`, `r1` cite `r2`, and so on, with every record committed earlier than its dependent. Each direct cause set is finite, but `r0` has infinitely many ancestors. D43’s closed-cut existence claim therefore lacks its premise.  
   **Smallest fix:** Give every record a finite natural-number causal height and require every cause to have a smaller height, or otherwise define commitment order as well-founded and prove finite ancestry.

2. **BLOCKING — Sections 6.2–6.4 permit a hard-limit violation after a retry.**  
   D34 permits the keeper to end an accepted disposition. Section 6.4 item 3 then says that whenever the participant range receives an active version, it adds `"accepted"`; there is no terminal transition rule or reservation recheck. With limit 1: accept link A; end A’s disposition; partition A’s home range before section 6.4 item 5 ends A; reserve and accept B; then retry delivery of A’s existing active version. The range can add `"accepted"` for A after `"ended"`, leaving A and B accepted and active simultaneously.  
   **Smallest fix:** Define a disposition state machine. Permit `"accepted"` only as a one-time atomic conversion of that link’s current `"reserved"` disposition, and prohibit transitions out of `"refused"`, `"released"`, or `"ended"`.

3. **BLOCKING — D44 and D45 never select the current version.**  
   D5 permits multiple active versions, and D4 gives each version its own payload. D44 merely tests whether “a version” is active, while D45 includes an entity without identifying which version supplies its payload. If active versions 2 and 3 contain different content, properties, authority data, or access policies, a query at the same cut has no defined input.  
   **Smallest fix:** Define the current version at a cut as the last version in the entity’s sequence included by that cut. Make visible state and the viewer view use that version; keep all versions only in history.

4. **BLOCKING — D16 makes D23’s signer computation undefined.**  
   D16 permits a role occurrence to name an object that does not exist. For an `"each participant"` or applicable `"named roles"` consent rule, D23 requires “the keeper of each participant.” A nonexistent object has no keeper under D22, so the mandatory signer list cannot be computed.  
   **Smallest fix:** Either require every participant used by those consent rules to exist at creation, or define an explicit signer rule for absent participant addresses.

5. **BLOCKING — Keeper change contradicts the immutable identity record.**  
   D6 puts the keeper in the immutable identity record. D24 nevertheless says, “If the keeper of a participant changes later,” and gives the new keeper control of dispositions. No record, authorization rule, cause, or state transition changes the keeper. D28 also leaves it unclear whether an object’s fixed signer is the old or new keeper. A protocol therefore cannot determine who controls a disposition after the alleged change.  
   **Smallest fix:** Either declare keepers immutable and remove the keeper-change case, or define an authenticated keeper-transfer record and its effect on current control and object signing.

6. **BLOCKING — D26, D29, and section 6.4 item 4 conflict on end authorization.**  
   D26 says the link type’s signature rule determines how many signers “must sign a version.” D29 says an ended version needs the end-rule signers, defaulting to one signer. Section 6.4 item 4 says the keeper alone can end a proposal, although for `"each participant"` the keeper of the link need not be a signer at all. For a two-signer type whose D26 rule requires both signatures, it is undefined whether ending needs both, one, or a possibly non-signer keeper. Object authorization is also incomplete: D28 names the signer, but no counterpart to D26 defines the applicable threshold and D44 does not test it.  
   **Smallest fix:** Define one version-validity predicate for every entity state and transition, including explicit precedence for ordinary end, automatic end, and proposal cancellation.

7. **MAJOR — D42’s cause table omits records needed to justify state.**  
   There is no cause row for a D41 handoff record, so a closed cut may contain a handoff without the old versions or dispositions it claims to transfer. A first object version need not cite the type version named by D17. An end added under section 6.4 item 5 need not cite the disposition whose termination caused it. These omissions make a “closed” cut insufficient to audit the represented transitions.  
   **Smallest fix:** Add causes for the last old-range entity version and transferred dispositions to a handoff; the referenced type version to every first entity version; and the triggering disposition to an end under section 6.4 item 5.

8. **MAJOR — D32 cannot order dispositions across a move.**  
   D32 chooses the disposition with “the largest position,” but positions are local to a range. After D41 moves a participant, an old disposition might be at old-range position 100 and its successor at new-range position 1. These numbers are not comparable, and D41 defines concatenation only for versions, not disposition sequences.  
   **Smallest fix:** Give each home-range tenure an ordered epoch and define disposition order lexicographically by epoch and local position, or select dispositions through their predecessor chain and the handoff.

9. **MAJOR — D5 permits a first active link version that D37 forbids.**  
   D5 makes `"proposed"` optional, so a link’s first version may be `"active"`. D37 requires every active version to cite “the version before it.” Such a first version has no predecessor. This bites even for a link with no hard-limited roles.  
   **Smallest fix:** Require every link that becomes active to have a proposed predecessor, or explicitly exempt a first active version from the predecessor cause.

10. **MAJOR — Participant ending produces contradictory attachment state.**  
    D32 defines any current `"accepted"` disposition as an attachment. D39 says that attachment is not active as soon as the cut contains the participant’s end version, even if the cleanup record is absent. At that same closed cut, D36 still sees the current disposition as `"accepted"`, and D45 returns it as accepted. Thus the link/view logic and D39 disagree until an effect that is not causally required enters the cut.  
    **Smallest fix:** Define an effective disposition at a cut that becomes `"ended"` when its participant has ended, and use it consistently in D36, hard-limit counts, D44, and D45.

## Draft-2 findings

| Draft-2 finding | Answered? |
|---|---|
| Mutable first version / undefined activation | Yes; the new D5–D37 conflict is a separate defect. |
| Digest did not prove acyclicity | Yes. |
| Undefined participant authority, owner change, key loss | **No**; keeper change remains undefined and signature-rule precedence is inconsistent. |
| Could not prohibit naming ended entities | Yes. |
| Erasing a type removed existing rules | Yes under D19 and D38. |
| Failed proposal held a hard limit forever | Yes apart from the explicitly stated unreachable-range question. |
| Hard limit did not bound links / ended consent left link active | **No**; the retry sequence above exceeds the hard limit. |
| Causes and closed cuts not well-founded | **No**; INV-DM6 remains unproved and the cause table is incomplete. |
| Move could branch and did not move disposition state | **No**; writer exclusivity is addressed, but transferred disposition ordering and causes are not. |
| Offline device had no number-allocation rule | Yes. |
| Address was not prefix-safe | Yes. |
| Viewer view removed ordinary links / exposed anchor | Yes for that specific finding. |
| Audience completeness proof was undefined | Yes; it is correctly demoted to requirements. |
| Entity graph view claimed losslessness | Yes. |
| Replacement had no rule | Yes at this model’s stated level. |
| Reader of a refused record was undefined | Yes. |

## Sound points

- D13–D15 establish acyclicity and a finite maximum link-chain length, assuming D14 validation is enforced. D38 does not erase the identity records needed by an unended referring link.
- D41’s old-stop/new-after-proof rule prevents two home ranges from writing concurrently if enforced; the remaining defect is ordering transferred state.
- D20’s random component plus collision rejection preserves D1. The concrete collision probability depends on the omitted length and randomness specification.
- D7 is a plausible salted-commitment construction; no defect follows solely from deferring the hash and byte encoding.
- D30’s fixed replacement authorization does not itself let an identity outside the old type’s replacement rule authorize replacement.
- The unreachable-home-range reservation problem is explicitly open and is not needed for the hard-limit violation reported above.

## Could not assess

The supplied material does not include the maximum rank, hash construction, leaf encoding, entropy requirements, key-loss/recovery rules, access-policy semantics, commitment proofs, storage structures, or replication protocol/model-checker results. In particular, whether every fixed signer can eventually lose all usable keys and leave a link impossible to end depends on specification 0.1.3.3.6, which was not provided.

OVERALL: NOT_SOUND