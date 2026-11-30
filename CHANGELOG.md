# Changelog

All notable changes to this catalog are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-11-30

### Added
- Initial catalog structure aligned with Agent Skills (`SKILL.md`) and Agent Companies (`agentcompanies/v1`).
- **Common skills (`bundles/common.yaml`):** `writing-a-skill`, `web-reference-sources`, `plan-and-archive`, `research-report`.
- **Open-source developer skills (`bundles/open-source-developer.yaml`):** `backlog-triage`, `issue-workflow`, `pr-workflow`, `record-design-decision`, `doc-maintenance`, `test-audit`.
- **Starter agent (`agents/open-source-developer/AGENTS.md`):** `agentcompanies/v1` agent composing all 10 skills.
- **Tooling & CI:** `scripts/validate_catalog.py`, `scripts/build_catalog_index.py` (`catalog.json`), zero-dependency `scripts/sync_skills.py`, `tests/test_catalog.py`, and GitHub Actions CI.
