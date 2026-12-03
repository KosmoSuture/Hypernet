Section 14, rows that draft 2 does not answer. I have only this document's table, not the draft-1 reviews.

- **NOT.** One owner versus many. D20–D22 split the words keeper, signer, and authority rule. The signer table still says "the authority of each participant", and nothing defines that phrase.
- **NOT.** Type version and limits. D16 binds a version. D18 does not enforce the limit in D17.
- **NOT.** Cross-range procedure. Section 6.2 contradicts D5, D23, D25, and D34, so "becomes active" is not a defined record.
- **NOT.** The number `n`. D43 covers the end of an anchor. Offline numbers stay open (item 1), and D44 does not carry the counter.
- **NOT.** Lossless view. D37 still says the inverse image is the model.
- **NOT.** Well-foundedness. Event order is gone. The digest reason does not cover objects, a closed cut, or D41.
- **NOT.** A named party answering a refusal. D29 stores "refused". It does not say which policy makes that record readable.
- **NOT.** Erase and move. Section 9 names them and leaves the cases below with no behaviour.

Answered, and not repeated as findings: row 4 (a visible attachment pulls in its link), row 5 (the order key has no other participant), row 7 (the summary is gone), row 10 (storage is out of the model), row 11 (ordinals, D36, "replaces"), row 12 (section 11), row 13 (D5), row 16 (D7 and a reserved `~`).

## Findings

**1. BLOCKING. "Proposed" to "active" is not a record the rest of the model allows, and a proposal can wait forever.**

D6 and section 6.2 put the state on the entity. Step 1 records the first version as "proposed". Step 4 then "makes the link active". D5 puts that state in the payload. D23 signs the digest of that payload. D11's first-version digest covers the type reference, the role map, and the participant digests, and does not say it covers the payload. D34 says the entity is active only when "its first version is active". D25 item 4, on an "accepted" disposition, stores "the position … at which the first version became active".

Step 3 writes "accepted" before step 4 has produced that position. If becoming active mutates the first version, the digest the signers covered and the digest parents store both move. If becoming active appends a second version, the first version stays "proposed" and D34 never treats the link as active.

Concrete case. The pinned type has consent "each participant" and a hard limit on role R. R names an object address that no range stores. D13 allows that, and D30 answers "not known". Step 4 waits for "accepted". Ending is a version, and D22 requires that missing participant's authority on every version. The address stays "proposed" forever. The same hold occurs if one signer never signs, or if the accept messages stay partitioned. Step 6 says a retry "gives the same answer". D29 says a later policy change replaces "accepted" with "ended" or "refused". Those two rules cannot both be followed. A keeper that applies a stale "accepted" activates a link whose current disposition is "ended". A participant that accepts a first version it was sent, without a proof that the keeper's log committed it, records "accepted" when INV-DM2 is false.

Smallest fix. Make every version immutable. The creating version stays "proposed", and its digest covers the type reference, the role map, the participant digests, and the payload. A disposition cites that position; the activation position is a later field. Activation is a new signed version whose state is "active". D34 reads the latest version at the cut. The keeper may append "ended" to abort a proposal when a required disposition is absent. A participant accepts only a first version with a proof of commitment in the keeper's log. A retry returns the disposition with the greatest position, and the keeper honours only that one.

**2. BLOCKING. The authority rule does not say who signs, and owner change, key loss, and policy change have no records.**

D21 says the authority rule names the signers and which signatures a version needs. D22's table replaces that, for a link, with "the authority of each participant" or "the authority of each participant in the role names that the type lists, and the keeper". "Authority" is not a defined term. The table does not say all, any, or a threshold, and it does not say whether one identity signs once when that identity is both the keeper and a participant's signer.

D2 stores keeper, authority rule, and access policy beside the version sequence. No rule changes them. D29 still says the owner changes the policy and the range then rewrites a disposition. INV-DM3 cites "the version that the disposition gives" of that policy. There is no policy-version record for it to cite.

