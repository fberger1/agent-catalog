# Security Policy

`fberger1/agent-catalog` is a supply-chain artifact consumed by AI coding agents and Paperclip companies. Every skill and company package in this repository is treated as security-sensitive.

## Security Model & Guarantees

1. **Derived Trust Levels (`catalog.json`):** Every skill is classified automatically from its files as `markdown_only`, `assets`, or `scripts_executables` (never self-declared). Executable scripts and binaries inside `skills/` are rejected by CI by default.
2. **Automated Content & Supply-Chain Checks (`scripts/validate_catalog.py`):**
   - Rejects covert Unicode characters (zero-width, BiDi overrides, Unicode tag block `U+E0000`–`U+E007F`).
   - Rejects dangerous instruction patterns (`curl | sh`, `wget | bash`, base64-to-shell, prompt-injection override phrases).
   - Rejects symlinks, files over 1 MiB, leaked local paths, secrets/API tokens, and PEM private keys.
   - Verifies SHA-256 integrity of every copied upstream file in `references/SOURCES.json`.
   - Enforces least privilege in company packages (`canCreateAgents: true` restricted to the root manager) and mandatory `capabilities` (40–600 chars) on every Paperclip agent.
3. **Fail-Closed Consumer Verification (`scripts/sync_skills.py`):**
   - Zero third-party Python dependencies (stdlib only).
   - Blocks path traversal and symlinks during `install`/`update`.
   - Verifies each installed skill's computed tree SHA-256 against `catalog.json` (aborting and removing partial copies on mismatch).
   - Provides `sync_skills.py verify` so downstream CI can verify installed skills against `skills-lock.json`.
4. **Immutable Releases & Hardened CI:**
   - GitHub Actions runs with `permissions: contents: read` and commit-SHA-pinned actions.
   - `main` requires passing CI and `v*` release tags are protected against silent rewrites.

## Consumer Best Practices

- **Pin releases:** Always install from an immutable SemVer tag (`--ref v0.5.1`) or commit SHA, never a floating branch.
- **Verify in CI:** Run `python3 scripts/sync_skills.py verify --target .agents/skills --lockfile skills-lock.json` in downstream CI.
- **Inspect third-party skills:** Automated checks catch known patterns, not subtle semantic social engineering—review diffs when upgrading tags.

## Reporting a Vulnerability

If you discover a prompt injection, secret leak, malicious skill PR, or validator bypass in this repository, please open a private security advisory on GitHub (`Security → Advisories → Report a vulnerability`) or contact the repository owner directly rather than posting exploit details in a public issue.
