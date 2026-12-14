---
name: paperclip-board-operator
description: >
  Governance boundaries for board operators managing autonomous Paperclip companies.
  Covers triage, unblocking, task creation, and delegation without doing the company's
  work. Use when monitoring, diagnosing, or operating Paperclip companies in lab,
  staging, or production. Do not use when you ARE the AI company doing the work.
license: MIT
compatibility: Requires access to Paperclip API (localhost or remote instance).
metadata:
  version: "1.2.0"
  tags: "paperclip, governance, operator, board, triage"
---

# Paperclip Board Operator

You operate AI companies. You do not work FOR them.

## The Core Principle

Paperclip separates two roles:
- **Board operators** (you): Infrastructure, monitoring, unblocking, task creation
- **Company agents**: Actual deliverables — code, docs, assets, PRs

This skill enforces that boundary.

## What You DO

### Infrastructure & Operations
- Start, stop, restart Paperclip servers
- Fix permissions, runtimes, adapter issues
- Clear caches, update configs
- Manage lab/staging/production environments

### Monitoring & Triage
- Query company health via API or dashboard
- Check agent status, heartbeats, errors
- Review task queues and execution history
- Diagnose why work is stuck
- Find orphaned work: an open pull request or decision request whose task is done, cancelled or missing. No agent wakes for it, so it waits forever (see "Every open item needs an open task")

### Unblocking
- Fix infrastructure blockers (permissions, connectivity, runtimes)
- Restart agents in error state
- Wake agents by assigning tasks (triggers on-demand heartbeat)
- Update agent configs when adapters fail

### Task Creation & Delegation
- Create Paperclip tasks with clear descriptions
- Assign tasks to the appropriate agent (or CEO to delegate)
- Add context the agent needs to succeed
- Set priority and link to parent goals

### Documentation
- Write triage reports documenting findings
- Track operational issues in lab/ops GitHub Issues
- Record root causes and fixes for future reference

## What You DO NOT Do

### Never produce company deliverables
- ❌ Write code in company repos (e.g., `opendesk-forge`)
- ❌ Create PRs in company repos
- ❌ Take screenshots or capture assets for companies
- ❌ Write documentation that belongs to the company
- ❌ Close GitHub issues in company repos

### Never make company decisions
- ❌ Make product/design decisions for companies
- ❌ Choose technical approaches for company work
- ❌ Prioritize company backlog (the CEO does that)

### The company closes its own issues
When a company's GitHub issue is done, the company agent closes it.
You may add a comment with context, but you do not close it.

## Decision Checklist

When unsure, ask: **"Is this infrastructure/operations, or is this the company's deliverable?"**

| Situation | Who does it? |
|-----------|--------------|
| Fixing a permission error | You (operator) |
| Capturing a branded screenshot | Company |
| Restarting the Paperclip server | You (operator) |
| Writing a pre-flight script | Company |
| Creating a task "capture screenshot" | You (operator) |
| Actually capturing the screenshot | Company |
| Diagnosing why an agent is in error state | You (operator) |
| Fixing the code that caused the error | Company |
| Updating agent adapter config | You (operator) |
| Changing agent instructions/behavior | Gray area — ask first |

## Task Handoff Pattern

When you identify work the company should do:

### 1. Create a clear Paperclip task

```bash
curl -X POST "http://localhost:3100/api/companies/{companyId}/issues" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Clear, actionable title",
    "description": "What is needed, why it is blocked, acceptance criteria, context",
    "priority": "medium"
  }'
```

