---
name: pr-workflow
description: >
  Prepare a branch for a GitHub pull request, inspect review comments and check
  status on the latest head commit, and repair failing checks in a bounded loop.
  Use when asked to open, prepare, check, or fix a GitHub PR, or when a push is
  followed by a failing check. Do not use to merge, approve, or close a PR (a
  person does that) or for non-GitHub forges.
license: MIT
compatibility: Requires git and GitHub CLI (gh) authenticated to the target repository.
metadata:
  version: "0.1.0"
  tags: "open-source-developer, github, pull-requests"
---

# Pull Request Workflow

Take a branch from "work complete" to "PR open and checks on the latest head commit are green", or stop with a clear blocker. Uses `origin` on GitHub and the `gh` CLI.

Adapted from upstream Paperclip PR skills kept unchanged in `references/` (provenance in `references/SOURCES.json`, rules in `web-reference-sources`):

| Reference | Take from it | Leave out |
|---|---|---|
| `references/check-pr.md` (MIT) | Reading review comments and check roll-ups; waiting for pending checks; PR description completeness | Non-GitHub forge branches, third-party review bot specifics |
| `references/prcheckloop.md` | Latest-head-SHA discipline, state tables, failure classes, one rerun for flakes, escalation report | Vendor-specific bot pairing |

## Rules

1. You MUST NOT merge, approve, close, or force-push a PR, and you MUST NOT ask anyone to. A person performs those actions.
2. You MUST NOT commit, push, or open a PR unless the user asked for it in this session. Preparing and checking are always allowed.
3. You MUST NOT stage with `git add -A` or `git add .`. Name files explicitly.
4. You MUST NOT skip git hooks (`--no-verify`) or alter git config unless asked. Fix hook failures and make a new commit.
5. You MUST NOT include secrets, tokens, internal IDs, or absolute home paths in commits or PR descriptions.
6. You MUST judge checks strictly against the **latest head SHA** (`headRefOid`) of the PR. Ignore results from older commits.

## 1. Before opening the PR

```bash
git status --short                      # stage only your changes
git branch --show-current               # work on a feature branch, not main
git fetch origin && git log --oneline origin/main..HEAD
```

- Run the repository's full test suite and linters (defined in `AGENTS.md`).
- Split unrelated work into separate commits or PRs.
- Write concise commit messages stating what changed and why, referencing any issue (`#<n>`).
- Include required documentation updates in the same PR (`doc-maintenance`).
- Rebase or merge `origin/main` so the PR has no conflicts, then re-run tests.

## 2. Open the PR (only when asked)

```bash
git push -u origin <branch>
gh pr create --base main --title "<short title>" --body-file <file>
```

The PR body states: what changed, why, how it was verified (test commands and counts, integration checks), known limitations, and any manual steps for reviewers. Return the PR URL.

## 3. Check the PR

```bash
gh pr view --json number,url,headRefOid,isDraft,statusCheckRollup,reviews
gh api "repos/{owner}/{repo}/pulls/<n>/comments"
gh api --paginate "repos/{owner}/{repo}/issues/<n>/comments?per_page=100"
```

Inspect in order and report each:

1. **Checks** on `headRefOid`: wait while queued or in progress (poll every 30s, stop after 10 minutes and report).
2. **Review comments** (inline and general): list each open point with file and line.
3. **Description gaps**: verify the PR body covers the items in section 2.

## 4. Repair failing checks (bounded)

Follow `references/prcheckloop.md` within these limits:

- At most **5** iterations of: inspect failing check on `headRefOid` → reproduce locally → fix → run local tests → commit → push → wait for new head checks.
- Rerun a failed job **once** without code changes, and only when logs clearly show infrastructure flakiness.
- If a CI failure does not reproduce locally, check for missing environment variables, clean-environment assumptions, or untracked local files.

Stop and report when: the same check fails for the same reason after two fixes, the fix requires a secret/permission/branch-protection change, an external service is down, or you hit 5 iterations. Present options using the decision format in `plan-and-archive`.

## 5. Report

Report: PR URL and branch, head SHA checked, check status (green/pending/failing by name), open review comments, local verification run, whether you pushed, and any blocker.
