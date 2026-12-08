import json
import re
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
SLUG = "queer-nightlife-ephemera"
PROFILE = ROOT / "knowledge/aesthetics" / f"{SLUG}.md"
LEDGER = PROFILE.with_suffix("") / "media-ledger.json"
ENTRY = ROOT / "skills/aesthetic-literacy/aesthetics" / f"{SLUG}.md"


def test_queer_nightlife_profile_cites_each_counted_work_and_labels_the_rave_boundary():
    frontmatter, profile = PROFILE.read_text(encoding="utf-8").split("---", 2)[1:]
    records = json.loads(LEDGER.read_text(encoding="utf-8"))["media"]
    counted = {
        record["artifact_id"]
        for record in records
        if record["review_status"] == "original" and record["qualifying_example"]
    }
    assert yaml.safe_load(frontmatter)["image_count"] == len(counted)
    for work in counted:
        assert f"`{work}`" in profile
    assert any(
        not record["qualifying_example"] and record["artifact_id"] == "tribal-gathering-1993"
        for record in records
    )

    entry = ENTRY.read_text(encoding="utf-8")
    assert "## Representative work" in entry
    assert "## Same brief, two treatments" in entry
    assert "## Cultural / Ethical Notes" in entry
    assert re.search(
        r"\[research profile\]\(https://github\.com/alexiseverage/aesthetic-frontend-skills/blob/"
        r"[0-9a-f]{40}/knowledge/aesthetics/queer-nightlife-ephemera\.md(?:#[^)]+)?\)",
        entry,
    )
