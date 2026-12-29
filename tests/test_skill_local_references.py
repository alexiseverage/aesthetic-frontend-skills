import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[1]
AESTHETIC_LITERACY = REPO_ROOT / "skills" / "aesthetic-literacy"
AESTHETIC_APPLICATION = REPO_ROOT / "skills" / "aesthetic-application"


REQUIRED_SKILL_LOCAL_REFERENCES = [
    AESTHETIC_LITERACY / "references" / "aesthetic-index.md",
    AESTHETIC_LITERACY / "references" / "aesthetic-manifest.json",
    AESTHETIC_LITERACY / "references" / "artifact-schema.md",
    AESTHETIC_LITERACY / "references" / "canonical-entry-example.md",
    AESTHETIC_APPLICATION / "references" / "output-contract.md",
    AESTHETIC_APPLICATION / "references" / "token-template.md",
    AESTHETIC_APPLICATION / "references" / "css-translation-patterns.md",
]


def test_skill_local_references_exist_for_installed_users():
    for path in REQUIRED_SKILL_LOCAL_REFERENCES:
        assert path.exists(), f"missing installed-user reference: {path.relative_to(REPO_ROOT)}"
        text = path.read_text(encoding="utf-8")
        assert len(text.strip()) > 200, f"reference is unexpectedly thin: {path.relative_to(REPO_ROOT)}"


def test_copying_the_installed_example_produces_a_valid_canonical_entry(tmp_path):
    example = (AESTHETIC_LITERACY / "references" / "canonical-entry-example.md").read_text()
    blocks = re.findall(r"^```markdown\n(.*?)^```$", example, re.MULTILINE | re.DOTALL)
    assert len(blocks) == 1, "expected one copyable Markdown entry"
    entry = tmp_path / "example-aesthetic.md"
    entry.write_text(blocks[0], encoding="utf-8")

    validation = subprocess.run(
        [sys.executable, REPO_ROOT / "scripts" / "validate_dictionary.py", "--schema-mode", "strict", entry],
        capture_output=True,
        text=True,
    )
    assert validation.returncode == 0, validation.stdout + validation.stderr


def test_installed_schema_lists_the_two_supported_evidence_levels():
    reference = (AESTHETIC_LITERACY / "references" / "artifact-schema.md").read_text()
    levels = re.search(r"^evidence_level: (.+)$", reference, re.MULTILINE)
    assert levels, "missing evidence_level in the frontmatter reference"
    assert {value.strip() for value in levels[1].split("|")} == {"limited", "standard"}


@pytest.mark.parametrize(("foreground", "background", "ratio", "verdict"), [
    ("#C0C0C0", "#FFFFFF", "1.82", r"below|fails"),
    ("#FFD600", "#FFFFFF", "1.41", r"below|fails"),
    ("#000000", "#FFD600", "14.87", r"passes"),
])
def test_application_examples_give_the_contrast_and_normal_text_verdict(foreground, background, ratio, verdict):
    examples = (AESTHETIC_APPLICATION / "EXAMPLES.md").read_text()
    pair = re.search(rf"{foreground}[^#\n]*{background}[^#\n]*?([\d.]+):1\b([^#\n]*)", examples, re.IGNORECASE)
    assert pair, f"missing contrast ratio for {foreground} text on {background}"
    assert pair[1] == ratio
    assert re.search(rf"\b(?:{verdict})\b.*?\bAA\b.*?\bnormal text\b", pair[2], re.IGNORECASE), pair[2]


def test_scoped_component_example_covers_only_the_two_requested_controls():
    contract = (AESTHETIC_APPLICATION / "references/component-notes-contract.md").read_text()
    sample = re.search(r"^```markdown\n(.*?)^```$", contract, re.M | re.S)
    assert sample, "Missing copyable two-control handoff"
    quality, save = sample[1].splitlines()
    assert quality.startswith("- **Playback quality**") and "focus" in quality.lower()
    assert save.startswith("- **Save preferences**") and "focus" in save.lower()
    assert "press" in save.lower()


