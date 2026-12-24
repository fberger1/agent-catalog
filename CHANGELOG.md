# Changelog

All notable changes to this catalog are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- **Consulting skills and bundle (`bundles/consulting.yaml`):** `consulting-engagement`, `evidence-register`, `solution-assessment`, `coexistence-and-reversibility`, `office-deliverables`, all 0.1.0, for neutral studies with agreed deliverables.
- `paperclip-scratch` 1.0.0: where a Paperclip agent keeps temporary files (run scratch folder, git-ignored `var/scratch/` for the next run of a task, no fixed `/tmp` paths, small cross-run files, short-path recipe, tidy up).

## [0.11.0] - 2026-12-01

### Changed
- **Full `agentskills.io` specification conformance across all 39 skills:**
  - Converted `metadata.tags` from YAML lists to comma-separated strings so `metadata` strictly conforms to the `agentskills.io` string-to-string map requirement (while `build_catalog_index.py` continues emitting `tags` as a JSON string array in `catalog.json`).
  - Added explicit `license: MIT` to all 39 `SKILL.md` files and concise `compatibility` declarations to CLI-dependent skills (`backlog-triage`, `issue-workflow`, `pr-workflow`, `release-and-versioning`, `paperclip-create-plugin`).
  - Hardened `scripts/validate_catalog.py` to enforce the 6-key `agentskills.io` frontmatter allowlist, `name` ≤ 64 chars, `description` ≤ 1024 chars, `compatibility` ≤ 500 chars, string-only `metadata` values, `SKILL.md` body ≤ 500 lines, and allowed skill subdirectories (`references/`, `scripts/`, `assets/`).
  - Updated `skills/writing-a-skill/SKILL.md` to document the full `agentskills.io` frontmatter contract.

## [0.10.0] - 2026-12-01

### Added
- **Corporate Venture AI company package (`companies/corporate-venture/`, `agentcompanies/v1` + `paperclip/v1`):** clean-room 5-agent intrapreneur team (`venture-lead`, `venture-coach`, `product-manager`, `lead-engineer`, `security-privacy-officer`) with starter project `stage-1-problem-and-pilot-fit`, initial charter/business-case/pilot-SOW/security kickoff task, weekly coaching & task-challenge routine, bi-weekly SteerCo evidence brief, metered monthly budgets, synced `markdown_only` skills, and `.paperclip.yaml` manifest.

## [0.9.0] - 2026-12-01

### Added
- **Release & Versioning skill (`skills/release-and-versioning/SKILL.md`):** clean-room `markdown_only` skill covering Semantic Versioning (`vMAJOR.MINOR.PATCH`), Keep a Changelog (`CHANGELOG.md`), a 5-point pre-release gate, annotated git tags, explicit branch+tag pushes, and post-push CI verification.

### Changed
- Added `release-and-versioning` to `bundles/open-source-developer.yaml` (now 14 resolved skills), `agents/open-source-developer/AGENTS.md`, `agents/paperclip-developer/AGENTS.md` (19 skills), and `companies/lean-saas-venture/agents/lead-engineer/AGENTS.md`.

## [0.8.0] - 2026-12-01

### Added
- **Delivery-to-Venture Coaching skill (`skills/delivery-to-venture-coaching/SKILL.md`):** two-pillar coaching skill for Delivery Managers transitioning into 0-to-1 corporate business development—combining a 7-trap Delivery-to-Venture Reflex Matrix, a Fixed-Slot Sparring Partner (weekly commercial focus audits, tough-conversation role-play, 30/60/90-day transition check-ins, post-event debriefs), and a Pre-Delegation Task/Project/Goal Challenger (`PROCEED` / `REFRAME / SHRINK` / `PAUSE — HUMAN MOVE FIRST`) to prevent automated delivery hiding.
- **Venture Coach agent (`agents/venture-coach/AGENTS.md`, 17 skills):** dedicated sparring partner and pre-delegation commercial challenger designed to sit alongside a venture lead and their AI company without mixing execution and coaching personas.

### Changed
- Updated `bundles/business-developer.yaml` and `agents/business-developer/AGENTS.md` (now 21 skills) to include `delivery-to-venture-coaching`.

## [0.7.0] - 2026-12-01

