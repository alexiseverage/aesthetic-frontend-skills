import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
DICTIONARY = Path("skills/aesthetic-literacy/aesthetics")
PROFILES = Path("knowledge/aesthetics")
PUBLISHED = "vintage-costume-pattern"


@pytest.fixture
def catalog(tmp_path: Path) -> Path:
    # A complete published pair that does not depend on sibling entries.
    for folder in (DICTIONARY, PROFILES):
        path = folder / f"{PUBLISHED}.md"
        (tmp_path / folder).mkdir(parents=True)
        shutil.copyfile(ROOT / path, tmp_path / path)
    return tmp_path


def strict_audit(catalog: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(ROOT / "scripts/audit_aesthetic_schema.py"), "--strict", "--root", str(catalog)],
        capture_output=True, text=True,
    )


def test_published_profile_must_clear_the_candidate_flag(catalog: Path):
    result = strict_audit(catalog)
    assert result.returncode == 0, result.stdout + result.stderr

    profile = catalog / PROFILES / f"{PUBLISHED}.md"
    profile.write_text(profile.read_text().replace("new_aesthetic: false", "new_aesthetic: true"))
    result = strict_audit(catalog)
    assert result.returncode == 1, result.stdout
    assert PUBLISHED in result.stdout and "new_aesthetic" in result.stdout


def write_candidate(catalog: Path, flag: str) -> Path:
    profile = catalog / PROFILES / "unpublished-study.md"
    profile.write_text(
        "---\nslug: unpublished-study\nlabel: Unpublished Study\n"
        "first_researched: '2026-10-01'\nlast_updated: '2026-10-01'\n"
        "source: test fixture\nimage_count: 0\nevidence_level: limited\n"
        f"{flag}\n---\n"
        "## Dimension Synthesis\n## Image Descriptions\nNo image corpus was collected.\n"
        "## Analysis\n## Connections\n## Research Updates\n",
        encoding="utf-8",
    )
    return profile


def test_explicit_unpublished_candidate_passes_strict_checks_outside_public_catalog(catalog: Path):
    profile = write_candidate(catalog, "new_aesthetic: true")
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts/validate_profile.py"), "--schema-mode", "strict", str(profile)],
        capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    result = strict_audit(catalog)
    assert result.returncode == 0, result.stdout + result.stderr

    # Generate the actual installable artifacts from the fixture checkout.
    shutil.copytree(ROOT / "scripts", catalog / "scripts")
    skill = DICTIONARY.parent / "SKILL.md"
    shutil.copyfile(ROOT / skill, catalog / skill)
    subprocess.run([sys.executable, str(catalog / "scripts/generate_aesthetic_index.py")], check=True)
    references = catalog / skill.parent / "references"
    manifest = json.loads((references / "aesthetic-manifest.json").read_text())
    assert manifest["fullEntryCount"] == 1
    assert [entry["slug"] for entry in manifest["entries"]] == [PUBLISHED]
    assert "unpublished-study" not in (references / "aesthetic-index.md").read_text()


@pytest.mark.parametrize("flag", ["", "new_aesthetic: false", "new_aesthetic: 'true'"])
def test_unpublished_profile_requires_an_explicit_boolean_candidate_flag(catalog: Path, flag: str):
    profile = write_candidate(catalog, flag)
    result = strict_audit(catalog)
    assert result.returncode == 1
    assert f"research profile has no dictionary entry: {profile.stem}" in result.stdout


def test_unpublished_candidate_does_not_cover_a_missing_canonical_profile(catalog: Path):
    (catalog / PROFILES / f"{PUBLISHED}.md").unlink()
    write_candidate(catalog, "new_aesthetic: true")
    result = strict_audit(catalog)
    assert result.returncode == 1
    assert f"dictionary entry has no research profile: {PUBLISHED}" in result.stdout


@pytest.mark.parametrize("flag", ["true", "false"])
def test_profile_cannot_claim_a_redirect_slug(catalog: Path, flag: str):
    profile = write_candidate(catalog, f"new_aesthetic: {flag}")
    (catalog / DICTIONARY / profile.name).write_text(
        f"---\nslug: {profile.stem}\nlabel: Unpublished Study\nfamily: material-print-craft\n"
        f"redirect: {PUBLISHED}\n---\nSee the canonical entry.\n",
        encoding="utf-8",
    )
    result = strict_audit(catalog)
    assert result.returncode == 1, result.stdout
    assert "redirect" in result.stdout and profile.stem in result.stdout
