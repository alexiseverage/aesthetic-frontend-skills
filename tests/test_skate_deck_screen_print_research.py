import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from audit_media import audit


PROFILE = ROOT / "knowledge/aesthetics/skate-deck-screen-print.md"


def test_skate_deck_reading_order_and_count_follow_inspected_works():
    metadata, content = PROFILE.read_text(encoding="utf-8").split("---", 2)[1:]
    frontmatter = yaml.safe_load(metadata)
    first_section = content.split("\n## ", maxsplit=1)[1].splitlines()[0]
    assert first_section == f"Current Synthesis — {frontmatter['last_updated']}"

    ledger = json.loads((PROFILE.with_suffix("") / "media-ledger.json").read_text(encoding="utf-8"))
    result = audit(ledger)
    assert not result["errors"]
    assert result["qualifying_unique_artifacts"] == frontmatter["image_count"]
    assert result["floor_met"]
    for view in ledger["media"]:
        if view["qualifying_example"]:
            assert f"`{view['record_id']}`" in content
