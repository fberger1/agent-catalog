---
name: record-design-decision
description: >
  Record an architectural or design choice, with its reason and the requirement
  it serves, in the project's decision register (defined in AGENTS.md, e.g.
  ARCHITECTURE.md or docs/adr/). Use when a change adds, reverses, or relies on
  a design choice (a new mechanism, rejected alternative, or limit), or when you
  would otherwise explain a "why" only in chat or a code comment. Do not use for
  open work or status (see backlog-triage) or for a step-by-step execution plan
  (see plan-and-archive).
metadata:
  version: "0.1.0"
  tags:
    - open-source-developer
    - architecture
    - adr
---

# Record a Design Decision

Future readers must be able to find why the system is built the way it is without reading the conversation that produced it. Check the project's `AGENTS.md` for the location of its decision register (for example a Decision Register table in `ARCHITECTURE.md` or numbered ADRs under `docs/adr/`).

## Rules

1. You MUST add or update an entry in the project's decision register when your change introduces, reverses, or depends on a significant design choice. Use the next free identifier (for example `D-nn` or `ADR-nnn`). Never reuse or renumber an ID.
2. Each entry records:
   - **Decision** (one clear sentence),
   - **Requirement / driver** it serves (requirement ID or `process`),
   - **Reason** (one concise sentence),
   - **Detail location** (where rejected alternatives and evidence live).
3. If a decision implies a new product requirement not yet documented, update the requirements document or ask the owner before inventing one.
4. A reversed decision keeps its row or record. Mark it superseded and cite the replacement ID and date (for example `"Superseded by D-14 on YYYY-MM-DD"`).
5. Put rejected options and supporting evidence in the linked detail section or research report (`research-report`), not crammed into a summary table cell.
6. You MUST NOT record status, priority, or to-do items in the decision register (`backlog-triage`).

## Checklist before finishing

- The decision ID is unique and monotonically assigned.
- Every referenced requirement ID and section heading exists.
- The repository's doc/glossary checks and test suite (see `AGENTS.md`) pass.
