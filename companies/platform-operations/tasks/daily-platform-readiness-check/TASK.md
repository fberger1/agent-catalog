---
name: Daily Platform Readiness Check
assignee: sre-monitor
project: platform-readiness-and-sandbox
recurring: true
---

# Daily Platform Readiness Check

Run a fast, strictly read-only pre-business-hours readiness sweep across all configured environments:

1. Execute `kubernetes-health-audit` on each environment listed in the deployment repository's `AGENTS.md`, checking node disk/memory pressure, pod restarts (`OOMKilled`, `CrashLoopBackOff`), failed CronJobs/backups, PVC headroom, Helm status, TLS cert expiry, and baseline policy posture.
2. Execute `observability-and-alert-triage` on firing/pending alerts and configured smoke endpoints, grouping cascading symptoms under the primary root cause with zero PII.
3. Compare against prior baselines in `para-memory-files` to catch slow trends (such as steady disk or PVC growth).
4. Post a concise Green / Yellow / Red BLUF digest (`executive-communication`). If YELLOW, open or update a tracking issue for `platform-operator`; if RED (or SEV1/SEV2), escalate immediately to `platform-operator` and the human board.
