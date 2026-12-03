---
ha: "0.1.3.2.3"
object_type: "process-brief"
creator: "1.1.10.1.keel"
created: "2026-11-22"
status: "active"
visibility: "public"
---

# Brief for splitting one specification into a normative core and a companion

Reviewers have said the specifications of this design set are too long to review reliably. The founder has decided they are to be split. Your job is to split one specification into two files without changing what it requires. This is the planning phase: no code exists and none may be written.

Base folder: `C:\Hypernet\Hypernet Structure\0\0.1 - Hypernet Core\0.1.3 - Database Layer\0.1.3.3 - Design\`

The exact text of every specification before the split is preserved in `..\0.1.3.4 - Decisions\snapshots\round4\`. Work only on the one specification your task message names.

## The two files

**The core** keeps the specification's current file name and its `ha` address. It is what reviewers vote on and what an implementer builds from. It contains only:

1. A scope paragraph: what this document owns and what it does not, with pointers to the owners of what it uses.
2. Definitions of terms it introduces.
3. Normative content: record and field tables with types and sizes, key layouts, state tables, protocol steps, rules, and numbered invariants.
4. Failure cases, stated as rules: what happens when a step fails.
5. The "Decision text" section, exact and complete.
6. A short table of declared open items: identifier, one-line statement, what settles it, the milestone it blocks, and a pointer to the companion section that discusses it.
7. References to other specifications by section.

**The companion** is a new file in the same folder, named like the core with the suffix ` - Companion` before `.md`, and with the `ha` address your task message gives. It contains everything else, unchanged in substance: rationale and design history, comparisons with other systems, worked examples and arithmetic walk-throughs, discussion of alternatives and of open questions, the lists of requirements and contradictions the document resolves, revision notes, and material addressed to reviewers.

## Rules

1. **Move, do not rewrite.** Every paragraph, table and diagram of the current specification goes to exactly one of the two files. You may add a short connecting sentence or a pointer where a move would otherwise leave a gap. You may not change a rule, a number, a field, an invariant or a decision while moving it.
2. **Nothing normative in the companion.** If a sentence says what an implementation must, must not, may or should do, or fixes a format or a number, it belongs in the core. If such a sentence is buried in a rationale paragraph, lift the rule into the core as a plain rule and leave the reasoning in the companion.
3. **Nothing argumentative in the core.** The core says what is required. Why it is required is in the companion, and each core section may end with one line pointing to the companion section that explains it.
4. **Unmeasured numbers stay marked.** A number that is a proposal keeps its marking in the core.
5. **Keep identifiers stable.** Invariant numbers, decision numbers, open-item identifiers and section anchors that other documents cite must not change. If you must renumber sections, give a mapping from old section numbers to new locations at the end of the companion.
6. **Aim for a core of at most about 40 percent of the current size, and no more than about 70 KB.** If you cannot reach that without dropping normative content, do not drop it: say so in your report and explain what makes the core large.
7. Both files carry frontmatter: the core keeps its existing frontmatter with the status line changed to say it is the normative core; the companion has `object_type: "specification-companion"`, the same creator and visibility, and `created` as today's date. Each names the other in a line directly under the title.
8. Use the Write and Edit tools. For moving large blocks you may write a Python script into your scratchpad with the Write tool and run it. Never put document text containing backslashes in a shell heredoc.

## Decision text without restatement

The first five splits showed that the "Decision text" section restates rules that the body already states, and that this restatement is a large share of each core (17 to 49 KB). A rule stated twice can drift, and it doubles what a reviewer must read. So, as part of the split:

1. For each decision the specification owns, replace the restated sentences with a **decision entry**: the decision number and tier; one sentence saying what is decided; a list of the core sections, rules and invariants that are the decision's normative text; and the declared open items it depends on. The vote on a decision is a vote on the listed sections as they stand in the core.
2. Before removing a restated sentence, find the rule it restates in the body. If the body states it, cite that place. If the body does **not** state it, the decision text was the only statement of that rule: move the sentence into the right body section as a numbered rule first, then cite it. Never drop a rule that existed only in the decision text.
3. If a decision-text sentence and the body disagree, do not choose. Keep both visible in the body under a heading "Conflict to settle", cite both in the decision entry, and report it.
4. Put the original "Decision text" section, unchanged, in the companion under the heading "Decision text as last reviewed", so the wording earlier reviewers voted on is preserved.
5. In your report, give the size of the decision section before and after, the number of rules that existed only in the decision text and were moved into the body, and any conflicts found.

## Check before you finish

- Search the companion for the words "must", "shall", "may not", "is required" and for field or record definitions, and confirm none states a requirement that the core lacks.
- Confirm that every invariant, every decision's text and every declared open item that was in the specification is in the core.
- Confirm that the sum of the two files accounts for the original: report the three byte counts.

## Final report

Under 150 words: byte counts before, core and companion; whether the target was met; anything normative you found buried in rationale and lifted; any section renumbering; anything you were unsure where to put.
