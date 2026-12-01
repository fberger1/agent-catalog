---
name: decision-framing
description: >
  Structure a tangled choice before committing: classify reversibility (two-way
  vs. one-way door), widen beyond false binaries, fix evaluation criteria before
  scoring options, weigh trade-offs honestly, and land on a clear recommendation.
  Use when asked "help me decide", "should we do A or B", "build vs. buy", or
  "what are our options". Do not use to stress-test a single already-chosen plan
  (see adversarial-review) or to format a final board update (see
  executive-communication).
metadata:
  version: "0.6.0"
  tags:
    - knowledge-worker
    - decisions
    - strategy
---

# Decision Framing

Turn an ambiguous choice into a clear, defensible decision by framing the question and criteria *before* judging options.

## Rules

1. **Classify reversibility first:**
   - **Two-way door (reversible, low cost to undo):** decide quickly with lightweight criteria and move.
   - **One-way door (hard or costly to reverse):** slow down, widen options, and verify key assumptions before committing.
2. **Break false binaries:** Whenever a choice is presented as "A vs. B", generate at least one third alternative (e.g., phased/hybrid approach, narrower scope, or deliberate "do nothing / wait for trigger").
3. **Fix criteria before scoring options:** Agree on 3–5 weighted evaluation criteria (and any hard non-negotiable constraints) *before* evaluating candidates so criteria are not reverse-engineered to justify a favorite.
4. **Separate facts from assumptions:** Mark unverified numbers or predictions explicitly and note what cheap test would validate the riskiest assumption.
5. **End with a clear call:** Commit to one recommended option with its reversibility/rollback path—never end with "it depends." Hand off to `executive-communication` if the decision needs to be pitched to a board.

## Decision Framing Template

```markdown
# Decision Frame: <Choice to Make>
**Date:** YYYY-MM-DD | **Decider:** <Single Owner> | **Reversibility:** Two-way door / One-way door | **Deadline:** YYYY-MM-DD

## 1. The Real Question & Hard Constraints
- **Decision question:** <One crisp sentence>
- **Non-negotiable constraints:** <Budget cap, compliance/privacy boundary, hard deadline>

## 2. Evaluation Criteria (Fixed Before Scoring)
| Criterion | Weight (High / Med / Low) | How We Measure It |
|---|---|---|
| <Criterion 1> | High | <Observable signal> |

## 3. Genuine Options (Minimum 3, Including Status Quo)
- **Option A:** <Description>
- **Option B:** <Description>
- **Option C (Hybrid / Phased / Status Quo):** <Description>

## 4. Trade-Off Matrix
| Option | Criterion 1 | Criterion 2 | Key Risk | Reversibility |
|---|---|---|---|---|
| A | ... | ... | ... | Easy / Hard |
| B | ... | ... | ... | Easy / Hard |
| C | ... | ... | ... | Easy / Hard |

## 5. Recommendation & Cost of Being Wrong
- **Recommended option:** **Option <X>** because <core trade-off won>.
- **What would flip this call:** <Single assumption or signal that would make us switch to Option Y>.
- **Rollback / mitigation if wrong:** <Concrete exit path>.
```

## Checklist before finishing

- Is there a single named decider and a reversibility classification?
- Were at least three genuine options (not a false binary) compared against pre-set criteria?
- Is the recommendation unmistakable, with an explicit flip condition?
