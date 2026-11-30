---
name: find-skills
description: >
  Discover, evaluate, and safely install reusable agent skills before
  reinventing a workflow. Use when the user asks "find a skill for X", "is there
  a skill that can...", or wants to extend agent capabilities for a specialized
  domain. Do not use to author or edit a SKILL.md from scratch (see
  writing-a-skill) or to copy raw documentation into references/ (see
  web-reference-sources).
metadata:
  version: "0.2.0"
  tags:
    - common
    - discovery
    - skills
---

# Find Skills

Discover and vet existing skills before building a new workflow from scratch. Adapted from `vercel-labs/skills/find-skills` (MIT, verbatim copy in `references/upstream-find-skills.md` with provenance in `references/SOURCES.json`).

## 1. Search in priority order

Stop at the first trusted match instead of jumping straight to third-party registries:

1. **Current repository** — check `skills/`, `.agents/skills/`, `.kiro/skills/`, or `.claude/skills/`. Extend an existing skill if it already owns the topic.
2. **Your curated catalog** — check `fberger1/agent-catalog` (`catalog.json` or `skills/`).
3. **Paperclip built-in Skills Store** (when running in Paperclip) — check `GET /api/skills/catalog` or the **Skills** page before pulling external copies.
4. **Open ecosystem (`skills.sh`)** — search with `npx skills find <query>` or browse `https://skills.sh/`.

## 2. Vet before recommending or installing

Never recommend or install a third-party skill based solely on its name or search rank. Verify all four:

1. **Source reputation & adoption** — prefer official maintainers or widely adopted repos (high install counts, >100 GitHub stars, recent maintenance).
2. **License** — confirm the license permits your intended use (e.g. MIT, Apache-2.0). Avoid unlicensed or incompatible copyleft skills when redistribution matters.
3. **Content & script safety** — read the actual `SKILL.md` and check whether the skill includes executable `scripts/` or instructions that run shell commands, exfiltrate data, or bypass approvals.
4. **Fit, not bloat** — confirm the skill contains concrete procedures (not an empty stub) and does not conflict with the project's `AGENTS.md`.

## 3. Present options clearly

For each recommended skill, give the user:

- Skill name, source repo, license, and install count / stars.
- One-sentence summary of what it covers and any caveats (e.g. includes scripts).
- The exact install command (see Step 4).

## 4. Install only with explicit user approval

Never run auto-confirmed global installs (`npx skills add ... -g -y`) without asking first. Prefer project-scoped or version-pinned installs:

- **From `fberger1/agent-catalog` (pinned):**
  ```bash
  python3 scripts/sync_skills.py install --source fberger1/agent-catalog --ref <tag> --skills <slug> --target .agents/skills
  ```
- **From `skills.sh` / GitHub (project-local):**
  ```bash
  npx skills add <owner>/<repo>@<skill>
  ```
- **Into a Paperclip company:**
  - UI: **Skills → Sources → Import from GitHub** (or **Skills → Import**).
  - API: `POST /api/companies/:companyId/skills/import` with `{"source": "<repo-or-skills-sh-url>"}`.
