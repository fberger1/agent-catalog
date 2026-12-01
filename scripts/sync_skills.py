#!/usr/bin/env python3
"""Zero-dependency helper to install, update, diff, and upload catalog skills to Paperclip.

Uses only the Python 3 standard library so any downstream repository can run it
without installing extra packages.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

LEAKAGE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("absolute Linux home path", re.compile(r"/home/[a-zA-Z0-9._-]+/")),
    ("absolute macOS home path", re.compile(r"/Users/[a-zA-Z0-9._-]+/")),
    ("absolute Windows home path", re.compile(r"C:\\Users\\")),
    ("UUID literal", re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")),
    ("GitHub token literal", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
    ("API secret key literal", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("PEM private key block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
]


def find_covert_unicode(text: str) -> list[str]:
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


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def hash_dir(directory: Path) -> tuple[dict[str, str], str]:
    files: dict[str, str] = {}
    for p in sorted(directory.rglob("*")):
        if p.is_file() and not p.name.startswith("."):
            rel = p.relative_to(directory).as_posix()
            files[rel] = sha256_bytes(p.read_bytes())
    digest_input = "\n".join(f"{k}:{v}" for k, v in sorted(files.items())).encode("utf-8")
    return files, sha256_bytes(digest_input)


def parse_simple_frontmatter(text: str) -> dict[str, str]:
    """Extract top-level scalar/folded fields (name, description) from YAML frontmatter without PyYAML."""
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end == -1:
        end = len(text) - 4 if text.endswith("\n---") else -1
    if end == -1:
        return {}
    lines = text[4:end].splitlines()
    result: dict[str, str] = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)$", line)
        if not m:
            i += 1
            continue
        key, val = m.group(1), m.group(2).strip()
        if val in (">", "|", ">-", "|-"):
            block: list[str] = []
            i += 1
            while i < len(lines) and (lines[i].startswith("  ") or lines[i].strip() == ""):
                block.append(lines[i].strip())
                i += 1
            result[key] = " ".join(part for part in block if part)
        else:
            if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
                val = val[1:-1]
            result[key] = val
            i += 1
    return result


def resolve_source(source: str, ref: str | None) -> tuple[Path, str, Path | None]:
    """Return (catalog_root, commit_sha, temp_dir_to_cleanup_or_None)."""
    local = Path(source).expanduser()
    if local.is_dir():
        commit = "local"
        try:
            proc = subprocess.run(
                ["git", "-C", str(local), "rev-parse", "HEAD"],
                capture_output=True,
                text=True,
                check=False,
            )
            if proc.returncode == 0 and proc.stdout.strip():
                commit = proc.stdout.strip()
        except FileNotFoundError:
            pass
        return local.resolve(), commit, None

    repo_url = source
    if not repo_url.startswith(("http://", "https://", "git@", "file://")):
        repo_url = f"https://github.com/{source}.git"

    tmpdir = Path(tempfile.mkdtemp(prefix="agent-catalog-"))
    cmd = ["git", "clone", "--depth", "1"]
    if ref:
        cmd.extend(["--branch", ref])
    cmd.extend([repo_url, str(tmpdir)])
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        shutil.rmtree(tmpdir, ignore_errors=True)
        raise RuntimeError(f"git clone failed: {proc.stderr.strip()}")
    sha = subprocess.run(
        ["git", "-C", str(tmpdir), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    return tmpdir, sha, tmpdir


def load_catalog(catalog_root: Path) -> dict[str, Any]:
    index_path = catalog_root / "catalog.json"
    if not index_path.is_file():
        raise RuntimeError(f"catalog.json not found in {catalog_root}")
    return json.loads(index_path.read_text(encoding="utf-8"))


def load_lockfile(lock_path: Path) -> dict[str, Any]:
    if not lock_path.is_file():
        return {"schema": "agent-catalog-lock/v1", "source": None, "ref": None, "commit": None, "skills": {}}
    return json.loads(lock_path.read_text(encoding="utf-8"))


def save_lockfile(lock_path: Path, data: dict[str, Any]) -> None:
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    lock_path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n", encoding="utf-8")


def copy_skill(src_dir: Path, dst_dir: Path, *, expected_root: Path | None = None) -> tuple[dict[str, str], str]:
    resolved_src = src_dir.resolve()
    if expected_root is not None:
        resolved_root = expected_root.resolve()
        if resolved_root not in resolved_src.parents:
            raise RuntimeError(f"path traversal blocked: '{src_dir}' escapes '{expected_root}'")
    for dirpath, dirnames, filenames in os.walk(resolved_src, followlinks=False):
        dp = Path(dirpath)
        for name in list(dirnames) + list(filenames):
            if (dp / name).is_symlink():
                raise RuntimeError(f"symlink blocked inside skill package: {dp / name}")
    if dst_dir.exists():
        shutil.rmtree(dst_dir)
    shutil.copytree(resolved_src, dst_dir, symlinks=False)
    return hash_dir(dst_dir)


def paperclip_get_json(
    server: str,
    path: str,
    api_key: str | None = None,
    timeout: int = 30,
) -> tuple[int, Any]:
    url = server.rstrip("/") + path
    headers = {"Accept": "application/json"}
    token = api_key if api_key is not None else os.environ.get("PAPERCLIP_API_KEY", "")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8")
            return resp.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            err_body = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            err_body = {"error": raw}
        return exc.code, err_body


def paperclip_post_json(
    server: str,
    path: str,
    payload: dict[str, Any],
    api_key: str | None = None,
    timeout: int = 60,
) -> tuple[int, dict[str, Any]]:
    url = server.rstrip("/") + path
    body = json.dumps(payload).encode("utf-8")
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    token = api_key if api_key is not None else os.environ.get("PAPERCLIP_API_KEY", "")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8")
            return resp.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            err_body = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            err_body = {"error": raw}
        return exc.code, err_body


def cmd_install(args: argparse.Namespace) -> int:
    catalog_root, commit, tmpdir = resolve_source(args.source, args.ref)
    try:
        catalog = load_catalog(catalog_root)
        wanted: list[str] = []
        if args.bundle:
            bundles = catalog.get("bundles", {})
            if args.bundle not in bundles:
                print(f"ERROR: unknown bundle '{args.bundle}'", file=sys.stderr)
                return 1
            wanted.extend(bundles[args.bundle]["resolved_skills"])
        if args.skills:
            for s in args.skills.split(","):
                s = s.strip()
                if s and s not in wanted:
                    wanted.append(s)
        if not wanted:
            print("ERROR: specify --bundle or --skills", file=sys.stderr)
            return 1

        skills_index = catalog.get("skills", {})
        for s in wanted:
            if s not in skills_index:
                print(f"ERROR: unknown skill '{s}' in catalog", file=sys.stderr)
                return 1

        target_root = Path(args.target)
        target_root.mkdir(parents=True, exist_ok=True)
        lock_path = Path(args.lockfile)
        lock = load_lockfile(lock_path)
        lock["source"] = args.source
        lock["ref"] = args.ref or catalog.get("version")
        lock["commit"] = commit

        for slug in wanted:
            dst = target_root / slug
            prev = lock["skills"].get(slug)
            if dst.exists() and prev and not args.force:
                _, current_sha = hash_dir(dst)
                if current_sha != prev["sha256"]:
                    print(
                        f"ERROR: '{slug}' has local modifications. Use --force to overwrite or run 'diff' first.",
                        file=sys.stderr,
                    )
                    return 1
            src = catalog_root / skills_index[slug]["path"]
            expected_sha = skills_index[slug].get("sha256")
            try:
                files, tree_sha = copy_skill(src, dst, expected_root=catalog_root / "skills")
            except RuntimeError as exc:
                print(f"ERROR: refusing to install '{slug}': {exc}", file=sys.stderr)
                return 1
            if expected_sha and tree_sha != expected_sha:
                shutil.rmtree(dst, ignore_errors=True)
                print(
                    f"ERROR: integrity check failed for '{slug}' (expected {expected_sha}, got {tree_sha}). Aborted.",
                    file=sys.stderr,
                )
                return 1
            lock["skills"][slug] = {
                "version": skills_index[slug]["version"],
                "sha256": tree_sha,
                "files": files,
            }
            print(f"Installed {slug} ({skills_index[slug]['version']})")

        save_lockfile(lock_path, lock)
        print(f"Updated {lock_path} ({len(wanted)} skill(s), commit {commit[:12]}).")
        return 0
    finally:
        if tmpdir:
            shutil.rmtree(tmpdir, ignore_errors=True)


def cmd_update(args: argparse.Namespace) -> int:
    lock_path = Path(args.lockfile)
    if not lock_path.is_file():
        print(f"ERROR: lockfile {lock_path} not found. Run 'install' first.", file=sys.stderr)
        return 1
    lock = load_lockfile(lock_path)
    source = args.source or lock.get("source")
    if not source:
        print("ERROR: no source in lockfile; pass --source", file=sys.stderr)
        return 1
    installed = sorted(lock.get("skills", {}).keys())
    if not installed:
        print("No skills recorded in lockfile.")
        return 0
    ns = argparse.Namespace(
        source=source,
        ref=args.ref,
        bundle=None,
        skills=",".join(installed),
        target=args.target,
        lockfile=args.lockfile,
        force=args.force,
    )
    return cmd_install(ns)


def cmd_diff(args: argparse.Namespace) -> int:
    lock_path = Path(args.lockfile)
    if not lock_path.is_file():
        print(f"ERROR: lockfile {lock_path} not found.", file=sys.stderr)
        return 1
    lock = load_lockfile(lock_path)
    target_root = Path(args.target)
    modified: list[str] = []

    for slug, info in sorted(lock.get("skills", {}).items()):
        local_dir = target_root / slug
        if not local_dir.is_dir():
            print(f"MISSING locally: {slug}")
            modified.append(slug)
            continue
        _, current_sha = hash_dir(local_dir)
        if current_sha != info["sha256"]:
            modified.append(slug)
            print(f"MODIFIED locally: {slug}")
            for p in sorted(local_dir.rglob("*.md")):
                text = p.read_text(encoding="utf-8")
                for label, pat in LEAKAGE_PATTERNS:
                    if pat.search(text):
                        print(f"  WARNING ({p.relative_to(target_root)}): possible local leak ({label})")

    if not modified:
        print("All installed skills match the pinned lockfile.")
        return 0

    source = args.source or lock.get("source")
    if source:
        catalog_root, _, tmpdir = resolve_source(source, lock.get("ref"))
        try:
            catalog = load_catalog(catalog_root)
            for slug in modified:
                if slug not in catalog.get("skills", {}):
                    continue
                up_file = catalog_root / catalog["skills"][slug]["path"] / "SKILL.md"
                lo_file = target_root / slug / "SKILL.md"
                if up_file.is_file() and lo_file.is_file():
                    diff_lines = difflib.unified_diff(
                        up_file.read_text(encoding="utf-8").splitlines(keepends=True),
                        lo_file.read_text(encoding="utf-8").splitlines(keepends=True),
                        fromfile=f"upstream/skills/{slug}/SKILL.md",
                        tofile=f"local/{slug}/SKILL.md",
                    )
                    sys.stdout.writelines(diff_lines)
        finally:
            if tmpdir:
                shutil.rmtree(tmpdir, ignore_errors=True)
    return 0


def cmd_paperclip_audit(args: argparse.Namespace) -> int:
    """Audit live Paperclip company agents for properly defined capabilities (40-600 chars)."""
    companies: list[dict[str, Any]] = []
    if args.company_id:
        companies.append({"id": args.company_id, "name": args.company_id})
    else:
        status, data = paperclip_get_json(args.server, "/api/companies", api_key=args.api_key)
        if status != 200 or not isinstance(data, list):
            print(f"ERROR: failed to list companies (HTTP {status}): {data}", file=sys.stderr)
            return 1
        companies = [c for c in data if c.get("status") == "active"]

    failures = 0
    checked = 0
    for co in companies:
        cid = co["id"]
        cname = co.get("name") or cid
        status, agents = paperclip_get_json(args.server, f"/api/companies/{cid}/agents", api_key=args.api_key)
        if status != 200 or not isinstance(agents, list):
            print(f"ERROR: failed to list agents for '{cname}' (HTTP {status})", file=sys.stderr)
            return 1
        for agent in agents:
            checked += 1
            aname = agent.get("name") or agent.get("id")
            cap = (agent.get("capabilities") or "").strip() if isinstance(agent.get("capabilities"), str) else ""
            if len(cap) < 40 or len(cap) > 600:
                failures += 1
                reason = "missing/empty" if not cap else f"length {len(cap)} outside 40-600 chars"
                print(f"FAIL [{cname}] {aname} (role={agent.get('role')}): capabilities {reason}")
            else:
                print(f"OK   [{cname}] {aname} (role={agent.get('role')}): capabilities ({len(cap)} chars)")

    if failures:
        print(f"\nAudit failed: {failures}/{checked} agent(s) need capabilities fixed.", file=sys.stderr)
        return 1
    print(f"\nAudit passed: all {checked} agent(s) have valid capabilities (40-600 chars).")
    return 0


def cmd_paperclip_import(args: argparse.Namespace) -> int:
    status, data = paperclip_post_json(
        args.server,
        f"/api/companies/{args.company_id}/skills/import",
        {"source": args.source},
        api_key=args.api_key,
        timeout=120,
    )
    if status not in (200, 201):
        print(f"ERROR: Paperclip import failed (HTTP {status}): {json.dumps(data)}", file=sys.stderr)
        return 1
    imported = data.get("imported") or []
    warnings = data.get("warnings") or []
    slugs = [item.get("slug") or item.get("name") for item in imported if isinstance(item, dict)]
    print(f"Imported {len(slugs)} skill(s) into company {args.company_id}: {', '.join(slugs) if slugs else '(none)'}")
    for w in warnings:
        print(f"  WARNING: {w}")
    return 0


def _upload_one_skill(
    server: str,
    company_id: str,
    skill_dir: Path,
    sharing_scope: str,
    api_key: str | None,
) -> int:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        print(f"ERROR: {skill_md} not found", file=sys.stderr)
        return 1
    markdown = skill_md.read_text(encoding="utf-8")
    fm = parse_simple_frontmatter(markdown)
    slug = fm.get("name") or skill_dir.name
    description = fm.get("description") or f"Skill {slug}"
    digest = sha256_bytes(markdown.encode("utf-8"))
    payload = {
        "name": slug,
        "slug": slug,
        "description": description,
        "markdown": markdown,
        "sharingScope": sharing_scope,
        "idempotencyKey": f"agent-catalog:{slug}:{digest[:16]}",
    }
    status, data = paperclip_post_json(
        server,
        f"/api/companies/{company_id}/skills",
        payload,
        api_key=api_key,
    )
    if status not in (200, 201):
        print(f"ERROR: upload failed for '{slug}' (HTTP {status}): {json.dumps(data)}", file=sys.stderr)
        return 1
    skill_id = data.get("id", "unknown")
    verb = "Uploaded" if status == 201 else "Already up to date"
    print(f"{verb} '{slug}' (id={skill_id}, HTTP {status})")
    return 0


def cmd_paperclip_upload(args: argparse.Namespace) -> int:
    skill_dirs: list[Path] = []
    tmpdir: Path | None = None
    try:
        if args.skill_dir:
            skill_dirs.append(Path(args.skill_dir).expanduser().resolve())
        elif args.bundle:
            source = args.source or str(Path(__file__).resolve().parent.parent)
            catalog_root, _, tmpdir = resolve_source(source, args.ref)
            catalog = load_catalog(catalog_root)
            bundles = catalog.get("bundles", {})
            if args.bundle not in bundles:
                print(f"ERROR: unknown bundle '{args.bundle}'", file=sys.stderr)
                return 1
            for slug in bundles[args.bundle]["resolved_skills"]:
                skill_dirs.append(catalog_root / catalog["skills"][slug]["path"])
        else:
            print("ERROR: specify --skill-dir or --bundle", file=sys.stderr)
            return 1

        for sdir in skill_dirs:
            rc = _upload_one_skill(args.server, args.company_id, sdir, args.sharing_scope, args.api_key)
            if rc != 0:
                return rc
        return 0
    finally:
        if tmpdir:
            shutil.rmtree(tmpdir, ignore_errors=True)


def cmd_verify(args: argparse.Namespace) -> int:
    """Verify installed skills match skills-lock.json SHA-256 and contain no symlinks or covert Unicode."""
    lock_path = Path(args.lockfile)
    if not lock_path.is_file():
        print(f"ERROR: lockfile {lock_path} not found.", file=sys.stderr)
        return 1
    lock = load_lockfile(lock_path)
    target_root = Path(args.target)
    problems: list[str] = []
    skills_map = lock.get("skills", {})
    for slug, info in sorted(skills_map.items()):
        local_dir = target_root / slug
        if not local_dir.is_dir():
            problems.append(f"{slug}: missing directory {local_dir}")
            continue
        for dirpath, dirnames, filenames in os.walk(local_dir, followlinks=False):
            dp = Path(dirpath)
            for name in list(dirnames) + list(filenames):
                if (dp / name).is_symlink():
                    problems.append(f"{slug}: unexpected symlink {dp / name}")
        _, current_sha = hash_dir(local_dir)
        if current_sha != info.get("sha256"):
            problems.append(f"{slug}: sha256 mismatch (lock={info.get('sha256')}, actual={current_sha})")
        for p in sorted(local_dir.rglob("*.md")):
            text = p.read_text(encoding="utf-8")
            uni = find_covert_unicode(text)
            if uni:
                problems.append(f"{slug}: covert Unicode in {p.relative_to(local_dir)} ({', '.join(uni)})")
    if problems:
        for prob in problems:
            print(f"FAIL: {prob}", file=sys.stderr)
        print(f"\nVerification failed with {len(problems)} problem(s).", file=sys.stderr)
        return 1
    print(f"Verified {len(skills_map)} skill(s) against {lock_path}: all hashes and safety checks passed.")
    return 0


def cmd_propose_upstream(args: argparse.Namespace) -> int:
    lock_path = Path(args.lockfile)
    if not lock_path.is_file():
        print(f"ERROR: lockfile {lock_path} not found.", file=sys.stderr)
        return 1
    lock = load_lockfile(lock_path)
    slug = args.skill
    info = lock.get("skills", {}).get(slug)
    if not info:
        print(f"ERROR: skill '{slug}' is not tracked in {lock_path}.", file=sys.stderr)
        return 1

    local_dir = Path(args.target) / slug
    if not local_dir.is_dir():
        print(f"ERROR: local skill directory {local_dir} not found.", file=sys.stderr)
        return 1

    _, current_sha = hash_dir(local_dir)
    if current_sha == info["sha256"]:
        print(f"No local changes in '{slug}' compared to pinned lockfile.")
        return 0

    leaks: list[str] = []
    for p in sorted(local_dir.rglob("*.md")):
        text = p.read_text(encoding="utf-8")
        for label, pat in LEAKAGE_PATTERNS:
            if pat.search(text):
                leaks.append(f"{p.relative_to(local_dir)}: {label}")
    if leaks:
        print("ERROR: refusing to propose upstream due to potential local leakage:", file=sys.stderr)
        for leak in leaks:
            print(f"  - {leak}", file=sys.stderr)
        return 1

    source = args.source or lock.get("source")
    if not source:
        print("ERROR: no upstream source in lockfile; pass --source", file=sys.stderr)
        return 1

    catalog_root, _, tmpdir = resolve_source(source, lock.get("ref"))
    try:
        catalog = load_catalog(catalog_root)
        if slug not in catalog.get("skills", {}):
            print(f"ERROR: skill '{slug}' not found in upstream catalog.", file=sys.stderr)
            return 1
        up_file = catalog_root / catalog["skills"][slug]["path"] / "SKILL.md"
        lo_file = local_dir / "SKILL.md"
        diff_lines = list(
            difflib.unified_diff(
                up_file.read_text(encoding="utf-8").splitlines(keepends=True),
                lo_file.read_text(encoding="utf-8").splitlines(keepends=True),
                fromfile=f"upstream/skills/{slug}/SKILL.md",
                tofile=f"local/{slug}/SKILL.md",
            )
        )
        sys.stdout.writelines(diff_lines)
        branch = f"improve/{slug}-{current_sha[:8]}"
        if not args.create_pr:
            print(
                f"\nLeak check passed. Dry-run complete for '{slug}'.\n"
                f"To open a PR upstream, re-run with --create-pr (branch '{branch}')."
            )
            return 0

        if tmpdir is None:
            print("ERROR: --create-pr requires a remote GitHub --source, not a local path.", file=sys.stderr)
            return 1
        subprocess.run(["git", "-C", str(catalog_root), "checkout", "-b", branch], check=True)
        copy_skill(local_dir, catalog_root / catalog["skills"][slug]["path"])
        subprocess.run(["git", "-C", str(catalog_root), "add", catalog["skills"][slug]["path"]], check=True)
        subprocess.run(
            ["git", "-C", str(catalog_root), "commit", "-m", f"Improve {slug} skill from downstream usage"],
            check=True,
        )
        subprocess.run(["git", "-C", str(catalog_root), "push", "-u", "origin", branch], check=True)
        title = args.title or f"Improve {slug} skill"
        body = args.body or f"Proposed generic improvement to `skills/{slug}` verified leak-free."
        subprocess.run(
            ["gh", "pr", "create", "--title", title, "--body", body],
            cwd=str(catalog_root),
            check=True,
        )
        return 0
    finally:
        if tmpdir:
            shutil.rmtree(tmpdir, ignore_errors=True)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Install, update, diff, and upload agent-catalog skills")
    sub = p.add_subparsers(dest="command", required=True)

    p_inst = sub.add_parser("install", help="Install a bundle or skill list locally")
    p_inst.add_argument("--source", required=True, help="Local catalog path or GitHub owner/repo or URL")
    p_inst.add_argument("--ref", default=None, help="Git tag or branch (for remote sources)")
    p_inst.add_argument("--bundle", default=None, help="Bundle name from catalog.json")
    p_inst.add_argument("--skills", default=None, help="Comma-separated skill slugs")
    p_inst.add_argument("--target", default=".agents/skills", help="Target skills directory")
    p_inst.add_argument("--lockfile", default="skills-lock.json", help="Lockfile path")
    p_inst.add_argument("--force", action="store_true", help="Overwrite locally modified skills")
    p_inst.set_defaults(func=cmd_install)

    p_upd = sub.add_parser("update", help="Update locked skills to a newer ref")
    p_upd.add_argument("--source", default=None, help="Override source from lockfile")
    p_upd.add_argument("--ref", default=None, help="Target git tag or branch")
    p_upd.add_argument("--target", default=".agents/skills", help="Target skills directory")
    p_upd.add_argument("--lockfile", default="skills-lock.json", help="Lockfile path")
    p_upd.add_argument("--force", action="store_true", help="Overwrite locally modified skills")
    p_upd.set_defaults(func=cmd_update)

    p_diff = sub.add_parser("diff", help="Show locally modified skills and unified diff against upstream")
    p_diff.add_argument("--source", default=None, help="Override source from lockfile")
    p_diff.add_argument("--target", default=".agents/skills", help="Target skills directory")
    p_diff.add_argument("--lockfile", default="skills-lock.json", help="Lockfile path")
    p_diff.set_defaults(func=cmd_diff)

    p_ver = sub.add_parser("verify", help="Verify installed skills against skills-lock.json SHA-256 and safety checks")
    p_ver.add_argument("--target", default=".agents/skills", help="Installed skills directory")
    p_ver.add_argument("--lockfile", default="skills-lock.json", help="Lockfile path")
    p_ver.set_defaults(func=cmd_verify)

    p_prop = sub.add_parser("propose-upstream", help="Leak-check a locally improved skill and dry-run or open an upstream PR")
    p_prop.add_argument("--skill", required=True, help="Skill slug to propose upstream")
    p_prop.add_argument("--source", default=None, help="Override upstream catalog source")
    p_prop.add_argument("--target", default=".agents/skills", help="Local skills directory")
    p_prop.add_argument("--lockfile", default="skills-lock.json", help="Lockfile path")
    p_prop.add_argument("--create-pr", action="store_true", help="Push branch and open a GitHub PR via gh")
    p_prop.add_argument("--title", default=None, help="Optional PR title")
    p_prop.add_argument("--body", default=None, help="Optional PR body")
    p_prop.set_defaults(func=cmd_propose_upstream)

    p_pc_aud = sub.add_parser("paperclip-audit", help="Audit live Paperclip agents for valid capabilities (40-600 chars)")
    p_pc_aud.add_argument("--server", default="http://127.0.0.1:3100", help="Paperclip server base URL")
    p_pc_aud.add_argument("--company-id", default=None, help="Audit one company UUID (default: all active companies)")
    p_pc_aud.add_argument("--api-key", default=None, help="Optional Bearer token (or PAPERCLIP_API_KEY env)")
    p_pc_aud.set_defaults(func=cmd_paperclip_audit)

    p_pc_imp = sub.add_parser("paperclip-import", help="Import skills into Paperclip via GitHub/skills.sh/URL API")
    p_pc_imp.add_argument("--server", default="http://127.0.0.1:3100", help="Paperclip server base URL")
    p_pc_imp.add_argument("--company-id", required=True, help="Target Paperclip company UUID")
    p_pc_imp.add_argument(
        "--source",
        default="https://github.com/fberger1/agent-catalog",
        help="GitHub URL, owner/repo, skills.sh URL, or npx skills add command",
    )
    p_pc_imp.add_argument("--api-key", default=None, help="Optional Bearer token (or PAPERCLIP_API_KEY env)")
    p_pc_imp.set_defaults(func=cmd_paperclip_import)

    p_pc_up = sub.add_parser("paperclip-upload", help="Upload local SKILL.md directory or bundle directly via Paperclip API")
    p_pc_up.add_argument("--server", default="http://127.0.0.1:3100", help="Paperclip server base URL")
    p_pc_up.add_argument("--company-id", required=True, help="Target Paperclip company UUID")
    p_pc_up.add_argument("--skill-dir", default=None, help="Path to a single local skill directory containing SKILL.md")
    p_pc_up.add_argument("--bundle", default=None, help="Bundle name to batch-upload from a catalog source")
    p_pc_up.add_argument("--source", default=None, help="Catalog path/repo for --bundle (defaults to this repo)")
    p_pc_up.add_argument("--ref", default=None, help="Git tag/branch for remote --source")
    p_pc_up.add_argument("--sharing-scope", default="company", choices=["private", "company", "public_link"])
    p_pc_up.add_argument("--api-key", default=None, help="Optional Bearer token (or PAPERCLIP_API_KEY env)")
    p_pc_up.set_defaults(func=cmd_paperclip_upload)

    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
