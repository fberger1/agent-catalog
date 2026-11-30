---
name: competitive-analysis
description: >
  Conduct an evidence-backed competitive teardown covering target ICP,
  positioning, pricing/business model, product strengths and gaps, and concrete
  strategic takeaways. Use when evaluating competitors, market alternatives, or
  build-vs-buy positioning. Do not use for internal architecture research (see
  research-report) or writing final marketing copy (see
  positioning-and-messaging).
metadata:
  version: "0.3.0"
  tags:
    - knowledge-worker
    - strategy
    - market-research
---

# Competitive Analysis

Produce a factual, decision-oriented comparison of real alternatives—never a generic feature-checkbox grid or hallucinated market stats.

## Rules

1. **Include the "do nothing / status quo" alternative:** Spreadsheets, manual workflows, or internal scripts are often the #1 real competitor.
2. **Date and cite every claim:** Record the source URL/document and date for pricing, features, and positioning. Mark anything not directly verified as `[inferred]` or `[unverified]`.
3. **Never invent market share, revenue, or pricing numbers.** State "Not publicly disclosed" instead of guessing.
4. **Focus on buying criteria, not exhaustive feature lists:** Compare on the 5–7 dimensions that actually decide deals for the target Ideal Customer Profile (ICP).
5. **End with actionable implications:** Every analysis must answer *so what?*—where we win, where we lose, and what to build or say differently.

## Output Structure

```markdown
# Competitive Analysis: <Market / Category>
**Date:** YYYY-MM-DD | **Target ICP:** <Who is buying>

## Executive Summary
- **Primary alternatives evaluated:** <3–5 competitors + status quo>
- **Biggest market gap / opportunity:** <1–2 sentences>
- **Recommended strategic move:** <1–2 sentences>

## Comparison Matrix
| Dimension | Our Offer | Competitor A | Competitor B | Status Quo |
|---|---|---|---|---|
| Target ICP | ... | ... | ... | ... |
| Core Positioning | ... | ... | ... | ... |
| Pricing / Model | ... | ... | ... | ... |
| Key Strengths | ... | ... | ... | ... |
| Key Weaknesses / Gaps | ... | ... | ... | ... |
| Switching Friction | ... | ... | ... | ... |

## Per-Competitor Teardown
### <Competitor Name>
- **Where they win:** <Concrete scenarios>
- **Where they lose:** <Concrete weaknesses, verified from docs/reviews/pricing>
- **Recent moves:** <Launches, pricing shifts, partnerships with dates>

## Strategic Implications
1. **Double down on:** <Differentiator competitors cannot easily copy>
2. **Defend / close gap on:** <Table-stakes capability we must match>
3. **Do not chase:** <Features that belong to a different ICP>

## Sources & Verification Limits
| Source | Used for | Date / Limits |
|---|---|---|
| <URL or doc> | Pricing / feature set | YYYY-MM-DD |
```

## Checklist before finishing

- Is the status quo / DIY alternative included?
- Is every pricing figure and claim backed by a dated source or explicitly tagged `[inferred]` / `[unverified]`?
- Do the Strategic Implications map directly to evidence in the matrix?
