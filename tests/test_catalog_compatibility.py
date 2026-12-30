"""Compare the released public contract with a candidate installation."""

import json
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

    def git(*args):
        subprocess.run(["git", *args], cwd=tmp_path, check=True, capture_output=True)

    git("init", "--quiet")
    git("add", ".")
    git("-c", "user.name=Test", "-c", "user.email=test@example.org", "commit", "-m", "Release")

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
