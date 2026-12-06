---
name: Bootstrap isolated dev sandbox and Platform Request contract
assignee: platform-operator
project: platform-readiness-and-sandbox
---

# Bootstrap isolated dev sandbox and Platform Request contract

Read the target deployment repository's `AGENTS.md` and establish a clean, GitOps-only foundation for software teams testing extensions or services:

1. Verify `dev` and `pilot`/`prod` environments are cleanly separated (separate overlays, separate cluster contexts, and separate failure domains on compact/single-node K3s labs) using `cloud-ops-and-iac` and `operational-change-guardrails`.
2. Confirm the `dev` sandbox runs a minimal component profile with synthetic test users only (zero real PII), baseline security policies enabled (e.g., Pod Security Standards `restricted`, Gateway API), and parameterized `storageClass`/ingress settings for portability to production K8s.
3. Document the Platform Request contract and upgrade-survival verification flow (`environment-provisioning-and-promotion`) in the deployment repository's `AGENTS.md` and issue/PR templates.
4. Ask `sre-monitor` to run an initial `kubernetes-health-audit` and smoke verification on `dev`, then summarize readiness and any human-board decisions needed (`executive-communication`).
