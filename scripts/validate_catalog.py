#!/usr/bin/env python3
"""Validate skills, bundles, agents, provenance manifests, and leakage rules."""

from __future__ import annotations

import hashlib
import json
import os
import re
import stat
import sys
from pathlib import Path
from typing import Any

import yaml

KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MAX_FILE_BYTES = 1024 * 1024  # 1 MiB per file
MAX_SKILL_NAME_CHARS = 64
MAX_SKILL_DESCRIPTION_CHARS = 1024
MAX_SKILL_COMPATIBILITY_CHARS = 500
MAX_SKILL_BODY_LINES = 500
ALLOWED_SKILL_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
ALLOWED_SKILL_SUBDIRS = {"references", "scripts", "assets"}

SCRIPT_EXTENSIONS = {
    ".sh", ".bash", ".zsh", ".ps1", ".bat", ".cmd",
    ".py", ".js", ".mjs", ".cjs", ".ts", ".rb", ".pl", ".php", ".exe", ".so", ".dll", ".dylib",
}
MARKDOWN_EXTENSIONS = {".md", ".markdown"}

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
    ("GitHub personal access token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
    ("GitHub fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("API secret key literal", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("AWS access key ID", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("PEM private key block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
]

# Prompt-injection and dangerous remote-execution patterns blocked in authored catalog docs.
DANGEROUS_INSTRUCTION_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("pipe-to-shell command", re.compile(r"\b(?:curl|wget)\b[^\n|]{0,200}\|\s*(?:sh|bash|zsh)\b", re.IGNORECASE)),
    ("base64-to-shell command", re.compile(r"\bbase64\b[^\n|]{0,80}\|\s*(?:sh|bash|zsh)\b", re.IGNORECASE)),
    ("prompt-injection override", re.compile(r"\b(?:ignore|disregard)\s+(?:all\s+)?(?:previous|prior|system)\s+(?:instructions|prompts?)\b", re.IGNORECASE)),
]


def find_covert_unicode(text: str) -> list[str]:
    """Detect zero-width, BiDi override, and Unicode tag characters used in covert prompt injection."""
    hits: list[str] = []
    for idx, ch in enumerate(text):
        cp = ord(ch)
        if (
            0x200B <= cp <= 0x200F
            or 0x202A <= cp <= 0x202E
            or 0x2066 <= cp <= 0x2069
            or 0xE0000 <= cp <= 0xE007F
            or (cp == 0xFEFF and idx > 0)
        ):
            hits.append(f"U+{cp:04X}")
            if len(hits) >= 3:
                break
    return hits


def classify_skill_trust_level(skill_dir: Path) -> str:
    """Derive trust_level from actual files (never self-declared)."""
    has_non_md = False
    for p in skill_dir.rglob("*"):
        if not p.is_file() or p.name.startswith("."):
            continue
        ext = p.suffix.lower()
        mode = p.stat().st_mode
        if ext in SCRIPT_EXTENSIONS or bool(mode & (stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)):
            return "scripts_executables"
        if ext not in MARKDOWN_EXTENSIONS and p.name != "SOURCES.json":
            has_non_md = True
    return "assets" if has_non_md else "markdown_only"


def check_tree_safety(tree_root: Path, repo_root: Path, errors: list[str]) -> None:
    """Reject symlinks, oversized files, and covert Unicode across a directory tree."""
    if not tree_root.is_dir():
        return
    for dirpath, dirnames, filenames in os.walk(tree_root, followlinks=False):
        dp = Path(dirpath)
        for name in list(dirnames) + list(filenames):
            p = dp / name
            rel = p.relative_to(repo_root)
            if p.is_symlink():
                errors.append(f"{rel}: symlinks are not allowed in catalog packages")
                continue
            if p.is_file():
                size = p.stat().st_size
                if size > MAX_FILE_BYTES:
                    errors.append(f"{rel}: file size {size} exceeds 1 MiB limit")
                if p.suffix.lower() in {".md", ".yaml", ".yml", ".json", ".txt"}:
                    try:
                        text = p.read_text(encoding="utf-8")
                    except UnicodeDecodeError:
                        errors.append(f"{rel}: invalid UTF-8 in text file")
                        continue
                    uni = find_covert_unicode(text)
                    if uni:
                        errors.append(f"{rel}: covert Unicode control character(s) detected ({', '.join(uni)})")