Concrete cases. Anchor-only: the keeper is the only signer. The key is destroyed. D21 rejects an unsigned version, D40's end is a version, and D41's erase includes an end. D24's escape is a new link, and only if "the authority rule of the old link type must permit this". D17 has no field for that permission, and the old link stays active because D8 and D40 do not end it. The entity cannot end and D20 still has the keeper paying for it. Owner change: after a link exists, either later versions still need the old owner's signature, or they need the new one's. Both readings fit the text. A new owner who will not sign an end leaves the link active, while D29 already lets that owner end the disposition. Link type says the link ends when a participant ends (D42 item 4). The ended participant is still a required signer of that end version, so the required end cannot be written.

Smallest fix. Snapshot the signer identities into the first version from the consent rule. One signature satisfies every role of that identity; the default is all of them. Put authority-rule and access-policy changes in the entity's version sequence. State that a later change of a participant's owner does not change the snapshot; the current owner may end the disposition only. Add a link-type field for the quorum that may end the link without the keeper, and make a successful "replaces" append "ended" on the old link.

**3. BLOCKING. INV-DM1's digest reason does not establish the invariant it is used for.**

The reason says that a participant cycle makes "a cycle of digests" and that "a person cannot find such inputs if the hash function is collision resistant". A collision is two inputs with one output. A cycle is a set of preimages each containing the next digest. The text gives no reduction, and it names no hash and no encoding.

D10 attaches a digest only when the participant is a link. An object participant contributes nothing. D13 allows the object not to exist. So a first version can be built before anything is known about an object participant, in every legitimate use of D13. Link participants are the other way: the outer digest cannot be formed until those first-version digests are known. A partition from a link participant's bytes blocks creation. That part is sound only while the preimage can be checked.

D41 removes the payloads and keeps "the record that the entity existed and ended … with the digests". D12 checks a received link by computing the digests again. After the preimage is gone, that check cannot be run. Concrete case: a range publishes two erasure stubs, each naming the other and each storing the other's digest, with no preimage. They match D41, D12 has nothing to recompute, and the stored participant relation is a cycle. The same hole meets a replica that arrives after an honest erase: it cannot tell a retained digest from an invented one. Imported data is not a defined operation; the only rule that would apply is this same D12 check.

D11 also omits the payload from the first-version digest, so the value parents store is not a digest of the version D5 defines. If finding 1 is implemented by editing the first version in place, a parent digest stops matching the participant.

Smallest fix. State the assumption as "no efficiently found cycle under this encoding" for a named hash, not collision resistance. Include the payload in the first-version digest. Keep, for the life of every referring link, the bytes that digest covers; a receiver rejects a link participant whose preimage is absent. For an object, either cite a digest of a named version or exclude that role from any proof that the participant existed.

**4. BLOCKING. A closed cut can omit the records a proof must read, and can show an ended participant still attached.**

D32 cites three kinds of cause: a disposition cites the link's first version, a later version cites the previous one, and a received record cites the remote record. The first version of a link does not cite the first versions of its link participants, nor the log position of the link-type version D16 names. D33 therefore admits a cut that contains the link and omits those bytes. Inside that cut, D12 cannot be run, the role map cannot be checked against D17, and the rank in D12 cannot be computed. Closure is still always definable for finite logs: drop every record whose cause is missing, then drop records that cite a dropped record, and take the greatest remaining position in each range. The empty cut qualifies. The document gives no bound on the chase (open item 9). I cannot cost it further.

D42 item 3 ends the ended entity's attachments by giving them end positions. Those writes are separate records, and D32 does not make them cite the end version. In one log, position 10 ends the entity and position 11 ends the attachment. The cut at 10 is closed. D34 still treats the attachment as active because it has no end position at or before the cut.

Smallest fix. The first version cites the log position of each participant link's first version and of the pinned link-type version. The attachment's end record cites the entity's end record. D34 treats an attachment as inactive when the participant is ended at the cut, even if the end position is later.

**5. BLOCKING. Erasing a link type destroys the rules existing links are bound to. Draft 2 added both halves.**