def test_installed_family_summary_matches_the_public_catalog():
    skill = (AESTHETIC_LITERACY / "SKILL.md").read_text(encoding="utf-8")
    manifest = json.loads(
        (AESTHETIC_LITERACY / "references" / "aesthetic-manifest.json").read_text()
    )
    families = {}
    for entry in manifest["entries"]:
        if entry["status"] == "canonical":
            families.setdefault(entry["family"], set()).add(entry["slug"])

    table = skill.split("| Family | Full Entries | Representative Slugs |\n")[1].split("\n\n")[0]
    listed_families = []
    for row in table.splitlines()[1:]:
        label, count, examples = [cell.strip() for cell in row.strip("|").split("|")]
        family = re.sub(r"[^a-z0-9]+", "-", label.strip("*").lower())
        listed_families.append(family)
        assert int(count) == len(families[family]), family
        assert examples
        for slug in examples.split(", "):
            assert slug.strip("`") in families[family], (slug, family)
    assert sorted(listed_families) == sorted(families)


@pytest.fixture
def miniature_catalog(tmp_path):
    scripts = tmp_path / "scripts"
    shutil.copytree(REPO_ROOT / "scripts", scripts)
    skill_dir = tmp_path / "skills" / "aesthetic-literacy"
    (skill_dir / "aesthetics").mkdir(parents=True)
    shutil.copy(AESTHETIC_LITERACY / "SKILL.md", skill_dir)
    return skill_dir, [sys.executable, scripts / "generate_aesthetic_index.py"]


def test_family_summary_tracks_catalog_edits_and_regenerates_reproducibly(miniature_catalog):
    skill_dir, command = miniature_catalog
    dictionary = skill_dir / "aesthetics"
    for slug in ("desktop-publishing", "warm-minimalism", "quiet-luxury"):
        shutil.copy(AESTHETIC_LITERACY / "aesthetics" / f"{slug}.md", dictionary)
    skill = skill_dir / "SKILL.md"

    subprocess.run(command, check=True)
    summary = skill.read_text(encoding="utf-8")
    assert "| **Digital / Internet-Native** | 1 | desktop-publishing |" in summary
    assert "2 full entries across 2 families" in summary
    assert "`quiet-luxury` → `warm-minimalism`" in summary

    desktop = dictionary / "desktop-publishing.md"
    desktop.write_text(
        desktop.read_text().replace("family: digital-internet-native", "family: material-print-craft")
    )
    checked = subprocess.run([*command, "--check"], text=True, capture_output=True)
    assert checked.returncode == 1
    assert "SKILL.md is stale" in checked.stdout
    subprocess.run(command, check=True)
    assert "| **Material / Print Craft** | 1 | desktop-publishing |" in skill.read_text()

    shutil.copy(AESTHETIC_LITERACY / "aesthetics" / "risograph.md", dictionary)
    checked = subprocess.run([*command, "--check"], text=True, capture_output=True)
    assert checked.returncode == 1
    assert "SKILL.md is stale" in checked.stdout
    subprocess.run(command, check=True)
    regenerated = skill.read_text()
    assert "| **Material / Print Craft** | 2 | desktop-publishing, risograph |" in regenerated
    assert "3 full entries across 2 families" in regenerated
    subprocess.run(command, check=True)
    assert skill.read_text() == regenerated
    subprocess.run([*command, "--check"], check=True)


