"""Reader journeys through a standalone installation of the distributed skills."""

import csv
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


def check(installation, *options):
    return subprocess.run(
        [sys.executable, ROOT / "scripts/installed_citations.py", installation / "aesthetic-literacy", *options],
        cwd=installation, capture_output=True, text=True,
    )


def test_frozen_inventory_reproduces_the_released_checkout_only_references(installed):
    literacy = "skills/aesthetic-literacy"
    manifest = json.loads(subprocess.check_output(
        ["git", "show", f"{REVISION}:{literacy}/references/aesthetic-manifest.json"], cwd=ROOT,
    ))
    families = {entry["slug"]: entry["family"] for entry in manifest["entries"]
                if entry["slug"] not in {"xlyk", "probnaya"}}
    paths = [f"{literacy}/aesthetics/{slug}.md" for slug in families]
    archive = subprocess.check_output(["git", "archive", REVISION, "--", *paths], cwd=ROOT)
    released = Counter()
    with tarfile.open(fileobj=io.BytesIO(archive)) as entries:
        for entry in entries:
            if not entry.isfile():
                continue
            slug = Path(entry.name).stem
            text = entries.extractfile(entry).read().decode()
            for target in re.findall(r"\]\((\.\./\.\./\.\./[^)]+)\)", text):
                source = installed.parent / entry.name
                assert not (source.parent / target.partition("#")[0]).resolve().exists()
                released[families[slug], slug, target] += 1
    assert released.total() == 262
    assert len({slug for _, slug, _ in released}) == 259
    files = {target.partition("#")[0].removeprefix("../../../") for _, _, target in released}
    in_checkout = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", REVISION, "--", *sorted(files)], cwd=ROOT, text=True,
    )
    assert set(in_checkout.splitlines()) == files
    recorded = Counter()
    for ledger in (ROOT / "docs/citations").glob("*.tsv"):
        with ledger.open() as rows:
            for row in csv.DictReader(rows, delimiter="\t"):
                recorded[ledger.stem, row["entry"], row["released"]] += 1
    assert recorded == released


def test_only_the_exact_outstanding_references_can_leave_the_package(installed):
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


def test_independent_batches_preserve_everything_except_the_exact_released_reference(installed):
    inventory = shutil.copytree(ROOT / "docs/citations", installed.parent / "inventory")
    options = ["--inventory", inventory]
    # Replay the pilots as pending so this fixture remains meaningful after all batches land.
    entries = installed / "aesthetic-literacy/aesthetics"
    sanborn = entries / "sanborn-fire-insurance-maps.md"
    minimal = entries / "1990s-minimalism.md"
    for entry, family in [(sanborn, "material-print-craft"), (minimal, "historical-design-movements")]:
        ledger = inventory / f"{family}.tsv"
        ledger.write_text("".join(
            line.replace("pinned", "pending") if line.startswith(entry.stem + "\t") else line
            for line in ledger.read_text().splitlines(keepends=True)
        ))
        entry.write_bytes(subprocess.check_output(
            ["git", "show", f"{REVISION}:skills/aesthetic-literacy/aesthetics/{entry.name}"], cwd=ROOT,
        ))

    expected = sanborn.read_bytes().replace(b"../../../knowledge/", BLOB.encode() + b"knowledge/")
    released = minimal.read_bytes()
    minimal.write_bytes(released.replace(b"#direct-media-audit", b"#research-history"))
    result = check(installed, *options)
    assert result.returncode != 0 and "1990s-minimalism.md#research-history" in result.stdout

    minimal.write_bytes(released)
    result = check(installed, *options, "--migrate", "material-print-craft")
    assert result.returncode == 0, result.stdout + result.stderr
    assert sanborn.read_bytes() == expected
    assert minimal.read_bytes() == released
    assert check(installed, *options).returncode == 0