D16 stores "the address of its link type and the number of one version", not a digest of that version. D17 puts role names, cardinalities, consent, and limits in that version. For an object, D5 says the payload is the content. D41 removes payloads. After the keeper of the type erases the pinned version, a live link still names the number, and the bytes that define its signers and its hard limit are gone. Later versions of that link cannot be checked, and finding 2's snapshot has nothing left to have been copied from if it was not already stored.

Smallest fix. Bind the link to the digest of the type version as well as the number. Forbid erasure of bytes that a live link's digest still names; the retained record must include those bytes.

**6. MAJOR. A hard limit does not bound the links D17 talks about, and a proposal occupies the quota with no release.**

D17 limits "the number of links of this type for one participant". D18 counts "accepted dispositions" and refuses one more. Step 3 accepts while the link is still "proposed", so a proposal that never activates occupies the quota. Nothing says the read of the count and the write of the disposition are one log record, so two accepts can both see a count under the limit. D29 then changes "accepted" to "ended" and says the link does not change. The count falls, and a second link is accepted. For a hard maximum of one, two links of that type are active. Withdrawing consent does not end the link.

Smallest fix. Define the quota as a conditional append in the participant's log. Count role occurrences whose latest disposition is "accepted", including those whose link is still "proposed". When the disposition of a hard-limit role ends, the link's keeper appends "ended", unless the pinned type says the link may outlive the disposition. Aborting a proposal (finding 1) removes it from the count.

**7. MAJOR. A move contradicts the keeper rule and can reuse addresses. The offline counter is still open.**

D20: only the range of the keeper adds a version, and a link's keeper is the anchor's keeper at the first version. D44: the version sequence continues in the new range, and the old range keeps a forwarding record. The keeper does not change, so exactly one of D20 or D44 can be obeyed. D44 moves versions. It does not move dispositions or the D14 counter. The new range of an anchor issues `n` again from the start, and `e~n` is issued twice, which D1 forbids. The new range of a participant counts none of the old accepted dispositions, so D18 accepts past the limit. INV-DM4's complete order is split across two logs, and neither range can prove it. In-flight proposals still address the old range. Two forwarding records for one entity are both allowed by the text.

Separately, open item 1: a device that is not connected has no rule for `n`. Two such devices can both allocate `e~1`. Sync then breaks D1. That is a required setting of this system, and the model leaves it open.

Smallest fix. One move record, appended only in the old range, names the single successor and carries the next `n` and the disposition set. The range allowed to append is the range named by the latest such record. Define offline `n` before any device syncs: a device-unique component, or a block of numbers the anchor's range hands out in advance.

**8. MAJOR. D14 does not give a prefix-free address, so D4's tree is not the anchor tree.**

D14 sets a link's address to ``e~n`` and says `~` occurs only there. D4 says the addresses form a tree under "address a is a prefix of address b". The document does not define how `n` is written. If `n` is decimal text, `e~1` is a prefix of `e~10`. D4 then makes one link an ancestor of a sibling. A prefix read of the descendants of `e~1` returns `e~10`. I have not seen an address grammar outside this document that would already make `~n` one atomic component.

Smallest fix. Define one encoding in which the parent is exactly `e`, no link address is a prefix of another address, and `n` is one atomic component. Reject any other encoding.

**9. MAJOR. The strict viewer view drops ordinary links, and its proof rule contradicts the addresses inside a visible link.**

D39 item 1 includes a link only when the caller can see every participant. One hidden participant removes the link. Concrete case: roles employee, employer, and payroll processor. The caller can see the first two. The processor is private. The employment link is absent, so a query on this view cannot return it. Open item 5 asks whether a type may show the link with the hidden role removed, and does not decide. Until it does, query meaning is not defined for mixed visibility. D18's "a query can report a link above a soft limit" has the same hole: a global count reveals that a hidden link exists, and a count over the viewer view reports a different number.

