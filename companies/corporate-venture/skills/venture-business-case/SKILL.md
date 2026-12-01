---
name: venture-business-case
description: >
  Size a new business opportunity bottom-up, design business-model and pricing
  hypotheses, model unit economics, weigh parent-company leverage vs.
  cannibalization, and frame a metered (tranche-based) funding ask. Use when
  evaluating a new venture idea, pricing a new offering, building an investment
  case, or pitching seed/tranche budget to sponsors. Do not use for customer
  problem discovery interviews (see product-discovery), feature specifications
  (see prd-writing), or partnership terms (see partnership-and-deal-memo).
metadata:
  version: "0.7.0"
  tags:
    - business-developer
    - intrapreneurship
    - strategy
    - unit-economics
---

# Venture Business Case

Build an honest, falsifiable business case for a 0→1 venture inside an existing company. Replace 5-year hockey-stick fiction with bottom-up math, explicit hypotheses, and metered funding tranches.

## Rules

1. **Bottom-up sizing only:** Calculate SAM and SOM from concrete counts (`target accounts × realistic conversion × annual contract value`). Never justify a venture with top-down math ("if we capture 1% of a $50B market").
2. **Label every number:** Tag every assumption as `Observed` (paid pilot, signed LOI, parent-company data, dated benchmark) or `Hypothesis` (untested estimate).
3. **Price from value, not cost-plus:** Anchor pricing hypotheses on the customer's quantified pain or status-quo cost, then verify gross margin and payback.
4. **Be blunt about parent-company leverage vs. friction:** List both the unfair advantages the parent provides (existing accounts, brand trust, data, distribution) and the real risks (cannibalization, channel conflict, slow procurement).
5. **Ask for metered tranches, not a blank check:** Tie the requested budget to the smallest set of milestones needed to prove or kill the riskiest commercial assumption.

## Venture Business Case Template

```markdown
# Venture Business Case: <Venture / Offering Name>
**Date:** YYYY-MM-DD | **Owner:** <Venture Lead> | **Stage:** Idea / Problem Fit / Pilot Fit

## 1. Opportunity & Bottom-Up Sizing
- **Target ICP & buyer:** <Specific company profile, economic buyer, and trigger event>
- **Value proposition:** <Pain solved and quantified customer outcome>
- **Bottom-up SOM (Year 1–3):**
  - Addressable accounts in initial segment: `<N>` (`Observed` / `Hypothesis`)
  - Target Year-1–3 active customers: `<n1 / n2 / n3>`
  - Expected ACV / ARPU: `<$X>` → Implied ARR: `<$Y1 / $Y2 / $Y3>`

## 2. Business Model & Unit Economics
| Metric | Value | Basis (`Observed` / `Hypothesis`) | Sensitivity / Risk |
|---|---|---|---|
| Pricing model & ACV | <e.g., $24k/yr platform + usage> | Hypothesis | <Price resistance> |
| Gross margin (%) | <e.g., 75%> | Hypothesis | <Delivery / onboarding labor> |
| Fully loaded CAC | <e.g., $18k> | Hypothesis | <Enterprise sales cycle length> |
| CAC payback (months) | <e.g., 12 mo> | Hypothesis | <Churn before payback> |
| Key break-even volume | <N customers> | Hypothesis | <Fixed team burn> |

## 3. Parent-Company Fit & Strategic Options
- **Unfair advantages leveraged:** <Existing relationships, proprietary data, compliance certifications, brand>
- **Cannibalization & channel-conflict check:** <Does this compete with a core BU or partner? How is it mitigated?>
- **Build vs. Partner vs. Buy:** <Why build internally instead of partnering or acquiring—and what would flip this call?>

## 4. Metered Funding Ask (Next Tranche Only)
- **Tranche requested:** `<$Amount>` and `<Headcount / FTE allocation>` for `<Timebox, e.g., 12 weeks>`
- **Riskiest assumption tested:** <Single commercial hypothesis this tranche must validate>
- **Unlock criteria (Proceed to next tranche):** <e.g., 3 paid pilots ≥ $15k each, ≥ 60% target margin>
- **Kill / Pivot criteria:** <Explicit threshold that stops or redirects spend>
```

## Checklist before finishing

- Is SOM derived bottom-up from account counts, conversion, and ACV (no top-down "% of market" shortcuts)?
- Are `Observed` facts clearly separated from `Hypothesis` numbers?
- Are cannibalization, channel conflict, and Build/Partner/Buy trade-offs addressed honestly?
- Is the funding ask scoped to one metered tranche with falsifiable Proceed and Kill/Pivot thresholds?
