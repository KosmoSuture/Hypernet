---
ha: "0.1.3.2.2"
object_type: "process-brief"
creator: "1.1.10.1.keel"
created: "2026-11-22"
status: "active"
visibility: "public"
---

# Brief for reconciling one specification with the others after a revision round

Fourteen documents of a database design set were each revised separately, by writers who could not see each other's changes. Each writer left a resolution record that lists changes it needs in *other* documents. Your job is to take one specification, apply the changes other documents asked of it, make it agree with the documents that own the mechanisms it uses, and remove duplication. This is the planning phase: no code exists and none may be written.

Base folder: `C:\Hypernet\Hypernet Structure\0\0.1 - Hypernet Core\0.1.3 - Database Layer\`

- Design documents: `0.1.3.3 - Design\` (overview `0.1.3.3.0`, specifications `0.1.3.3.1` to `0.1.3.3.13`).
- Resolution records: `0.1.3.4 - Decisions\round3-resolutions\` (one per document; each has a section "Changes needed elsewhere").
- **Edit only the one specification your task message names.** Do not edit the overview or any other file except your own record (step 6).

## Who owns what

When two documents describe the same mechanism differently, the owner's text is the authority and the other document must reference it.

| Mechanism | Owner |
|---|---|
| Address grammar, capsule and manifest format, segments, version history, import and export | 0.1.3.3.1 |
| Link records, stubs, link proofs, consent and refusal, link state machine, checker, link types | 0.1.3.3.2 |
| Key layout, trees, indexes, chunk store, on-disk records, compaction, erasure staging on disk | 0.1.3.3.3 |
| Ranges, commit log, stub journal replication, checkpoints and freshness, migration cutover, forks, split and merge, replica roles | 0.1.3.3.4 |
| Delegation, placement records, serving sets as records, anchoring and the witnessed map, witnesses, resolution, root | 0.1.3.3.5 |
| Identity, key events, key hierarchy and envelopes, capabilities and authorization, host trust classes, visibility classes, audit, what each party may learn | 0.1.3.3.6 |
| Wire protocols, API surfaces, error codes, edge and relay rules | 0.1.3.3.7 |
| Byte, round-trip, CPU and energy budgets and how they are measured | 0.1.3.3.8 |
| Crate layout, test and model plan, milestones | 0.1.3.3.9 |
| Librarian role, scaling control loop, serving-set policy | 0.1.3.3.10 |
| Costs, metering, payment, funding | 0.1.3.3.11 |
| Ownership transfer, succession, recovery policy, holds, lawful requests, erasure policy, takedown | 0.1.3.3.12 |
| Service levels, incident response, upgrades, ceremonies, operator authority | 0.1.3.3.13 |

## Method

1. Read your specification in full. Read the "Changes needed elsewhere" section of **every** resolution record and collect each item addressed to your specification.
2. For each item:
   - If it concerns a mechanism **you own**, decide it on the merits. Adopt it by editing your text, or decline it with a short reason. You are the authority for that mechanism, and you must not leave the two documents disagreeing silently.
   - If it concerns a mechanism **another document owns**, read that document's current text for the mechanism and make your specification agree with it. Replace any restatement of the owner's records, state machines or rules with a short reference to the owner's section, keeping only what is specific to your document.
3. Look for anything else in your specification that restates another owner's mechanism, and reduce it to a reference in the same way. The aim is that each definition appears once in the whole set. Do not remove content that only your document holds.
4. Check your numbers (sizes, periods, thresholds, quorum rules) against the owner of each number and make them agree. Where the owners themselves disagree, do not pick silently: record it in your report.
5. Keep invariants numbered and the "Decision text" section exact. Raise the revision note at the top by one and list what changed. Use the Edit tool for precise edits; for large structured changes you may write a Python script into your scratchpad with the Write tool and run it. Never put document text containing backslashes in a shell heredoc.
6. Write a record at `0.1.3.4 - Decisions\reconciliation-2\specNN reconciliation.md` (create the folder if missing) with frontmatter: the `ha` your task message gives, `object_type: "review-record"`, `creator: "1.1.10.1.keel (delegated agent)"`, `created` as today's date, `status: "complete"`, `visibility: "public"`. It contains:
   - a table of every item addressed to your specification: source record, the item, adopted / declined / aligned-to-owner, section changed, reason;
   - "Reduced to references": what you replaced with a reference, and to where;
   - "Still disagrees": anything your specification still disagrees with another document about, with both positions;
   - "Changes for the overview": exact sentences the overview should change, since nobody but its author edits it;
   - the size of your specification before and after.

## Final report

Under 180 words: items adopted, declined and aligned; bytes before and after; the most important remaining disagreement; changes the overview needs.
