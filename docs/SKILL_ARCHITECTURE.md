# Skill Architecture

How reusable **Agent Skills**, **Bundles**, **Agents**, and **AI Company packages** in this catalog are structured, versioned, and consumed across coding harnesses and Paperclip runtimes.

## 1. Design Principles

1. **Composition over inheritance:** Capabilities are composed from thin agent identities (`agents/<slug>/AGENTS.md`) plus flat `skills:` lists grouped into reusable `bundles/*.yaml` manifests—never by merging or templating prompt prose.
2. **Strict vendor neutrality:** Catalog skills, bundles, agents, and company blueprints contain zero project-specific paths, private tool names, secrets, or instance IDs. Project-specific commands and paths stay in each downstream repository's `AGENTS.md`.
3. **Progressive disclosure:** Every `skills/<slug>/SKILL.md` carries a concise routing `description` (`Use when...` / `Do not use for...`). Harnesses load only `name` + `description` upfront and read the full `SKILL.md` (and `references/`) on demand.
4. **Immutable upstream provenance:** Verbatim third-party reference files live under `references/` with SHA-256 digests and source URLs tracked in `references/SOURCES.json`.

## 2. The Four Instruction & Skill Layers

| Layer | Where It Lives | Loaded When | Purpose |
|---|---|---|---|
| **1. Project Rules** | Downstream repo `AGENTS.md` | Always on in that repo | Local test commands, file layout, CI quirks, repo invariants |
| **2. Agent Identity** | `agents/<slug>/AGENTS.md` (+ `.paperclip.yaml` `capabilities` in company packages) | Every agent turn | Role mission, domain boundaries, delegation rules, descriptive `capabilities` |
| **3. Portable Domain Skills** | This catalog (`skills/<slug>/SKILL.md`, composed via `bundles/*.yaml`) | On demand via routing description | Reusable procedures across projects and harnesses |
| **4. Platform Runtime Skills** | Provided by the execution runtime (e.g., Paperclip's bundled `paperclipai/paperclip/*` skills) | Assigned per agent by the runtime or bootstrapper | Runtime mechanics (heartbeats, checkout, memory, task creation, hiring) |

Keeping Layer 3 (this catalog) separate from Layer 1 (repo rules) and Layer 4 (runtime mechanics) allows the same skill or company blueprint to run across multiple repositories, harnesses, and orchestrators without forks.

## 3. Catalog Packaging & Indexes

```text
agent-catalog/
├── skills/<slug>/SKILL.md          # Canonical Agent Skills (agentskills.io)
│   └── references/SOURCES.json     # Optional verbatim upstream provenance
├── bundles/<name>.yaml             # Composable skill groups (may include other bundles)
├── agents/<slug>/AGENTS.md         # Standalone agent identities (agentcompanies/v1)
├── companies/<slug>/               # Portable AI company blueprints (agentcompanies/v1 + paperclip/v1)
├── catalog.json                    # Generated index with SemVer metadata & per-skill SHA-256 digests
├── paperclip.skills.json           # Generated root manifest for Paperclip GitHub skill import
└── scripts/
    ├── validate_catalog.py         # Schema, link, provenance, and leakage validator
    ├── build_catalog_index.py      # Rebuilds catalog.json and paperclip.skills.json
    └── sync_skills.py              # Zero-dependency installer, lockfile verifier, and upstream diff tool
```

## 4. Two Consumption Channels

```text
                     agent-catalog (SemVer tagged)
                                   │
             ┌─────────────────────┴─────────────────────┐
             │                                           │
             ▼                                           ▼
  Channel A: Workspace Sync                   Channel B: Paperclip Runtime Store
  (skills.sh / scripts/sync_skills.py)        (skillSources / paperclip.skills.json)
             │                                           │
             ▼                                           ▼
  Downstream repo .agents/skills/             Paperclip Company Skills Store
  pinned by skills-lock.json                             │
                                                         ▼
                                              Per-agent desiredSkills sync
                                              (+ runtime baseline skills at bootstrap)
                                                         │
                                                         ▼
                                              Adapter delivery (persistent or ephemeral)
```

### Channel A — Repository Workspace Sync (Coding Harnesses)

Install individual skills or bundles directly into a repository's `.agents/skills/` directory:

- **Via `skills.sh`:** `npx skills add <owner>/agent-catalog`
- **Via `scripts/sync_skills.py`:** pins exact release tag, commit SHA, and per-file SHA-256 hashes in `skills-lock.json`, refuses to overwrite local edits on `update`, and verifies drift with `verify`.

### Channel B — Paperclip Company Skills Store (Autonomous AI Companies)

Paperclip runs a three-stage skill lifecycle:

1. **Import into the Company Library:** Declare the catalog under `skillSources` in `.paperclip.yaml` (or import via UI / `scripts/sync_skills.py paperclip-import`). Paperclip reads `paperclip.skills.json`, pins the commit SHA, and classifies trust level (`markdown_only`, `assets`, `scripts_executables`).
2. **Assign per-agent `desiredSkills`:** Each `agents/<slug>/AGENTS.md` lists domain skills by shortname in YAML frontmatter (`skills:`). When bootstrapping into Paperclip, the bootstrapper merges domain skills with Paperclip's baseline runtime skills (`paperclipai/paperclip/*`) and syncs them via `POST /api/agents/:id/skills/sync`:
   - `paperclip` → every native agent
   - `para-memory-files` → every native agent unless a catalog `para-memory-files` skill is already attached (avoid duplicates)
   - `paperclip-create-agent` → only agents with `canCreateAgents: true`
   - `paperclip-converting-plans-to-tasks` → leads/managers and agents that hand off across boundaries
   - `first-task` → **only** blank single-agent unseeded companies (omitted on pre-staffed companies so it never collides with seeded starter tasks)
   See [`skills/company-creator/SKILL.md`](../skills/company-creator/SKILL.md) for the complete runtime skill mapping.
3. **Adapter Runtime Delivery:** Native Paperclip adapters materialize `desiredSkills` into the underlying harness either persistently (symlinks/managed directory) or ephemerally at session start (`state: configured`).

## 5. Upstream Contribution Loop

When a downstream team improves an installed skill in `.agents/skills/`:

1. Inspect local changes against the pinned catalog snapshot:
   ```bash
   python3 scripts/sync_skills.py diff --target .agents/skills
   ```
2. Strip any repo-specific terms (keep those in the downstream repo's `AGENTS.md`) and leak-check/open an upstream PR:
   ```bash
   python3 scripts/sync_skills.py propose-upstream --skill <slug> --create-pr
   ```
3. After merge and release tagging, downstream repos pull the update via `sync_skills.py update` and Paperclip companies refresh their `skillSources` import.
