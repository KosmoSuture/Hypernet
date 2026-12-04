## 1. ACCURACY

- **MAJOR — Global uniqueness is overstated.**  
  Quote: “The address is its name everywhere in the world.”  
  D1 guarantees uniqueness only within the formal model’s set of entities. It does not define federation between installations or a worldwide namespace. Correct: “An entity has one unique address within this database model; the system-wide namespace rules remain to be specified.”

- **MINOR — The guide contradicts itself about existing code.**  
  Quote: “No code exists.”  
  PART B describes three executable computer models: “A program made each state of the models.” Correct: “No database implementation or product code exists; three small experimental models exist.”

- **MAJOR — A new keeper cannot necessarily change or end a link.**  
  Quote: “The new keeper controls the answers of that participant, and can change or end its own entity.”  
  This is true for an object, but not generally for a link. Under D24, changing a link requires its signature rule, and ending it requires its end rule. Because its signer list is fixed, the new keeper might not be a signer. Correct: “The new keeper controls the participant’s dispositions. It can change or end an object; changing or ending a link still requires that link’s fixed signature or end rule.”

- **MAJOR — The inputs to automatic dispositions are materially understated.**  
  Quote: “The inputs are your policy, the state of the link, and the state of your object.”  
  D36–D37 also require the current disposition, role map, referenced type version, hard-limit counts, named versions and prior log state. D36a additionally processes signed keeper inputs. Correct: say these three are only some inputs, then list the others.

- **MAJOR — The closed-cut example asserts more than D44 establishes.**  
  Quotes: “A closed cut is one snapshot across the logs of all ranges” and the unconditional “Yes” entries in the table.  
  As PART C observes, D44 does not define the range universe or position 0. The example also does not establish that A1 and B1 have no omitted causes. Correct: “Assuming these are the only relevant logs, A1 and B1 have no omitted causes, and positions begin as shown, cuts 1–3 are closed.” The general definition should say that draft 17 does not yet define the domain of a cut.

I could not check claims derived from the architecture overview, object, storage, replication, resolution, security, Librarian, query-research or milestone specifications, nor repository records not reproduced here.

## 2. HONESTY OF STATUS

- **MINOR — Section 2 is substantially honest and consistent with PART B and PART C.** It correctly says draft 17 is unaccepted, its invariants are merely stated, both reviews require changes, and the required model check has not occurred on the current rules. The review counts and severities match PART C. Replace “No code exists” as noted above.

- **MAJOR — Section 8.2 gives excess confidence locally.** It first presents closed cuts and three examples as determinate, then later admits that the range domain and zero position are undefined. The qualification must precede the example.

Sections 11–13 otherwise avoid presenting AI reviews or model checking as proof. Their warnings are appropriately strong.

## 3. CLARITY

- **MAJOR — Sections 5.3–6: version state, in force, disposition and attachment.**  
  The four-term table helps, but the following state machines and exceptions overwhelm it. Use one story:

  1. A link is proposed.
  2. Hard-limit participants reserve capacity.
  3. Enough fixed signers sign, producing an active **version**.
  4. The link is **in force** only while all four D39 tests hold.
  5. Each participant separately has an **attachment** only when its effective disposition is accepted.

  Emphasize: “active version” is historical record state; “in force” is a cut-dependent calculation; “attachment” is participant-specific.

- **MAJOR — Section 5.3: named version.**  
  “Present time as home range” and the three implicit D6a cases remain too abstract. Better explanation: “A record freezes the exact earlier version it was allowed to see; it never means ‘latest worldwide.’ First use a version written during the range’s current tenure as home, otherwise the version cited by the handoff, otherwise the newest proven copy held locally.”

- **MAJOR — Section 8.2: closed cut.**  
  Start with the closure chain `B1 → A2 → B2`, where an arrow means “the item on the right requires the item on the left.” Then say:

  - `{B1}` is closed.
  - `{B1,A2}` is closed.
  - `{B1,A2,B2}` is closed.
  - `{B1,B2}` is not closed because A2 is missing.

  Only afterward map those sets to log positions, with the draft-17 domain defect stated first.

## 4. WHAT IS MISSING

- **BLOCKING — No user-level consistency or transaction contract.** The guide does not say which multi-entity operations are atomic, what concurrent writers observe, whether reads are monotonic, or what an API promises during delay, partition or handoff. Causes and closed cuts are primitives, not a product contract.

- **MAJOR — Type evolution is not explained completely.** D18 pins every entity—not only links—to one exact type version permanently. The guide explains the consequence for links but not objects, nor how schema migration or compatibility works.

- **MAJOR — There is no upgrade and recovery strategy.** The material does not explain compatibility between record-format versions, rolling upgrades, backup restoration, log reconstruction or recovery after corruption. The generic failure question in 12.4 does not supply these rules.

- **MAJOR — Economic feasibility is unknown.** Permanent metadata, causal proofs, global-cut information and attacker-created dispositions can create substantial storage and write amplification. The guide identifies fragments of this risk but provides no workload model, measurements or affordability threshold.

## 5. READINESS FOR CODE

**BLOCKING — No, the project is not ready for database code, record formats or architecture-fixing prototypes.** Only disposable experiments aimed at answering a stated question are justified.

Conditions, in order:

1. **BLOCKING:** Define the threat model, user-visible consistency contract, measurable acceptance criteria, legal/privacy constraints and the founder decisions that change specifications.
2. **BLOCKING:** Repair all draft-17 findings together, including D36a ordering, replacement witnesses/signers, rank enforcement and a complete cut domain; review the resulting single draft.
3. **BLOCKING:** Rewrite the object, link, storage, replication, resolution, security, API and query specifications on that exact model, including bootstrap, migration, transactions, failure, recovery and upgrades.
4. **BLOCKING:** Independently model-check sections 5–9 plus the replication protocol, including later link versions, replacement, erase, moves, failures and adversarial histories.
5. **BLOCKING:** Obtain review by independent database, distributed-systems, security, privacy and legal specialists. Two AI “sound” results would not substitute for this.
6. **BLOCKING:** Resolve every resulting finding and have the founder accept one versioned, internally consistent plan. Only then should M1 record-format work begin.

OVERALL: SOUND_AFTER_CHANGES
