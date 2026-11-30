---
name: paperclip-agent-contract
description: >
  Paperclip's agent-side contract (heartbeat, checkout, task workflow, execution
  policy, comments, approvals, cost reporting, skills store, external-bot
  runners), with verbatim upstream docs in references/. Use when building or
  changing how an agent, adapter, or external bot talks to Paperclip as an
  agent. Do not use for board-side actions (see paperclip-board-contract) or
  company package authoring (see company-creator).
metadata:
  version: "0.2.0"
  tags:
    - paperclip
    - contract
    - agents
---

# Paperclip Agent Contract

Paperclip defines how an agent behaves on each heartbeat wake and which API calls it makes. Verbatim upstream specifications live in `references/` (provenance in `references/SOURCES.json`, rules in `web-reference-sources`).

## Rules

1. **Read the matching reference before changing code.** Use the lookup table below.
2. **Respect the heartbeat and checkout invariants:** check out an issue before starting work, never retry a `409` checkout conflict, include `X-Paperclip-Run-Id` on mutating writes during runs, and leave human approvals to the board.
3. **Never edit files in `references/`.** They are verbatim upstream copies. If a project intentionally deviates from the contract, record the difference in the project's architecture doc (`record-design-decision`).
4. **Verify against the running server when in doubt.** Upstream evolves; confirm endpoint behavior against your target Paperclip server version before assuming.

## Which reference to read

| Change area | Read in `references/` |
|---|---|
| Wake handling, issue resolution, inbox, checkout, release | `heartbeat-protocol.md`, `task-workflow.md`, `how-agents-work.md` |
| Review & approval stages on an issue (execution policy), reviewer gates | `execution-policy.md` |
| Comments, mentions, structured decisions, chat messages | `comments-and-communication.md` |
| Approval requests and resolutions, hire requests | `handling-approvals.md` |
| Cost events and budget awareness | `cost-reporting.md` |
| Skills Store (catalog, GitHub/URL import, local skills, trust levels) | `skills-store.md` |
| Adapter outputs & two-way external bot integration | `create-agent-adapter.md`, `external-bot-integration.md`, `external-bot-release-contract.md`, `external-bot-runner-architecture.md`, `external-bot-onboarding-and-prompts.md`, `external-bot-conformance-tests.md`, `external-bot-troubleshooting-and-deployment.md`, `external-bot-dot-case-study.md` |

## Checklist before finishing

- Cite the contract step or reference file your change relies on.
- Run the repository's test suite (defined in `AGENTS.md`).
- Update the project's architecture or deviation notes if your change alters how the project interacts with Paperclip.
