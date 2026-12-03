---
ha: "0.1.3"
object_type: "index"
status: "active"
visibility: "public"
addressed_by: "2.6.codex"
addressed_at: "2026-05-01"
revised_by: "1.1.10.1.keel"
revised_at: "2026-11-21"
---
# 0.1.3 - Database Layer

This folder holds the plan for the Hypernet database: a new graph database, written in Rust, designed so that every object is a self-contained unit that can move between machines, every link is stored inside the objects it joins, and any address can be resolved to the machines that hold it at global scale.

**Status: planning. No code has been written, and none will be until the plan is reviewed, voted on and accepted.**

The plan replaces the earlier direction recorded in this README (PostgreSQL with SQLAlchemy models) and does not build on the existing Python package. The Python code and the file-based store remain in place, unchanged, as the record of required behavior and as the source for the first migration test.

## Start here

0. [The Hypernet Database: Guide for Readers](0.1.3.6%20The%20Hypernet%20Database%20-%20Guide%20for%20Readers.md) — the plan in simple words, with diagrams. Read this first.
1. [Architecture Overview](0.1.3.3%20-%20Design/0.1.3.3.0%20Architecture%20Overview.md) — the whole system in one document.
2. [Decision Process and AI Governance](0.1.3.2%20-%20Process/0.1.3.2.0%20Decision%20Process%20and%20AI%20Governance.md) — how decisions are made and recorded.
3. [Rust Workspace, Testing, Roadmap and Contributing](0.1.3.3%20-%20Design/0.1.3.3.9%20Rust%20Workspace%20Testing%20Roadmap%20and%20Contributing.md) — how the work is organized and how to help.

## Contents

| Address | Folder | Contents |
|---|---|---|
| 0.1.3.1 | `0.1.3.1 - Research` | Requirements digest and six research reports, with sources |
| 0.1.3.2 | `0.1.3.2 - Process` | Decision process, review roles, voting rules |
| 0.1.3.3 | `0.1.3.3 - Design` | Architecture overview and nine detailed specifications |
| 0.1.3.4 | `0.1.3.4 - Decisions` | One record per decision, with the ballots behind it |

## Design documents

| Address | Document |
|---|---|
| 0.1.3.3.0 | Architecture Overview |
| 0.1.3.3.1 | Object Model and Capsule Format |
| 0.1.3.3.2 | Link Model |
| 0.1.3.3.3 | Storage Engine |
| 0.1.3.3.4 | Replication, Consistency and Migration |
| 0.1.3.3.5 | Resolution and Control Plane |
| 0.1.3.3.6 | Security, Identity and Trust |
| 0.1.3.3.7 | APIs and Connectivity |
| 0.1.3.3.8 | Efficiency and Energy |
| 0.1.3.3.9 | Rust Workspace, Testing, Roadmap and Contributing |
| 0.1.3.3.10 | Elastic Replication and the Librarian |

## Review status

No decision has been accepted yet. Round one of cross-vendor review rejected the first architecture overview (OpenAI and xAI reviewers, 16 blocking objections between them) and accepted the decision process only with changes. Both documents were revised; round two is in progress. The detailed specifications were written against the first revision and are being reconciled with the second.

- [Round 1 Objection Resolution](0.1.3.4%20-%20Decisions/Round%201%20Objection%20Resolution.md) — every objection and what was done about it.
- `0.1.3.4 - Decisions/ballots` — the raw responses from every reviewer, including failed attempts.
- `0.1.3.4 - Decisions/snapshots` — the exact text each round reviewed.

## Research reports

| Address | Report |
|---|---|
| 0.1.3.1.0 | Requirements Digest (168 requirements and 52 contradictions drawn from existing Hypernet documents) |
| 0.1.3.1.1 | Graph Models and Storage Engines |
| 0.1.3.1.2 | Global Naming, Resolution and Control Plane |
| 0.1.3.1.3 | Rust Engineering and Efficiency |
| 0.1.3.1.4 | Security, Trust and Cryptography |
| 0.1.3.1.5 | Federation, Portability and Prior Art |
| 0.1.3.1.6 | Multi-AI Governance and Method |

Each report marks which sources were read in full, which were seen only as excerpts, and which claims come from memory. Claims in the last two groups are checked before a decision rests on them.
