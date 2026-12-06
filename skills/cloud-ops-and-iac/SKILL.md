---
name: cloud-ops-and-iac
description: >
  Design, author, and operate repeatable cloud infrastructure using
  Infrastructure as Code (Terraform/OpenTofu, Docker/Compose, Kubernetes/Helm)
  across local, private-network, and public cloud environments: environment
  parity, state and secret hygiene, ingress/TLS and firewalling, backups and
  verified restore drills, safe rollouts/rollbacks, and cost guardrails. Use
  when authoring or changing IaC, container stacks, reverse proxies, DNS/TLS,
  backup/DR procedures, or cloud deployment runbooks. Do not use for Paperclip's
  application deployment contract (see paperclip-deployment), AppSec/DevSecOps
  audits (see secure-code-and-config-review), or high-level NFR design reviews
  (see architecture-review).
license: MIT
metadata:
  version: "0.1.0"
  tags: "cloud, iac, operations, devops"
---

# Cloud Operations & Infrastructure as Code

Operate cloud infrastructure as versioned, reviewable, reproducible code across any provider (OpenStack, AWS, GCP, Azure, VPS, or self-hosted Kubernetes) without relying on manual console clicks or tribal knowledge.

## Rules

1. **Read the repository's `AGENTS.md` first** for target cloud provider, regions, IaC toolchain (`tofu`/`terraform`, `docker compose`, `helm`), state backend, and verification commands. Keep provider-specific details in the target repository, not hardcoded into reusable templates.
2. **Make IaC the single source of truth.** Avoid ad-hoc dashboard/console mutations. If an emergency manual fix occurs, reconcile it back into IaC immediately and verify zero unexpected drift.
3. **Plan before apply—never destroy stateful resources silently.** Always inspect the full diff/plan output before applying, and flag any destructive replacement of databases, persistent volumes, object buckets, DNS zones, or TLS keys for explicit human approval.
4. **Pin versions and image digests.** Pin IaC provider constraints, lockfiles (`.terraform.lock.hcl`), Helm chart versions, and container image tags/digests (`@sha256:...`). Never deploy floating `:latest` tags in staging or production.
5. **Keep secrets out of git and plaintext IaC state.** Never commit credentials, private keys, or `.env` files. Use runtime secret injection, encrypted secret files (e.g., SOPS/age), or a managed secret store, and treat IaC state backends as sensitive (encrypted at rest, restricted access, never in git).
6. **Fail closed on network boundaries.** Bind internal application and database ports to loopback or private subnets. Expose only the reverse proxy or load balancer (HTTPS `:443`) to the public internet, and restrict administrative/SSH access to private networks (Tailscale/WireGuard/VPN/bastion) or explicit `/32` allowlists.
7. **Prove backups, restores, and rollbacks before go-live.** An untested backup is not a backup. Verify a cold restore onto a clean target and document a concrete rollback procedure before onboarding real workloads.

## Environment Promotion Model

| Stage | Reachability | Stateful backing | Artifact pinning | Promotion gate |
|---|---|---|---|---|
| **Local** | Loopback (`127.0.0.1`) | Local/embedded DB & disk | Local build or pinned dev tag | Smoke test passes |
| **Private / Staging** | Private network (Tailscale, VPN, VPC) | Managed or isolated DB + object storage | Pinned release tag / digest | IaC `plan` clean, config review passed, backup/restore verified |
| **Public / Production** | HTTPS reverse proxy / LB on public DNS | Managed DB + off-host backups + S3-compatible object storage | Immutable digest promoted from staging | Security & privacy sign-off, pre-upgrade snapshot, rollback plan ready |

## Core Workflows

### 1. IaC & State Hygiene
- Separate state per environment (e.g., `staging` vs. `prod`) using a remote, encrypted backend with locking enabled.
- Ignore local state and secret var files (`.terraform/`, `*.tfstate*`, `*.auto.tfvars` containing secrets, `.env`).
- Run formatting, syntax validation, and plan checks (`fmt`, `validate`, `plan` / `docker compose config`) before every apply or PR merge.
- Record non-obvious cloud/topology choices (region, managed vs. self-hosted DB, proxy choice, cost ceiling) via `record-design-decision`.

### 2. Network, Ingress & TLS
- Terminate TLS at a managed load balancer or hardened reverse proxy (e.g., Caddy, Nginx, Traefik) with automated certificate renewal and HTTP → HTTPS redirects.
- Keep application servers and databases off public interfaces; use firewall/security-group rules that allow only required ports from explicit sources.
- Prefer private overlay access (Tailscale, WireGuard, corporate VPN) for internal tools, dashboards, and SSH instead of exposing admin surfaces publicly.

### 3. Stateful Data, Backups & Disaster Recovery
- Keep compute stateless and replaceable; persist data exclusively in managed databases, dedicated persistent volumes, or S3-compatible object storage.
- Store automated backups off-host (separate bucket/account/availability zone) with explicit retention and encryption at rest.
- Document and run a periodic **cold-restore drill**: rebuild compute from IaC, restore DB + object storage from backup, and confirm application health and data integrity.

### 4. Secrets Custody & Rotation
- Separate non-sensitive config templates (`.env.example`, public vars) from secret material.
- Scope cloud credentials (API keys, object-storage keys, IAM/OpenStack roles) to least privilege per environment and service.
- Maintain a repeatable rotation path for TLS certs, DB passwords, object-storage keys, and application auth secrets without manual guesswork.

### 5. Safe Rollouts, Rollbacks & Observability
- Take a verified database snapshot before applying schema migrations or major version upgrades.
- Batch changes into planned maintenance windows when restarts disrupt active jobs or connections.
- Verify post-deploy health checks, error logs, and critical user flows before closing a rollout; keep the previous pinned image digest and rollback steps ready.
- Configure baseline operational alerts: uptime/health probe, disk/volume capacity, DB connection/storage limits, backup job failure, and monthly cost/budget anomaly alert.

## Pre-Deploy & Go-Live Checklist

- [ ] **IaC validated:** Formatter, validator, and `plan` / `compose config` pass cleanly; zero unreviewed destructive diffs.
- [ ] **Artifacts pinned:** Container images, IaC providers, and modules pinned to explicit versions/digests.
- [ ] **Ingress & firewall verified:** App/DB ports unreachable from public internet; HTTPS terminates cleanly with valid TLS; SSH/admin restricted.
- [ ] **Secrets clean:** Zero secrets in git, container layers, or unencrypted state; least-privilege cloud credentials confirmed.
- [ ] **Backups & restore tested:** Automated off-host backups enabled and a restore drill verified.
- [ ] **Rollback & runbook ready:** Previous digest/config recorded, rollback steps documented, and runbook updated (`doc-maintenance`).
- [ ] **Observability & budget:** Health check, log inspection path, disk/backup alerts, and cost ceiling verified.
- [ ] **Security & privacy handoff:** Run `secure-code-and-config-review` on all IaC/Docker/proxy configs (and `privacy-impact-assessment` when region/provider changes affect personal data residency).
