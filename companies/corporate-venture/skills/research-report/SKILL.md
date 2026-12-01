---
name: research-report
description: >
  Write a research report in docs/research/ that starts with a short executive
  summary: question, finding, what applies locally, what was done or recommended,
  and what is still unverified. Use when asked to research, study, evaluate, or
  compare a system, tool, protocol, or integration and write it down. Do not use
  for an implementation plan (see plan-and-archive), for checking existing docs
  against code (see doc-maintenance), or for copying a web document unchanged
  (see web-reference-sources).
metadata:
  version: "0.1.0"
  tags:
    - common
    - research
    - documentation
---

# Research Report

A research report is a Markdown file in `docs/research/<slug>.md` (kebab-case). The reader is someone who has not seen the conversation that prompted it.

## Rules

1. You MUST start the file with the executive summary below, directly under the title and date, before any section numbered 1.
2. You MUST verify every statement about the current repository against the code, a test, or a live check, and name the function or test. Do not cite line numbers; they move.
3. You MUST label each claim about an outside system with its source and date, and state whether it was **read**, **run**, or **inferred**. A page you could only partly read is a source you did not use; say so.
4. You MUST mark every finding as one of: **confirmed gap**, **already handled**, **by design**, or **inferred** (not tested). A gap you did not reproduce is inferred.
5. You MUST NOT propose renames or new vocabulary inside a report. Record observed terms in a table and leave naming to its own piece of work.
6. You MUST NOT put secrets, tokens, internal IDs, or private/forbidden terms in the file. Describe private endpoints or proprietary systems in neutral terms unless the repository policy allows naming them.
7. Follow-up work goes in a plan (`plan-and-archive`) or issue tracker (`backlog-triage`), not as an open to-do list inside the report. When a linked plan is archived, update the report's link to the archive path.

## Executive summary (template)

Keep it to one screen. Plain sentences, no marketing words, no counts unless the number itself is the finding.

```markdown
## Executive summary

**Question.** One or two sentences: what was asked and why it matters here.

**Problem the outside party solved.** (Or: what the subject is.) Name the constraint that shaped it.

**How they solved it.** The mechanism, in the few ideas that matter. Name them.

**What does not carry over.** What differs in our setup and why.

**What carried over, and what we did.** (Or: what we recommend.)

| Finding | Verdict or fix |
| --- | --- |
| ... | ... |

**Already sound.** What needed no change.

**Remaining limits.** What is still open, unverified, or only tested offline. State the evidence level each claim reached (unit test, integration test, live check, not run).

**Vocabulary.** Only if our terms differ from the subject's: one line pointing to the observed-terms table.
```

For a pure comparison with no code change, replace "What carried over, and what we did" with **Recommendation**, put the recommendation first, and state the cost of choosing wrong.

## Body (after the summary)

Numbered sections, in this order, skipping what does not apply:

1. Sources (table: source, what it was used for, limits of the reading).
2. Problem statement.
3. How the subject works or was solved.
4. Where our project differs (table).
5. Takeaways, one row each: lesson, verdict (rule 4), evidence, and the task that changes it.
6. Not applicable.
7. Vocabulary observed (sample table, labelled as a sample).
8. Follow-up (link to the plan or its archive file, or GitHub issue).

## Before you finish

- Every function, test, and file the report names exists. Check with `grep`.
- Every "fixed" claim names a test that fails without the fix.
- The summary states what was not run.
- If the report came from a conversation, the summary contains no sentence that only makes sense with that conversation.
- Run the repository's test suite (see `AGENTS.md`) if you changed anything besides Markdown.
