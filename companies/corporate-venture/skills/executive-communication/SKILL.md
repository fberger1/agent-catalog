---
name: executive-communication
description: >
  Write clear, high-signal communications for executives, leadership teams, and
  boards using BLUF (Bottom Line Up Front), Pyramid Principle, SCQA framing, and
  structured decision memos. Use when drafting an executive summary, leadership
  update, board brief, escalation note, or decision proposal. Do not use for
  deep technical research reports (see research-report) or meeting transcripts
  (see meeting-synthesis).
metadata:
  version: "0.3.0"
  tags:
    - knowledge-worker
    - communication
    - executive
---

# Executive Communication

Executives read top-down under time pressure. Lead with the answer, back it with crisp evidence, and make the required decision or action unmistakable.

## Core Rules

1. **BLUF (Bottom Line Up Front):** State the conclusion, recommendation, or ask in the first 2–3 sentences. Never bury the point at the end of a chronological narrative.
2. **Pyramid Principle:** Group supporting arguments into 2–4 mutually exclusive, collectively exhaustive (MECE) pillars beneath the headline. Every paragraph opens with its claim.
3. **One explicit ask:** If you need a decision, budget, approval, or unblock, state exactly what you need, from whom, and by when. If it is FYI only, label it `FYI — no action required`.
4. **Numbers over adjectives:** Replace "significantly faster" or "many users" with concrete figures, dates, and baselines. Label estimates or unverified numbers explicitly.
5. **Respect length budgets:** Status update ≤ half a page; decision memo ≤ 1–2 pages; put raw data and appendices below a horizontal rule or in linked documents.

## Formats

### 1. Executive Decision Memo (SCQA + Options)

```markdown
# Decision: <Short title>
**Date:** YYYY-MM-DD | **Owner:** <Name/Role> | **Decision needed by:** <Date>

## Recommendation (BLUF)
We recommend **Option A** because <one-sentence core reason>. Doing nothing costs <quantified or concrete impact>.

## Context (SCQA)
- **Situation:** <Shared baseline fact>
- **Complication:** <What changed or why the status quo fails>
- **Question:** <The single decision to make now>

## Options
| Option | Upside | Downside / Risk | Effort / Cost | Recommended |
|---|---|---|---|---|
| A. <Option> | ... | ... | ... | Yes |
| B. <Option> | ... | ... | ... | No |

## Cost of a wrong choice & reversibility
- If Option A fails: <consequence and rollback/mitigation path>.

## Decision / Ask
Approve Option A by <date> so <owner> can start <next step>.
```

### 2. Executive Status Update (RAG)

```markdown
# <Initiative> — Status (<Green | Amber | Red>)
**TL;DR:** <1–2 sentences: on track or what needs executive attention right now.>

- **Decisions / unblocks needed:** <Item, owner, deadline — or "None.">
- **Completed since last update:** <2–3 concrete outcomes, not activity lists>
- **Next milestones:** <Milestone + target date>
- **Top risks:** <Risk → mitigation + owner>
```

## Checklist before sending

- Can a busy executive understand the recommendation and ask in 30 seconds by reading only the first section and bold text?
- Are jargon, internal acronyms, and filler words removed?
- Is every metric sourced or explicitly labeled as an estimate?
