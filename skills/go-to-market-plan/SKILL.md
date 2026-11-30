---
name: go-to-market-plan
description: >
  Design a focused go-to-market (GTM) launch plan covering ICP, acquisition
  channels, launch tiering, core assets, distribution sequence, funnel KPIs,
  and a 30/60/90-day feedback loop. Use when launching a product, feature, or
  new venture and planning distribution and demand generation. Do not use for
  defining core product positioning from scratch (see positioning-and-messaging)
  or product requirements (see prd-writing).
metadata:
  version: "0.3.0"
  tags:
    - marketing-expert
    - gtm
    - growth
---

# Go-To-Market (GTM) Plan

Turn clear positioning into a disciplined, measurable launch and distribution plan focused on 1–2 channels that actually reach the target ICP.

## Rules

1. **Focus beats spray-and-pray:** Pick 1 primary acquisition channel and at most 1 secondary channel for v1. Do not list 8 channels with no owner or budget.
2. **Match launch tier to real significance:** Not every release deserves a Tier-1 launch. Right-size effort to customer impact.
3. **Define funnel metrics before launch:** Set explicit targets for awareness → activation → conversion/retention and verify tracking is live before launch day.
4. **Close the loop with product and sales:** Every GTM plan includes a 30/60/90-day review to cut underperforming channels and feed buyer objections back into `positioning-and-messaging` and `product-discovery`.

## GTM Plan Template

```markdown
# GTM Plan: <Product / Launch Name>
**Date:** YYYY-MM-DD | **Owner:** <Name/Role> | **Launch Tier:** Tier 1 (Major) / Tier 2 (Feature) / Tier 3 (Minor)

## 1. Target Audience & Positioning Link
- **Primary ICP:** <Specific buyer & user>
- **Core promise:** <1 sentence from positioning-and-messaging>
- **Conversion offer (CTA):** <Free trial / demo / GitHub install / waitlist>

## 2. Channel Strategy (Max 2 Primary Channels)
| Channel | Why ICP Is Here | Concrete Tactic | Owner | Budget / Effort | Target Metric |
|---|---|---|---|---|---|
| <Primary channel> | ... | ... | ... | ... | ... |
| <Secondary channel> | ... | ... | ... | ... | ... |

## 3. Launch Assets & Readiness Checklist
| Asset | Purpose | Owner | Due Date | Status |
|---|---|---|---|---|
| Landing page / README | Convert visitors to CTA | ... | YYYY-MM-DD | Pending |
| Demo video / walkthrough | Prove value in <2 min | ... | YYYY-MM-DD | Pending |
| Announcement post / email | Drive initial traffic | ... | YYYY-MM-DD | Pending |
| Objection FAQ / sales deck | Unblock buyer questions | ... | YYYY-MM-DD | Pending |

## 4. Launch Sequence
- **T-14 days:** Finalize messaging, dry-run onboarding/CTA, verify analytics.
- **T-7 days:** Pre-brief early adopters / partners / internal team.
- **Launch day (T-0):** Publish primary announcement, activate channel 1, monitor activation funnel and support.
- **T+7 days:** Follow-up content addressing top real questions/objections observed.

## 5. Funnel KPIs & 30/60/90-Day Review
- **North-star launch metric:** <Concrete number by Day 30>
- **Day 30 check:** Validate activation rate and channel CAC/effort; double down or cut.
- **Day 60 check:** Refine messaging from real user language; expand working channel.
- **Day 90 check:** Review retention/pipeline impact and feed lessons to Product.
```

## Checklist before launch

- Is the primary CTA tested end-to-end (no broken links, signups, or install commands)?
- Are channel owners and Day-30 kill/scale criteria explicitly defined?
- Is analytics/attribution in place to measure the funnel KPIs?
