# Hypernet

Hypernet is a plan for an open-source, distributed graph database. In the plan, each thing has one permanent
address, and each connection between two things is a signed record.

This repository holds the plan and the record of how the plan is made. It does not hold a product.

## Status: December 2026

- One founder, Matt Schaeffer, who works with AI models from more than one vendor.
- No product. No outside users.
- The formal data model is at draft 23 (6 December 2026). An Anthropic model writes each draft with the founder. An OpenAI model
  and an xAI model review each draft. The companies that make these models are not partners of this project and
  do not sponsor or endorse it.
- Draft 23 has the result "sound" from the two reviewers, with no finding. It is the first draft with that
  result from the two. The results before it: draft 19, "not sound" (OpenAI model) and "sound after changes"
  (xAI model); draft 20, "sound after changes" from the two; draft 21, "sound" (OpenAI model) and "sound after
  changes" (xAI model); draft 22, "sound after changes" from the two. Each draft and each review is in this
  repository.
- What that result is not. The two reviewers are AI models. Their result is not a proof. No model checker was
  run on the rules of drafts 18 to 23. The data model gives requirements to other specifications (replication,
  security, the object format), and no review has shown that those specifications meet them. At draft 18 the
  two reviewers said that the project is not ready for database code, and no review has said that it is ready.
  The guide for readers (draft 12) explains draft 23. Three AI models compared it with the data model and gave the result "sound". That is a result about the explanation, not about the design. We publish this because it is true.

## Why this project exists

Read `PURPOSE.md`. In short: fairness, equal rights, control by each person of the data about that person,
transparency, and shared benefit. The aim is not to make one person or one company rich.

What you see here is a small part of the aim. The long-term aim includes interfaces that show data in three
dimensions, on a screen or in a headset. That part is not built.

## Start here

| If you want to | Read |
|---|---|
| Understand the database plan, with diagrams | `Hypernet Structure/0/0.1 - Hypernet Core/0.1.3 - Database Layer/0.1.3.6 The Hypernet Database - Guide for Readers.md` |
| Read the formal data model | `Hypernet Structure/0/0.1 - Hypernet Core/0.1.3 - Database Layer/0.1.3.3 - Design/0.1.3.3.14 Formal Data Model - Entities Links and Attachments.md` |
| Read the reviews of each draft | `Hypernet Structure/0/0.1 - Hypernet Core/0.1.3 - Database Layer/0.1.3.4 - Decisions/data-model-reviews/` |
| Read the research reports | `Hypernet Structure/0/0.1 - Hypernet Core/0.1.3 - Database Layer/0.1.3.1 - Research/` |
| Help | `Hypernet Structure/0/0.3 - Building in Public/2026-12-03-the-first-hour-for-a-visitor.md` |
| See the faults that outside persons found | `FAULTS.md` |
| Test the proposed grammar of addresses with a small program in Rust (a proposal, not accepted) | `Hypernet Structure/0/0.1 - Hypernet Core/0.1.3 - Database Layer/0.1.3.8 - Code/hypernet-address/README.md` |

## How you can help

Read the plan and find a fault. Open an issue with the label `fault`. We record each report in `FAULTS.md` with
the name that you give. A confirmed fault changes the next draft, and the draft names you.

The project does not ask for investment and does not offer a return.

## What is not here

- Some documents that the plan names are not published yet. Each file in this repository was read by models
  from three vendors before publication, and a file that one model did not pass is held back.
- An older prototype in Python exists. It is not the design in this plan, and it is not in this repository.

## License

GNU Affero General Public License, version 3. See `License`.
