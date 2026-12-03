# The first hour for a visitor

This document is written to the STE writing rules (documentation standard 0.1.3.2.6, stage 1).

**Status:** draft 1, 2026-12-03.

An earlier review of a launch plan (October 2026) found this fault: a visitor who "joins" gets nothing to do.
This document gives the answer. It is the text for a `CONTRIBUTING.md` file and for the landing page.

## 1. What this project is today

- A plan for an open-source graph database with one permanent address for each thing and a signed record for
  each connection.
- One founder. No funding. No product. No outside users.
- The plan and the reviews of the plan are public. No draft of the data model has the result "sound" from the
  two reviewers together.

## 2. Three things that you can do now

### 2.1 Find a fault (30 to 60 minutes)

1. Read the guide for readers: `0.1.3.6 The Hypernet Database - Guide for Readers.md`. It has diagrams.
2. Read section 12 of the guide. It lists what is not solved.
3. Select one rule in the data model (`0.1.3.3.14`) and try to break it. A good question: "Can two honest
   computers get two different answers from this rule?"
4. Open an issue with the label `fault`. Give the rule number, the smallest example, and the result that you
   think is wrong.

We record each fault in the public fault ledger (`FAULTS.md`) with your name or handle, the date, and the
result: confirmed, not confirmed, or open. A confirmed fault changes the next draft, and the draft names you.

### 2.2 Give a skilled opinion (one hour)

We need persons who know these subjects:

| Subject | The question that we cannot answer alone |
|---|---|
| Distributed systems | Is the handoff of an entity between ranges correct when messages are late or lost? |
| Cryptography | The plan needs a proof that a range gives the same answer to each reader. Which known construction fits? |
| Graph query languages | Should the query language be a known standard (GQL) or a new one? |
| Rust | How do we structure the first crate so that the storage engine can change later? |
| 3D and WebXR | How does a person move in a graph of a million nodes and not get lost? |
| Law (nonprofit, securities) | What legal form makes "no company owns the data" true? |

Open an issue with the label `opinion`.

### 2.3 Build a small thing (a weekend)

The database has no code, and we will not write it until the plan is accepted. These small tools do not depend
on an open decision:

- a library that reads and checks an address;
- a tool that draws the address tree of this repository in 3D in a browser;
- a model-check program for one rule of the data model (three exist in Python; none covers replacement, erase,
  or later versions).

## 3. What you get

- Your name in the fault ledger and in the draft that your work changed.
- An honest answer. If we think that you are wrong, we say why, in public.
- No payment. The project has no money. If that changes, the rule for payment will be public before the first
  payment.

## 4. Rules

- Be direct about the work and kind to the person.
- Do not put personal data of any person in an issue.
- Security faults in running software: do not open a public issue. The address for private reports will be on
  the landing page.
