---
name: doc-maintenance
description: >
  Check a repository's documentation against the current code and git history
  since the last review, and fix drift with minimal edits. Also runs any
  project glossary or terminology check defined in AGENTS.md. Use when checking
  whether docs are up to date, after behavior, API, configuration, or skill
  changes land, or before a release. Do not use to write brand-new
  documentation, to edit copied upstream files in references/, or to edit a
  document another session is modifying.
metadata:
  version: "0.1.0"
  tags:
    - open-source-developer
    - documentation
    - maintenance
---

# Doc Maintenance

Find where repository documentation no longer matches the code and fix only the drift.

## Rules

1. You MUST verify every statement you change against the current code, a test, or a live check. Never copy an unverified claim from another document.
2. You MUST make the smallest edit that makes the fact true. Do not rewrite sections, reformat unrelated tables, or do stylistic churn.
3. You MUST NOT edit files under `references/` that come from upstream (`web-reference-sources`), and you MUST NOT edit files that `git status` shows as modified by someone else—report the drift instead.
4. You MUST NOT commit unless the user asked. Use `pr-workflow` if opening a pull request.
5. If a document marks a finding as open when code has fixed it (or vice versa), update the status and cite the commit or test that proves it.

## Scope

Check the repository's `AGENTS.md` for its canonical document list. Typically this includes:

- `README.md` (setup, commands, capabilities)
- `AGENTS.md` (routing table, commands, rules)
- Architecture / design documents (decision register, supported features, limits)
- Requirements or capability inventories
- Skill indexes (`skills/README.md`) and terminology/glossary files

Out of scope: archived plans (`docs/archive/`), copied upstream references, release changelogs unless preparing a release.

## Procedure

1. **Find the commit range.** Read the first line of `.doc-review-cursor` if the repository uses one; otherwise use the last commit that touched each document:
   ```bash
   LAST=$(head -1 .doc-review-cursor 2>/dev/null)
   git log --oneline --no-merges ${LAST:+$LAST..}HEAD
   git status --short
   ```
2. **Classify commits.** Read diffs when messages are vague:
   - **Feature:** new command, config, env var, skill, endpoint, or capability → usually needs a doc update.
   - **Breaking:** removed or renamed behavior → docs must update.
   - **Fix:** update docs only if they describe the old behavior.
   - **Ignore:** internal refactors, tests only, formatting.
3. **Build a short change list** (one line per notable change with commit SHA).
4. **Audit each in-scope document** for:
   - Documented behavior that no longer exists (false positives),
   - New behavior missing from docs (false negatives),
   - Stale "not fixed", "deferred", or "unsupported" claims,
   - Broken section references, renamed flags/files, or stale counts,
   - Commands that no longer work (run cheap checks to confirm).
5. **Edit minimally.** Fix only verified factual drift.
6. **Run terminology/glossary checks** if defined in `AGENTS.md`.
7. **Verify.** Run the repository's test suite and doc checks (see `AGENTS.md`).
8. **Advance cursor** (if the repo uses `.doc-review-cursor`): write `git rev-parse HEAD` to `.doc-review-cursor`.

## Report

State: commit range scanned, notable changes found, each edit made (file and fact), glossary check results, items left untouched (and why), and test results.
