import json
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


def test_suprematism_revision_traces_period_comparisons_and_preserves_lookup():
    profile = ROOT / "knowledge/aesthetics/suprematism.md"
    _, metadata, body = profile.read_text(encoding="utf-8").split("---", 2)
    frontmatter = yaml.safe_load(metadata)
    assert body.split("\n## ", maxsplit=1)[1].splitlines()[0] == (
        f"Current Synthesis — {frontmatter['last_updated']}"
    )

    ledger = json.loads((profile.with_suffix("") / "media-ledger.json").read_text())
    works = {
        record["artifact_id"]: record
        for record in ledger["media"]
        if record["review_status"] == "original" and record["qualifying_example"]
    }
    assert len(works) == frontmatter["image_count"] >= 10
    assert {"sup-red-square", "sup-white", "sup-suetine"} <= works.keys()
    assert any(record.get("duplicate_of") for record in ledger["media"])
    assert all(record["handling"].startswith("Link only.") for record in works.values())

    entry = ROOT / "skills/aesthetic-literacy/aesthetics/suprematism.md"
    _, metadata, guidance = entry.read_text(encoding="utf-8").split("---", 2)
    installed = yaml.safe_load(metadata)
    assert installed["slug"] == "suprematism"
    assert installed["aliases"] == ["Suprematist", "Malevich Abstraction"]
    assert installed["evidence_level"] == frontmatter["evidence_level"]
    assert "## Information Structure / Interaction" in guidance
