"""Reader journeys through a standalone installation of the distributed skills."""

import io
import json
import re
import shutil
import subprocess
import sys
import tarfile
from collections import Counter
from pathlib import Path

import pytest

from scripts.validation_common import RESEARCH_EXEMPTIONS

ROOT = Path(__file__).resolve().parents[1]
REVISION = "7dc483829105af89edf7b8d75594d5fafbb7439c"
BLOB = f"https://github.com/alexiseverage/aesthetic-frontend-skills/blob/{REVISION}/"


@pytest.fixture
def installed(tmp_path):
    return shutil.copytree(ROOT / "skills", tmp_path / "skills")


@pytest.mark.parametrize("alias, slug, apply, audit, fragment", [
    ("DRTV offer screens", "infomercial-offer-screens",
     "package selector updates contents and total", "stable action/contact tier", "#live-home-shopping-graphics"),
    ("decorative abundance", "maximalism",
     "Start with a clear user path", "hierarchy, rhythm, and story", "#bounded-application-eclectic-fashion-house-maximalism"),
    ("Sanborn insurance atlas sheets", "sanborn-fire-insurance-maps",
     "original building tint", "keyed building footprints", ""),
    ("Anatomical fugitive sheets", "anatomical-flap-atlases",
     "show which layer is open", "stable surrounding context", ""),
    ("CK minimalism", "1990s-minimalism",
     "Lead with one excellent image", "room to inspect a focal object", "#direct-media-audit"),
    ("William Morris style", "arts-and-crafts",
     "visible construction", "Material-aware construction", "#direct-visual-research--2026-11-12"),
    ("Wiener Secession", "vienna-secession",
     "ornament as integrated structure", "Integrated lettering", "#direct-visual-research--2026-11-12"),
    ("Solari Departure Boards", "split-flap-departure-boards",
     "leave unchanged information readable", "a definite settled state", ""),
    ("clockwork automatons", "steampunk",
     "Seat the reading within a bezel", "legible mechanical assembly", ""),
    ("retrowave", "synthwave",
     "copy on stable dark surfaces", "a coherent nostalgic world", "#direct-media-audit"),
    ("clay UI", "claymorphism",
     "explicit labels, focus rings", "light/dark edge modeling", "#direct-media-audit"),
])
def test_choose_apply_and_audit_offline_then_follow_the_optional_citation(
    installed, alias, slug, apply, audit, fragment
):
    assert not (installed.parent / "knowledge").exists()
    for skill in ("aesthetic-literacy", "aesthetic-application", "aesthetic-audit"):
        assert "aesthetics/<slug>.md" in (installed / skill / "SKILL.md").read_text()

    literacy = installed / "aesthetic-literacy"
    index = (literacy / "references/aesthetic-index.md").read_text()
    row, = [row for row in index.splitlines() if alias in row]
    assert row.startswith(f"| `{slug}` |")
    entry = (literacy / f"aesthetics/{slug}.md").read_text()
    assert apply in entry.split("## Frontend / UI Guidance")[1]
    assert audit in entry.split("## Non-Negotiables")[1].split("## Connotation")[0]
    assert f"]({BLOB}knowledge/aesthetics/{slug}.md{fragment})" in entry


def check(installation, validator="installed_citations.py"):
    return subprocess.run(
        [sys.executable, ROOT / "scripts" / validator, installation],
        cwd=installation.parent, capture_output=True, text=True,
    )


def test_every_released_checkout_only_reference_still_reaches_the_same_work(installed):
    literacy = "skills/aesthetic-literacy"
    manifest = json.loads(subprocess.check_output(
        ["git", "show", f"{REVISION}:{literacy}/references/aesthetic-manifest.json"], cwd=ROOT,
    ))
    paths = [f"{literacy}/aesthetics/{entry['slug']}.md" for entry in manifest["entries"]
             if entry["slug"] not in RESEARCH_EXEMPTIONS]
    archive = subprocess.check_output(["git", "archive", REVISION, "--", *paths], cwd=ROOT)
    expected = Counter()
    actual = Counter()
    with tarfile.open(fileobj=io.BytesIO(archive)) as entries:
        for entry in entries:
            if not entry.isfile():
                continue
            released = entries.extractfile(entry).read().decode()
            for target in re.findall(r"\]\(\.\./\.\./\.\./([^)]+)\)", released):
                # The two dated audits had incorrect section names in the release.
                if target in {
                    "knowledge/aesthetics/arts-and-crafts.md#research-updates--2026-11-12",
                    "knowledge/aesthetics/vienna-secession.md#research-updates--2026-11-12",
                }:
                    target = target.partition("#")[0] + "#direct-visual-research--2026-11-12"
                expected[entry.name, BLOB + target] += 1
            current = (installed.parent / entry.name).read_text()
            for target in re.findall(r"\]\(([^)]+)\)", current):
                if target.startswith(BLOB):
                    actual[entry.name, target] += 1
    assert expected.total() == 262
    assert len({source for source, _ in expected}) == 259
    assert not (expected - actual)


