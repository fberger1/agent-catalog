---
name: privacy-impact-assessment
description: >
  Conduct a lightweight Privacy Impact Assessment (DPIA) and Privacy by Design
  review aligned with GDPR and Swiss FADP for new features, AI workflows, or
  third-party vendors handling personal data. Use when introducing new PII
  collection, analytics, AI model/vendor data flows, or cross-border transfers.
  Do not use for technical security threat modeling (see threat-modeling) or
  everyday hygiene rules (see security-and-privacy-baseline).
metadata:
  version: "0.5.0"
  tags:
    - privacy
    - gdpr
    - fadp
    - compliance
---

# Privacy Impact Assessment (Privacy by Design / DPIA)

Evaluate personal-data flows *before* launch so privacy controls (minimization, lawful basis, retention, deletion, vendor boundaries) are built into the product rather than bolted on later.

## Rules

1. **Map real data flows, not intentions:** Trace every field from collection → storage → AI/LLM processing → third-party subprocessors → backups → deletion.
2. **Challenge every field (Data Minimization):** If a personal-data field is not strictly required for the stated user goal, drop or anonymize it.
3. **Verify AI/LLM vendor data handling:** Explicitly check whether prompts/outputs are retained, used for model training, or transferred across borders (EU / Switzerland / US), and whether a Data Processing Agreement (DPA) is required.
4. **End with a clear verdict:** `Go`, `Conditional-Go` (list blocking conditions before launch), or `No-Go`.

## Lightweight DPIA Template

```markdown
# Privacy Impact Assessment: <Feature / Product / Vendor>
**Date:** YYYY-MM-DD | **Reviewer:** <Role> | **Verdict:** Go / Conditional-Go / No-Go

## 1. Data Inventory & Lawful Basis
| Data Element | Category (PII / Sensitive / Anonymous) | Purpose | Lawful Basis (Contract / Consent / Legitimate Interest / Legal) | Minimization Check |
|---|---|---|---|---|
| <Email address> | PII | Account login & transactional notices | Contract | Required; do not share with ad trackers |

## 2. Storage, Retention & Deletion
- **Where stored:** <Database, logs, backups, vector store — list all>
- **Encryption & access:** <TLS in transit, encryption at rest, role-based access>
- **Retention period:** <Exact duration, e.g., 30 days after account deletion>
- **Deletion / export path:** <How a user exercises access, rectification, or erasure rights (including backups/memory)>

## 3. Subprocessors & Cross-Border Transfers
| Vendor / Model | Data Sent | Region / Jurisdiction | Trains on Data? | DPA / Safeguard |
|---|---|---|---|---|
| <Provider> | <Prompt context (no PII)> | <CH / EU / US> | No (verified YYYY-MM-DD) | DPA signed / SCCs |

## 4. Privacy Risks & Required Controls
| Risk | Likelihood / Impact | Control Required Before Launch | Owner |
|---|---|---|---|
| <PII accidentally logged in debug traces> | Med / High | Strip PII fields in logger + automated test | Engineering |

## 5. Blocking Conditions (if Conditional-Go)
- [ ] <Concrete condition verified before GA>
```

## Checklist before sign-off

- Are backups, logs, analytics, and agent memory files included in the retention and deletion path?
- Are all unverified vendor privacy claims marked `[unverified — confirm before launch]`?
- Does the verdict clearly separate launch blockers from post-launch improvements?
