---
name: product-discovery
description: >
  Frame customer problems, map risky assumptions (desirability, viability,
  feasibility), design lean validation experiments, and prioritize opportunities
  before committing engineering build time. Use when exploring a new product
  idea, validating customer pain, planning user interviews, or prioritizing a
  roadmap. Do not use for writing a detailed implementation specification (see
  prd-writing) or competitive teardowns (see competitive-analysis).
metadata:
  version: "0.3.0"
  tags:
    - product-manager
    - discovery
    - strategy
---

# Product Discovery

De-risk what to build before spending engineering capacity. Separate problem evidence from solution ideas and test the riskiest assumption first.

## Rules

1. **Problem before solution:** State who has the problem, how often it occurs, what workaround they use today, and what it costs them—before proposing features.
2. **Evidence over opinions:** Label every claim as `Observed` (interview, telemetry, support tickets) or `Hypothesis` (needs testing).
3. **Test the leap-of-faith assumption first:** Identify the single assumption that, if false, kills the initiative, and design the cheapest experiment to test it.
4. **Define falsifiable pass/fail criteria upfront:** Decide what metric or signal means "proceed", "pivot", or "stop" before running the experiment.

## Discovery Brief Template

```markdown
# Discovery Brief: <Opportunity / Problem>
**Date:** YYYY-MM-DD | **Owner:** <Name/Role>

## 1. Problem Statement & Target User
- **Target user / ICP:** <Specific role and context>
- **Core job-to-be-done / pain:** <What they are trying to accomplish and where it breaks>
- **Current workaround:** <How they cope today>
- **Evidence:** <Observed data or labeled hypotheses>

## 2. Assumption Map
| Assumption | Category (Desirability / Viability / Feasibility / Usability) | Risk (H/M/L) | Current Evidence | Test Method |
|---|---|---|---|---|
| <Users will pay $X/mo> | Viability | High | None (hypothesis) | Pricing interview / smoke test |

## 3. Lean Validation Plan
- **Experiment:** <Smallest test: prototype, concierge MVP, landing page, 5 user interviews>
- **Pass criteria (Proceed):** <Observable threshold>
- **Fail criteria (Pivot / Stop):** <Observable threshold>
- **Timebox:** <Days/weeks>

## 4. Opportunity Prioritization (RICE / Impact-Effort)
| Candidate Opportunity | Reach | Impact | Confidence | Effort | Verdict |
|---|---|---|---|---|---|
| <Opportunity A> | ... | ... | ... | ... | Test now |
```

## User Interview Guardrails

- Ask about **past behavior** ("Walk me through the last time this broke"), not hypothetical futures ("Would you use a tool that...?").
- Never pitch your solution during the first half of a discovery interview.
- Record exact customer wording; it feeds directly into `positioning-and-messaging`.
