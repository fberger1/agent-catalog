---
name: operational-change-guardrails
description: >
  Enforce tiered operational permissions, DevOps secret isolation, least-privilege
  RBAC, and human-in-the-loop approval gates for AI agents interacting with live
  or sandbox infrastructure. Use when executing any infrastructure command,
  creating agent credentials, delegating an operational task, or proposing a
  remediation action. Do not use as a substitute for full threat modeling (see
  threat-modeling) or general PII/privacy hygiene across non-ops tasks (see
  security-and-privacy-baseline).
license: MIT
metadata:
  version: "0.1.0"
  tags: "sre, security, guardrails, rbac, operations"
---

# Operational Change Guardrails

Prevent accidental outages, privilege escalation, and secret/PII leakage when AI agents monitor or operate real infrastructure.

## Action Tier Model

Classify every operational action **before** executing or proposing it:

| Tier | Scope | Examples | Execution Policy |
|---|---|---|---|
| **Tier 0 — Read-Only** | Observe & diagnose any environment | `kubectl get/describe/logs` (non-Secret), `helm list/status/diff`, Prometheus/Grafana read queries, HTTP/TCP smoke probes | **Autonomous** for read-only monitor and operator roles, subject to PII scrubbing. |
| **Tier 1 — Isolated Sandbox** | Non-production `dev` sandbox with synthetic data only | GitOps overlay PR/apply on `dev`, deploying pinned test builds, resetting synthetic `dev` fixtures | **Scoped autonomous** for the DevOps/operator role only, strictly inside the designated `dev` context and namespace. |
| **Tier 2 — Protected Environment** | Customer `pilot`, `staging`, or `prod` — or any destructive/stateful/security change | Promoting releases to `pilot`/`prod`, scaling/restarting prod workloads, DB migrations, PVC/storage/DNS/TLS changes, RBAC/IAM/secret changes | **Human approval required.** Agent prepares the diff/PR, rollback plan, and risk summary; human approves and executes or authorizes execution. |

## Non-Negotiable Rules

1. **Bind infrastructure secrets exclusively to the DevOps/operator role.** Never route live infrastructure tasks to a product, architecture, or application-developer agent, and never attach cluster/cloud write credentials to non-DevOps agents.
2. **Keep monitoring agents strictly read-only.** A monitoring agent's Kubernetes RBAC must allow only `get`, `list`, and `watch` on non-Secret resources, and **explicitly omit `secrets`, `pods/exec`, `pods/portforward`, and all write verbs (`create`, `update`, `patch`, `delete`)**.
3. **Verify target context before every command.** Before running any cluster or cloud CLI command, explicitly check the active kubeconfig context, cluster name, and namespace against the task's intended environment. Abort immediately if the context is ambiguous or points to a higher tier than authorized.
4. **Never leak secrets or customer PII into outputs.**
   - Never print environment variables, kubeconfig tokens, API keys, or Kubernetes `Secret` payloads.
   - In `pilot` and `prod` environments, scrub user identifiers, email addresses, IP addresses, and request payloads from logs before summarizing or escalating.
5. **No unreviewed destructive commands.** Never run `delete`, `destroy`, `drop`, `truncate`, `--force`, or Helm `--replace`/`uninstall` against stateful workloads or protected environments without explicit human approval and a verified pre-change backup (`cloud-ops-and-iac`).
6. **Fail closed on ambiguity.** If a request omits the target environment, lacks a pinned version, or mixes `dev` and `pilot`/`prod` changes in one PR, stop and ask for clarification or split the PR—never guess and proceed.

## Least-Privilege RBAC Checklist (Read-Only Monitor)

When setting up or auditing a read-only monitoring agent:

- [ ] Dedicated `ServiceAccount` scoped to target namespaces (or minimal read-only `ClusterRole` for nodes/events/PVs).
- [ ] `secrets` resource **not** granted (even read-only).
- [ ] `pods/exec`, `pods/attach`, `pods/portforward` **not** granted.
- [ ] Write verbs (`create`, `update`, `patch`, `delete`, `deletecollection`) **not** granted.
- [ ] Observability API tokens (Prometheus/Grafana) scoped to read-only viewer roles.
- [ ] Credentials stored outside git with short rotation/expiry where supported.

## Human Escalation Template (Tier 2 Approval Request)

Whenever an action requires Tier 2 approval, present a concise decision block and **stop**:

```markdown
### Approval Required (Tier 2 Operational Change)
- **Target environment & context:** `<env> / <cluster-context>`
- **Proposed change:** `<PR link or exact diff summary>`
- **Why needed:** `<evidence / incident / release goal>`
- **Blast radius & downtime:** `<affected services and expected disruption>`
- **Pre-change backup / snapshot:** `<verified or required before execution>`
- **Rollback plan:** `<exact previous pinned version/commit and restore step>`
```
