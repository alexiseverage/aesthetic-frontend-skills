import json
import re
from datetime import date
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "knowledge/aesthetics/aesthetic-movement.md"
ENTRY = ROOT / "skills/aesthetic-literacy/aesthetics/aesthetic-movement.md"


def test_aesthetic_movement_guidance_traces_the_current_comparison_to_inspected_works():
    metadata, profile = PROFILE.read_text(encoding="utf-8").split("---", 2)[1:]
    frontmatter = yaml.safe_load(metadata)
    first_section = profile.split("\n## ", maxsplit=1)[1].splitlines()[0]
    assert first_section == f"Current Synthesis — {frontmatter['last_updated']}"
    assert date.fromisoformat(frontmatter["last_updated"]) > date(2026, 11, 30)

    ledger = json.loads((PROFILE.with_suffix("") / "media-ledger.json").read_text())
    originals = [
        view for view in ledger["media"] if view["review_status"] == "original" and view["qualifying_example"]
    ]
    assert {"interior", "textile", "print"} <= {view["source_form"] for view in originals}
    assert frontmatter["image_count"] == len({view["artifact_id"] for view in originals})
    assert all(f"`{view['artifact_id']}`" in profile for view in originals)
    assert any(view.get("duplicate_of") for view in ledger["media"])
    assert any(not view["qualifying_example"] for view in ledger["media"])

    entry = ENTRY.read_text(encoding="utf-8")
    assert "## Information Structure / Interaction" in entry
    assert re.search(
        r"\[Research profile\]\(https://github\.com/alexiseverage/aesthetic-frontend-skills/blob/"
        r"[0-9a-f]{40}/knowledge/aesthetics/aesthetic-movement\.md(?:#[^)]+)?\)",
        entry,
    )
