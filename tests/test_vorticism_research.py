import json
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "knowledge/aesthetics/vorticism.md"


def test_vorticism_distinguishes_the_two_issues_from_independent_artwork():
    metadata, profile = PROFILE.read_text(encoding="utf-8").split("---", 2)[1:]
    frontmatter = yaml.safe_load(metadata)
    first_section = profile.split("\n## ", maxsplit=1)[1].splitlines()[0]
    assert first_section == f"Current Synthesis — {frontmatter['last_updated']}"

    ledger = json.loads((PROFILE.with_suffix("") / "media-ledger.json").read_text(encoding="utf-8"))
    originals = {
        record["artifact_id"]: record
        for record in ledger["media"]
        if record["review_status"] == "original" and record["qualifying_example"]
    }
    assert len(originals) == frontmatter["image_count"] >= 10
    assert originals["vor-blast-1"]["source_form"] == "periodical"
    assert originals["vor-blast-2"]["source_form"] == "periodical"
    assert {"painting", "sculpture", "photograph"} <= {
        record["source_form"] for record in originals.values()
    }
    assert all(f"`{work_id}`" in profile for work_id in originals)
    assert {record["artifact_id"] for record in ledger["media"] if record.get("duplicate_of")} >= {
        "vor-blast-1", "vor-blast-2"
    }
