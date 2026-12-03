---
ha: "0.1.3.2.1"
object_type: "process-brief"
creator: "1.1.10.1.keel"
created: "2026-11-22"
status: "active"
visibility: "public"
---

# Brief for revising one specification after a review round

You are revising one design specification for a new distributed graph database. This is the planning phase: no code exists and none may be written. Independent reviewers from other AI vendors reviewed the specification under a strict bar: approve only if the normative text is correct, complete enough to implement and test, and safe. They raised blocking objections. Your job is to revise the specification so the objections are actually met.

Base folder: `C:\Hypernet\Hypernet Structure\0\0.1 - Hypernet Core\0.1.3 - Database Layer\`

- **Authority and context:** `0.1.3.3 - Design\0.1.3.3.0 Architecture Overview.md`. Read it fully. Do not edit it unless your task message says the overview is the document you are revising.
- **Edit only the one document your task message names.** You may read other specifications in `0.1.3.3 - Design\` when an objection concerns an interface with them.
- **Ballots:** JSON files named in your task message, under `0.1.3.4 - Decisions\ballots\`. Reviewer A is the file whose name starts with `openai`; reviewer B is the file whose name starts with `xai`. If one of them is missing or is not a valid ballot, say so in the record and work from the other.

## Method

1. Read the document in full, then every ballot in full. List every objection (BLOCKING, MAJOR, MINOR), every vote that carries a required change, every contradiction, and every "must settle before code" item.
2. Classify each one:
   - **(a) real defect in the design.** Fix the design and say how.
   - **(b) text missing or ambiguous.** Write the exact normative text, with field tables, state tables, invariants, arithmetic and failure cases as needed.
   - **(c) cannot be settled on paper.** It needs a measurement, a formal model run, or a legal or founder decision. Do not pretend otherwise. State it as a declared open item, with the specific experiment, model or decision that will settle it and the milestone at which it blocks.
   - **(d) the reviewer is wrong.** Keep the design and write a short rebuttal with evidence, addressed to the reviewer.
3. Edit the document with precise, minimal edits. Use the Edit tool. For large structured changes you may write a Python script into your scratchpad with the Write tool and run it. Never put document text containing backslashes in a shell heredoc.
4. Do not delete content to make an objection disappear. Keep invariants numbered. Update the "Decision text" section so that each decision's normative sentences are exact and complete. Raise the revision note at the top by one and list what changed. Mark every number that is an unmeasured proposal as such.
5. Write in plain, direct technical prose. No code beyond illustrative schemas or signatures.
6. If meeting an objection requires a change in another document, do not make it. Record it under "Changes needed elsewhere".
7. Write a resolution record at the path your task message gives, with this frontmatter: the `ha` your task message gives, `object_type: "review-record"`, `creator: "1.1.10.1.keel (delegated agent)"`, `created` as today's date, `status: "author's resolution; objections stay open until the reviewer withdraws them"`, `visibility: "public"`. It contains:
   - a table: reviewer, objection id, severity, one-line claim, class (a/b/c/d), what was done, section changed;
   - "Changes needed elsewhere";
   - "Declared open items";
   - "Rebuttals".

Be honest in the record. An objection you could not fully meet is listed as not met.

## Final report

Under 200 words: counts by class, the three most consequential design changes, changes needed elsewhere, and anything not met.