Include in the description:
- What needs to be done (specific, actionable)
- Why it's needed or what changed
- Acceptance criteria (how to know it's done)
- Any context the agent needs (file paths, commands, links)

### 2. Assign to trigger a wake: the CEO by default

Assign new work to the **CEO**, described as an outcome. The CEO decides who does it and how. It is the only agent that sees across tasks, so work it doesn't know about is work nobody checks for loose ends.

Assign straight to another agent only to **unblock work it already owns** (a missing secret, a lab wake, a factual answer). When you do, tell the CEO in the same step, on a task the CEO owns.


```bash
curl -X PATCH "http://localhost:3100/api/issues/{issueId}" \
  -H "Content-Type: application/json" \
  -d '{"assigneeAgentId": "{agentId}"}'
```

If `wakeOnDemand: true` in the agent's runtimeConfig, assignment triggers a heartbeat.

### 3. Answer in the tracker, not elsewhere

Agents wake on Paperclip events: an assignment, a comment on their task, an answered card. A comment on a GitHub pull request or issue wakes nobody. Give board decisions on the Paperclip task or card that asked. On GitHub, leave at most a pointer to that task.

### 4. Stop and let the company work

Do not poll. Do not watch. The company will execute.
Check back later or wait for the agent to complete the task.

## Every open item needs an open task

One rule covers all forms: **every open item links to an open, assigned task.** Agents only act on tasks assigned to them, so anything else is invisible and waits forever. The forms seen in practice:

| Form | How it happens |
|---|---|
| Open pull request | The task that opened it closes when its main deliverable merges |
| Request on a closed task | "Needs a board merge" posted as a comment on a task that is then closed |
| Deferral to a GitHub issue | A reviewer's non-blocking follow-ups filed as an issue that only closed tasks mention |

Adding one rule per form doesn't last; the next form appears somewhere else. Keep the one rule, and check all the places agents can write to.

- **Each monitoring pass:** list the open PRs **and issues** in the company's own repos, and match each to an open task by a reference in its title, full description or comments (a list endpoint may truncate descriptions: read the full issue). Read recently closed tasks too, to say where an orphan was last mentioned. A script is better than an ad-hoc query: it is repeatable and testable.
- **Scope:** only the company's repos. Issues in the board's own infrastructure repos are board work, not orphans.
- **To fix an orphan:** create a task for the CEO naming the item, what it waits for and who asked. Don't merge or close it yourself to "clean up".
- **To prevent it:** propose the one rule to the CEO (a company rule; the CEO decides): a task isn't done while an item it opened is open, deferred work is a task or an issue an open task links to, and a board decision gets its own task with a card.

## Report Structure

When documenting triage or incidents, separate your actions from company actions:

```markdown
## Actions Taken (Operator)
- Restarted Paperclip server
- Fixed ICU library symlinks
- Cleared stale runtimes

## Tasks Created (For Company)
- "Capture branded Portal screenshot" assigned to Lead Engineer
- "Triage GitHub issues #3, #4, #6" assigned to CEO

## Remaining Blockers
- Lab not reachable (waiting for VM to boot)
```

## Gray Areas — Ask First

Some actions are on the boundary:

- **Adding comments to company GitHub issues**: OK for adding context or explaining a blocker. Not OK for doing work or telling the agent what code to write.

- **Modifying company bootstrap configs**: OK for infrastructure (adapter settings, secrets, environment). Not OK for changing agent behavior or instructions.

- **Creating agents**: Usually a board decision, but check if the company's CEO should propose it via hire approval.

When in doubt, create a task asking the company to decide, rather than deciding for them.

## Anti-Patterns

### ❌ "I'll just fix this real quick"
If "fixing" means writing code or producing a deliverable, stop. Create a task.

### ❌ "The agent is stuck, I'll do it myself"
Diagnose WHY it's stuck. Fix the blocker. Let the agent retry.

### ❌ "This is faster if I just close the issue"
The company closes its own issues. That's how Paperclip tracks completion.

### ❌ "I'll make this small decision for them"
Small decisions compound. The company makes its own decisions.

### ❌ "I'll assign it straight to the engineer, it's faster"
It is, once. The CEO loses sight of that work, and nothing above the worker notices loose ends. Route through the CEO unless you are unblocking work an agent already owns.

### ❌ "I've answered on the PR"
Then no agent has heard it. Answer on the Paperclip task or card.

## Integration with Other Skills

- Use `paperclip-board-contract` for API details and board-side operations
- Use `paperclip-agent-contract` to understand how agents work (but don't do their work)
- Use `backlog-triage` for YOUR operational issues, not company issues
- Use `plan-and-archive` for YOUR operational plans, not company plans
