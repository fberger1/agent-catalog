"""Tests for agent-catalog validation, index generation, and downstream sync."""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import build_catalog_index  # noqa: E402
import sync_skills  # noqa: E402
import validate_catalog  # noqa: E402


def test_real_catalog_is_valid() -> None:
    errors = validate_catalog.validate_catalog(REPO_ROOT)
    assert errors == [], "\n".join(errors)


def test_catalog_index_is_fresh() -> None:
    expected = build_catalog_index.build_index(REPO_ROOT)
    index_path = REPO_ROOT / "catalog.json"
    assert index_path.is_file(), "catalog.json must exist"
    actual = json.loads(index_path.read_text(encoding="utf-8"))
    assert actual == expected


def test_validator_catches_leakage_and_missing_routing(tmp_path: Path) -> None:
    shutil.copytree(REPO_ROOT / "skills", tmp_path / "skills")
    shutil.copytree(REPO_ROOT / "bundles", tmp_path / "bundles")
    shutil.copytree(REPO_ROOT / "agents", tmp_path / "agents")

    bad_skill = tmp_path / "skills" / "bad-skill"
    bad_skill.mkdir()
    (bad_skill / "SKILL.md").write_text(
        "---\nname: bad-skill\ndescription: Does stuff without routing.\n---\n\nSee /home/alice/secret and bernard.\n",
        encoding="utf-8",
    )

    errors = validate_catalog.validate_catalog(tmp_path)
    joined = "\n".join(errors)
    assert "routing guidance" in joined
    assert "bernard" in joined
    assert "absolute Linux home path" in joined


def test_validator_catches_circular_bundle(tmp_path: Path) -> None:
    (tmp_path / "skills" / "demo").mkdir(parents=True)
    (tmp_path / "skills" / "demo" / "SKILL.md").write_text(
        "---\nname: demo\ndescription: Use when testing.\n---\n\n# Demo\n",
        encoding="utf-8",
    )
    (tmp_path / "bundles").mkdir()
    (tmp_path / "bundles" / "a.yaml").write_text(
        "name: a\ndescription: Bundle A\nincludes: [b]\nskills: [demo]\n",
        encoding="utf-8",
    )
    (tmp_path / "bundles" / "b.yaml").write_text(
        "name: b\ndescription: Bundle B\nincludes: [a]\nskills: []\n",
        encoding="utf-8",
    )

    errors = validate_catalog.validate_catalog(tmp_path)
    assert any("circular bundle include" in e for e in errors)


def test_validator_catches_sources_sha_mismatch(tmp_path: Path) -> None:
    ref_dir = tmp_path / "skills" / "demo" / "references"
    ref_dir.mkdir(parents=True)
    (tmp_path / "skills" / "demo" / "SKILL.md").write_text(
        "---\nname: demo\ndescription: Use when testing.\n---\n\n# Demo\n",
        encoding="utf-8",
    )
    (ref_dir / "upstream.md").write_text("edited content\n", encoding="utf-8")
    (ref_dir / "SOURCES.json").write_text(
        json.dumps(
            {
                "upstream.md": {
                    "url": "https://raw.githubusercontent.com/example/repo/main/upstream.md",
                    "commit": "0" * 40,
                    "sha256": "1" * 64,
                    "fetched": "2026-11-30",
                }
            }
        ),
        encoding="utf-8",
    )

    errors = validate_catalog.validate_catalog(tmp_path)
    assert any("sha256 mismatch" in e for e in errors)


def test_sync_install_update_and_diff(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    target = tmp_path / ".agents" / "skills"
    lockfile = tmp_path / "skills-lock.json"

    # 1. Install full open-source-developer bundle (10 skills)
    rc = sync_skills.main(
        [
            "install",
            "--source",
            str(REPO_ROOT),
            "--bundle",
            "open-source-developer",
            "--target",
            str(target),
            "--lockfile",
            str(lockfile),
        ]
    )
    assert rc == 0
    assert lockfile.is_file()
    lock_data = json.loads(lockfile.read_text(encoding="utf-8"))
    assert len(lock_data["skills"]) == 10
    assert (target / "writing-a-skill" / "SKILL.md").is_file()
    assert (target / "pr-workflow" / "references" / "SOURCES.json").is_file()

    # 2. Clean diff reports no local modifications
    capsys.readouterr()
    rc = sync_skills.main(["diff", "--target", str(target), "--lockfile", str(lockfile)])
    assert rc == 0
    assert "match the pinned lockfile" in capsys.readouterr().out

    # 3. Local edit blocks update without --force, and shows in diff with leak warning
    edited = target / "research-report" / "SKILL.md"
    edited.write_text(edited.read_text(encoding="utf-8") + "\nSee /home/alice/local.txt\n", encoding="utf-8")

    rc = sync_skills.main(["update", "--target", str(target), "--lockfile", str(lockfile)])
    assert rc == 1

    capsys.readouterr()
    rc = sync_skills.main(["diff", "--target", str(target), "--lockfile", str(lockfile)])
    assert rc == 0
    diff_out = capsys.readouterr().out
    assert "MODIFIED locally: research-report" in diff_out
    assert "possible local leak" in diff_out
    assert "+See /home/alice/local.txt" in diff_out

    # 4. Update with --force restores clean upstream copy
    rc = sync_skills.main(["update", "--target", str(target), "--lockfile", str(lockfile), "--force"])
    assert rc == 0
    assert "/home/alice/local.txt" not in edited.read_text(encoding="utf-8")
