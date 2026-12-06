---
name: company-creator
description: >
  Author, validate, and maintain portable AI company packages in Paperclip's
  Agent Companies format (agentcompanies/v1: COMPANY.md, AGENTS.md, TEAM.md,
  PROJECT.md, TASK.md, SKILL.md, .paperclip.yaml). Use when creating, editing,
  importing, or exporting an agentcompanies/v1 company or agent package. Do not
  use for agent heartbeat behavior (see paperclip-agent-contract) or general
  board governance APIs (see paperclip-board-contract).
license: MIT
metadata:
  version: "0.3.0"
  tags: "paperclip, agentcompanies, packaging"
---

# Company Creator (`agentcompanies/v1`)

Author portable, GitHub-native AI company and agent packages conforming to the [Agent Companies specification](https://agentcompanies.io/specification). Verbatim upstream specification and example files live in `references/` (`references/SOURCES.json`).

## References

| File in `references/` | What it is |
|---|---|
| `companies-spec.md` | Normative specification (`agentcompanies/v1-draft`). Read before designing or extending a package. |
| `companies-spec-quickref.md` | One-page summary of package kinds, layout, and frontmatter. |
| `example-company.md` | Complete minimal company package example. |
| `from-repo-guide.md` | Turning an existing repository into a company package. |
| `upstream-company-creator-SKILL.md` | Upstream Paperclip interview and workflow guide. |

## Rules

1. **Follow canonical file names and layout:** `COMPANY.md`, `agents/<slug>/AGENTS.md`, `teams/<slug>/TEAM.md`, `projects/<slug>/PROJECT.md`, `tasks/<slug>/TASK.md`, `skills/<slug>/SKILL.md`.
2. **Keep vendor-specific settings out of base Markdown:** place Paperclip adapter configs, roles, budgets, permissions, env inputs, and routine schedules in `.paperclip.yaml`.
3. **Write `.paperclip.yaml` in YAML block style** (not inline flow lists like `[a]` or `{a: b}`), as Paperclip's importer expects block syntax.
4. **Define `capabilities` for every agent in `.paperclip.yaml` (mandatory, 40–600 chars):** Paperclip does not infer `capabilities` from `AGENTS.md` on import, and leaving it null breaks task assignment. Follow the 3-part rule:
   - **Owned domains** (what areas this agent owns),
   - **Concrete deliverables** (what outputs/tasks to assign to it),
   - **Delegation boundaries** (what it does *not* handle when adjacent roles overlap).
   When generating a new package from standalone `AGENTS.md` files, fall back to `AGENTS.md` `description` as a starting point rather than leaving `capabilities` empty.
5. **Reference skills by shortname** in `AGENTS.md` (`skills: [my-skill]`), and keep provenance/pinning metadata inside the skill package (`sources[]`).
6. **Apply Security & Privacy by Design:** grant `canCreateAgents: true` only to the root CEO/manager role (never to worker agents), keep untrusted-input agents isolated from shell-capable agents where possible, attach `security-and-privacy-baseline` to every agent, and never export secrets, database IDs, or machine-local absolute paths into package files.
7. **Never edit files in `references/`.** They are verbatim upstream copies.

## Paperclip Runtime Skills (Native Agents)

Keep portable catalog packages strictly vendor-neutral (domain skills only). When targeting Paperclip directly—or bootstrapping a portable catalog package into Paperclip—ensure native agents receive Paperclip's bundled runtime skills (`paperclipai/paperclip/*`) according to role and permissions:

| Bundled Skill | Assign To | Notes |
|---|---|---|
| `paperclipai/paperclip/paperclip` | **Every native agent** | Required for heartbeat, checkout, status updates, issue documents (`PUT /documents`), mentions, and governance. |
| `paperclipai/paperclip/para-memory-files` | **All agents** *(unless already provided by a catalog `para-memory-files` skill)* | Avoid attaching both a catalog copy and the bundled copy to the same agent. |
| `paperclipai/paperclip/paperclip-converting-plans-to-tasks` | **Root lead/manager & roles that hand off across owner/permission/review boundaries** | Prevents task spam and enforces real `blockedByIssueIds` dependencies. |
| `paperclipai/paperclip/paperclip-create-agent` | **Only agents with `canCreateAgents: true`** | Governs Paperclip's approval-based hiring flow. |
| `paperclipai/paperclip/first-task` | **Blank single-agent unseeded companies only** | **Omit on pre-staffed, ready-to-go companies**—it runs Paperclip's UI onboarding interview and can collide with seeded initial tasks. |
| `paperclipai/paperclip/suggestion-box` | Optional (lead / engineering / ops roles) | Lightweight friction reporting; omit `complain`, `paperclip-board`, `agentmail`, and `slack` unless explicitly needed. |

When importing domain skills from an external GitHub catalog, declare `skillSources` in `.paperclip.yaml` so Paperclip imports the catalog before syncing per-agent `desiredSkills`.

## Non-destructive server preview

Test any company package against a running Paperclip server without creating records:

```python
body = {
    "source": {"type": "inline", "rootPath": None, "files": files, "expectedFileCount": len(files)},
    "include": {"company": True, "agents": True, "projects": True, "issues": True, "skills": True},
    "target": {"mode": "new_company", "newCompanyName": "Probe"},
    "agents": "all",
    "collisionStrategy": "rename",
}
# POST http://127.0.0.1:3100/api/companies/import/preview
```

## Checklist before finishing

- Confirm every `AGENTS.md`, `PROJECT.md`, and `TASK.md` slug matches its folder name.
- For Paperclip-targeted native packages, verify required `paperclipai/paperclip/*` runtime skills are assigned (or injected by your bootstrapper) and `first-task` is omitted on pre-staffed companies.
- Validate the package with the project's validator and `POST /api/companies/import/preview` when a Paperclip server is available.
