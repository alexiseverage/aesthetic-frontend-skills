import json
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from audit_media import audit


def test_poster_research_counts_production_and_condition_views_once():
    profile = ROOT / "knowledge/aesthetics/polish-poster-school.md"
    _, metadata, body = profile.read_text(encoding="utf-8").split("---", 2)
    frontmatter = yaml.safe_load(metadata)
    ledger = json.loads(
        (profile.with_suffix("") / "media-ledger.json").read_text(encoding="utf-8")
    )
    assert body.split("\n## ", 1)[1].splitlines()[0] == (
        f"Current Synthesis — {frontmatter['last_updated']}"
    )
    result = audit(ledger)
    assert not result["errors"]
    assert result["qualifying_unique_artifacts"] == frontmatter["image_count"] == 33
    views = {view["record_id"]: view for view in ledger["media"]}
    assert views["the-marriage-worn"]["duplicate_of"] == "the-marriage-plate"
    assert views["dogs-of-war-gouache"]["duplicate_of"] == "dogs-of-war-print"
    assert views["vertigo-bass-transparency"]["qualifying_example"] is False
    assert all(f"`{view_id}`" in body for view_id in views)
