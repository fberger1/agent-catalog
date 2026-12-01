---
name: partnership-and-deal-memo
description: >
  Evaluate and structure external partnerships (co-sell, channel, OEM,
  technology/ecosystem alliances) and internal cross-BU distribution agreements
  as concise, decision-ready deal memos covering give/get value, commercial
  economics, exclusivity guardrails, and 90-day validation milestones. Use when
  proposing, negotiating, or reviewing a strategic partnership or cross-BU
  commercial agreement. Do not use for direct customer pilot SOWs (see
  design-partner-and-pilot-deals) or overall venture sizing (see
  venture-business-case).
metadata:
  version: "0.7.0"
  tags:
    - business-developer
    - partnerships
    - deal-memo
    - commercial
---

# Partnership & Deal Memo

Structure external alliances and internal cross-BU commercial deals so both sides know the exact give/get, economics, risk boundaries, and proof required before deep integration or lock-in.

## Rules

1. **Test incentives before drafting terms:** A partnership survives only when both sides' sales, product, and leadership incentives align in day-to-day execution—not just in a press release.
2. **Default to non-exclusive:** Never grant exclusivity (geographic, vertical, or technical) unless backed by binding minimum revenue commitments and a clear cure/termination trigger.
3. **Prove commercial pull before heavy engineering:** Validate joint demand through a 90-day manual or lightweight co-sell pilot before building bespoke technical integrations.
4. **Clarify ownership of customer, pricing, data, and support:** Ambiguity on who owns the billing relationship, tier-1 support, and customer data destroys partnerships after launch.
5. **Define a clean exit upfront:** Specify termination notice, customer transition, IP ownership, and data return before signing.

## Partnership Deal Memo Template

```markdown
# Partnership Deal Memo: <Partner / Internal BU Name>
**Date:** YYYY-MM-DD | **Owner:** <Venture Lead> | **Type:** Co-sell / Channel / OEM / Tech Alliance / Cross-BU | **Recommendation:** Proceed / Conditional / Pass

## 1. Strategic Rationale & Give/Get
- **Why this partner, why now:** <Specific distribution, capability, or credibility unlock>
- **What we bring (Give):** <Product, accounts, expertise, margin>
- **What they bring (Get):** <Qualified pipeline, technical integration, market access, co-funding>
- **Incentive check:** <How does the partner's frontline team actually get compensated or measured for pushing this?>

## 2. Commercial Structure & Ownership
| Element | Proposed Term | Guardrail / Fallback |
|---|---|---|
| **Commercial model** | <Referral fee / Reseller margin / Rev-share / Co-sell> | <Margin floor> |
| **Pricing & contracting** | <Who sets price and holds customer paper> | <Discount approval cap> |
| **Exclusivity** | Non-exclusive (default) | <If exclusive: binding minimums + sunset> |
| **Delivery & support** | <Who handles onboarding and Tier-1/Tier-2 support> | <SLA boundary> |
| **IP & data ownership** | <Each retains background IP; customer data rules> | <Privacy/security baseline> |

## 3. Risks & Mitigations
- **Channel conflict / parent-BU friction:** <Impact on direct sales or core BUs and mitigation>
- **Dependency / lock-in risk:** <What happens if the partner deprioritizes us?>
- **Compliance / security / privacy check:** <Required Legal/InfoSec/DPIA sign-off before data exchange>

## 4. 90-Day Proof-of-Value Gate (Before Deep Commitment)
- **Joint milestones:** <e.g., 5 qualified joint customer intros, 2 joint pilots closed within 90 days>
- **Minimum engineering before gate:** <Zero or bounded lightweight integration>
- **Go / No-Go review date:** `YYYY-MM-DD`
- **Exit / unwind terms:** <Notice period, customer continuity, data deletion>
```

## Checklist before finishing

- Is the frontline incentive of the partner's team explicitly verified (not just executive enthusiasm)?
- Is exclusivity avoided or gated behind binding minimums?
- Are customer ownership, pricing control, support, IP/data, and exit clauses unambiguous?
- Is there a 90-day commercial proof gate before committing heavy engineering?
