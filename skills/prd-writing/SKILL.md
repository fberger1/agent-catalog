---
name: prd-writing
description: >
  Write clear, testable Product Requirements Documents (PRDs) with problem
  context, target users, measurable success metrics, explicit non-goals, user
  flows, edge cases, acceptance criteria, and rollout plans. Use when turning a
  validated opportunity into buildable requirements for engineering and design.
  Do not use for open-ended opportunity exploration (see product-discovery) or
  step-by-step engineering execution plans (see plan-and-archive).
metadata:
  version: "0.3.0"
  tags:
    - product-manager
    - prd
    - requirements
---

# PRD Writing

Translate a validated customer problem into unambiguous, testable requirements that engineering, design, and QA can build and verify without guesswork.

## Rules

1. **Specify the *what* and *why*, not premature implementation details:** Leave technical architecture to engineering unless a constraint (compliance, latency, API contract) is a true product requirement.
2. **Explicit Non-Goals are mandatory:** Name what v1 will *not* do so scope creep is caught early.
3. **Every requirement must be testable:** Avoid vague adjectives ("fast", "intuitive", "easy"). Write concrete acceptance criteria (`Given / When / Then` or measurable thresholds).
4. **Cover failure and edge states:** Empty states, permission denials, partial failures, and rollback paths belong in the PRD, not as afterthoughts.
5. **Define success metrics before launch:** Pair a primary outcome metric with a guardrail metric (so optimizing one doesn't quietly break another).

## PRD Template

```markdown
# PRD: <Feature / Product Name>
**Status:** Draft / Review / Approved | **Owner:** <PM> | **Date:** YYYY-MM-DD

## 1. Problem & Context
- **Problem:** <1–3 sentences grounded in user evidence>
- **Target user:** <Specific persona / segment>
- **Why now:** <Trigger or strategic link>

## 2. Goals & Success Metrics
- **Primary metric:** <Metric, baseline, target, timeframe>
- **Guardrail metric:** <Metric that must not regress>

## 3. Non-Goals (Explicitly Out of Scope for v1)
- <Item 1 and brief reason>
- <Item 2>

## 4. User Flows & Functional Requirements
### Requirement 1: <Short imperative title>
- **User story / flow:** <Step-by-step observable behavior>
- **Acceptance criteria:**
  - Given <precondition>, when <action>, then <observable result>.
- **Edge cases & error states:** <Empty state, invalid input, permission denied, timeout>

## 5. Non-Functional Requirements, Security & Privacy by Design
- **Data & privacy (GDPR / FADP):** <What personal data is collected, why it is the minimum required, retention period, deletion path; trigger `privacy-impact-assessment` if new PII or third-party AI/SaaS vendors are introduced>
- **Security & permissions:** <Authn/authz rules, trust boundaries, least privilege; trigger `threat-modeling` if new auth, untrusted input, or privileged actions are added>
- **Performance / scale limits:** <Concrete numbers>
- **Analytics / instrumentation:** <Events needed to measure Section 2 (no PII in telemetry)>

## 6. Rollout & Rollback Plan
- **Release stages:** <Internal dogfood → beta → GA>
- **Rollback trigger & mechanism:** <Feature flag / revert condition>

## 7. Open Questions
- <Question> — **Owner:** <Name>, **Resolve by:** <Date>
```

## Checklist before review

- Are Non-Goals explicit and concrete?
- Can QA write test cases directly from Section 4 without asking clarifying questions?
- Does every success metric in Section 2 have corresponding instrumentation in Section 5?
