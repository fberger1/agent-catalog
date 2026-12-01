---
name: issue-workflow
description: >
  Work one GitHub issue from start to close using gh: read the issue and its
  plan, fix test-first, verify, commit only your files, push, comment and close
  the issue, and archive the plan. Use when asked to work on, fix, finish, or
  close a GitHub issue (#n), or to execute a plan in docs/plans/ tied to an
  issue. Do not use to find or rank open work or create issues (see
  backlog-triage) or to manage an open pull request (see pr-workflow).
license: MIT
compatibility: Requires git and GitHub CLI (gh) authenticated to the target repository.
metadata:
  version: "0.1.0"
  tags: "open-source-developer, github, workflow"
---

# Issue Workflow

Execute one GitHub issue from initial read to closing comment with verifiable evidence.

## Rules

1. You MUST verify that `gh` works before claiming it does not (`command -v gh; gh auth status`). A single empty or timed-out command is not proof that `gh` is unavailable; re-run it on its own without `&&` chains.
2. You MUST read the issue (`gh issue view <n> --json number,title,state,labels,body,comments`) and any linked plan in `docs/plans/` before editing code.
3. You MUST NOT close, relabel, or rewrite an issue you did not create without telling the user. When the user asked you to work on the issue, or the approved plan includes closing it, closing at the end is covered—report that you closed it.
4. You MUST NOT put secrets, tokens, internal IDs, or private paths in an issue comment or committed file.
5. You MUST NOT claim a limit of your tools (missing CLI, no network, unavailable server) that you did not actually test.

## Steps

1. **Read.** Inspect the issue, its comments, any linked plan in `docs/plans/`, and the project's `AGENTS.md` for local test commands and rules. Settle open questions from code or documentation before editing.
2. **Test first.** Write a failing test reproducing the bug or specifying the new behavior in the matching test file. A test counts as red only if it fails for the intended reason, not because of a missing helper or syntax error.
3. **Minimal fix.** Apply the smallest change that makes the test pass, then run the repository's full test suite (see `AGENTS.md`). Record any design choice via `record-design-decision` and update affected docs via `doc-maintenance`.
4. **Verify end-to-end.** Run any manual, CLI, or integration check required by the issue or the project's `AGENTS.md`. Clean up any temporary test artifacts or probe data. Note unrelated oddities without chasing them out of scope.
5. **Plan.** Tick plan steps only after their verification passes. Add dated lines to "Decisions and findings". When all steps pass, archive the plan with `git mv` (`plan-and-archive`) and verify no dangling links remain.
6. **Commit only your files.** Other sessions may share the working tree or index:
   ```bash
   git status --short
   git diff --cached --stat
   git add <your files>              # never `git add -A` or `git add .`
   git commit -m "<what changed> (#n)" -- <your files>
   git show --stat HEAD              # confirm the commit holds only your files
   ```
   Do not rewrite pushed history.
7. **Push** (`git push`) when requested by the user or workflow. Never bypass hooks (`--no-verify`).
8. **Close** with a comment citing the commit SHA, behavior change, and verification evidence:
   ```bash
   gh issue close <n> --comment "Fixed in <short-sha>: <behavior>. Verified with <tests/checks>."
   ```
   Or use `Closes #<n>` in the commit message when pushing directly to the default branch. Confirm state with `gh issue view <n> --json state`.

## Report

Summarize what you ran, what passed, what you could not run, any unrelated uncommitted files left untouched, and any out-of-scope observations noted for follow-up.
