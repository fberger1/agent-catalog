---
name: writing-a-skill
description: >
  How to write and maintain a SKILL.md (frontmatter, routing-style description,
  layout, best practices, and multi-harness discovery links). Use when creating
  or editing any skill in a repository or catalog. Do not use for unrelated
  application code changes.
license: MIT
metadata:
  version: "0.1.0"
  tags: "common, skills, authoring"
---

# Writing a Skill

A skill is reusable instructions an agent loads on demand. It is a directory with a `SKILL.md` file that starts with YAML frontmatter.

## Structure

```text
skills/
└── my-skill/
    ├── SKILL.md          # main document
    ├── references/       # optional supporting files (with SOURCES.json for copied web files)
    ├── scripts/          # optional helper scripts
    └── assets/           # optional templates or assets
```

## `SKILL.md` format

```markdown
---
name: my-skill
description: >
  Short routing description of what this skill does, when to use it, and when
  not to use it.
---

# My Skill

Detailed instructions for the agent...
```

Frontmatter fields (`agentskills.io` specification — only these 6 top-level keys are allowed):

- `name` (required): unique identifier, kebab-case (`a-z`, `0-9`, single `-`), max 64 characters, matching the folder name.
- `description` (required): routing description (max 1024 characters) that tells the agent when to load the skill. Write it as decision logic ("Use when ... Do not use for ..."), not marketing copy.
- `license` (optional): SPDX license identifier (e.g., `MIT`) or bundled license reference.
- `compatibility` (optional): environment or CLI prerequisites (max 500 characters, e.g., `Requires git and GitHub CLI (gh).`).
- `metadata` (optional): **string-to-string mapping** for catalog attributes such as `version: "0.1.0"` and comma-separated `tags: "common, skills"`. Do not use nested maps or lists inside `metadata`.
- `allowed-tools` (optional, experimental): space-delimited list of pre-approved tools.

Keep the main `SKILL.md` body under **500 lines** (progressive disclosure); move bulky documentation into `references/`.

## Runtime behavior

1. The agent sees only each skill's `name` and `description`.
2. It decides whether the skill is relevant to the current task.
3. If relevant, it loads the full `SKILL.md`.
4. It follows the instructions.

Keeping the body loaded on demand keeps the agent's base context small.

## Best practices

- Write `description` as routing logic, with explicit "Use when" and "Do not use for" guidance.
- Be specific and actionable so the agent can follow the skill without ambiguity.
- Include concrete commands, templates, and examples. They are more reliable than abstract prose.
- Keep each skill focused on one concern.
- Put bulky supporting detail or copied upstream documentation in `references/` instead of bloating `SKILL.md`.
- Keep generic skills portable: refer to the project's `AGENTS.md` for repository-specific test commands, document paths, or local conventions instead of hardcoding them.

## Find before you make

Before writing a new skill, check whether one already exists. Stop at the first good match:

1. Existing skills in the current repository or your shared skill catalog. Extend a skill that owns the topic instead of adding a duplicate.
2. Relevant upstream repositories (`.agents/skills/` or `skills/`).
3. A GitHub or web search for `SKILL.md` on the topic.

Then choose:

- **A good match exists upstream:** copy it unchanged into `references/` (see `web-reference-sources`) and write a short `SKILL.md` stating what to take from it and what does not apply locally.
- **A partial match:** write your own skill in your own words, credit the upstream source, and check its license first.
- **No match:** write it from scratch and note in your change description that no suitable upstream skill was found.

Check that any candidate holds the actual procedure (not a stub) and that its license permits copying.

## Multi-harness discovery links

Different coding agents discover skills in different folders (for example `.agents/skills/`, `.kiro/skills/`, `.claude/skills/`, or a canonical `skills/` directory). Check the project's `AGENTS.md` for which skill locations the repository maintains.

When a repository stores canonical skills in one folder and links them into harness folders:

- Adding a skill creates a relative symlink in every configured harness skill location.
- Removing a skill removes the matching symlink from every location (`rm <link>`, never the target directory).
- Run the repository's skill-link check or test suite (defined in `AGENTS.md`) after any change.