### Added
- **Business Developer & Corporate Intrapreneur bundle & agent (`bundles/business-developer.yaml`, `agents/business-developer/AGENTS.md`, 20 skills):** composes `knowledge-worker` + `product-discovery` with 4 new `markdown_only` skills for 0-to-1 business building inside a large enterprise:
  - `venture-business-case` (bottom-up TAM/SAM/SOM sizing, unit economics, parent-company leverage vs. cannibalization, and metered tranche funding asks).
  - `design-partner-and-pilot-deals` (B2B qualification scorecard, anti-free-POC guardrails, timeboxed Pilot SOW with commercial conversion criteria, and weekly pipeline hygiene).
  - `corporate-venture-navigation` (metered stage-gates with Kill/Pivot/Persevere triggers, ring-fencing vs. mothership leverage charter, corporate immune-system risk register, and SteerCo cadence).
  - `partnership-and-deal-memo` (external alliances and cross-BU agreements with frontline incentive checks, non-exclusivity guardrails, and 90-day validation gates).

## [0.6.0] - 2026-12-01

### Added
- **4 new original `knowledge-worker` skills (`bundles/knowledge-worker.yaml`, now 15 resolved skills):**
  - `decision-framing` (two-way vs. one-way doors, widening beyond false binaries, criteria-first scoring).
  - `adversarial-review` (premortem, concrete failure mechanisms, hidden-assumption audit, cognitive-bias check).
  - `workshop-design` (outcome-driven facilitation blueprint with silent ideation and diverge→converge agendas).
  - `design-interview` (compact guided requirements interview one decision branch at a time).

### Changed
- Updated `knowledge-worker`, `product-manager`, `marketing-expert`, `security-privacy-officer` agents and `companies/lean-saas-venture/` to include the 4 new skills.

## [0.5.1] - 2026-12-01

### Security
- Added covert-Unicode (zero-width, BiDi, tag block), prompt-injection/pipe-to-shell, symlink, 1 MiB file-size, and derived `trust_level` enforcement (`markdown_only` / `assets`; rejects `scripts_executables` by default) to `scripts/validate_catalog.py` and `catalog.json`.
- Hardened `scripts/sync_skills.py` with path-traversal and symlink guards, fail-closed SHA-256 verification against `catalog.json` on `install`/`update`, and a new `verify` subcommand for downstream CI.
- Hardened `.github/workflows/ci.yml` (`permissions: contents: read`, SHA-pinned GitHub Actions) and pinned `requirements-dev.txt`.
- Added `SECURITY.md` documenting the catalog threat model, trust levels, and consumer pinning guidance.

## [0.5.0] - 2026-12-01

### Added
- **Universal Security & Privacy baseline (`bundles/common.yaml`, now 7 skills):** `security-and-privacy-baseline` (GDPR/Swiss FADP data classification, minimization, zero-PII/secret hygiene, prompt-injection defense, least privilege, and escalation triggers) inherited by every agent.
- **Security & Privacy Officer bundle & agent (`bundles/security-privacy-officer.yaml`, `agents/security-privacy-officer/AGENTS.md`, 14 skills):** `threat-modeling` (STRIDE + OWASP Agentic/LLM risks), `privacy-impact-assessment` (lightweight DPIA), and `secure-code-and-config-review` (AppSec/DevSecOps checklist).
- **CI security hardening (`scripts/validate_catalog.py`):** added credential/token/PEM-key leakage patterns and least-privilege validation rejecting `canCreateAgents: true` on non-root worker agents in `.paperclip.yaml`.

### Changed
- Embedded Security & Privacy by Design gates into `skills/prd-writing/SKILL.md` and `skills/company-creator/SKILL.md`.
- Upgraded `companies/lean-saas-venture/` to 5 agents by adding `security-privacy-officer` (`role: security`) and a pre-build Threat Model + DPIA review step in `tasks/validate-and-spec-mvp/TASK.md`.

## [0.4.1] - 2026-12-01

### Added
- Mandatory `capabilities` validation (40–600 chars) for every company agent in `.paperclip.yaml` inside `scripts/validate_catalog.py`.
- 3-part `capabilities` authoring rule (owned domains, concrete deliverables, delegation boundaries) in `skills/company-creator/SKILL.md`.
- `paperclip-audit` subcommand in `scripts/sync_skills.py` to audit live Paperclip companies for missing or out-of-bounds agent `capabilities`.

