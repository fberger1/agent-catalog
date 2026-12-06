---
name: Verify read-only RBAC and observability baseline
assignee: sre-monitor
project: platform-readiness-and-sandbox
---

# Verify read-only RBAC and observability baseline

Confirm that read-only monitoring works cleanly on target environments without violating least privilege or data privacy:

1. Verify your Kubernetes RBAC against the checklist in `operational-change-guardrails`: `get`/`list`/`watch` on non-Secret resources only, with zero access to `secrets`, `pods/exec`, or write verbs.
2. Run a full baseline `kubernetes-health-audit` across target namespaces, prioritizing node disk/RAM headroom, OOMKills, PVC status, Helm releases, TLS cert expiry, Pod Security Standards, and Gateway API status.
3. Verify the configured telemetry path (`observability-and-alert-triage`): confirm Prometheus/Alertmanager queries (if deployed) or lightweight K8s events + smoke-check URLs work with zero PII exposure.
4. Record the initial healthy baseline in `para-memory-files` and deliver a 1-page Green/Yellow/Red readiness report to `platform-operator`.