def test_generated_aesthetic_index_is_current():
    result = subprocess.run(
        [sys.executable, "scripts/generate_aesthetic_index.py", "--check"],
        cwd=REPO_ROOT,
        text=True,
        capture_output=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert "SKILL.md is current" in result.stdout
    assert "aesthetic-index.md is current" in result.stdout
    assert "aesthetic-manifest.json is current" in result.stdout


def test_installed_index_and_manifest_list_outrun_with_its_parent_and_emphasis():
    index = (AESTHETIC_LITERACY / "references" / "aesthetic-index.md").read_text()
    rows = [
        line for line in index.splitlines()
        if line.startswith("| Outrun |")
    ]
    assert len(rows) == 1, "Outrun must be discoverable by its own name"
    _, _, parent, emphasis, _ = rows[0].split("|")
    assert parent.strip() == "`synthwave`"
    assert "racing" in emphasis.lower() and "grid" in emphasis.lower()
    assert "outrun" not in next(
        line.lower() for line in index.splitlines() if line.startswith("| `synthwave` |")
    ), "Outrun has a narrower meaning than an alias"

    manifest = json.loads((AESTHETIC_LITERACY / "references" / "aesthetic-manifest.json").read_text())
    records = {entry["slug"]: entry for entry in manifest["entries"]}
    assert {"name": "Outrun", "emphasis": emphasis.strip()} in records["synthwave"]["variants"]
    assert "outrun" not in records
    assert "outrun" not in [alias.lower() for alias in records["synthwave"]["aliases"]]


def test_manifest_omits_variants_for_an_entry_without_named_variants(miniature_catalog):
    skill, command = miniature_catalog
    (skill / "aesthetics" / "plain.md").write_text("---\nslug: plain\nlabel: Plain\nfamily: test\n---\n")
    subprocess.run(command, check=True)
    manifest = json.loads((skill / "references" / "aesthetic-manifest.json").read_text())
    [entry] = manifest["entries"]
    assert entry["slug"] == "plain" and "variants" not in entry


def test_index_projects_a_new_variant_with_a_multiline_emphasis(miniature_catalog):
    skill, command = miniature_catalog
    (skill / "aesthetics" / "test-style.md").write_text(
        "---\nslug: test-style\nlabel: Test Style\nfamily: test\n"
        "variants:\n  - name: Night Drive\n    emphasis: |\n"
        "      Separate A | B.\n      Align to a fixed horizon.\n---\n"
    )
    subprocess.run(command, check=True)
    index = (skill / "references" / "aesthetic-index.md").read_text()
    assert r"| Night Drive | `test-style` | Separate A \| B. Align to a fixed horizon. |" in index


def test_custom_index_and_manifest_export_leaves_installed_skill_untouched(miniature_catalog, tmp_path):
    skill_dir, command = miniature_catalog
    shutil.copy(AESTHETIC_LITERACY / "aesthetics" / "risograph.md", skill_dir / "aesthetics")
    installed_skill = (skill_dir / "SKILL.md").read_bytes()
    index = tmp_path / "export" / "index.md"
    manifest = tmp_path / "export" / "manifest.json"
    export = [*command, "--index-path", index, "--manifest-path", manifest]

    subprocess.run(export, check=True)
    assert "| `risograph` |" in index.read_text()
    assert json.loads(manifest.read_text())["fullEntryCount"] == 1
    assert (skill_dir / "SKILL.md").read_bytes() == installed_skill
    subprocess.run([*export, "--check"], check=True)

    exported_skill = index.parent / "SKILL.md"
    exported_skill.write_bytes(installed_skill)
    subprocess.run([*export, "--skill-path", exported_skill], check=True)
    assert "| **Material / Print Craft** | 1 | risograph |" in exported_skill.read_text()
    assert (skill_dir / "SKILL.md").read_bytes() == installed_skill


def test_generator_writes_public_manifest_and_detects_stale_output(tmp_path):
    index_path = tmp_path / "aesthetic-index.md"
    manifest_path = tmp_path / "aesthetic-manifest.json"
    skill_path = tmp_path / "SKILL.md"
    skill_path.write_bytes((AESTHETIC_LITERACY / "SKILL.md").read_bytes())
    command = [
        sys.executable,
        "scripts/generate_aesthetic_index.py",
        "--skill-path",
        str(skill_path),
        "--index-path",
        str(index_path),
        "--manifest-path",
        str(manifest_path),
    ]

    generated = subprocess.run(
        command,
        cwd=REPO_ROOT,
        text=True,
        capture_output=True,
        check=False,
    )

    assert generated.returncode == 0, generated.stdout + generated.stderr
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["schemaVersion"] == 1
    assert manifest["fullEntryCount"] == 500
    assert manifest["redirectCount"] == 3
    assert manifest["familyCount"] == 8
    assert [entry["slug"] for entry in manifest["entries"]] == sorted(
        entry["slug"] for entry in manifest["entries"]
    )
    assert all(
        {"slug", "label", "family", "status", "aliases"}.issubset(entry)
        for entry in manifest["entries"]
    )
    redirects = [entry for entry in manifest["entries"] if entry["status"] == "redirect"]
    assert redirects == [
        {
            "slug": "juggalo",
            "label": "Juggalo → see Lot Choir",
            "family": "contemporary-lifestyle",
            "status": "redirect",
            "aliases": [],
            "redirect": "lot-choir",
        },
        {
            "slug": "quiet-luxury",
            "label": "Quiet Luxury → see Warm Minimalism",
            "family": "contemporary-lifestyle",
            "status": "redirect",
            "aliases": [],
            "redirect": "warm-minimalism",
        },
        {
            "slug": "thuggalo",
            "label": "Thuggalo → see Hem Cipher",
            "family": "emerging-hybrid",
            "status": "redirect",
            "aliases": [],
            "redirect": "hem-cipher",
        },
    ]

    manifest_path.write_text("{}\n", encoding="utf-8")
    checked = subprocess.run(
        [*command, "--check"],
        cwd=REPO_ROOT,
        text=True,
        capture_output=True,
        check=False,
    )

    assert checked.returncode == 1
    assert "aesthetic-manifest.json is stale" in checked.stdout

    regenerated = subprocess.run(command, cwd=REPO_ROOT, check=False)
    assert regenerated.returncode == 0
    index_path.write_text("# stale\n", encoding="utf-8")
    checked = subprocess.run(
        [*command, "--check"],
        cwd=REPO_ROOT,
        text=True,
        capture_output=True,
        check=False,
    )

    assert checked.returncode == 1
    assert "aesthetic-index.md is stale" in checked.stdout


def test_skill_workflows_prefer_dictionary_entries_over_root_research_logs():
    literacy = (AESTHETIC_LITERACY / "SKILL.md").read_text(encoding="utf-8")
    application = (AESTHETIC_APPLICATION / "SKILL.md").read_text(encoding="utf-8")

    for text in [literacy, application]:
        assert "aesthetics/<slug>.md" in text
        assert "Do not load root research logs" in text
        assert "provenance, maintenance, or research" in text

    assert "references/aesthetic-index.md" in literacy
    assert "references/output-contract.md" in application


def test_installed_discovery_links_a_shared_task_across_families():
    refs = AESTHETIC_LITERACY / "references"
    index = (refs / "aesthetic-index.md").read_text()
    row = next(line for line in index.splitlines() if line.startswith("| Organize a collection |"))
    for slug in ("early-internet", "entomological-specimen-drawers"):
        assert f"(../aesthetics/{slug}.md)" in row
    catalog = json.loads((refs / "aesthetic-manifest.json").read_text())
    by_slug = {record["slug"]: record for record in catalog["entries"]}
    collection_entries = [
        entry for entry in catalog["entries"]
        if "Organize a collection" in entry.get("interfaceTasks", [])
    ]
    collection_families = {entry["family"] for entry in collection_entries}
    assert {"technical-institutional", "digital-internet-native"} <= collection_families
    assert {"early-internet", "entomological-specimen-drawers"} <= {
        entry["slug"] for entry in collection_entries
    }
    assert set(by_slug["desktop-publishing"]["sourceForms"]) == {
        "Software interface", "Printed publication",
    }
    assert "sourceForms" not in by_slug["bauhaus"] and "interfaceTasks" not in by_slug["bauhaus"]
