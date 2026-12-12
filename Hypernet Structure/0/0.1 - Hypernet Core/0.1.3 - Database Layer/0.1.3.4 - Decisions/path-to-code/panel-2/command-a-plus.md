**1. AN ATOMIC STEP FOR SEVERAL ENTITIES OF ONE RANGE**  
*Smallest exact change* – add a new request type **group request** and a new record type **group record**.  

*Form of the request* – a group request contains:  
- a list of member requests (each a request to add a version of an entity);  
- a condition that must be true at the held cut before the range adds the group record (e.g. “entity X version > 7”).  

*What is written to the log* – a single **group record** with header (number, state, keeper, access policy, digest, list of member version identifiers), empty payload, and signature of the keeper of the home range that adds it. Its causes are the current version of each member entity; its height is 1 + max height of causes.  

*Who signs what* – each member version is signed by its keeper per existing rules; the group record is signed by the keeper of the home range.  

*Validity rule* – all member versions must be valid in the state before the group; the group record is valid only if each member version is valid and the condition holds.  

*Place in D36a* – a group request is a single request item. The range validates each member request, then adds the group record as one entry; automatic records follow as usual.  

*Automatic records* – none specific; the group record is added as a single entry, and automatic records apply to members as before.  

*Causes and height* – as defined above.  

*D45* – group records are not entities and are not part of the visible state; member versions appear as before.  

*Cut and proof* – the group record is a single entry; any cut containing it contains all its members because they are part of the same record. The proof of the group record includes the proofs of the member versions.  

*Invariants* – no new invariants needed; INV‑DM6 already ensures a finite past.  

*Condition example* – a transfer between two accounts: member requests decrement account A and increment account B; the condition ensures A’s balance is sufficient. The group record cites the current versions of A and B.  

*What each change breaks* – adding a new request type does not affect existing requests; adding a new record type does not affect existing records; adding a condition field to requests does not affect existing requests; adding reserved fields to the header (see D4‑1) does not affect existing records.  

**Rule text**  

**D36a‑1.** A request may be a group request. A group request contains:  
- a list of member requests, each of which is a request to add a version of an entity;  
- a condition that must be true at the held cut before the range adds the group record.  
The range processes a group request by validating each member request according to the existing rules, then adds a single group record to the log. The group record is added after the member requests are validated, and before any automatic records that apply to the members.  

**D43‑1.** A group record has:  
- a header with number, state, keeper, access policy, digest, and a list of member version identifiers;  
- a payload that is empty;  
- signatures as per D30, signed by the keeper of the home range that adds the record.  
The causes of a group record are the current version of each entity that is a member of the group, in the order of the member list. The height of the group record is 1 + the largest height of its causes.  

**D4‑1.** The header of a record may contain additional fields. These fields are reserved for future use and are ignored unless defined by a later rule.  

**D45‑1.** The visible state does not include group records. Group records are not entities and are not part of the visible state. The member versions are included as before.  

---

**2. THE SAME FOR TWO RANGES**  
Draft 24 must already contain reserved fields in the header (D4‑1) to allow future protocol fields without changing the record format. It must also permit a state of a version that is written and not yet visible; this can be achieved later by adding a new state “pending” to D5 or by using a flag in the header. Since a new state can be added without altering the record format (it is just an enum value), **nothing is required now**. The rule of D45 does not need change because the visible state is defined in terms of entities and links, not records. Therefore, we can wait; later we can add “pending” and use reserved fields for a two‑phase commit protocol, leaving D45 unchanged.  

---

**3. WHAT A SIGNATURE COVERS (D30)**  
The current rule is **not a fault**. The signature covers the identity digest and the header of the version, which includes the digest of the payload. The causes and height are part of the proof, not the record itself. The home range cannot change the causes of an existing record because the record is immutable after it is added. The signer knows the causes at signing time, so they can sign them. Thus the freedom does not allow the home range to do anything unauthorized; it merely separates the signature from the proof, which is intentional to allow the range to compute the causes after receiving the record from another range. No new rule is needed.  

---

**4. TIME**  
Time as an item of the input of a range is **not the right smallest change**. The model can enforce constraints via conditions on versions and hard limits. Adding time would require changes to the input format, to the rules that use time, and to invariants that track time – a non‑minimal change. Therefore, we can wait. If time is needed later, we can add a new field “timestamp” to the header of a record and reserve space now via D4‑1. For now, no change is needed.  

---

**5. ANYTHING ELSE that must change before the byte form is fixed**  
The only change that must be made now to avoid future breakage is to reserve space in the header for future fields. This is achieved by **D4‑1**. It ensures that later additions of new fields (e.g., for atomic steps across ranges, for time, for new protocol data) can be done without altering the byte format of existing records. All other changes (group record, condition field) are new record/request types and do not affect existing records.  

---

**6. WHAT NOT TO CHANGE**  
Changes others may propose but we judge wrong or too early:  

- **Adding a new state “prepared” for cross‑range atomicity** – not needed now because we can use a flag in the header; adding a new state would require changes to D24 and D5 and could affect existing rules.  
- **Adding a new record type for two‑phase commit** – not needed now because we can use existing record types with flags; a new record type would increase complexity and may not be necessary.  
- **Adding time as an input** – not needed now; constraints can be expressed via conditions; time would require changes to many rules and invariants.  
- **Changing signature coverage to include causes and height** – not needed now; it would break existing signatures and require a transition rule; the current coverage is sufficient.  
- **Adding a rule that a link must have a replacement rule if its type gives one** – not needed now; it would break existing links and require changes to many records; the current flexibility is useful.  

*Reason*: these changes are not minimal for the founder’s aim and can be added later without affecting existing records if we reserve space now.