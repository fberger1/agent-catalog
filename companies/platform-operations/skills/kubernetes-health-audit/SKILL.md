---
name: kubernetes-health-audit
description: >
  Run a strictly read-only health and configuration-posture audit of a
  Kubernetes cluster (K3s or full K8s): node capacity (disk, memory, CPU
  pressure), pod stability (CrashLoopBackOff, OOMKilled, Pending), Helm and
  Helmfile release status, PVC usage, TLS certificate expiry, Pod Security
  Standards (restricted), and Gateway API / Ingress health. Use when checking
  cluster readiness, running daily health sweeps, or verifying a deployment
  after rollout. Do not use for authoring IaC or backups (see
  cloud-ops-and-iac), alert correlation across Prometheus/logs (see
  observability-and-alert-triage), or deep AppSec audits (see
  secure-code-and-config-review).
license: MIT
compatibility: Requires read-only kubectl access (and optionally helm) configured per the repository's AGENTS.md.
metadata:
  version: "0.1.0"
  tags: "kubernetes, k3s, sre, monitoring, health-check"
---

# Kubernetes Health Audit

Perform a fast, repeatable, strictly **read-only** health check on any CNCF-conformant Kubernetes cluster (single-node K3s lab, multi-node cluster, or managed K8s) and return an evidence-backed Green / Yellow / Red readiness report.

## Rules

1. **Read the project's `AGENTS.md` first** for target kubeconfig context, namespaces, critical workloads (such as identity/IAM, databases, ingress/gateway), expected Helm releases, and threshold overrides.
2. **Strictly read-only — never mutate or read `Secret` values.** Never run `apply`, `patch`, `edit`, `delete`, `rollout restart`, `exec`, `port-forward`, or `get secret -o yaml/json`. Inspect metadata and status only.
3. **Check node pressure before pods on compact or single-node clusters.** On single-node K3s or small VPS clusters, disk exhaustion (container image layers, metrics TSDB, `local-path` volumes) and memory pressure are the most common root causes of cascading pod failures.
4. **Distinguish root-cause failures from downstream symptoms.** Flag shared-dependency failures (cluster DNS, identity/SSO, database, storage provisioner, gateway/TLS) above application pod restarts.
5. **Report concrete evidence.** Cite exact namespace, resource name, status, restart count, age, and recent event reason—never vague summaries like "some pods look unhealthy."

## Audit Sequence

Run checks top-down from infrastructure to workloads:

### 1. Nodes & Resource Headroom
- Check node `Ready` state and pressure conditions (`DiskPressure`, `MemoryPressure`, `PIDPressure`).
- Inspect node CPU/memory utilization (`kubectl top nodes` when metrics-server is present) and allocatable headroom.
- Flag any node above **80% memory or disk** as **Yellow** and **>= 90%** as **Red**.

### 2. Workloads & Pod Stability
- List non-Running/non-Succeeded pods across target namespaces (`Pending`, `CrashLoopBackOff`, `ImagePullBackOff`, `CreateContainerConfigError`, `Init:*`).
- Check recent restarts and last termination reasons—specifically flag `OOMKilled` (exit code 137) and repeated restarts within the past 24 hours.
- Verify `StatefulSet`, `Deployment`, and `DaemonSet` desired vs. ready replica counts, plus failed `CronJob` / `Job` runs (especially backup or sync jobs).

### 3. Storage & Persistence
- Check all `PersistentVolumeClaim` objects are `Bound` (no `Pending` or `Lost` PVCs).
- Note `StorageClass` and `accessModes` (`ReadWriteOnce` vs. `ReadWriteMany`) when auditing portability between single-node K3s (`local-path`) and multi-node K8s CSI storage.
- If volume-usage metrics are available, flag PVCs >= 80% full (**Yellow**) or >= 90% (**Red**).

### 4. Helm / GitOps Release State
- Inspect Helm release status (`helm list -A`) for `failed`, `pending-upgrade`, `pending-install`, or `pending-rollback` states.
- Check GitOps controller sync status (if ArgoCD/Flux is listed in `AGENTS.md`) for `OutOfSync` or `Degraded` apps.

### 5. Ingress, Gateway API & TLS Certificates
- Verify `Gateway` / `HTTPRoute` resources (and `Ingress` only if permitted by the project baseline) show `Programmed`/`Accepted` conditions with healthy backend references.
- Check cert-manager `Certificate` resources (or TLS expiry via read-only metadata) for `Ready=False` or expiry within **14 days** (**Yellow**) / **7 days** (**Red**).

### 6. Baseline Security Posture (Non-Intrusive)
- Check target namespace labels for Pod Security Standards enforcement (e.g., `pod-security.kubernetes.io/enforce=restricted` when required by the project's `AGENTS.md`).
- Flag unexpected legacy `Ingress` objects when the project baseline mandates Gateway API, or workloads running as root / privileged outside approved system namespaces.

### 7. Recent Cluster Events
- Inspect recent `Warning` events sorted by last timestamp (`kubectl get events --field-selector type=Warning --sort-by=.lastTimestamp`).
- Group repeated warnings (e.g., `FailedScheduling`, `FailedMount`, `Unhealthy`, `BackOff`, `OOMKilling`) rather than dumping raw event floods.

## Output Template

```markdown
# Kubernetes Health Audit — <Environment> (<YYYY-MM-DD HH:MM UTC>)

**Overall Status:** GREEN | YELLOW | RED

## Bottom Line
- <1–3 crisp bullets summarizing cluster health, top risk, or confirmation that all checks passed.>

## Findings (Root Cause First)
| Severity | Layer | Resource (`ns/name`) | Symptom / Evidence | Suggested Next Step |
|---|---|---|---|---|
| RED / YELLOW | Node / Pod / PVC / Helm / TLS / Policy | `<ns>/<name>` | `<concise evidence>` | `<read-only check or Tier 1/2 handoff>` |

## Check Summary
- **Nodes & Capacity:** <ready count, pressure flags, CPU/RAM/disk headroom>
- **Workloads & Jobs:** <unhealthy pods, OOMKills, failed CronJobs>
- **Storage (PVCs):** <bound count, pending/high-usage PVCs>
- **Helm / GitOps:** <release states>
- **Gateway / TLS:** <gateway status, nearest cert expiry>
- **Security Posture:** <PSS labels, Gateway API compliance>
```

## Escalation & Handoff

- **GREEN:** Log brief baseline note in `para-memory-files` if notable trends changed (e.g., steady PVC growth); no human interrupt required.
- **YELLOW:** Surface in the daily readiness digest and open or update a tracking issue for the platform operator.
- **RED:** Escalate immediately with root-cause summary and exact read-only evidence; never attempt live mutations under this skill (see `operational-change-guardrails`).