## [0.4.0] - 2026-11-30

### Added
- **First complete AI Company package (`companies/lean-saas-venture/`):** `agentcompanies/v1` + `.paperclip.yaml` sidecar combining 4 cross-functional roles (`ceo`, `product-manager`, `marketing-lead`, `lead-engineer`), `mvp-launch` project, initial discovery task, weekly executive review routine, budgets, and auto-synced package skills.
- **Company validation & indexing:** `scripts/validate_catalog.py` now validates company packages (single root CEO, acyclic `reportsTo` tree, project/task slug references, YAML block-style `.paperclip.yaml`, and leakage checks); `scripts/build_catalog_index.py` indexes `companies` in `catalog.json` and keeps company-local skill copies synced with canonical `skills/`.
- **Downstream → upstream PR helper:** added `propose-upstream` to `scripts/sync_skills.py` with fail-closed leakage checks, unified diff preview, and optional `--create-pr` via `gh`.

## [0.3.0] - 2026-11-30

### Added
- **Knowledge-worker bundle (`bundles/knowledge-worker.yaml`, `common` + 4 = 10 skills):** `executive-communication`, `meeting-synthesis`, `competitive-analysis`, and `stakeholder-alignment`.
- **Product manager bundle (`bundles/product-manager.yaml`, `knowledge-worker` + 2 = 12 skills):** `product-discovery` and `prd-writing`.
- **Marketing expert bundle (`bundles/marketing-expert.yaml`, `knowledge-worker` + 2 = 12 skills):** `positioning-and-messaging` and `go-to-market-plan`.
- **Composed `agentcompanies/v1` agents (`agents/`):** `knowledge-worker` (10 skills), `product-manager` (12 skills), and `marketing-expert` (12 skills).

## [0.2.0] - 2026-11-30

### Added
- **Common skills (`bundles/common.yaml`, now 6 skills):**
  - `find-skills` (safely adapted from `vercel-labs/skills/find-skills` with local-first search, license/script safety gate, and Paperclip Skills Store awareness).
  - `para-memory-files` (adapted from Paperclip's PARA persistent memory skill with upstream `schemas.md`).
- **Paperclip expert bundle (`bundles/paperclip-expert.yaml`, 5 skills):** `paperclip-agent-contract`, `paperclip-board-contract`, `company-creator`, `paperclip-create-plugin`, and `create-agent-adapter`, each with verbatim upstream references and verified `SOURCES.json` provenance.
- **Composed agent (`agents/paperclip-developer/AGENTS.md`):** `agentcompanies/v1` agent composing all 17 skills (`common` + `open-source-developer` + `paperclip-expert`).

### Changed
- Updated `agents/open-source-developer/AGENTS.md` to include `find-skills` and `para-memory-files` (12 skills).

## [0.1.1] - 2026-11-30

### Added
- Generated root `paperclip.skills.json` manifest (built and checked by `scripts/build_catalog_index.py`) for first-class Paperclip GitHub skill imports.
- `paperclip-import` and `paperclip-upload` subcommands in zero-dependency `scripts/sync_skills.py` to import from GitHub/`skills.sh` or upload local skills/bundles directly via Paperclip's REST API.
- Unit tests covering `paperclip.skills.json` freshness and Paperclip API import/upload payloads, auth headers, and idempotency keys.

## [0.1.0] - 2026-11-30

### Added
- Initial catalog structure aligned with Agent Skills (`SKILL.md`) and Agent Companies (`agentcompanies/v1`).
- **Common skills (`bundles/common.yaml`):** `writing-a-skill`, `web-reference-sources`, `plan-and-archive`, `research-report`.
- **Open-source developer skills (`bundles/open-source-developer.yaml`):** `backlog-triage`, `issue-workflow`, `pr-workflow`, `record-design-decision`, `doc-maintenance`, `test-audit`.
- **Starter agent (`agents/open-source-developer/AGENTS.md`):** `agentcompanies/v1` agent composing all 10 skills.
- **Tooling & CI:** `scripts/validate_catalog.py`, `scripts/build_catalog_index.py` (`catalog.json`), zero-dependency `scripts/sync_skills.py`, `tests/test_catalog.py`, and GitHub Actions CI.
