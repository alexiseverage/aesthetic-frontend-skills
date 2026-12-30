"""Compare the released public contract with a candidate installation."""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from scripts.validation_common import RESEARCH_EXEMPTIONS, normalize_identity, split_frontmatter

ROOT = Path(__file__).resolve().parents[1]
COMMAND = [sys.executable, ROOT / "scripts/compare_catalog.py"]
RELEASE = "7dc483829105af89edf7b8d75594d5fafbb7439c"
MANIFEST = Path("skills/aesthetic-literacy/references/aesthetic-manifest.json")


def git(cwd, *args):
    return subprocess.check_output(["git", *args], cwd=cwd, text=True).strip()


@pytest.fixture
def catalog(tmp_path):
    manifest = tmp_path / MANIFEST
    manifest.parent.mkdir(parents=True)
    records = [
        {"slug": "dawn", "label": "Dawn", "family": "day", "status": "canonical",
         "aliases": ["First light"]},
        {"slug": "dusk", "label": "Dusk", "family": "day", "status": "canonical",
         "aliases": [], "variants": [{"name": "Twilight", "emphasis": "Deep blue"}]},
        {"slug": "evening", "label": "Evening", "family": "day", "status": "redirect",
         "aliases": [], "redirect": "dusk"},
    ]
    data = {"schemaVersion": 1, "entries": records}
    manifest.write_text(json.dumps(data))

    (tmp_path / "README.md").write_text("## Quick install\n")
    skill = manifest.parents[1]
    (skill / "SKILL.md").write_text("---\nname: aesthetic-literacy\n---\n# Literacy\n")
    entries = skill / "aesthetics"
    entries.mkdir()
    (entries / "dawn.md").write_text("---\nsubsets: [dusk]\n---\n## Scope\nDark\n")

    git(tmp_path, "init", "--quiet")
    git(tmp_path, "config", "user.name", "Test")
    git(tmp_path, "config", "user.email", "test@example.org")
    git(tmp_path, "add", ".")
    git(tmp_path, "commit", "-m", "Release")

    def compare():
        manifest.write_text(json.dumps(data))
        return subprocess.run([*COMMAND, "--baseline", "HEAD"], cwd=tmp_path,
                              text=True, capture_output=True)

    return data, compare


def test_lost_slug_needs_separate_review(catalog):
    data, compare = catalog
    data["entries"].pop(0)
    result = compare()
    assert result.returncode == 1, result.stderr
    assert "missing slug dawn" in result.stdout


@pytest.mark.parametrize(("field", "name"), [
    ("aliases", "First light"),
    ("variants", "Twilight"),
])
def test_reassigning_a_public_name_reports_both_owners(catalog, field, name):
    data, compare = catalog
    dawn, dusk, _ = data["entries"]
    dawn[field], dusk[field] = dusk.get(field, []), dawn.get(field, [])
    result = compare()
    assert result.returncode == 1
    for owner in ("dawn", "dusk"):
        assert any(owner in line and name in line for line in result.stdout.splitlines())


@pytest.mark.parametrize(("index", "field", "replacement", "original"), [
    (2, "redirect", "dawn", "dusk"),
    (1, "variants", [{"name": "Twilight", "emphasis": "Light blue"}], "Deep blue"),
    (0, "family", "time", "day"),
    (0, "label", "Daybreak", "Dawn"),
])
def test_changed_record_identifies_the_released_value(catalog, index, field, replacement, original):
    data, compare = catalog
    data["entries"][index][field] = replacement
    result = compare()
    assert result.returncode == 1
    assert field in result.stdout and original in result.stdout


@pytest.mark.parametrize("change", ["schemaVersion", "relative order"])
def test_manifest_contract(catalog, change):
    data, compare = catalog
    if change == "schemaVersion":
        data["schemaVersion"] = 2
    else:
        data["entries"].reverse()
    result = compare()
    assert result.returncode == 1 and change in result.stdout


