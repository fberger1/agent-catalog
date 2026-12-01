---
name: design-interview
description: >
  Run a compact, structured guided interview to resolve ambiguous requirements,
  hidden edge cases, and design trade-offs one decision branch at a time before
  writing a plan or specification. Use when a user has an early idea or vague
  request and wants interactive questioning before execution. Do not use for
  straightforward bug fixes, well-specified tasks, or post-mortems.
metadata:
  version: "0.6.0"
  tags:
    - knowledge-worker
    - discovery
    - design
---

# Design Interview

Resolve ambiguity *before* building by walking down the decision tree one question at a time and producing a crisp handoff summary.

## Rules

1. **Check existing facts first:** Inspect available code, docs, or context before asking the user anything you can verify directly.
2. **One decision at a time:** Ask 1 focused question (at most 2 tightly linked questions) per turn—never dump a 15-question questionnaire.
3. **Always offer a recommendation:** Pair every question with 2–3 concrete options, putting your recommended option first with a one-line rationale so the user can approve quickly or push back sharply.
4. **Resolve dependencies in order:** Settle **goal & non-goals** first, then **constraints (security, privacy, budget, timeline)**, then **architecture / workflow trade-offs**, then **verification criteria**.
5. **Know when to stop:** Once the core branches are resolved (typically 3–6 turns), stop interviewing and emit a concise **Design Handoff Brief** ready for `plan-and-archive` or `prd-writing`.

## Interview Flow

1. **Scope & Non-Goals:** Confirm the exact outcome and what v1 explicitly excludes.
2. **Users, Interfaces & Failure Modes:** Clarify who interacts with it and what happens when inputs are missing, malformed, or untrusted (`security-and-privacy-baseline`).
3. **Key Trade-Offs:** Surface 1–2 irreversible choices and settle them with clear options (`decision-framing`).
4. **Definition of Done:** Agree on the exact automated or observable checks that prove completion.

## Handoff Brief Template (End of Interview)

```markdown
# Design Handoff: <Initiative Name>
**Date:** YYYY-MM-DD

- **Goal:** <1–2 sentences>
- **Explicit Non-Goals:** <Bullet list>
- **Decisions Locked:**
  1. <Decision + rationale>
  2. <Decision + rationale>
- **Constraints (Security / Privacy / Performance):** <Concrete limits>
- **Verification Criteria:** <Observable checks>
- **Next Step:** Hand off to `plan-and-archive` (engineering) or `prd-writing` (product).
```

## Checklist before finishing

- Did you inspect existing repo/doc facts before asking questions?
- Did every question include a clear recommended option?
- Are all locked decisions and explicit Non-Goals captured in the handoff brief?
