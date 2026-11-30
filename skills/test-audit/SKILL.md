---
name: test-audit
description: >
  Review a test suite for redundant, vacuous, or implementation-coupled tests,
  and decide with evidence what to keep, merge, or remove. Use when asked for a
  test audit, test pruning, duplicate coverage analysis, or lower test cost,
  and before adding a test that looks similar to an existing one. Do not use to
  fix a failing test or to delete tests merely because they are old, large, or
  slow.
metadata:
  version: "0.1.0"
  tags:
    - open-source-developer
    - testing
    - quality
---

# Test Audit

Reduce what a test suite costs to run and maintain while preserving its ability to catch real regressions. Investigate thoroughly and delete only with evidence; keeping a test after review is a valid outcome.

Check the project's `AGENTS.md` for test commands and suite layout (unit, integration, end-to-end).

## Rules

1. You MUST NOT delete or weaken a test without answering all four questions of the decision gate in your report.
2. You MUST NOT treat size, slowness, similar names, or suspected generated style as a reason by itself to remove a test.
3. You MUST run the full test suite before and after, reporting pass counts and how many cases were removed or consolidated.
4. You MUST NOT touch test files modified by another session (`git status`).
5. You MUST NOT commit a throwaway audit report file unless asked; put the report in your reply.

## Decision gate

For every candidate test, answer all four questions:

1. Which observable contract and which realistic regression does it cover?
2. Which remaining test would catch that exact regression by exercising the same production code? If none, the test is **not** redundant.
3. Does the candidate cover a failure mode nothing else covers (transport/HTTP error, permission, lifecycle transition, storage boundary, platform quirk, default value)?
4. What concrete improvement comes from removing or merging it (fewer executions, fewer fixtures, less maintenance, lower runtime)? If you cannot name one, keep it.

Prefer the smallest test that reaches the responsible production code. A heavy integration test is not stronger proof than a focused unit test reaching the same branch.

## Signs worth investigating

- Two tests assert the same behavior through the same entry point under different names.
- A vacuous assertion that cannot fail (a mock returns the value that is then asserted, or `is not None` on a literal).
- A test coupled to private implementation details (helper names, internal call order) when the real contract is the visible output or state.
- A parametrized table where multiple rows execute the exact same branch.
- A single-use fixture as long as the test itself.

## Procedure

1. **Baseline.** Run the full test suite and record total test count and pass count.
2. **Inspect.** Read candidate tests, the tests that would remain, the production code under test, and recent `git log` for the test file.
3. **Plan.** Classify each candidate: `retain`, `repair`, `consolidate`, `delete`, or `defer`. Move any unique assertions into the keeper first.
4. **Intended-failure control.** For each keeper that inherits coverage, temporarily break the production line it covers (never commit the break) and verify the keeper fails for the right reason. Restore the line. A keeper that stays green proves nothing.
5. **Edit and verify.** Apply removals/merges, re-run the full test suite, and compare counts.
6. **Report.** Summarize candidates and gate answers, tests kept/removed, checks run, deferred items, and measurable impact.

## Before adding a new test

- Name the regression no existing test catches. Extend the owning test file or parametrized table instead of creating a parallel file.
- Exercise real production logic; do not mock the thing you assert.
- Assert observable outcomes that survive behavior-preserving refactors.
- A negative test must reach its guard with otherwise valid input.
- A bug-fix test must fail against the unfixed code for the exact failure mode reported.
