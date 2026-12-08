import json
from pathlib import Path

import yaml

from scripts.audit_media import audit


ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "knowledge/aesthetics/punk-zine.md"


def test_punk_zine_profile_counts_inspected_issues_once_and_keeps_poster_as_comparison():
    metadata, profile = PROFILE.read_text(encoding="utf-8").split("---", 2)[1:]
    frontmatter = yaml.safe_load(metadata)
    first_section = profile.split("\n## ", maxsplit=1)[1].splitlines()[0]
    assert first_section == f"Current Synthesis — {frontmatter['last_updated']}"

    ledger = json.loads((PROFILE.with_suffix("") / "media-ledger.json").read_text(encoding="utf-8"))
    works = [record for record in ledger["media"] if record["review_status"] == "original"]
    zines = [record for record in works if record["qualifying_example"]]
    result = audit(ledger, target=30)
    assert not result["errors"]
    assert result["qualifying_unique_artifacts"] == frontmatter["image_count"]
    assert {record["country"] for record in zines} >= {"United Kingdom", "Finland", "Australia"}
    assert all(record["source_form"] == "zine" and f"`{record['artifact_id']}`" in profile for record in zines)

    poster = next(record for record in works if record["artifact_id"] == "pz-gorton-1978")
    assert poster["source_form"] == "record-promotion poster"
    assert poster["qualifying_example"] is False
    assert any(record.get("duplicate_of") == "pz-sideburns-1-chords" for record in ledger["media"])
