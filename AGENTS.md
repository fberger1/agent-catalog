# AGENTS.md

Guidance for AI coding agents and contributors maintaining `agent-catalog`.

## Purpose

This repository holds a curated, vendor-neutral catalog of reusable Agent Skills (`skills/`), composable skill bundles (`bundles/`), standalone agents (`agents/`), and future AI company packages (`companies/`).

## Commands

- Validate catalog schema, links, `SOURCES.json`, and leakage rules: `python3 scripts/validate_catalog.py`
- Rebuild catalog index: `python3 scripts/build_catalog_index.py`
- Check catalog index is up to date: `python3 scripts/build_catalog_index.py --check`
- Run unit tests: `pytest -q`

## Rules

1. **Stay strictly generic.** Never commit project-specific paths, internal tool names, company names, secrets, UUIDs, or absolute home paths into `skills/`, `bundles/`, or `agents/`. Refer to "the project's `AGENTS.md`" for local commands and document locations.
2. **Follow Agent Skills and `agentcompanies/v1`.** Every `skills/<slug>/SKILL.md` must have kebab-case `name` matching its directory and a routing-style `description` ("Use when..." / "Do not use for..."). Every `agents/<slug>/AGENTS.md` must reference skills by shortname.
3. **Composition over inheritance.** Compose capabilities via `bundles/*.yaml` and flat `skills:` lists in `AGENTS.md`. Do not introduce custom prompt-merging syntax.
4. **Preserve upstream provenance.** Any file copied from the web or another repo into `references/` must stay unmodified and be listed in that folder's `SOURCES.json` with `url`, `commit`, `sha256`, and `fetched`.
5. **Keep `catalog.json` fresh.** Run `python3 scripts/build_catalog_index.py` whenever you add, remove, or edit a skill, bundle, or agent.
6. **Verify before committing.** Run `python3 scripts/validate_catalog.py`, `python3 scripts/build_catalog_index.py --check`, and `pytest -q`.
