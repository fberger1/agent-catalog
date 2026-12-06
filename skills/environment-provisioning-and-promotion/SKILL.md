---
name: environment-provisioning-and-promotion
description: >
  Manage the platform-operations lifecycle between isolated dev/test sandboxes
  and protected pilot/staging/production environments via GitOps overlays:
  fulfill structured Platform Requests from product or extension teams (deploy
  pinned builds/Helm overlays, configure sandbox integration hooks, run
  post-deploy smoke and upgrade-survival checks, reset synthetic test state) and
  prepare human-approved promotion PRs. Use when provisioning or updating a test
  sandbox for a software team, validating upgrade survival, or promoting a
  verified release from dev to pilot/staging/production. Do not use for
  authoring base IaC/Terraform modules or backup drills (see cloud-ops-and-iac)
  or pure read-only monitoring (see kubernetes-health-audit and
  observability-and-alert-triage).
license: MIT
metadata:
  version: "0.1.0"
  tags: "platform-engineering, gitops, environments, promotion, sre"
---

# Environment Provisioning & Promotion

Operate a clean, repeatable contract between **product/extension engineering teams** (who need fast, reliable test sandboxes) and **protected pilot/production environments** (which hold real user data and require strict change control).

## Rules

1. **Read the project's `AGENTS.md` first** for repository layout (`environments/dev/`, `environments/pilot/`, `environments/prod/`), GitOps/Helmfile commands, baseline compliance requirements (such as Pod Security Standards or Gateway API), and approval rules.
2. **Isolate sandboxes from protected environments—including failure domains.** Never deploy experimental builds or run destructive test resets on a customer pilot or production cluster. On compact or single-node clusters (such as K3s labs), isolate dev sandboxes on a separate VM/node so an OOMKill or disk-fill cannot disrupt pilot users.
3. **Keep sandboxes minimal and synthetic.** Enable only the core dependencies plus the target components a team actually needs to test, and seed **synthetic test users only** (zero real PII) so dev teams can inspect diagnostics safely.
4. **GitOps overlays only—zero manual patching.** Apply all configuration, themes, OIDC clients, routes, and extension charts through versioned overlays (e.g., Helmfile/Helm values, Kustomize). Reject ad-hoc `kubectl edit` fixes or upstream forks.
5. **Pin every artifact and prove upgrade survival.** Require explicit chart versions and image tags/digests (never `:latest`). When extensions claim upgrade compatibility, verify that re-applying or bumping the base platform release preserves the extension cleanly.
6. **Follow `cloud-ops-and-iac` and `operational-change-guardrails`.** Dev sandbox reconciliation may run at Tier 1 (scoped autonomous); every promotion to pilot, staging, or production is a **Tier 2** change requiring a reviewed PR and explicit human approval.

## Platform Request Contract (Dev Team → Platform Ops)

Before acting on a request from a product or extension team, require (or ask once for) these minimal fields in a GitHub Issue or PR:

```markdown
## Platform Request
- **Target environment:** `dev` (sandbox) | `pilot` (promotion) | `prod` (promotion)
- **Request type:** Deploy extension | Update overlay/hook | Upgrade-survival test | Reset sandbox | Promote release
- **Artifact / Pin:** `<chart/repo URL + version + immutable image tag/digest>`
- **Required platform hooks:** <e.g., OIDC client config, Gateway API route, ConfigMap/theme values, synthetic test accounts>
- **Baseline compliance attested:** PSS Restricted? Gateway API only? Zero hardcoded secrets?
- **Acceptance / smoke check:** <exact URL, API call, or visual/DOM check proving success>
```

Reject any request that targets `pilot` or `prod` directly without a prior passing run in `dev`, or that embeds plaintext secrets.

## Core Workflows

### 1. Fulfill a Dev Sandbox Deploy Request (Tier 1)
1. Validate the request against the contract (pinned versions, `dev`-only overlay, no plaintext secrets, resource requests/limits set, namespace/baseline rules satisfied).
2. Commit or review the overlay change in the `dev` environment path of the deployment repository.
3. Reconcile the `dev` environment using the dry-run/diff command defined in `AGENTS.md` before applying.
4. Request post-deploy verification (`kubernetes-health-audit` + `observability-and-alert-triage` smoke checks) to confirm pods, baseline policy (e.g., PSS Restricted, Gateway API), and acceptance checks pass.
5. Reply on the requesting issue/PR with a concise pass/fail report: deployed version, sandbox URL, smoke-check output, and any redacted crash events/logs if it failed.

### 2. Upgrade-Survival Verification
For extensions or overlays that must survive base platform upgrades:
1. Record the healthy pre-upgrade smoke-check baseline on `dev`.
2. Re-apply or bump the base platform release via GitOps/Helmfile without touching manual cluster state.
3. Re-run the acceptance and smoke checks to verify the extension/configuration remains intact with zero manual intervention.
4. Record the tested base version + extension version pair in the issue/PR.

### 3. Sandbox State Reset
1. Confirm the target context is strictly `dev` (never `pilot` or `prod`; verify cluster context and namespace explicitly before running).
2. Reset only the scoped sandbox state or re-seed synthetic fixtures per the runbook in `AGENTS.md`.
3. Verify baseline health before handing the sandbox back to the engineering team.

### 4. Promote Verified Release (`dev` → `pilot` / `prod`, Tier 2)
1. Confirm the exact pinned artifact and overlay passed all smoke and upgrade-survival checks in `dev`.
2. Open a clean promotion PR porting only the reviewed overlay diff into the target environment (`environments/pilot/` or `environments/prod/`), keeping environment-specific parameters (domains, `storageClass`, replicas, secret references) intact.
3. Attach verification evidence:
   - Passing `dev` deploy & smoke report
   - Upgrade-survival result (if applicable)
   - Security & config review sign-off (`secure-code-and-config-review` / security compliance verdict)
   - Pre-change backup/snapshot confirmation and rollback version/command (`cloud-ops-and-iac`)
4. **Stop and request explicit human approval.** Never merge or apply a `pilot`/`prod` promotion autonomously.
5. After human-approved rollout, run read-only post-deploy verification (`kubernetes-health-audit` + `observability-and-alert-triage`) and close the promotion issue with evidence.

## Portability Check (Lab/K3s → Production/K8s)

Whenever creating or promoting overlays, verify zero lab-only assumptions leak into shared templates:
- Parameterize `storageClass` and `accessModes` (do not assume `local-path` RWO or RWX globally).
- Parameterize ingress/Gateway class names and TLS issuers.
- Keep resource requests/limits configurable per environment tier.