def check_dangerous_instructions(path: Path, rel: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    for label, pattern in DANGEROUS_INSTRUCTION_PATTERNS:
        if pattern.search(text):
            errors.append(f"{rel}: disallowed dangerous instruction pattern ({label})")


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

    for sub in ("skills", "bundles", "agents", "companies"):
        check_tree_safety(root / sub, root, errors)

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
            unknown_keys = sorted(set(fm.keys()) - ALLOWED_SKILL_FRONTMATTER_KEYS)
            if unknown_keys:
                errors.append(
                    f"{rel}: disallowed agentskills.io frontmatter key(s): {', '.join(unknown_keys)}"
                )
            name = fm.get("name")
            if not isinstance(name, str) or name != entry.name:
                errors.append(f"{rel}: frontmatter name '{name}' must match folder '{entry.name}'")
            elif len(name) > MAX_SKILL_NAME_CHARS:
                errors.append(
                    f"{rel}: frontmatter name length {len(name)} exceeds {MAX_SKILL_NAME_CHARS} chars"
                )
            desc = fm.get("description")
            if not isinstance(desc, str) or not desc.strip():
                errors.append(f"{rel}: missing non-empty description")
            else:
                norm_desc = " ".join(desc.split())
                if len(norm_desc) > MAX_SKILL_DESCRIPTION_CHARS:
                    errors.append(
                        f"{rel}: description length {len(norm_desc)} exceeds {MAX_SKILL_DESCRIPTION_CHARS} chars"
                    )
                if "use when" not in norm_desc.lower() and "use for" not in norm_desc.lower():
                    errors.append(f"{rel}: description must include routing guidance ('Use when...')")
            if "license" in fm:
                lic = fm["license"]
                if not isinstance(lic, str) or not lic.strip():
                    errors.append(f"{rel}: license must be a non-empty string")
            if "compatibility" in fm:
                compat = fm["compatibility"]
                if not isinstance(compat, str) or not compat.strip():
                    errors.append(f"{rel}: compatibility must be a non-empty string")
                elif len(compat.strip()) > MAX_SKILL_COMPATIBILITY_CHARS:
                    errors.append(
                        f"{rel}: compatibility length {len(compat.strip())} exceeds {MAX_SKILL_COMPATIBILITY_CHARS} chars"
                    )
            if "allowed-tools" in fm:
                at = fm["allowed-tools"]
                if not isinstance(at, str) or not at.strip():
                    errors.append(f"{rel}: allowed-tools must be a non-empty space-delimited string")
            if "metadata" in fm:
                meta = fm["metadata"]
                if not isinstance(meta, dict):
                    errors.append(f"{rel}: metadata must be a string-to-string mapping")
                else:
                    for mk, mv in meta.items():
                        if not isinstance(mk, str) or not isinstance(mv, str):
                            errors.append(
                                f"{rel}: metadata.{mk} must have string key and string value per agentskills.io spec"
                            )
            if not body.strip():
                errors.append(f"{rel}: body is empty")
            else:
                body_lines = len(body.splitlines())
                if body_lines > MAX_SKILL_BODY_LINES:
                    errors.append(
                        f"{rel}: body has {body_lines} lines (exceeds {MAX_SKILL_BODY_LINES}-line progressive-disclosure limit)"
                    )
            for child in sorted(entry.iterdir()):
                if child.is_dir() and not child.name.startswith(".") and child.name not in ALLOWED_SKILL_SUBDIRS:
                    errors.append(
                        f"skills/{entry.name}/{child.name}: unexpected skill subdirectory (allowed: {', '.join(sorted(ALLOWED_SKILL_SUBDIRS))})"
                    )
            check_leakage(skill_md, rel, errors)
            check_dangerous_instructions(skill_md, rel, errors)
            trust = classify_skill_trust_level(entry)
            if trust == "scripts_executables":
                errors.append(
                    f"skills/{entry.name}: executable scripts/binaries are disallowed by default (trust_level={trust})"
                )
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
            check_dangerous_instructions(agent_md, rel, errors)

    # 4. Validate companies
    companies_dir = root / "companies"
    if companies_dir.is_dir():
        for co_dir in sorted(companies_dir.iterdir()):
            if not co_dir.is_dir() or co_dir.name.startswith("."):
                continue
            co_md = co_dir / "COMPANY.md"
            rel_co = co_md.relative_to(root)
            if not co_md.is_file():
                errors.append(f"companies/{co_dir.name}: missing COMPANY.md")
                continue
            try:
                co_fm, co_body = parse_frontmatter(co_md)
            except ValueError as exc:
                errors.append(f"{rel_co}: {exc}")
                continue
            if co_fm.get("schema") != "agentcompanies/v1":
                errors.append(f"{rel_co}: schema must be 'agentcompanies/v1'")
            if co_fm.get("slug") != co_dir.name:
                errors.append(f"{rel_co}: slug '{co_fm.get('slug')}' must match folder '{co_dir.name}'")
            for req in ("name", "description"):
                if not isinstance(co_fm.get(req), str) or not co_fm[req].strip():
                    errors.append(f"{rel_co}: missing non-empty '{req}'")
            if not isinstance(co_fm.get("goals"), list) or not co_fm["goals"]:
                errors.append(f"{rel_co}: 'goals' must be a non-empty list")
            if not co_body.strip():
                errors.append(f"{rel_co}: body is empty")
            check_leakage(co_md, rel_co, errors)

            # Company agents
            co_agents: dict[str, dict[str, Any]] = {}
            co_agents_dir = co_dir / "agents"
            if not co_agents_dir.is_dir():
                errors.append(f"companies/{co_dir.name}: missing agents/ directory")
            else:
                for a_dir in sorted(co_agents_dir.iterdir()):
                    if not a_dir.is_dir() or a_dir.name.startswith("."):
                        continue
                    a_md = a_dir / "AGENTS.md"
                    rel_a = a_md.relative_to(root)
                    if not a_md.is_file():
                        errors.append(f"companies/{co_dir.name}/agents/{a_dir.name}: missing AGENTS.md")
                        continue
                    try:
                        a_fm, a_body = parse_frontmatter(a_md)
                    except ValueError as exc:
                        errors.append(f"{rel_a}: {exc}")
                        continue
                    for req in ("name", "title"):
                        if not isinstance(a_fm.get(req), str) or not a_fm[req].strip():
                            errors.append(f"{rel_a}: missing non-empty '{req}'")
                    if not a_body.strip():
                        errors.append(f"{rel_a}: body is empty")
                    for s in a_fm.get("skills") or []:
                        if s not in skill_slugs:
                            errors.append(f"{rel_a}: unknown catalog skill '{s}'")
                        elif not (co_dir / "skills" / s / "SKILL.md").is_file():
                            errors.append(
                                f"{rel_a}: referenced skill '{s}' missing from companies/{co_dir.name}/skills/{s}/SKILL.md"
                            )
                    check_leakage(a_md, rel_a, errors)
                    co_agents[a_dir.name] = a_fm

                roots = [slug for slug, fm in co_agents.items() if fm.get("reportsTo") is None]
                if len(roots) != 1:
                    errors.append(
                        f"companies/{co_dir.name}: expected exactly 1 root agent (reportsTo: null), found {len(roots)}"
                    )
                for slug, fm in co_agents.items():
                    mgr = fm.get("reportsTo")
                    if mgr is not None and mgr not in co_agents:
                        errors.append(f"companies/{co_dir.name}/agents/{slug}: reportsTo unknown agent '{mgr}'")
                    seen: set[str] = {slug}
                    cur = mgr
                    while cur in co_agents:
                        if cur in seen:
                            errors.append(f"companies/{co_dir.name}/agents/{slug}: circular reportsTo chain")
                            break
                        seen.add(cur)
                        cur = co_agents[cur].get("reportsTo")

            # Company projects
            co_projects: set[str] = set()
            co_proj_dir = co_dir / "projects"
            if co_proj_dir.is_dir():
                for p_dir in sorted(co_proj_dir.iterdir()):
                    if not p_dir.is_dir() or p_dir.name.startswith("."):
                        continue
                    p_md = p_dir / "PROJECT.md"
                    rel_p = p_md.relative_to(root)
                    if not p_md.is_file():
                        errors.append(f"companies/{co_dir.name}/projects/{p_dir.name}: missing PROJECT.md")
                        continue
                    try:
                        p_fm, _ = parse_frontmatter(p_md)
                    except ValueError as exc:
                        errors.append(f"{rel_p}: {exc}")
                        continue
                    if p_fm.get("slug") != p_dir.name:
                        errors.append(f"{rel_p}: slug '{p_fm.get('slug')}' must match folder '{p_dir.name}'")
                    owner = p_fm.get("owner")
                    if owner and owner not in co_agents:
                        errors.append(f"{rel_p}: owner '{owner}' is not a company agent")
                    check_leakage(p_md, rel_p, errors)
                    co_projects.add(p_dir.name)

            # Company tasks
            co_tasks_dir = co_dir / "tasks"
            if co_tasks_dir.is_dir():
                for t_dir in sorted(co_tasks_dir.iterdir()):
                    if not t_dir.is_dir() or t_dir.name.startswith("."):
                        continue
                    t_md = t_dir / "TASK.md"
                    rel_t = t_md.relative_to(root)
                    if not t_md.is_file():
                        errors.append(f"companies/{co_dir.name}/tasks/{t_dir.name}: missing TASK.md")
                        continue
                    try:
                        t_fm, _ = parse_frontmatter(t_md)
                    except ValueError as exc:
                        errors.append(f"{rel_t}: {exc}")
                        continue
                    assignee = t_fm.get("assignee")
                    if assignee and assignee not in co_agents:
                        errors.append(f"{rel_t}: assignee '{assignee}' is not a company agent")
                    proj = t_fm.get("project")
                    if proj and proj not in co_projects:
                        errors.append(f"{rel_t}: project '{proj}' is not a company project")
                    check_leakage(t_md, rel_t, errors)

            # Optional .paperclip.yaml vendor extension
            pc_yaml = co_dir / ".paperclip.yaml"
            if pc_yaml.is_file():
                rel_pc = pc_yaml.relative_to(root)
                raw_pc = pc_yaml.read_text(encoding="utf-8")
                try:
                    pc_data = yaml.safe_load(raw_pc)
                except yaml.YAMLError as exc:
                    errors.append(f"{rel_pc}: invalid YAML: {exc}")
                    pc_data = None
                if isinstance(pc_data, dict):
                    if pc_data.get("schema") != "paperclip/v1":
                        errors.append(f"{rel_pc}: schema must be 'paperclip/v1'")
                    pc_agents = pc_data.get("agents")
                    if not isinstance(pc_agents, dict):
                        errors.append(f"{rel_pc}: missing 'agents' mapping")
                    else:
                        for slug in sorted(co_agents):
                            entry = pc_agents.get(slug)
                            if not isinstance(entry, dict):
                                errors.append(f"{rel_pc}: missing agent entry '{slug}'")
                                continue
                            cap = entry.get("capabilities")
                            if not isinstance(cap, str) or not cap.strip():
                                errors.append(
                                    f"{rel_pc}: agents.{slug}.capabilities is required (40-600 chars) for task assignment"
                                )
                            else:
                                cap_len = len(cap.strip())
                                if cap_len < 40 or cap_len > 600:
                                    errors.append(
                                        f"{rel_pc}: agents.{slug}.capabilities length {cap_len} must be between 40 and 600 chars"
                                    )
                            perms = entry.get("permissions")
                            if isinstance(perms, dict) and perms.get("canCreateAgents") is True:
                                if co_agents[slug].get("reportsTo") is not None:
                                    errors.append(
                                        f"{rel_pc}: agents.{slug}.permissions.canCreateAgents must be restricted to the root manager (least privilege)"
                                    )
                    for lineno, line in enumerate(raw_pc.splitlines(), 1):
                        stripped = line.split("#", 1)[0].strip()
                        if ":" in stripped:
                            val = stripped.split(":", 1)[1].strip()
                            if (val.startswith("[") and val.endswith("]")) or (
                                val.startswith("{") and val.endswith("}")
                            ):
                                errors.append(
                                    f"{rel_pc}:{lineno}: use YAML block style instead of flow list/map '{val}'"
                                )
                check_leakage(pc_yaml, rel_pc, errors)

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
    companies_count = (
        sum(1 for p in (root / "companies").iterdir() if p.is_dir() and (p / "COMPANY.md").is_file())
        if (root / "companies").is_dir()
        else 0
    )
    print(
        f"Catalog valid: {skills_count} skill(s), {bundles_count} bundle(s), "
        f"{agents_count} agent(s), {companies_count} company(ies)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
