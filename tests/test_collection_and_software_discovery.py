"""Check reviewed assignments through both installed lookup formats."""

import json
from pathlib import Path

import pytest


REFERENCES = Path(__file__).resolve().parents[1] / "skills/aesthetic-literacy/references"


@pytest.mark.parametrize(
    "slug, family, field, term",
    [
        ("1970s-recipe-card-libraries", "material-print-craft", "interfaceTasks", "Organize a collection"),
        ("wunderkammer", "historical-design-movements", "interfaceTasks", "Organize a collection"),
        ("napster-era-p2p-clients", "digital-internet-native", "sourceForms", "Software interface"),
    ],
)
def test_browse_links_to_the_reviewed_canonical_entry(slug, family, field, term):
    manifest = json.loads((REFERENCES / "aesthetic-manifest.json").read_text())
    entry, = (item for item in manifest["entries"] if item["slug"] == slug)
    assert entry["status"] == "canonical"
    assert entry["family"] == family
    assert term in entry.get(field, [])

    rows = (REFERENCES / "aesthetic-index.md").read_text().splitlines()
    row, = (line for line in rows if line.startswith(f"| {term} |"))
    assert f"[{entry['label']}](../aesthetics/{slug}.md)" in row
