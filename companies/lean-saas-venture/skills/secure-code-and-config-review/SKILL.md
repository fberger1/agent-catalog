---
name: secure-code-and-config-review
description: >
  Perform an evidence-based AppSec and DevSecOps review of code, infrastructure,
  and agent configurations: fail-closed authn/authz, secret and file-mode
  hygiene, injection/SSRF/path-traversal guards, supply-chain pinning, least
  privilege, and security regression tests. Use when reviewing PRs, configs,
  Docker/Terraform files, or agent/adapter code before release. Do not use for
  high-level architecture threat modeling (see threat-modeling) or test-suite
  pruning (see test-audit).
metadata:
  version: "0.5.0"
  tags:
    - security
    - code-review
    - devsecops
---

# Secure Code & Configuration Review

Review changes against concrete, verifiable failure modes and require automated tests for every security boundary.

## Rules

1. **Check the actual code and config, not assumptions:** Cite the exact file, function, or config key for every finding.
2. **Verify fail-closed behavior:** Confirm that missing tokens, invalid signatures, malformed paths, and unexpected status codes deny access rather than silently falling through.
3. **Require intended-failure security tests:** Every security guard (allowlist, auth check, path sanitizer, secret redactor) must have a negative test that reaches the guard with otherwise valid input and proves it rejects the unsafe case.
4. **Report by severity:** Separate `Blocker (High/Critical)` from `Medium` and `Low / Hardening` so teams fix real risks first.

## Review Checklist

### 1. AuthN, AuthZ & Trust Boundaries
- [ ] Every mutating endpoint enforces authentication and tenant/company boundary checks server-side (never trust client-supplied IDs or roles alone).
- [ ] Local-only/unauthenticated dev modes (`local_trusted`, debug ports) are strictly bound to `127.0.0.1` / loopback and cannot silently expose to `0.0.0.0`.
- [ ] Agent/service permissions follow least privilege (no unnecessary `canCreateAgents`, admin tokens, or wildcard IAM roles).

### 2. Secrets, PII & File Hygiene
- [ ] Zero hardcoded secrets, API keys, tokens, private keys, or real PII in source, tests, fixtures, or git history.
- [ ] Sensitive runtime files (`.env`, keys, journals, session files, backups) are created with restrictive permissions (`0600` files / `0700` dirs) and git-ignored.
- [ ] Logs, error messages, and telemetry redact tokens, cookies, and PII.

### 3. Input Validation & Injection Guards
- [ ] Parameterized queries / safe ORM usage (no string-concatenated SQL).
- [ ] No `shell=True` or unescaped shell interpolation with untrusted input; no `eval`/`exec`/unsafe YAML (`yaml.load` without `SafeLoader`).
- [ ] File paths and attachment names are sanitized against path traversal (`..`, symlinks, null bytes) and size-limited.
- [ ] Outbound HTTP fetches validate target URLs/hosts against SSRF (blocking link-local/metadata IPs `169.254.169.254` and private networks when fetching user-supplied URLs).

### 4. Supply Chain, Infra & CI
- [ ] Dependencies and GitHub Actions are pinned (lockfiles committed; avoid floating unverified third-party scripts).
- [ ] Containers run as non-root with minimal capabilities and read-only rootfs where feasible.
- [ ] CI runs automated tests and secret/dependency scanning (`pip-audit`, `npm audit`, `gitleaks`, or equivalent).

## Output Format

Summarize: **Verdict** (`Approve`, `Request Changes`, or `Block`), **Findings table** (`Severity | File/Area | Issue | Concrete Fix | Required Test`), and **What was not reviewed** (e.g., runtime penetration testing).
