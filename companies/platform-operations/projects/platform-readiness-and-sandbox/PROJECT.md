---
slug: platform-readiness-and-sandbox
name: Platform Readiness & Dev Sandbox
description: Establish an isolated GitOps dev sandbox for software engineering teams alongside read-only monitoring, RBAC guardrails, and human-approved promotion gates for customer pilot and production clusters.
owner: platform-operator
---

# Platform Readiness & Dev Sandbox

Establish the core Day-2 operating foundation:
1. Isolated, minimal `dev` sandbox managed via GitOps overlays and a clear Platform Request contract for product/extension teams.
2. Strictly read-only RBAC, health checks, and zero-PII observability for `pilot`/`prod` clusters.
3. Clean, repeatable promotion gates (`dev` → `pilot` → `prod`) portable from compact K3s labs to multi-node K8s.
