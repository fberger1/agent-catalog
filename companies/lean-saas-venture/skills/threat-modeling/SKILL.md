---
name: threat-modeling
description: >
  Produce a pragmatic 1-page Threat Model combining STRIDE (software and
  infrastructure) with OWASP Agentic/LLM threat classes (prompt injection,
  excessive agency, tool/skill supply chain, blast-radius isolation). Use when
  designing a new system, feature, agent workflow, adapter, or integration that
  touches auth, untrusted input, external tools, or sensitive data. Do not use
  for line-by-line code audits (see secure-code-and-config-review) or GDPR/FADP
  data-flow reviews (see privacy-impact-assessment).
metadata:
  version: "0.5.0"
  tags:
    - security
    - threat-modeling
    - architecture
---

# Threat Modeling (STRIDE + AI-Agent Risks)

Identify high-impact failure modes *before* writing code so mitigations are designed in and tied to concrete tests.

## Rules

1. **Model the real trust boundaries:** Name every boundary where untrusted input crosses into privileged execution (public web → agent prompt, agent reply → API/shell, third-party package → workspace, loopback → network).
2. **Cover both classic and AI-agent threats:**
   - **STRIDE:** Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege.
   - **Agentic / LLM:** Indirect prompt injection, excessive agency / confused deputy (e.g., untrusted-input agent delegating to a shell-capable agent), secret/PII exfiltration via tools or logs, poisoned skills/packages, unbounded cost/loop consumption.
3. **Rank ruthlessly:** Rate severity (`High` / `Medium` / `Low`) under the real deployment model, and note what deployment change would escalate a risk (e.g., moving off loopback).
4. **Every mitigation has a proof:** Pair each High/Medium mitigation with a concrete test, validator rule, or operational check. Record accepted residual risks explicitly.

## 1-Page Threat Model Template

```markdown
# Threat Model: <System / Feature>
**Date:** YYYY-MM-DD | **Owner:** <Role> | **Deployment Assumption:** <e.g., single-tenant SaaS / loopback-only / multi-tenant>

## 1. Assets & Trust Boundaries
- **Critical assets:** <Credentials, customer PII, billing/spend authority, source repo, shell access>
- **Trust boundaries:** <Untrusted external text → LLM context; Agent → API allowlist; User → Tenant DB>

## 2. Ranked Threats & Mitigations
| ID | Threat (STRIDE / Agentic) | Entry Point | Severity | Mitigation | Verification (Test / Check) |
|---|---|---|---|---|---|
| T1 | Indirect prompt injection triggering privileged tool | Untrusted issue comment / web page | High | Strict API allowlist + isolate shell agents from untrusted-input companies | Unit test rejecting disallowed tool call |
| T2 | Secret/PII leakage into logs or git | Agent reply / debug logging | High | Redaction filter + pre-commit/CI secret scanner + mode 0600 files | Secret scanner test + file-mode check |

## 3. Escalation Triggers (What Breaks These Assumptions)
- <e.g., Binding an unauthenticated local service beyond 127.0.0.1 turns T3 from Low to High.>

## 4. Accepted Residual Risks
- <Risk, why accepted for v1, and owner who signed off.>
```

## Checklist before sign-off

- Are AI-agent threats (prompt injection, confused deputy, blast radius) evaluated alongside STRIDE?
- Does every High threat have a mitigation verified by a test or hard guard (not just prose)?
- Are deployment assumptions and escalation triggers explicitly stated?
