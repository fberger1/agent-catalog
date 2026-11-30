#!/usr/bin/env python3
"""Validate skills, bundles, agents, provenance manifests, and leakage rules."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# Terms that must never leak from private/project-specific repos into generic catalog files.
FORBIDDEN_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("bernard", re.compile(r"\bbernard\b", re.IGNORECASE)),
    ("BRI- issue prefix", re.compile(r"\bBRI-\d*\b")),
    ("CONFORMANCE_AUDIT", re.compile(r"CONFORMANCE_AUDIT\.md")),
    ("Bridge Regression", re.compile(r"Bridge Regression")),
    ("fake_paperclip", re.compile(r"\bfake_paperclip\b")),
    ("absolute Linux home path", re.compile(r"/home/[a-zA-Z0-9._-]+/")),
    ("absolute macOS home path", re.compile(r"/Users/[a-zA-Z0-9._-]+/")),
    ("absolute Windows home path", re.compile(r"C:\\Users\\")),
]


def parse_frontmatter(path: Path) -> tuple[dict[str, Any], str]:
    """Parse YAML frontmatter delimited by --- lines from a Markdown file."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing opening '---' YAML frontmatter delimiter")
    end = text.find("\n---\n", 4)
    if end == -1:
        if text.endswith("\n---"):
            end = len(text) - 4
        else:
            raise ValueError("missing closing '---' YAML frontmatter delimiter")
    raw_yaml = text[4:end]
    data = yaml.safe_load(raw_yaml)
    if not isinstance(data, dict):
        raise ValueError("YAML frontmatter must be a mapping")
    body = text[end + 5 :] if end + 5 <= len(text) else ""
    return data, body


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_leakage(path: Path, rel: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    for label, pattern in FORBIDDEN_PATTERNS:
        if pattern.search(text):
            errors.append(f"{rel}: forbidden project-specific or local term matched ({label})")


def validate_sources_json(ref_dir: Path, root: Path, errors: list[str]) -> None:
    sources_file = ref_dir / "SOURCES.json"
    if not sources_file.is_file():
        return
    rel = sources_file.relative_to(root)
    try:
        data = json.loads(sources_file.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{rel}: invalid JSON: {exc}")
        return
    if not isinstance(data, dict):
        errors.append(f"{rel}: root must be a JSON object")
        return
    keys = list(data.keys())
    if keys != sorted(keys):
        errors.append(f"{rel}: keys must be sorted alphabetically")
    for filename, meta in data.items():
        target = ref_dir / filename
        if not target.is_file():
            errors.append(f"{rel}: listed file '{filename}' does not exist")
            continue
        if not isinstance(meta, dict):
            errors.append(f"{rel}: entry '{filename}' must be an object")
            continue
        url = meta.get("url", "")
        if not isinstance(url, str) or not url.startswith("https://"):
            errors.append(f"{rel}: '{filename}' url must start with https://")
        fetched = meta.get("fetched", "")
        if not isinstance(fetched, str) or not DATE_RE.match(fetched):
            errors.append(f"{rel}: '{filename}' fetched must be YYYY-MM-DD")
        expected_sha = meta.get("sha256", "")
        actual_sha = sha256_file(target)
        if expected_sha != actual_sha:
            errors.append(
                f"{rel}: '{filename}' sha256 mismatch (manifest={expected_sha}, actual={actual_sha})"
            )


def resolve_bundle_skills(
    bundle_name: str,
    bundles: dict[str, dict[str, Any]],
    visiting: set[str],
) -> list[str]:
    if bundle_name in visiting:
        raise ValueError(f"circular bundle include involving '{bundle_name}'")
    visiting.add(bundle_name)
    bundle = bundles[bundle_name]
    resolved: list[str] = []
    for inc in bundle.get("includes") or []:
        if inc not in bundles:
            raise ValueError(f"bundle '{bundle_name}' includes unknown bundle '{inc}'")
        for skill in resolve_bundle_skills(inc, bundles, visiting):
            if skill not in resolved:
                resolved.append(skill)
    for skill in bundle.get("skills") or []:
        if skill not in resolved:
            resolved.append(skill)
    visiting.remove(bundle_name)
    return resolved


def validate_catalog(root: Path) -> list[str]:
    """Return a list of validation error messages (empty means valid)."""
    errors: list[str] = []

    # 1. Validate skills
    skills_dir = root / "skills"
    skill_slugs: set[str] = set()
    if not skills_dir.is_dir():
        errors.append("missing skills/ directory")
    else:
        for entry in sorted(skills_dir.iterdir()):
            if not entry.is_dir() or entry.name.startswith("."):
                continue
            skill_md = entry / "SKILL.md"
            rel = skill_md.relative_to(root)
            if not skill_md.is_file():
                errors.append(f"skills/{entry.name}: missing SKILL.md")
                continue
            if not KEBAB_RE.match(entry.name):
                errors.append(f"skills/{entry.name}: directory name must be kebab-case")
            try:
                fm, body = parse_frontmatter(skill_md)
            except ValueError as exc:
                errors.append(f"{rel}: {exc}")
                continue
            name = fm.get("name")
            if name != entry.name:
                errors.append(f"{rel}: frontmatter name '{name}' must match folder '{entry.name}'")
            desc = fm.get("description")
            if not isinstance(desc, str) or not desc.strip():
                errors.append(f"{rel}: missing non-empty description")
            elif "use when" not in desc.lower() and "use for" not in desc.lower():
                errors.append(f"{rel}: description must include routing guidance ('Use when...')")
            if not body.strip():
                errors.append(f"{rel}: body is empty")
            check_leakage(skill_md, rel, errors)
            ref_dir = entry / "references"
            if ref_dir.is_dir():
                validate_sources_json(ref_dir, root, errors)
            skill_slugs.add(entry.name)

    # 2. Validate bundles
    bundles_dir = root / "bundles"
    bundles: dict[str, dict[str, Any]] = {}
    if bundles_dir.is_dir():
        for bundle_file in sorted(bundles_dir.glob("*.yaml")):
            rel = bundle_file.relative_to(root)
            try:
                data = yaml.safe_load(bundle_file.read_text(encoding="utf-8"))
            except yaml.YAMLError as exc:
                errors.append(f"{rel}: invalid YAML: {exc}")
                continue
            if not isinstance(data, dict):
                errors.append(f"{rel}: bundle must be a YAML mapping")
                continue
            name = data.get("name")
            if name != bundle_file.stem:
                errors.append(f"{rel}: name '{name}' must match filename '{bundle_file.stem}'")
            if not isinstance(data.get("description"), str) or not data["description"].strip():
                errors.append(f"{rel}: missing non-empty description")
            for s in data.get("skills") or []:
                if s not in skill_slugs:
                    errors.append(f"{rel}: unknown skill '{s}'")
            check_leakage(bundle_file, rel, errors)
            bundles[bundle_file.stem] = data

        for bname in sorted(bundles):
            try:
                resolve_bundle_skills(bname, bundles, set())
            except ValueError as exc:
                errors.append(f"bundles/{bname}.yaml: {exc}")

    # 3. Validate agents
    agents_dir = root / "agents"
    if agents_dir.is_dir():
        for entry in sorted(agents_dir.iterdir()):
            if not entry.is_dir() or entry.name.startswith("."):
                continue
            agent_md = entry / "AGENTS.md"
            rel = agent_md.relative_to(root)
            if not agent_md.is_file():
                errors.append(f"agents/{entry.name}: missing AGENTS.md")
                continue
            try:
                fm, body = parse_frontmatter(agent_md)
            except ValueError as exc:
                errors.append(f"{rel}: {exc}")
                continue
            if fm.get("schema") != "agentcompanies/v1":
                errors.append(f"{rel}: schema must be 'agentcompanies/v1'")
            if fm.get("slug") != entry.name:
                errors.append(f"{rel}: slug '{fm.get('slug')}' must match folder '{entry.name}'")
            for req in ("name", "title", "description"):
                if not isinstance(fm.get(req), str) or not fm[req].strip():
                    errors.append(f"{rel}: missing non-empty '{req}'")
            agent_skills = fm.get("skills")
            if not isinstance(agent_skills, list) or not agent_skills:
                errors.append(f"{rel}: 'skills' must be a non-empty list of skill shortnames")
            else:
                for s in agent_skills:
                    if s not in skill_slugs:
                        errors.append(f"{rel}: unknown skill '{s}'")
            if not body.strip():
                errors.append(f"{rel}: body is empty")
            check_leakage(agent_md, rel, errors)

    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errors = validate_catalog(root)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        print(f"\nValidation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1
    skills_count = sum(
        1 for p in (root / "skills").iterdir() if p.is_dir() and (p / "SKILL.md").is_file()
    )
    bundles_count = len(list((root / "bundles").glob("*.yaml"))) if (root / "bundles").is_dir() else 0
    agents_count = (
        sum(1 for p in (root / "agents").iterdir() if p.is_dir() and (p / "AGENTS.md").is_file())
        if (root / "agents").is_dir()
        else 0
    )
    print(
        f"Catalog valid: {skills_count} skill(s), {bundles_count} bundle(s), {agents_count} agent(s)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