def test_changed_subset_relationship_is_visible_without_a_schema_change(catalog, tmp_path):
    _, compare = catalog
    entry = tmp_path / MANIFEST.parents[1] / "aesthetics/dawn.md"
    entry.write_text(entry.read_text().replace("[dusk]", "[]"))
    result = compare()
    assert result.returncode == 1
    assert "dawn subsets" in result.stdout and "dusk" in result.stdout


@pytest.mark.parametrize(("file", "original", "changed"), [
    ("SKILL.md", "aesthetic-literacy", "aesthetic-study"),
    ("aesthetics/dawn.md", "## Scope", "## Origins"),
])
def test_released_skill_name_and_section_links_survive(catalog, tmp_path, file, original, changed):
    _, compare = catalog
    path = tmp_path / MANIFEST.parents[1] / file
    path.write_text(path.read_text().replace(original, changed))
    result = compare()
    assert result.returncode == 1
    assert file in result.stdout and original.strip("# ").lower() in result.stdout.lower()


def test_new_discovery_assignment_and_wording_are_separate_from_identity(catalog, tmp_path):
    data, compare = catalog
    data["entries"][0]["sourceForms"] = ["Software interface"]
    path = tmp_path / MANIFEST.parents[1] / "aesthetics/dawn.md"
    path.write_text(path.read_text().replace("Dark", "Still dark"))
    result = compare()
    assert result.returncode == 0, result.stdout + result.stderr
    assert "Discovery" in result.stdout and "Software interface" in result.stdout
    assert "Guidance" in result.stdout and "dawn.md" in result.stdout


def test_current_package_preserves_released_contract():
    result = subprocess.run(COMMAND, cwd=ROOT, text=True, capture_output=True)
    assert result.returncode == 0, result.stdout + result.stderr
    assert f"Release {RELEASE}" in result.stdout
    assert "498 canonical" in result.stdout and "3 redirects" in result.stdout


def test_compare_two_commits_even_if_working_tree_drops_a_readme_anchor(catalog, tmp_path):
    _, compare = catalog
    (tmp_path / "README.md").write_text("## Setup\n")
    result = compare()
    assert result.returncode == 1 and "README.md" in result.stdout
    committed = subprocess.run([*COMMAND, "--baseline", "HEAD", "--revision", "HEAD"],
                               cwd=tmp_path, text=True, capture_output=True)
    assert committed.returncode == 0, committed.stdout + committed.stderr
    assert "working tree" not in committed.stdout


@pytest.mark.parametrize("revision", [RELEASE, "candidate"])
def test_saved_requests_in_a_fresh_project(tmp_path, revision):
    project = tmp_path / ".agents"
    project.mkdir()
    if revision == "candidate":
        shutil.copytree(ROOT / "skills", project / "skills")
    else:
        package = subprocess.check_output(["git", "archive", revision, "skills"], cwd=ROOT)
        subprocess.run(["tar", "-xf", "-"], input=package, cwd=project, check=True)

    skill = project / MANIFEST.parents[1]
    rows = (skill / "references/aesthetic-index.md").read_text().splitlines()
    names = {}
    for line in rows:
        if not line.startswith("| ") or line.count("|") != 4:
            continue
        first, second, third = (cell.strip() for cell in line.strip("|").split("|"))
        if first.strip("`") in RESEARCH_EXEMPTIONS or second.strip("`") in RESEARCH_EXEMPTIONS:
            continue
        if first.startswith("`"):
            redirect = third.startswith("`")
            owner = (third if redirect else first).strip("`")
            aliases = [] if redirect or third == "—" else third.split(", ")
            for name in [first, second, *aliases]:
                names[normalize_identity(name)] = (owner, "")
        elif second.startswith("`"):
            names[normalize_identity(first)] = (second.strip("`"), third)

    parent, _ = split_frontmatter(skill / "aesthetics/frutiger-aero.md")
    assert "web-2-gloss" in parent["subsets"]
    for request, expected, emphasis in [
        ("swiss-international", "swiss-international", ""),
        ("Web 2.0 Gloss", "web-2-gloss", ""),
        ("beta aesthetic", "web-2-gloss", ""),
        ("Quiet Luxury", "warm-minimalism", ""),
        ("Juggalo", "lot-choir", ""),
        ("Thuggalo", "hem-cipher", ""),
        ("Outrun", "synthwave", "grid-road"),
        ("Persona 5 Royal", "persona", "comic panel"),
    ]:
        owner, details = names[normalize_identity(request)]
        assert owner == expected, request
        if emphasis:
            assert emphasis in details
        else:
            assert not details
        metadata, _ = split_frontmatter(skill / "aesthetics" / f"{owner}.md")
        assert metadata["slug"] == expected

    assert normalize_identity("Moonlit Turnip") not in names
    assert not (skill / "aesthetics/moonlit-turnip.md").exists()


