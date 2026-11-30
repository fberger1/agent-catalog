---
name: paperclip-board-contract
description: >
  Paperclip's board-side contract (company setup, org structure, managing agents
  and tasks, approvals, budgets, delegation, import/export, activity log), with
  verbatim upstream docs in references/. Use when building or changing board
  tooling, company bootstrapping, governance rules, or any code that creates
  companies, agents, goals, or routines as the board. Do not use for agent-side
  heartbeat behavior (see paperclip-agent-contract).
metadata:
  version: "0.2.0"
  tags:
    - paperclip
    - contract
    - governance
---

# Paperclip Board Contract

The board is the human governance side of Paperclip: creating companies and agents, setting goals and budgets, and deciding approvals. In `local_trusted` mode, requests on loopback without a bearer token act as the board, so tooling must carefully enforce boundaries when acting on behalf of agents. Verbatim upstream docs live in `references/` (`references/SOURCES.json`).

## Rules

1. **Read the matching reference before changing board tooling.**
2. **Keep governed actions with people:** approval decisions, hiring approvals, budget overrides, and agent termination belong to the board, not autonomous agents.
3. **Never edit files in `references/`.** Record intentional project-level deviations in the repository's architecture document (`record-design-decision`).
4. **Preserve `local_trusted` compatibility** when tooling supports loopback development without an API key, and never widen an agent's allowed board actions without explicit user approval.
5. **Confirm against your target Paperclip server** before relying on evolving API fields.

## Which reference to read

| Change area | Read in `references/` |
|---|---|
| Creating a company, goals, CEO, org chart, initial launch | `creating-a-company.md`, `org-structure.md`, `editing-first-task-texts.md` |
| Creating, configuring, pausing, or terminating agents; hiring | `managing-agents.md`, `approvals.md` |
| Issues, assignment, status lifecycle, delegation | `managing-tasks.md`, `delegation.md` |
| Approval types and board overrides | `approvals.md` |
| Budgets, cost tracking, hard stops | `costs-and-budgets.md` |
| Company export and import (company packages) | `importing-and-exporting.md` (and `company-creator` for `agentcompanies/v1`) |
| Audit trail and debugging | `activity-log.md`, `dashboard.md` |
| Execution workspaces and runtime services | `execution-workspaces-and-runtime-services.md` |

## Checklist before finishing

- Cite the board reference your change relies on.
- Run the repository's test suite (defined in `AGENTS.md`).
- Verify non-destructive changes against Paperclip's preview/read endpoints before mutating live companies.
