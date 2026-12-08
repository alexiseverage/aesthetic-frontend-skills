import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from audit_media import audit


PROFILE = ROOT / "knowledge/aesthetics/constructivism.md"


def test_constructivism_corpus_preserves_old_plates_and_adds_other_source_forms():
    metadata, profile = PROFILE.read_text(encoding="utf-8").split("---", 2)[1:]
    frontmatter = yaml.safe_load(metadata)
    assert profile.split("\n## ", maxsplit=1)[1].splitlines()[0] == (
        f"Current Synthesis — {frontmatter['last_updated']}"
    )

    ledger = json.loads((PROFILE.with_suffix("") / "media-ledger.json").read_text(encoding="utf-8"))
    result = audit(ledger)
    assert not result["errors"]
    originals = [
        view for view in ledger["media"]
        if view["review_status"] == "original" and view["qualifying_example"]
    ]
    assert result["qualifying_unique_artifacts"] == frontmatter["image_count"] == len(originals)
    assert {view["legacy_id"] for view in originals if "legacy_id" in view} == {
        f"CO{index:02}" for index in range(1, 12)
    }
    assert {"book", "film-poster", "textile-design", "construction"} <= {
        view["source_form"] for view in originals
    }
    assert all(f"`{view['record_id']}`" in profile for view in originals)