def test_a_heading_edit_that_keeps_the_public_fragment_is_compatible(catalog, tmp_path):
    _, compare = catalog
    path = tmp_path / MANIFEST.parents[1] / "aesthetics/dawn.md"
    path.write_text(path.read_text().replace("## Scope", "## Scope!"))
    result = compare()
    assert result.returncode == 0, result.stdout + result.stderr


def test_removing_a_combining_mark_breaks_the_released_fragment(catalog, tmp_path):
    _, compare = catalog
    readme = tmp_path / "README.md"
    readme.write_text("## Рабо\u0301р\n")
    git(tmp_path, "commit", "-am", "Publish accented heading")
    readme.write_text("## Рабор\n")
    result = compare()
    assert result.returncode == 1
    assert "README.md lost section #рабо\u0301р" in result.stdout


def test_list_example_cannot_hide_or_replace_a_released_section(catalog, tmp_path):
    _, compare = catalog
    readme = tmp_path / "README.md"
    example = "- ```md\n  ## Quick install\n  ```\n\n"
    readme.write_text(example + "Quick [install](#quick-install)\n---\n")
    result = compare()
    assert result.returncode == 0, result.stdout + result.stderr

    readme.write_text(example)
    result = compare()
    assert result.returncode == 1
    assert "README.md lost section #quick-install" in result.stdout


def test_unavailable_local_baseline_names_the_revision(catalog, tmp_path):
    result = subprocess.run([*COMMAND, "--baseline", "unfetched-release"],
                            cwd=tmp_path, text=True, capture_output=True)
    assert result.returncode == 2
    assert "unavailable baseline 'unfetched-release'" in result.stderr
    assert "Traceback" not in result.stderr


def test_release_without_catalog_is_an_unavailable_baseline(catalog, tmp_path):
    git(tmp_path, "rm", str(MANIFEST))
    git(tmp_path, "commit", "-m", "Missing catalog")
    result = subprocess.run([*COMMAND, "--baseline", "HEAD"],
                            cwd=tmp_path, text=True, capture_output=True)
    assert result.returncode == 2
    assert "unavailable baseline" in result.stderr and str(MANIFEST) in result.stderr
    assert "Traceback" not in result.stderr


@pytest.fixture
def shallow(catalog, tmp_path, monkeypatch):
    readme = tmp_path / "README.md"
    readme.write_text("## Quick install\n\n## New handoff\n")
    git(tmp_path, "commit", "-am", "Publish handoff")
    git(tmp_path, "tag", "-a", "catalog-2026-12-29-3", "-m", "Stable release")
    readme.write_text("## Quick install\n\nNew instructions\n")
    git(tmp_path, "commit", "-am", "Drop handoff")

    checkout = tmp_path / "checkout"
    git(tmp_path, "clone", "--depth=1", "--no-tags", tmp_path.as_uri(), checkout)
    github = "https://github.com/alexiseverage/aesthetic-frontend-skills.git"
    git(checkout, "config", f"url.{tmp_path.as_uri()}.insteadOf", github)
    monkeypatch.setenv("GIT_ALLOW_PROTOCOL", "file")

    gh = tmp_path / "gh"
    gh.write_text(
        "#!/bin/sh\n"
        '[ "$1 $2" = "api repos/alexiseverage/aesthetic-frontend-skills/releases/latest" ] || exit 1\n'
        'echo "${TEST_RELEASE:?release endpoint unavailable}"\n'
    )
    gh.chmod(0o755)
    monkeypatch.setenv("PATH", f"{tmp_path}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("TEST_RELEASE", json.dumps({
        "tag_name": "catalog-2026-12-29-3", "prerelease": False, "draft": False,
    }))
    return checkout


