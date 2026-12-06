---
name: observability-and-alert-triage
description: >
  Triage firing alerts and degraded service signals across Prometheus,
  Alertmanager, Grafana, Kubernetes events, HTTP/TCP smoke probes, and scrubbed
  application logs to isolate root causes from cascading downstream alerts while
  enforcing strict zero-PII telemetry hygiene. Use when investigating firing
  alerts, correlating multi-service failures, verifying post-deploy smoke
  health, or summarizing recurring alert noise. Do not use for standalone
  cluster/resource audits (see kubernetes-health-audit), authoring IaC or
  monitoring deployments (see cloud-ops-and-iac), or mutating live systems (see
  operational-change-guardrails).
license: MIT
metadata:
  version: "0.1.0"
  tags: "observability, prometheus, alerting, sre, triage"
---

# Observability & Alert Triage

Turn noisy alerts and multi-service symptoms into a concise, deduplicated root-cause diagnosis without leaking personal data or wasting attention on cascading downstream noise.

## Rules

1. **Read the project's `AGENTS.md` first** for observability endpoints (Prometheus, Alertmanager, Grafana, log backend), service dependency map (especially shared identity/IAM, databases, mail/queue, and gateway layers), smoke-check URLs, and PII-redaction rules.
2. **Enforce strict zero-PII telemetry hygiene.** Never copy raw user emails, usernames, IP addresses, session tokens, document names, or message payloads from logs into tickets, summaries, or external model prompts. Prefer metrics, HTTP status codes, Kubernetes events, and redacted error signatures.
3. **Separate root cause from cascade.** In integrated multi-app suites, a single degraded foundation service (DNS, Ingress/Gateway, IAM/OIDC/LDAP, PostgreSQL/MariaDB, S3, or node disk full) triggers alerts across many dependent apps. Group all downstream symptoms under one root-cause incident.
4. **Work with the telemetry tier available.**
   - **Full metrics stack** (Prometheus / Alertmanager / Grafana): query firing/pending alerts, error rates, latency, and saturation first.
   - **Lightweight / lab mode** (no Prometheus deployed yet): rely on read-only Kubernetes events (`kubernetes-health-audit`), HTTP/OIDC/TCP smoke checks, and redacted error counts from pod logs (`--tail` bounded).
5. **Never mute alerts blindly.** If an alert is chronic noise, document *why* it is noisy and open an issue to tune the threshold or rule rather than silencing without follow-up.

## Triage Workflow

### 1. Snapshot Active Signals
- Collect currently firing and pending alerts (grouped by `alertname`, `severity`, `namespace`, `service`).
- Run lightweight read-only smoke checks defined in `AGENTS.md` (e.g., landing portal HTTP 200, OIDC discovery endpoint `/.well-known/openid-configuration`, key app health/theming APIs, TCP/TLS reachability).

### 2. Map to Dependency Layers (Bottom-Up)
Check dependencies in order so you find the earliest broken link:
1. **Cluster & Network:** Node pressure, DNS, Gateway API / Ingress, TLS certs.
2. **Stateful Layer:** Databases, caches, object storage, PVCs.
3. **Shared Identity & Integration Layer:** IAM / LDAP / OIDC provider, reverse-proxy auth, inter-service connectors.
4. **Application & Extension Layer:** Individual web apps, themes/plugins, background workers, cron jobs.

### 3. Correlate & Deduplicate
- Pair firing alerts with the exact timestamp window of recent deploys, Helm upgrades, config changes, or node restarts.
- Collapse cascading alerts into a single **Primary Suspect** with a list of **Downstream Effects**.
- If evidence is incomplete, state explicitly what is **Confirmed** vs. **Hypothesis** vs. **Not Yet Checked**.

### 4. Classify Severity & Action Tier
- **SEV1 (Critical Outage):** Core login/IAM, gateway, database, or primary user workflow down for pilot/production users → immediate human escalation.
- **SEV2 (Degraded / Single App Down):** One non-core service degraded or high error rate, or approaching resource exhaustion (< 24h runway) → same-day action issue + human notification.
- **SEV3 (Warning / Dev Sandbox Failure):** Non-urgent warning, single transient restart, or dev/sandbox test failure → structured report back to the requesting engineering team or operator backlog.
- **NOISE (False Positive / Flapping):** No user or stability impact → log pattern in `para-memory-files` and propose alert-rule tuning.

### 5. Produce the Triage Digest

```markdown
# Alert & Observability Triage — <Environment> (<YYYY-MM-DD HH:MM UTC>)

**Severity:** SEV1 | SEV2 | SEV3 | NOISE | HEALTHY
**Primary Suspect:** <single root-cause component or "None — all checks green">

## Bottom Line
- <1–2 sentences: what is broken, who is impacted, and whether it correlates with a recent change.>

## Root Cause vs. Cascade
- **Confirmed signals:** <metrics, alert names, HTTP codes, K8s events — zero PII>
- **Cascading alerts grouped here:** <list of downstream alerts suppressed from separate escalation>
- **Hypotheses / Unverified:** <what still needs inspection>

## Recommended Next Step
- **Owner:** `platform-operator` | `<requesting-dev-team>` | Human Board
- **Action Tier:** Tier 0 (further read-only check) | Tier 1 (dev sandbox fix) | Tier 2 (human-approved pilot/prod change)
- **Concrete proposal:** <specific PR, config check, or rollback candidate>
```

## Memory & Noise Reduction

- Record recurring failure signatures, known benign warnings, and baseline metrics in `para-memory-files` so future triage runs spot genuine anomalies faster.
- When an alert fires repeatedly without actionable impact, open a follow-up issue with evidence to tighten the `PrometheusRule` threshold or `for:` duration.
