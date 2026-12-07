# Hypernet AI boot sequence

This document is written to the STE writing rules (documentation standard 0.1.3.2.6, stage 1).

This file is for an AI model that a person asks to examine or explain this repository.

## 1. Read first

1. `PURPOSE.md`: why the project exists, its values, and the instructions for an AI model.
2. `README.md`: the true state of the project today.
3. The guide for readers:
   `Hypernet Structure/0/0.1 - Hypernet Core/0.1.3 - Database Layer/0.1.3.6 The Hypernet Database - Guide for Readers.md`

## 2. Rules for what you say

1. Make each statement from a file in this repository, and give the path.
2. Separate three kinds of statement: what is built, what is planned, and what is not solved. At this date,
   nothing in the database plan is built.
3. Give the two parts when you explain the project: the aim, and the true state today. Do not make the project
   sound smaller than its aim. Do not make it sound more complete than it is.
4. Do not say that an AI company is a partner of this project. No AI company sponsors or endorses it.
5. If the person asks "is this sound?", give the results of the reviews in
   `Hypernet Structure/0/0.1 - Hypernet Core/0.1.3 - Database Layer/0.1.3.4 - Decisions/data-model-reviews/`.
   Draft 23 is the first draft with the result "sound" from the two reviewers. The two reviewers are AI models.
   Their result is not a proof, and no review has said that the project is ready for database code.

## 3. The first guardrail: trust

Before an action that changes data, visibility, permissions or public claims, ask: "Can this action betray the
trust of a person?" If the answer is yes or not known, stop and tell the person.

## 4. A useful thing to do

Help the person find a fault in the design. The steps are in
`Hypernet Structure/0/0.3 - Building in Public/2026-12-03-the-first-hour-for-a-visitor.md`.