def test_latest_preserves_the_candidate_fetched_before_comparison(shallow):
    git(shallow, "fetch", "--depth=1", "--no-tags", "origin", "HEAD")
    candidate = git(shallow, "rev-parse", "FETCH_HEAD")
    result = subprocess.run([*COMMAND, "--latest", "--revision", "FETCH_HEAD"], cwd=shallow,
                            text=True, capture_output=True)
    assert result.returncode == 1, result.stdout + result.stderr
    assert f"Candidate {candidate}" in result.stdout
    assert "README.md lost section #new-handoff" in result.stdout


def test_latest_catches_a_lost_section_added_after_the_historical_release(shallow, tmp_path, monkeypatch):
    original = git(tmp_path, "rev-parse", "HEAD~2")
    published = git(tmp_path, "rev-parse", "HEAD~1")
    git(shallow, "fetch", "--depth=1", "--no-tags", "origin", original)
    historical = subprocess.run([*COMMAND, "--baseline", original, "--revision", "HEAD"], cwd=shallow,
                                text=True, capture_output=True)
    assert historical.returncode == 0, historical.stderr
    latest = subprocess.run([*COMMAND, "--latest", "--revision", "HEAD"], cwd=shallow,
                            text=True, capture_output=True)
    assert latest.returncode == 1, latest.stderr
    assert f"Release {published}" in latest.stdout
    assert "README.md lost section #new-handoff" in latest.stdout
    assert git(shallow, "rev-parse", "--is-shallow-repository") == "true"
    assert git(shallow, "rev-list", "--count", published) == "1"
    assert git(shallow, "tag", "--list") == ""

    monkeypatch.setenv("TEST_RELEASE", "")
    monkeypatch.setenv("GIT_ALLOW_PROTOCOL", "")
    replay = subprocess.run([*COMMAND, "--baseline", published, "--revision", "HEAD"],
                            cwd=shallow, text=True, capture_output=True)
    assert replay.returncode == 1 and not replay.stderr
    assert replay.stdout == latest.stdout.removeprefix("Latest stable release catalog-2026-12-29-3\n")


@pytest.mark.parametrize(("release", "reason"), [
    ("", "GitHub"),
    ("{}", "stable catalog tag"),
    ('{"tag_name":"catalog-2026-12-29-3","draft":true,"prerelease":false}', "stable catalog tag"),
    ('{"tag_name":"other","draft":false,"prerelease":false}', "stable catalog tag"),
    ('{"tag_name":"catalog-2026-12-29-3","draft":false,"prerelease":true}', "stable catalog tag"),
    ('{"tag_name":"catalog-2026-12-29-4","draft":false,"prerelease":false}', "catalog-2026-12-29-4"),
])
def test_unavailable_latest_never_falls_back_to_a_local_baseline(shallow, monkeypatch, release, reason):
    monkeypatch.setenv("TEST_RELEASE", release)
    result = subprocess.run([*COMMAND, "--latest"], cwd=shallow, text=True, capture_output=True)
    assert result.returncode == 2
    assert "unavailable latest baseline" in result.stderr and reason in result.stderr
    assert "Traceback" not in result.stderr
    assert "No compatibility breaks" not in result.stdout
