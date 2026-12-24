# Agent Catalog

A curated, versioned catalog of reusable **Agent Skills**, **Agents**, and (in future releases) **AI Companies**, built on the open [Agent Skills](https://agentskills.io) (`SKILL.md` / `skills.sh`) and [Agent Companies](https://agentcompanies.io/specification) (`agentcompanies/v1`) standards.

## What is in this catalog (`v0.11.0`)

### Common skills (`bundles/common.yaml` — 7 skills)
Useful to any AI agent across domains:

| Skill | Purpose |
|---|---|
| [`writing-a-skill`](skills/writing-a-skill/SKILL.md) | Author and maintain `SKILL.md` files with routing-style descriptions and multi-harness links. |
| [`find-skills`](skills/find-skills/SKILL.md) | Discover, vet (reputation, license, script safety), and install existing skills from your catalog, Paperclip Store, or `skills.sh`. |
| [`web-reference-sources`](skills/web-reference-sources/SKILL.md) | Copy web/GitHub documents into `references/` unchanged with `SOURCES.json` provenance and SHA-256 checks. |
| [`plan-and-archive`](skills/plan-and-archive/SKILL.md) | Write tracked plans in `docs/plans/`, archive them to `docs/archive/` via `git mv`, and present decisions consistently. |
| [`research-report`](skills/research-report/SKILL.md) | Write evidence-backed research reports in `docs/research/` opening with a one-screen executive summary. |
| [`para-memory-files`](skills/para-memory-files/SKILL.md) | Persistent file-based PARA memory (knowledge graph, daily notes, tacit knowledge) across sessions. |
| [`security-and-privacy-baseline`](skills/security-and-privacy-baseline/SKILL.md) | Everyday Security & Privacy by Design guardrails (GDPR/FADP data classification, zero-PII/secret hygiene, prompt-injection defense, least privilege). |

### Open-source developer skills (`bundles/open-source-developer.yaml` — `common` + 7 skills = 14)
Includes `common` plus 7 software-engineering workflow skills:

| Skill | Purpose |
|---|---|
| [`backlog-triage`](skills/backlog-triage/SKILL.md) | Manage open work in GitHub Issues (labels, priority, ranking) instead of TODOs in documents. |
| [`issue-workflow`](skills/issue-workflow/SKILL.md) | Execute one GitHub issue from read to close: test first, minimal fix, safe scoped commits, closing evidence. |
| [`pr-workflow`](skills/pr-workflow/SKILL.md) | Prepare a branch for a GitHub PR, inspect checks on the latest head SHA, and repair failures in a bounded loop. |
| [`record-design-decision`](skills/record-design-decision/SKILL.md) | Record architectural choices, reasons, and linked requirements in the project's decision register. |
| [`doc-maintenance`](skills/doc-maintenance/SKILL.md) | Detect and fix documentation drift against code and git history with minimal edits. |
| [`test-audit`](skills/test-audit/SKILL.md) | Review test suites for redundant or vacuous tests using a strict four-question decision gate. |
| [`release-and-versioning`](skills/release-and-versioning/SKILL.md) | Cut disciplined releases using SemVer, Keep a Changelog (`CHANGELOG.md`), a pre-release gate, annotated git tags, and post-push CI verification. |

### Paperclip expert skills (`bundles/paperclip-expert.yaml` — 6 skills)
Specialist skills for building and deploying on Paperclip:

| Skill | Purpose |
|---|---|
| [`paperclip-agent-contract`](skills/paperclip-agent-contract/SKILL.md) | Agent-side heartbeat, checkout, task workflow, execution policy, approvals, skills store, and external-bot runner contract. |
| [`paperclip-board-contract`](skills/paperclip-board-contract/SKILL.md) | Board-side company setup, org structure, agent/task governance, budgets, import/export, and activity log contract. |
| [`paperclip-deployment`](skills/paperclip-deployment/SKILL.md) | Deploy, migrate, and operate Paperclip across `local_trusted`, `authenticated/private` (Tailscale/VPN/LAN), and `authenticated/public` cloud topologies (Docker, ECS, Postgres, S3, secrets vaults, backups, restart hygiene). |
| [`company-creator`](skills/company-creator/SKILL.md) | Author and validate portable `agentcompanies/v1` packages (`COMPANY.md`, `AGENTS.md`, `PROJECT.md`, `TASK.md`, `.paperclip.yaml`). |
| [`paperclip-create-plugin`](skills/paperclip-create-plugin/SKILL.md) | Scaffold and iterate on external Paperclip plugins with the CLI-first workflow. |
| [`create-agent-adapter`](skills/create-agent-adapter/SKILL.md) | Build or modify Paperclip agent adapters across server, UI, and CLI registries. |

### Paperclip agent runtime skills (no bundle)
Attached to the agents of a Paperclip company, not to the people building it:

| Skill | Purpose |
|---|---|
| [`paperclip-scratch`](skills/paperclip-scratch/SKILL.md) | Where an agent keeps temporary files during a run: the run's own scratch folder, a git-ignored folder for the next run of the same task, never fixed paths under the shared `/tmp`. |

### Knowledge-worker skills (`bundles/knowledge-worker.yaml` — `common` + 8 skills = 15)
Core executive, decision, facilitation, analysis, and cross-functional operations skills:

| Skill | Purpose |
|---|---|
| [`executive-communication`](skills/executive-communication/SKILL.md) | BLUF, Pyramid Principle, SCQA decision memos, and concise leadership/board status updates. |
| [`decision-framing`](skills/decision-framing/SKILL.md) | Structure tangled choices: two-way vs. one-way doors, widen beyond false binaries, fix criteria before scoring. |
| [`adversarial-review`](skills/adversarial-review/SKILL.md) | Stress-test proposals via premortem, concrete failure mechanisms, hidden-assumption audits, and cognitive-bias checks. |
| [`workshop-design`](skills/workshop-design/SKILL.md) | Design outcome-driven workshops with silent ideation, diverge→converge agendas, and concrete exit artifacts. |
| [`design-interview`](skills/design-interview/SKILL.md) | Compact guided interview to resolve ambiguous requirements and trade-offs one decision branch at a time. |
| [`meeting-synthesis`](skills/meeting-synthesis/SKILL.md) | Convert raw notes/transcripts into decisions, single-owner action items, open risks, and a 5-line recap. |
| [`consulting-engagement`](skills/consulting-engagement/SKILL.md) | Run a client engagement: scope check, deliverable register, effort table, kick-off package, weekly report. |
| [`evidence-register`](skills/evidence-register/SKILL.md) | Keep facts, assumptions and unknowns apart across a study, each with source and date. |
| [`solution-assessment`](skills/solution-assessment/SKILL.md) | Compare solutions with one grid, maturity levels and a neutrality check. |
| [`coexistence-and-reversibility`](skills/coexistence-and-reversibility/SKILL.md) | Analyse coexistence, portability and exit between collaboration platforms. |
| [`office-deliverables`](skills/office-deliverables/SKILL.md) | Produce Word, Excel and PowerPoint files from reviewed text and check every page. |
| [`competitive-analysis`](skills/competitive-analysis/SKILL.md) | Evidence-backed competitor teardowns (including status quo), dated sources, and strategic implications. |
| [`stakeholder-alignment`](skills/stakeholder-alignment/SKILL.md) | Map influence/incentives, pre-wire skeptics, steelman objections, and draft crisp alignment pre-reads. |

### Product manager skills (`bundles/product-manager.yaml` — `knowledge-worker` + 2 skills = 12)
| Skill | Purpose |
|---|---|
| [`product-discovery`](skills/product-discovery/SKILL.md) | Frame problems, map risky assumptions, design lean validation tests, and prioritize opportunities. |
| [`prd-writing`](skills/prd-writing/SKILL.md) | Author testable PRDs with measurable success/guardrail metrics, explicit non-goals, edge cases, and rollout plans. |

### Marketing expert skills (`bundles/marketing-expert.yaml` — `knowledge-worker` + 2 skills = 12)
| Skill | Purpose |
|---|---|
| [`positioning-and-messaging`](skills/positioning-and-messaging/SKILL.md) | Define 5-element product positioning and a proof-backed messaging hierarchy with objection handling. |
| [`go-to-market-plan`](skills/go-to-market-plan/SKILL.md) | Design a focused 1–2 channel GTM launch plan with assets, sequence, funnel KPIs, and 30/60/90-day reviews. |

### Security & privacy officer skills (`bundles/security-privacy-officer.yaml` — `knowledge-worker` + 3 skills = 18)
| Skill | Purpose |
|---|---|
| [`threat-modeling`](skills/threat-modeling/SKILL.md) | 1-page Threat Model combining STRIDE and OWASP Agentic/LLM risks (prompt injection, excessive agency, blast radius). |
| [`privacy-impact-assessment`](skills/privacy-impact-assessment/SKILL.md) | Lightweight GDPR / Swiss FADP Privacy Impact Assessment (DPIA) for features, AI data flows, and third-party vendors. |
| [`secure-code-and-config-review`](skills/secure-code-and-config-review/SKILL.md) | AppSec and DevSecOps review checklist: fail-closed auth, secret/file-mode hygiene, injection/SSRF guards, supply-chain pinning, and security tests. |

### Business developer skills (`bundles/business-developer.yaml` — `knowledge-worker` + `product-discovery` + 5 skills = 21)
Intrapreneurial 0-to-1 business building inside a large enterprise:
| Skill | Purpose |
|---|---|
| [`venture-business-case`](skills/venture-business-case/SKILL.md) | Bottom-up opportunity sizing, pricing & unit economics, parent-company leverage vs. cannibalization, and metered tranche funding asks. |
| [`design-partner-and-pilot-deals`](skills/design-partner-and-pilot-deals/SKILL.md) | B2B qualification, commitment-backed design partnerships and paid pilots, timeboxed Pilot SOWs with conversion paths, and pipeline hygiene. |
| [`corporate-venture-navigation`](skills/corporate-venture-navigation/SKILL.md) | Metered stage-gate governance (Kill/Pivot/Persevere), ring-fencing vs. mothership leverage, corporate immune-system risk register, and SteerCo cadence. |
| [`partnership-and-deal-memo`](skills/partnership-and-deal-memo/SKILL.md) | External alliances (co-sell, channel, OEM) and cross-BU agreements with frontline incentive checks, non-exclusivity guardrails, and 90-day validation gates. |
| [`delivery-to-venture-coaching`](skills/delivery-to-venture-coaching/SKILL.md) | Two-pillar coaching for Delivery Managers transitioning to 0→1 venture leadership: fixed-slot sparring partner (weekly audits, role-play, 30/60/90-day check-ins) and pre-delegation goal/task challenger. |

### Platform SRE & cloud operations skills (`bundles/platform-sre.yaml` — `common` + 5 skills = 13)
| Skill | Purpose |
|---|---|
| [`cloud-ops-and-iac`](skills/cloud-ops-and-iac/SKILL.md) | Vendor-neutral IaC and cloud operations: environment parity, state & secret hygiene, ingress/TLS, firewalling, backups & restore drills, rollouts/rollbacks, and cost guardrails. |
| [`kubernetes-health-audit`](skills/kubernetes-health-audit/SKILL.md) | Strictly read-only K3s/K8s cluster health audit covering node disk/RAM pressure, pod stability (`OOMKilled`, `CrashLoopBackOff`), Helm releases, PVCs, TLS expiry, PSS Restricted, and Gateway API posture. |
| [`observability-and-alert-triage`](skills/observability-and-alert-triage/SKILL.md) | Correlate Prometheus/Alertmanager, K8s events, smoke checks, and scrubbed logs to isolate root causes from cascading alerts with strict zero-PII telemetry hygiene. |
| [`environment-provisioning-and-promotion`](skills/environment-provisioning-and-promotion/SKILL.md) | Fulfill structured dev-sandbox Platform Requests via GitOps overlays, verify upgrade survival, and prepare human-approved `dev → pilot/prod` promotion PRs. |
| [`operational-change-guardrails`](skills/operational-change-guardrails/SKILL.md) | Enforce tiered operational permissions (Tier 0 read-only, Tier 1 isolated sandbox, Tier 2 human-approved pilot/prod), DevOps secret isolation, and least-privilege RBAC. |

### Agents (`agents/`)

| Agent | Composed Skills | Standard |
|---|---|---|
| [`open-source-developer`](agents/open-source-developer/AGENTS.md) | `common` + `open-source-developer` (14 skills) | `agentcompanies/v1` |
| [`paperclip-developer`](agents/paperclip-developer/AGENTS.md) | `common` + `open-source-developer` + `paperclip-expert` (21 skills) | `agentcompanies/v1` |
| [`paperclip-operator`](agents/paperclip-operator/AGENTS.md) | `common` + `cloud-ops-and-iac`, `paperclip-deployment`, `paperclip-board-contract`, config review, architecture & runbook skills (15 skills) | `agentcompanies/v1` |
| [`platform-operator`](agents/platform-operator/AGENTS.md) | `common` + `open-source-developer` + `platform-sre` + config review & executive comms (22 skills) | `agentcompanies/v1` |
| [`sre-monitor`](agents/sre-monitor/AGENTS.md) | `common` + read-only K8s health audit, alert triage, operational guardrails & executive comms (12 skills) | `agentcompanies/v1` |
| [`knowledge-worker`](agents/knowledge-worker/AGENTS.md) | `common` + `knowledge-worker` (15 skills) | `agentcompanies/v1` |
| [`product-manager`](agents/product-manager/AGENTS.md) | `knowledge-worker` + `product-manager` (17 skills) | `agentcompanies/v1` |
| [`marketing-expert`](agents/marketing-expert/AGENTS.md) | `knowledge-worker` + `marketing-expert` (17 skills) | `agentcompanies/v1` |
| [`security-privacy-officer`](agents/security-privacy-officer/AGENTS.md) | `knowledge-worker` + `security-privacy-officer` (18 skills) | `agentcompanies/v1` |
| [`business-developer`](agents/business-developer/AGENTS.md) | `knowledge-worker` + `business-developer` (21 skills) | `agentcompanies/v1` |
| [`venture-coach`](agents/venture-coach/AGENTS.md) | `common` + coaching, decision & venture-literacy skills (17 skills) | `agentcompanies/v1` |

### Companies (`companies/`)

| Company | Agents | Starter Work & Governance | Standard |
|---|---|---|---|
| [`lean-saas-venture`](companies/lean-saas-venture/COMPANY.md) | 5 (`ceo`, `product-manager`, `marketing-lead`, `lead-engineer`, `security-privacy-officer`) | `mvp-launch` project, initial discovery + security/privacy sign-off task, weekly executive review routine, monthly budgets & `.paperclip.yaml` | `agentcompanies/v1` + `paperclip/v1` |
| [`corporate-venture`](companies/corporate-venture/COMPANY.md) | 5 (`venture-lead`, `venture-coach`, `product-manager`, `lead-engineer`, `security-privacy-officer`) | `stage-1-problem-and-pilot-fit` project, venture charter + pilot SOWs + pilot-tier security/privacy review, weekly coaching & task-challenge routine, bi-weekly SteerCo brief, metered budgets & `.paperclip.yaml` | `agentcompanies/v1` + `paperclip/v1` |
| [`platform-operations`](companies/platform-operations/COMPANY.md) | 2 (`platform-operator`, `sre-monitor`) | `platform-readiness-and-sandbox` project, isolated dev sandbox + Platform Request contract bootstrap, read-only RBAC & observability verification, daily morning readiness check routine, tiered budgets & `.paperclip.yaml` | `agentcompanies/v1` + `paperclip/v1` |

Import a company package into Paperclip with `companies.sh`:
```bash
npx companies.sh add fberger1/agent-catalog/companies/lean-saas-venture
npx companies.sh add fberger1/agent-catalog/companies/corporate-venture
npx companies.sh add fberger1/agent-catalog/companies/platform-operations
```

## Quick start

### Option A — Install with `skills.sh`
Because canonical skills live at `skills/<slug>/SKILL.md`, standard Agent Skills installers discover them automatically:

```bash
npx skills add fberger1/agent-catalog
```

### Option B — Install, pin, and update with `sync_skills.py` (zero dependencies)
Use `scripts/sync_skills.py` (Python 3 stdlib only) to install a bundle or specific skills, pin them in `skills-lock.json`, and diff local edits for upstream PRs:

```bash
# Install a bundle from a local clone or GitHub ref
python3 scripts/sync_skills.py install \
  --source https://github.com/fberger1/agent-catalog \
  --ref v0.1.0 \
  --bundle open-source-developer \
  --target .agents/skills

# Update pinned skills to a newer release (refuses to clobber locally edited files)
python3 scripts/sync_skills.py update --ref v0.2.0 --target .agents/skills

# Diff local edits against the pinned upstream snapshot
python3 scripts/sync_skills.py diff --target .agents/skills
```

### Option C — Upload or import into Paperclip (UI or API)

**Via Paperclip UI:**
1. Open **Skills → Sources → Import from GitHub → "... or add public repo by URL"**.
2. Paste `https://github.com/fberger1/agent-catalog` (or `.../tree/v0.1.1` to pin a release).
3. Click **Find skills**, select the skills you want, and click **Import**. Future updates can be pulled with one **Refresh** click.

**Via Paperclip REST API (`scripts/sync_skills.py`, zero dependencies):**
```bash
# Import directly from GitHub (or skills.sh / raw URL) into a Paperclip company
python3 scripts/sync_skills.py paperclip-import \
  --server http://127.0.0.1:3100 \
  --company-id <company-uuid> \
  --source https://github.com/fberger1/agent-catalog

# Upload a local skill directory (or an entire bundle) directly via POST /api/companies/:id/skills
python3 scripts/sync_skills.py paperclip-upload \
  --server http://127.0.0.1:3100 \
  --company-id <company-uuid> \
  --skill-dir skills/research-report
```
Pass `--api-key <token>` or set `PAPERCLIP_API_KEY` when targeting an authenticated Paperclip server; omit it on `local_trusted` loopback instances.

## Composition over inheritance

Instead of merging multiple `AGENTS.md` prompt bodies (which produces conflicting instructions and breaks `agentcompanies/v1`), capabilities are composed from **thin agent identities** plus **flat `skills:` lists**, grouped into reusable `bundles/*.yaml` manifests.

For example, a `paperclip-developer` agent composes `common` + `open-source-developer` + `paperclip-expert` without duplicating or patching prompt prose.

See [`docs/SKILL_ARCHITECTURE.md`](docs/SKILL_ARCHITECTURE.md) for the full four-layer instruction and skill architecture (project `AGENTS.md`, agent identity, portable domain skills, and platform runtime skills), consumption channels, and upstream contribution loop.

## Keeping downstream customizations clean & contributing upstream

1. **Keep project-specific rules in your repository's `AGENTS.md`** (test commands, doc paths, glossary checks, CI quirks). Never hardcode project names or private paths inside an installed catalog skill.
2. **When you improve a generic skill**, run `sync_skills.py propose-upstream --skill <slug>` to leak-check your diff (and pass `--create-pr` to open a PR via `gh`).

## Development & validation

```bash
pip install -r requirements-dev.txt
python3 scripts/validate_catalog.py
python3 scripts/build_catalog_index.py --check
pytest -q
```

## Versioning

Releases use repository-level Semantic Versioning tags (`v0.1.0`, `v0.2.0`, ...) documented in [CHANGELOG.md](CHANGELOG.md), paired with per-skill SHA-256 digests in [`catalog.json`](catalog.json).
