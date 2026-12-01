---
name: workshop-design
description: >
  Design an outcome-driven facilitated workshop, kickoff, planning session,
  retrospective, or decision meeting with a timed agenda, pre-work,
  anti-groupthink mechanics, and concrete exit artifacts. Use when planning a
  group working session so participants leave with a real decision or artifact
  instead of aimless discussion. Do not use to summarize a meeting that already
  happened (see meeting-synthesis).
metadata:
  version: "0.6.0"
  tags:
    - knowledge-worker
    - facilitation
    - workshops
---

# Workshop Design

Structure group working sessions backward from the concrete artifact or decision participants must produce by the end of the clock.

## Rules

1. **Start from the exit artifact, not the topic:** Define the exact tangible output (e.g., a prioritized top-5 roadmap, a signed-off risk matrix, a decided option) before designing a single agenda block.
2. **Require lightweight pre-work:** Never spend the first 25 minutes reading background slides aloud. Send a 1-page pre-read 48 hours early (`executive-communication` / `stakeholder-alignment`).
3. **Prevent groupthink with silent writing first:** Use silent individual ideation (3–5 minutes) before open discussion so the loudest or most senior voice does not anchor the room.
4. **Separate diverge, cluster, and converge:** Never critique ideas while generating them; timebox ideation, grouping, and decision-making into distinct blocks with explicit transition rules.
5. **Reserve the last 10 minutes for ownership:** Every workshop closes with named owners, due dates, and a handoff to `meeting-synthesis`.

## Workshop Blueprint Template

```markdown
# Workshop Blueprint: <Session Title>
**Date:** YYYY-MM-DD | **Duration:** <e.g., 90 min> | **Facilitator:** <Name> | **Decider:** <Name>

## 1. Objective & Tangible Exit Artifact
- **Goal:** <1 sentence>
- **Exit artifact:** <Exact deliverable that must exist when time ends>
- **Out of scope (parking lot):** <Topics explicitly deferred>

## 2. Participants & Pre-Work (Send T-48h)
- **Attendees (target ≤ 8 for decisions):** <Roles/Names>
- **Pre-work (≤ 10 min):** <1-page brief or specific question each attendee must answer before arriving>

## 3. Timed Agenda (Diverge → Cluster → Converge)
| Time | Block | Mode (Silent / Pairs / Group) | Activity & Prompt | Output |
|---|---|---|---|---|
| 00–05 | Framing & Rules | Group | Restate goal, exit artifact, and parking lot | Shared frame |
| 05–15 | Silent Ideation | Silent | Each person writes ideas/risks independently | Raw items |
| 15–35 | Clustering | Group | Group duplicates and clarify wording (no debating yet) | Themed clusters |
| 35–65 | Evaluation & Trade-offs | Group | Dot-vote or score against pre-set criteria | Shortlist |
| 65–80 | Decision | Group / Decider | Commit to top choices; log unresolved items | Final artifact |
| 80–90 | Ownership & Close | Group | Assign single owner + due date per action | Action table |

## 4. Facilitation Guardrails
- **If discussion stalls:** <Timebox to 3 min, then Decider makes a two-way-door call or assigns an owner to resolve offline.>
- **Post-session handoff:** Publish summary within 24h using `meeting-synthesis`.
```

## Checklist before finishing

- Is the exit artifact concrete and verifiable?
- Does the agenda include silent individual thinking before open group debate?
- Do all timed blocks sum cleanly to the total session duration, including a 10-minute close for ownership?
