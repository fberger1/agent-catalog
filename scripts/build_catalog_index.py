#!/usr/bin/env python3
"""Build or verify catalog.json and paperclip.skills.json."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

from validate_catalog import parse_frontmatter, resolve_bundle_skills, sha256_file

VERSION_RE = re.compile(r"^## \[(\d+\.\d+\.\d+)\]", re.MULTILINE)
PAPERCLIP_REQUIREMENTS = "Git and GitHub CLI (gh) for issue and pull request workflow skills."


def detect_catalog_version(root: Path) -> str:
    changelog = root / "CHANGELOG.md"
    if changelog.is_file():
        m = VERSION_RE.search(changelog.read_text(encoding="utf-8"))
        if m:
            return m.group(1)
    return "0.1.0"


def hash_skill_dir(skill_dir: Path) -> tuple[dict[str, str], str]:
    """Return (relpath -> sha256 map, deterministic combined tree sha256)."""
    files: dict[str, str] = {}
    for p in sorted(skill_dir.rglob("*")):
        if p.is_file() and not p.name.startswith("."):
            rel = p.relative_to(skill_dir).as_posix()
            files[rel] = sha256_file(p)
    digest_input = "\n".join(f"{k}:{v}" for k, v in sorted(files.items())).encode("utf-8")
    tree_sha = hashlib.sha256(digest_input).hexdigest()
    return files, tree_sha


def build_index(root: Path) -> dict[str, Any]:
    skills_out: dict[str, Any] = {}
    for entry in sorted((root / "skills").iterdir()):
        if not entry.is_dir() or not (entry / "SKILL.md").is_file():
            continue
        fm, _ = parse_frontmatter(entry / "SKILL.md")
        meta = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}
        files, tree_sha = hash_skill_dir(entry)
        skills_out[entry.name] = {
            "name": fm["name"],
            "description": " ".join(str(fm["description"]).split()),
            "version": str(meta.get("version", "0.1.0")),
            "tags": list(meta.get("tags") or []),
            "path": f"skills/{entry.name}",
            "sha256": tree_sha,
            "files": files,
        }

    raw_bundles: dict[str, dict[str, Any]] = {}
    bundles_dir = root / "bundles"
    if bundles_dir.is_dir():
        for bf in sorted(bundles_dir.glob("*.yaml")):
            raw_bundles[bf.stem] = yaml.safe_load(bf.read_text(encoding="utf-8"))

    bundles_out: dict[str, Any] = {}
    for name in sorted(raw_bundles):
        b = raw_bundles[name]
        bundles_out[name] = {
            "name": b["name"],
            "description": b["description"],
            "version": str(b.get("version", "0.1.0")),
            "includes": list(b.get("includes") or []),
            "skills": list(b.get("skills") or []),
            "resolved_skills": resolve_bundle_skills(name, raw_bundles, set()),
        }

    agents_out: dict[str, Any] = {}
    agents_dir = root / "agents"
    if agents_dir.is_dir():
        for entry in sorted(agents_dir.iterdir()):
            if not entry.is_dir() or not (entry / "AGENTS.md").is_file():
                continue
            fm, _ = parse_frontmatter(entry / "AGENTS.md")
            agents_out[entry.name] = {
                "slug": fm["slug"],
                "name": fm["name"],
                "title": fm["title"],
                "description": fm["description"],
                "version": str(fm.get("version", "0.1.0")),
                "license": fm.get("license", "MIT"),
                "path": f"agents/{entry.name}/AGENTS.md",
                "skills": list(fm.get("skills") or []),
            }

    return {
        "schema": "agent-catalog/v1",
        "version": detect_catalog_version(root),
        "skills": skills_out,
        "bundles": bundles_out,
        "agents": agents_out,
    }


def build_paperclip_manifest(index: dict[str, Any]) -> dict[str, Any]:
    """Build Paperclip's optional root paperclip.skills.json manifest."""
    skill_paths = [f"{info['path']}/SKILL.md" for _, info in sorted(index["skills"].items())]
    return {
        "version": 1,
        "skills": skill_paths,
        "requirements": PAPERCLIP_REQUIREMENTS,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build or check catalog.json and paperclip.skills.json")
    parser.add_argument("--check", action="store_true", help="Exit non-zero if generated files are stale")
    args = parser.parse_args(argv)

    root = Path(__file__).resolve().parent.parent
    index = build_index(root)
    paperclip_manifest = build_paperclip_manifest(index)

    targets = [
        (root / "catalog.json", json.dumps(index, indent=2, sort_keys=False) + "\n"),
        (root / "paperclip.skills.json", json.dumps(paperclip_manifest, indent=2, sort_keys=False) + "\n"),
    ]

    if args.check:
        stale = [
            path.name
            for path, rendered in targets
            if not path.is_file() or path.read_text(encoding="utf-8") != rendered
        ]
        if stale:
            print(
                f"ERROR: {', '.join(stale)} missing or out of date. Run: python3 scripts/build_catalog_index.py",
                file=sys.stderr,
            )
            return 1
        print("catalog.json and paperclip.skills.json are up to date.")
        return 0

    for path, rendered in targets:
        path.write_text(rendered, encoding="utf-8")
    print(f"Wrote catalog.json and paperclip.skills.json (version {index['version']}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