def test_checkout_only_links_also_fail_outside_catalog_entries(installed):
    reference = installed / "aesthetic-literacy/references/aesthetic-index.md"
    reference.write_text(reference.read_text() + "\n[more](../../../knowledge/aesthetics/bauhaus.md)\n")
    result = check(installed)
    assert result.returncode != 0
    assert reference.name in result.stdout and "bauhaus.md" in result.stdout


def test_new_escape_fails_even_if_the_file_exists_in_the_checkout(installed):
    result = check(installed)
    assert result.returncode == 0, result.stdout + result.stderr

    entries = installed / "aesthetic-literacy/aesthetics"
    new = entries / "sanborn-fire-insurance-maps.md"
    new.write_text(new.read_text() + "\n[more](../../../knowledge/aesthetics/bauhaus.md)\n")
    result = check(installed)
    assert result.returncode != 0
    assert "sanborn-fire-insurance-maps" in result.stdout and "bauhaus.md" in result.stdout


@pytest.mark.parametrize("replacement, error", [
    ("missing.md", "missing research file"),
    ("1990s-minimalism.md#not-an-audit", "broken research anchor"),
])
def test_reader_must_reach_a_real_file_and_heading_at_the_revision(installed, replacement, error):
    entry = installed / "aesthetic-literacy/aesthetics/1990s-minimalism.md"
    entry.write_text(entry.read_text().replace("1990s-minimalism.md#direct-media-audit", replacement))
    result = check(installed)
    assert result.returncode != 0
    assert error in result.stdout and replacement in result.stdout


def test_preexisting_citations_are_verified_at_their_own_revision(installed):
    entry = installed / "aesthetic-literacy/aesthetics/wpa-poster-style.md"
    entry.write_text(entry.read_text().replace("#little-jessie-james", "#missing-heading"))
    result = check(installed)
    assert result.returncode != 0
    assert "broken research anchor" in result.stdout and "wpa-poster-style.md#missing-heading" in result.stdout


def test_application_cannot_depend_on_a_file_outside_its_installation(installed):
    reference = installed / "aesthetic-application/SKILL.md"
    reference.write_text(reference.read_text() + "\n[more](../../knowledge/aesthetics/bauhaus.md)\n")
    # Simulate a complete checkout. The file exists but a standalone install would lose it.
    knowledge = installed.parent / "knowledge/aesthetics"
    knowledge.mkdir(parents=True)
    (knowledge / "bauhaus.md").write_text("# Bauhaus")
    result = check(installed)
    assert result.returncode != 0 and "escapes validation root" in result.stdout


def test_a_missing_installation_is_not_a_clean_check(tmp_path):
    result = check(tmp_path / "skills")
    assert result.returncode != 0 and "No markdown files" in result.stdout


def test_heading_in_a_local_reference_must_be_available_offline(installed):
    template = installed / "aesthetic-application/assets/token-spec-template.md"
    template.write_text(template.read_text().replace("#typography-tokens", "#missing-tokens"))
    result = check(installed)
    assert result.returncode != 0 and "token-template.md#missing-tokens" in result.stdout


@pytest.mark.parametrize("validator", ["installed_citations.py", "validate_links.py"])
def test_reference_definition_must_resolve_within_the_install(installed, validator):
    entry = installed / "aesthetic-literacy/aesthetics/bauhaus.md"
    entry.write_text("""[Study][p]

```md
[example]: missing.md
[example](lost.md)
```

[p]: ../../../knowledge/aesthetics/bauhaus.md "Study"
""")
    result = check(installed, validator)
    assert result.returncode != 0
    assert "../../../knowledge/aesthetics/bauhaus.md" in result.stdout
    assert "missing.md" not in result.stdout and "lost.md" not in result.stdout


def test_example_headings_do_not_create_installed_anchors(installed):
    guide = installed / "aesthetic-literacy/SKILL.md"
    target = "references/canonical-entry-example.md#anti-patterns"
    guide.write_text(guide.read_text() + f"\n[Failures]({target})\n")
    result = check(installed)
    assert result.returncode != 0
    assert "broken local anchor" in result.stdout and target in result.stdout
