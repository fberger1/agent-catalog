---
name: plan-and-archive
description: >
  Write a plan as a file in docs/plans/ before a multi-step change, track it while
  executing, and archive it to docs/archive/ with git mv once every step is done
  and verified. Also covers how to present a decision to the user (recommendation
  first, comparison table, plain language, cost of a wrong choice, recording the
  answer). Use when a task needs a plan (several files or sessions, an evaluation,
  a migration), when asked to plan, when presenting options for approval, or when
  finishing the last step of an existing plan. Do not use for a one-step fix or to
  delete or rewrite old archived files.
metadata:
  version: "0.1.0"
  tags:
    - common
    - planning
    - decisions
---

# Plan and Archive

A plan is a Markdown file in the repository. While work is open it lives in `docs/plans/`. When the work is finished it moves to `docs/archive/` via `git mv`, keeping git history intact and searchable instead of deleting the file.

## 1. Create the plan

File: `docs/plans/<slug>.md` (kebab-case slug). Template:

```markdown
---
status: active
created: YYYY-MM-DD
---
# <Title>

## Goal
One or two sentences. What is true when this is done.

## Out of scope
- ...

## Steps
- [ ] 1. <action> (verify: <command or observable result>)
- [ ] 2. ...

## Decisions and findings
(Append as you go. Dated, one line each.)
```

Rules:

- Every step has a verification you can run. A step without a verification is not a step.
- Follow the repository's test commands (defined in `AGENTS.md`) after code changes.
- Agree the plan with the user before executing when it changes behavior or touches more than three files.

## 2. Execute

- Tick a box (`[x]`) only after its verification passed. Update the plan text if reality differs, and note why under "Decisions and findings".
- Do not leave a step half-ticked at the end of a session. Mark it `- [ ] (blocked: <reason>)` instead.

## 3. Archive when complete

Archive only when all of these hold:

1. Every step is `[x]`, or is explicitly struck out with a reason (`- [~] 4. ... (dropped: <reason>)`).
2. The verifications ran and passed, and the repository's test suite is green if code changed.
3. Lasting knowledge has moved to its owner document (architecture doc, relevant skill, or issue tracker). Archives are historical records, not active specs.
4. Nothing in the repository still points at `docs/plans/<slug>.md`.

If a condition fails, leave the plan in `docs/plans/` with `status: active`. If the work is abandoned, archive it with `status: abandoned`.

Commands, from the repository root:

```bash
DATE=$(date +%F)
git mv docs/plans/<slug>.md docs/archive/$DATE-<slug>.md
# Edit the frontmatter of the moved file:
#   status: archived        (or abandoned)
#   archived: <DATE>
#   reason: <one line: what was delivered, or why it stopped>
grep -rIn "docs/plans/<slug>" --exclude-dir=.git --exclude-dir=.venv . # must print nothing
```

Commit the move and the frontmatter edit together so history shows one clean "archive" change. Do not commit unless the user asked.

## Archiving a document that was not written as a plan

For a finished evaluation or report in the repository root, move lasting knowledge to its owner, fix incoming links, then use `git mv` into `docs/archive/<date>-<slug>.md` with the archive header. Use the date of archiving, not of writing.

## Rules for the archive

- Never edit the body of an archived file. Only its header may change.
- Never delete archived files. If one is wrong, add a dated note in a new plan.
- Link to the archive path from the owner document if a reader needs historical context.

## Presenting a decision to the user

Follow this format whenever you ask the user to choose between two or more options or to approve a design choice:

1. **Recommendation first.** Before the table, state which option you recommend and why, in one or two sentences.
2. **Comparison table.** Use one table with the columns `Option | Pros | Cons | Recommended`. Write one row per option. Mark exactly one row `Yes`, and leave the others `No` or empty.
3. **Plain language.** Use everyday words. Explain each technical term in one short phrase the first time you use it.
4. **Cost of a wrong choice.** State what happens if the user picks the wrong option, whether the choice can be reversed, and how.

Example:

> I recommend option A, because it keeps the old files in git history and can be undone with one command.
>
> | Option | Pros | Cons | Recommended |
> |---|---|---|---|
> | A. Archive the plan with `git mv` (move the file and keep its history) | History is kept. Easy to undo. | The file stays in the tree. | Yes |
> | B. Delete the plan file | Tree stays small. | History is harder to find. | No |
>
> If you pick B by mistake, the file is still in git history. You can restore it with `git checkout <commit> -- <path>`.

### Recording the answer

- If a plan file exists for the work, add the question, the chosen option, and the user's reason to its "Decisions and findings" section.
- If no plan file exists, record the question, chosen option, and reason in your final report.
