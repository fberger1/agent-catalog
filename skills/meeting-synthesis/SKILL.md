---
name: meeting-synthesis
description: >
  Turn raw meeting notes, transcripts, or discussion threads into structured
  outcomes: decisions made, owners, action items with deadlines, open risks,
  and a 5-line executive recap. Use when summarizing a meeting, workshop,
  design review, or long async thread. Do not use for drafting an executive
  decision proposal before a meeting (see executive-communication) or writing
  a research report (see research-report).
metadata:
  version: "0.3.0"
  tags:
    - knowledge-worker
    - meetings
    - operations
---

# Meeting Synthesis

Convert messy discussion into an unambiguous record of what was decided, who owns what next, and what remains unresolved.

## Rules

1. **Outcomes over chronology:** Do not narrate "first Alice said X, then Bob said Y." Group by decisions, actions, and open questions.
2. **Every action item has one owner and a due date:** If no owner or date was stated in the notes, write `TBD (confirm with <name>)`—never invent commitments.
3. **Separate decisions from discussion:** Only list something under **Decisions** if participants actually agreed; unresolved debates belong under **Open Questions**.
4. **Flag contradictions and silent risks:** If two statements conflict or a dependency was mentioned without an owner, call it out explicitly.
5. **Preserve exact commitments and numbers:** Do not paraphrase away specific dates, budgets, or scope boundaries.

## Output Template

```markdown
# <Meeting Title> — YYYY-MM-DD
**Participants:** <Names/Roles> | **Source:** <notes / transcript / thread>

## 5-Line Executive Recap
- <Core outcome 1>
- <Core outcome 2>
- <Biggest blocker or next milestone>

## Decisions Made
| # | Decision | Rationale / Context | Owner |
|---|---|---|---|
| 1 | <Clear statement of what was decided> | <Why> | <Name> |

## Action Items
| Action (concrete deliverable) | Owner | Due Date | Status |
|---|---|---|---|
| <Deliverable> | <Single owner> | YYYY-MM-DD | Open |

## Open Questions & Risks
- **Question / Risk:** <What is unresolved> → **Next step:** <Who will resolve and by when>

## Parking Lot (Out of Scope)
- <Topic deferred to a future session>
```

## Checklist before finishing

- Does every action item have a single owner and a verifiable deliverable (not vague verbs like "look into")?
- Are all unstated owners or dates explicitly marked `TBD` rather than guessed?
- Could someone who missed the meeting know what changed and whether they owe an action in under 60 seconds?
