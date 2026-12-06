---
name: release-and-versioning
description: >
  Cut disciplined, auditable software releases using Semantic Versioning
  (vMAJOR.MINOR.PATCH), Keep a Changelog (CHANGELOG.md), a strict pre-release
  gate (tests green, doc-maintenance check, clean tree, zero secrets), annotated
  git tags, and post-push CI verification. Use when preparing, tagging, or
  publishing a release, bumping a version, or updating CHANGELOG.md. Do not use
  for day-to-day feature commits or PR review loops (see issue-workflow and
  pr-workflow) or routine doc drift checks outside a release (see
  doc-maintenance).
license: MIT
compatibility: Requires git; GitHub CLI (gh) optional for verifying CI runs on pushed tags.
metadata:
  version: "0.9.0"
  tags: "open-source-developer, release, versioning, changelog"
---

# Release and Versioning

Ship every release with predictable versioning, a human-readable changelog, a passing pre-release gate, and an immutable annotated git tag.

## Semantic Versioning (`vMAJOR.MINOR.PATCH`)

| Bump | When to use | Example |
|---|---|---|
| **PATCH** (`0.8.1`) | Backward-compatible bug fixes, security patches, or doc/metadata corrections | Fix validation bug or tighten secret-leakage regex |
| **MINOR** (`0.9.0`) | Backward-compatible new features, skills, endpoints, or opt-in capabilities | Add a new skill, bundle, or non-breaking API field |
| **MAJOR** (`1.0.0`) | Breaking changes to public APIs, schemas, CLI flags, or contracts (or first stable `1.0.0`) | Remove a deprecated flag or change schema format |

Pre-`1.0.0` note: keep minor bumps for new capabilities and patch bumps for fixes so downstream consumers can pin safely.

## Pre-Release Gate (All Must Pass)

1. **Scope check:** Review `git log <last-tag>..HEAD --oneline` so every user-facing change is accounted for.
2. **Documentation & indexes fresh:** Run `doc-maintenance` and any project index/build check defined in the project's `AGENTS.md` (e.g., `README.md` version badge, manifest rebuilds, lockfiles).
3. **Full test & validation suite green:** Run every test, linter, and validator listed in the project's `AGENTS.md`—no skipped failures.
4. **Security & secret hygiene:** Verify zero secrets, tokens, private paths, or unintended untracked files are staged (`security-and-privacy-baseline`).
5. **Clean working tree:** After the release commit, `git status --short` must be empty before tagging.

## Keep a Changelog (`CHANGELOG.md`)

Insert a new dated section at the top of `CHANGELOG.md` (below the header, above the previous release) using only the relevant standard headings in order:

- `Added` — new features, skills, endpoints, or packages
- `Changed` — behavior or interface changes in existing functionality
- `Deprecated` — soon-to-be-removed features
- `Removed` — removed features
- `Fixed` — bug fixes
- `Security` — vulnerability fixes, hardening, or trust-boundary updates

```markdown
## [X.Y.Z] - YYYY-MM-DD

### Added
- Concise, user-facing summary of what was added and why it matters.

### Changed
- Notable behavior or schema updates.

### Fixed
- Bug fix with observable impact.
```

## Release Execution Sequence

1. Update version references (manifest, package metadata, `README.md`) and `CHANGELOG.md`.
2. Re-run the full pre-release gate (validators, index checks, and test suite).
3. Stage **only** the intended release files by name (never `git add -A`) and create the release commit:
   ```bash
   git commit -m "Release vX.Y.Z: <short summary>"
   ```
4. Create an **annotated** git tag (never a lightweight tag) on the release commit:
   ```bash
   git tag -a vX.Y.Z -m "Release vX.Y.Z: <short summary>"
   ```
5. Push the branch and tag explicitly (only when authorized to push):
   ```bash
   git push origin <default-branch> vX.Y.Z
   ```
6. **Verify CI on the pushed commit/tag:** Confirm required status checks pass (e.g., `gh run list --limit 3`) and, if the repository publishes GitHub Releases, verify release notes match `CHANGELOG.md`.

## Rules

- **Never retag or force-push a published tag.** If a bug slips into `vX.Y.Z`, ship `vX.Y.(Z+1)`.
- **Never bypass hooks (`--no-verify`) or skip failing tests** to get a tag out faster.
- **Refer to the project's `AGENTS.md`** for repository-specific build, test, and index commands.

## Checklist before finishing

- Does the version bump match SemVer (`MAJOR` / `MINOR` / `PATCH`)?
- Does `CHANGELOG.md` follow Keep a Changelog with today's `YYYY-MM-DD` date?
- Did the full test, doc, and validation suite pass on the exact release commit?
- Was an annotated tag (`git tag -a vX.Y.Z -m "..."`) created on a clean working tree?
- If pushed, did CI pass on the pushed commit and tag?
