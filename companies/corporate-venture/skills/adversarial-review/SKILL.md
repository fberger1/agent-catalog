---
name: adversarial-review
description: >
  Stress-test a proposed strategy, plan, PRD, or architecture through a
  structured premortem, concrete failure mechanisms, hidden-assumption audit,
  and cognitive-bias check. Use when asked to challenge, red-team, critique, or
  poke holes in an existing proposal before committing resources. Do not use to
  compare multiple open options from scratch (see decision-framing) or to run a
  technical security threat model (see threat-modeling).
metadata:
  version: "0.6.0"
  tags:
    - knowledge-worker
    - review
    - premortem
---

# Adversarial Review (Premortem & Red-Team)

Pressure-test an existing proposal so fatal flaws surface cheaply on paper instead of expensively in execution.

## Rules

1. **Steelman before attacking:** Restate the proposal's core thesis and strongest case in 3–4 lines first so the author knows you understood it accurately.
2. **Challenge the plan, never the person:** Every critique must name a concrete *failure mechanism* ("X fails because Y triggers Z"), not vague skepticism. Drop any objection you cannot substantiate.
3. **Run a premortem:** Imagine it is 6 months after launch and the initiative failed completely—write the 3 most plausible root causes.
4. **Audit cognitive biases explicitly:** Check for sunk-cost fallacy, confirmation bias, optimism bias on timelines/adoption, survivor bias, and unstated dependencies on third parties.
5. **End with the smallest de-risking test:** Pair each High-severity flaw with the cheapest concrete check or guardrail that would prove or retire the risk.

## Stress-Test Memo Template

```markdown
# Adversarial Review: <Proposal / Plan Name>
**Date:** YYYY-MM-DD | **Overall Risk Verdict:** Solid / Needs De-Risking / High Risk of Failure

## 1. Steelman Summary
<3–4 sentences restating the proposal's goal and why it could work.>

## 2. Premortem (6 Months Later — Why Did This Fail?)
1. **Failure Mode 1 (Most Likely):** <Concrete chain of events>
2. **Failure Mode 2:** <Concrete chain of events>
3. **Failure Mode 3:** <Concrete chain of events>

## 3. Hidden Assumptions & Blind Spots
| Assumption Embedded in Proposal | Evidence Status (Verified / Assumed / Contradicted) | Impact If False | Smallest Test to Validate |
|---|---|---|---|
| <Assumption> | Assumed | High | <Cheap experiment or check> |

## 4. Strongest Counter-Arguments
- **Counter-argument 1:** <Mechanism + concrete scenario>
- **Counter-argument 2:** <Mechanism + concrete scenario>

## 5. Cognitive Bias Check
- **Biases spotted:** <e.g., Sunk cost / Optimism on adoption / False urgency — with specific evidence from the draft>

## 6. Recommended De-Risking Actions Before Proceeding
1. <Blocking check or scope adjustment>
2. <Guardrail or kill-criterion>
```

## Checklist before finishing

- Did you restate the proposal fairly before critiquing it?
- Does every counter-argument explain a concrete mechanism rather than generic doubt?
- Does every High-impact blind spot have a concrete, cheap validation step?
