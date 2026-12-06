---
schema: agentcompanies/v1
kind: company
slug: platform-operations
name: Platform Operations
description: Lean two-agent GitOps and SRE operations team that provisions and verifies isolated dev/test sandboxes for software engineering teams while running strictly read-only monitoring and human-approved promotions for pilot and production Kubernetes platforms.
version: "0.1.0"
license: MIT
goals:
  - Keep isolated dev/test sandboxes fast, reproducible, and baseline-compliant so product and extension engineering teams can deploy and test via a structured GitOps Platform Request contract.
  - Protect customer pilot and production platforms with strictly read-only daily readiness checks, zero-PII alert triage, and human-approved GitOps promotion gates.
tags:
  - operations
  - sre
  - devops
  - gitops
  - kubernetes
  - security-by-design
---

# Platform Operations

A lean, two-agent AI operations company built on `fberger1/agent-catalog` skills, ready to import into Paperclip. Designed to run cleanly on both compact K3s labs and full multi-node Kubernetes production clusters by keeping environment specifics in the target deployment repository's `AGENTS.md`.

## Org Structure

- **Platform Operator** (`platform-operator`, root) — DevOps and GitOps owner holding infrastructure credentials exclusively. Manages environment overlays (`dev` vs. `pilot`/`prod`), fulfills engineering team Platform Requests on isolated sandboxes, runs upgrade-survival checks, and opens human-approved promotion PRs.
- **SRE Monitor** (`sre-monitor`, reports to `platform-operator`) — strictly read-only reliability monitor (no write verbs, no `Secret` access). Runs daily readiness sweeps, verifies post-deploy sandbox and production health, correlates Prometheus/Alertmanager and smoke-check signals, and escalates actionable findings with zero-PII telemetry hygiene.
