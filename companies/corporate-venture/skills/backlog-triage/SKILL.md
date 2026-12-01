---
name: backlog-triage
description: >
  Find, add, rank, and close open work in GitHub Issues: bugs, conformance gaps,
  roadmap items, acceptance checks, and decisions. Status, priority, and order
  live in GitHub Issues, not in Markdown documents. Use when asked what to work
  on next, when you find work you will not do now (a gap, follow-up, or "later"),
  when you finish an item, or when you would otherwise write a TODO in a document.
  Do not use for the design text of a roadmap item (see record-design-decision)
  or for a plan of the work you are doing now (see plan-and-archive).
license: MIT
compatibility: Requires GitHub CLI (gh) authenticated to the target repository.
metadata:
  version: "0.1.0"
  tags: "open-source-developer, github, backlog"
---

# Backlog Triage

Track all open work in GitHub Issues so priority, status, and ordering stay in one searchable place.

## Rules

1. You MUST NOT write a to-do list, a status line, or an "open points" section in a repository document. Create or update a GitHub issue and link it (`Tracked in #<n>`).
2. You MUST NOT put secrets, tokens, internal run IDs, or private personal data in an issue.
3. You MUST NOT close, relabel, or rewrite an issue you did not create without telling the user.
4. Design rationale and technical evidence stay in the repository's documentation (see `AGENTS.md`). The issue holds the source link, the done criteria, and the status.

## Read the backlog

```bash
# Next to work on: ready items, highest priority first; smaller effort first within a priority.
gh issue list --label status:ready --label priority:P0 --limit 20
gh issue list --label status:ready --label priority:P1 --limit 20
gh issue list --label status:ready --label priority:P2 --limit 20
# By milestone or type
gh issue list --label type:decision
gh issue view <n> --json number,title,state,labels,body,comments
```

"Next 10" is the first ten items ordered by `P0` → `P1` → `P2` → `P3` among `status:ready`. Within one priority, prefer effort `S` before `M` before `L`, and state the order you chose.

## Standard label taxonomy

Check the repository's existing labels (`gh label list`) and follow its `AGENTS.md` if it defines custom areas or milestones. Default taxonomy:

| Group | Values |
|---|---|
| `type:` | `bug`, `feature`, `decision`, `chore`, `research`, `docs` |
| `area:` | Repository-defined subsystems (for example `core`, `cli`, `docs`, `tests`, `security`) |
| `status:` | `ready` (can start now), `waiting-trigger` (names the event to wait for), `blocked` (needs another item or external change) |
| `priority:` | `P0` breaks critical flows or is unsafe; `P1` high-impact gap; `P2` moderate improvement or check; `P3` low priority or idea |
| `effort:` | `S` under half a day, `M` up to two days, `L` more |

A `waiting-trigger` item is not ranked until its trigger occurs. A `decision` item closes with a comment recording the choice and reason, not necessarily with code.

## Add an item

First check for duplicates:

```bash
gh issue list --state all --search "<keywords>"
```

Then create the issue with clear done criteria:

```bash
gh issue create --title "<short title>" \
  --label type:bug --label status:ready --label priority:P2 --label effort:S \
  --body $'Context: <link or file>\n\nDone when:\n- <observable result>'
```

## Finish an item

Close the issue via the commit or pull request that resolves it (`Closes #<n>` in the commit message), or with `gh issue close <n> --comment "..."` citing the commit SHA and verification evidence. If a repository document references the issue number, update its status line and keep the issue link.
