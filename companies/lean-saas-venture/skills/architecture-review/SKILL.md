---
name: architecture-review
description: >
  Review a proposed system design, service architecture, or major refactoring
  for non-functional requirements (scalability, reliability, operability,
  security, cost), coupling and cohesion, failure modes, and migration risk.
  Use when evaluating an architecture proposal, RFC, or design document before
  committing to build. Do not use for line-by-line code audits (see
  secure-code-and-config-review), security threat modeling (see threat-modeling),
  or strategic decision framing (see decision-framing).
license: MIT
metadata:
  version: "0.5.0"
  tags: "architecture, review, nfr, design"
---

# Architecture Review

Evaluate system designs against explicit non-functional requirements and failure modes before committing to build so costly rework surfaces cheaply on paper.

## Rules

1. **State the deployment assumption upfront:** Name the target scale, latency budget, availability tier, and cost ceiling the design must meet. A design cannot be evaluated in the abstract.
2. **Check NFRs explicitly:** Scalability, reliability/availability, operability (observability, deploy/rollback, incident response), security boundaries, and cost efficiency each get a verdict.
3. **Identify coupling hotspots:** Flag shared databases, synchronous cross-service calls on the critical path, and circular dependencies that make independent scaling or deployment impossible.
4. **Map failure propagation:** For every external dependency, ask what happens when it is slow, wrong, or down—and whether the design degrades gracefully or cascades.
5. **Assess migration and rollout risk:** For non-greenfield work, ask how the system moves from the current state to the proposed state, what can break mid-migration, and how to roll back.

## Architecture Review Template

```markdown
# Architecture Review: <System / Feature>
**Date:** YYYY-MM-DD | **Reviewer:** <Role> | **Verdict:** Approve / Conditional / Rework Needed

## 1. Context & Deployment Assumptions
- **Target scale:** <e.g., 10k requests/min, 1M records>
- **Latency budget:** <e.g., p99 < 500ms>
- **Availability tier:** <e.g., 99.9% monthly uptime>
- **Cost ceiling:** <e.g., < $X/month at target scale>

## 2. Non-Functional Requirements Checklist
| NFR | Requirement | Design Approach | Verdict (Met / Partial / Gap) |
|---|---|---|---|
| Scalability | <e.g., handle 10x burst> | <e.g., stateless workers + autoscaler> | Met |
| Reliability | <e.g., survive single-AZ failure> | <e.g., multi-AZ + circuit breaker> | Partial |
| Operability | <e.g., zero-downtime deploy, <15 min MTTR> | <e.g., blue-green + dashboards> | Gap |
| Security | <e.g., tenant isolation, encrypted at rest> | <e.g., row-level policies, KMS> | Met |
| Cost efficiency | <e.g., < $5k/month at 1M records> | <e.g., spot instances, tiered storage> | Partial |

## 3. Coupling & Cohesion Analysis
| Component | Depends On | Coupling Type | Risk | Recommendation |
|---|---|---|---|---|
| <Service A> | <Service B> | Synchronous RPC on critical path | High—outage propagates | Add async queue or circuit breaker |
| <Service C> | <Shared DB X> | Schema coupling | Medium—coordinated migrations | Extract dedicated schema |

## 4. Failure Mode Mapping
| Dependency | Failure Scenario | Impact | Mitigation in Design |
|---|---|---|---|
| <External API> | Slow (p99 > 5s) | Request timeout, user error | Timeout + fallback cache |
| <Database> | Unavailable | Full outage | Multi-AZ replica promotion |

## 5. Migration & Rollout Risk
- **Current state:** <Brief description>
- **Proposed state:** <Brief description>
- **Migration path:** <Steps to transition>
- **Rollback strategy:** <How to revert if migration fails>
- **Breaking changes:** <What cannot be undone easily>

## 6. Summary of Findings
| ID | Finding | Severity | Recommendation |
|---|---|---|---|
| A1 | <Finding> | High / Medium / Low | <Concrete fix or design change> |

## 7. Overall Verdict & Conditions
- **Verdict:** <Approve / Conditional / Rework Needed>
- **Conditions for approval:** <What must change before build starts>
```

## Checklist before sign-off

- Are NFRs stated explicitly with measurable thresholds, not vague ("highly available")?
- Is every coupling hotspot identified with a concrete mitigation or accepted risk?
- Does the failure-mode table cover slow, wrong, and down scenarios for each external dependency?
- Is the migration/rollout path realistic given current production traffic and data?
- Does every High-severity finding have a concrete design change, not just a warning?