The primary order itself is usable. Its key is role name, link type address, link address, ordinal, and it does not contain another participant. A second structure per audience, holding only entities that audience can see, is a coherent place for the other join order. It is not defined here (D31 defers it). Completeness is not coherent yet: INV-DM4 proves that no disposition the range recorded was omitted, while D39 forbids a proof that contains an address outside the caller's view. Those cannot both be shown for a partial audience.

D39 also says a proof contains no address outside the viewer view. A visible link's address is `e~n`, so it contains the anchor, and D15 says the anchor need not be a participant. D16 puts the link-type address on the link. Item 1 does not require the caller to see the anchor or the type. Every such proof contains an address the same sentence forbids.

Smallest fix. On the link type, mark each role covering or redactable. The link is in the view when every covering participant is visible. Omitting a redactable role yields a proof marked redacted. Define viewer-completeness as "no disposition of a link in this view is omitted", proved from a structure that contains only that view. State that a visible link reveals its anchor address and its type address, and include those two entities in the view as identifiers when their bodies stay hidden. Compute a soft-limit report only on the viewer view, and label it that way.

**10. MAJOR. D37 is not lossless. This is the draft-1 finding, still open.**

D37 says each role occurrence is an edge from the link to the participant, that a node with outgoing edges is a link and a node with none is an object, and then: "The model is the image of this view under the inverse mapping" and "No information is lost." The view, as written, has nodes and labelled edges. It does not carry the keeper, the authority rule, the access policy, the version sequence, the payload, the state, the link-type reference, the participant digests, the anchor when it is not a participant, or the dispositions. The inverse cannot return the model in D2–D36. The edge direction and the object/link test are fine. Section 12 tells the object model to replace its property-graph mapping with this view.

Smallest fix. Claim only what the view preserves: addresses, the object/link distinction, and the role map (role name, ordinal, participant address, and, for a link, the first-version digest). Say that D2's other parts and all dispositions stay outside it.

## Sound

- D3 keeps object and link disjoint.
- D7 allows repeated role names with distinct ordinals, and makes (role name, ordinal) unique in one link.
- D8 freezes the role map after the first version.
- D9 and D19 allow a link, including a link type, to be a participant.
- D16's rule that a later type version does not alter an existing link is sound; the pin fails only under erasure, in finding 5.
- D26, D28, and D30 are usable: an attachment is an "accepted" disposition, an accept of a still-proposed link is not visible state, and "not known" means no record.
- D31's key publishes no other participant's address.
- D33 is the right closure rule for whatever the cause set is.
- D35 makes a query say whether it reads the visible state or the history.
- D36 keeps a validity interval as author data.
- D38 labels the binary picture as lossy.
- D43 leaves existing links in place when an anchor ends and allocates no new address under that anchor.
- Section 10 correctly refuses to define storage, and the three duties it imposes on a store are the right ones.
- Section 11 limits itself to "can represent" and requires a further specification for each item.
- Recomputing a digest and rejecting a mismatch (D12) is the right check whenever the preimage is still present.
- Anchor-only creation has a defined mechanical outcome: with no hard limit the link can become active, and a named party can store "refused" without stopping the link. Whether that is enough against abuse is open item 3, not a missing transition.

## Not assessed

- The draft-1 review files named in the header. Only section 14's paraphrases are here.
- Research reports 0.1.3.1.7, 0.1.3.1.9, and 0.1.3.1.12, and specifications 0.1.3.3.1, 0.1.3.3.2, 0.1.3.3.3, and 0.1.3.3.6.
- Any address grammar outside D4 and D14.
- Import, other than applying D12 to bytes a receiver already has. No import operation is defined.
- A concrete hash. None is named, so no cycle search was checked against an algorithm.
- Equivocation inside a range log. The document assumes one log and does not state a consensus rule.
- Costs: open items 4, 6, and 9 give no numbers. Rank has no maximum, and verification cost follows the participant chain.
- Open items 7 and 8 (symmetric role names, and "one link for one role map") are questions, not contradictions. The text already treats two links with the same type and role map as two entities.

OVERALL: NOT_SOUND