import json
import re
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_current_risograph_synthesis_traces_back_to_the_inspected_work():
    profile = (ROOT / "knowledge/aesthetics/risograph.md").read_text(encoding="utf-8")
    ledger = json.loads((ROOT / "knowledge/aesthetics/risograph/media-ledger.json").read_text())
    summary = re.search(r"^## Current Synthesis — (\d{4}-\d{2}-\d{2})\n(.*?)(?=^## )", profile, re.M | re.S)
    assert summary, "Readers need a dated current synthesis before the prior study"
    assert summary.start() < profile.index("## Source Summary") < profile.index("## Research Updates")
    assert date.fromisoformat(summary[1]) > date(2026, 11, 12)
    assert "- 2026-11-12: Inspected 53 full photographs" in profile

    pencils = next(view for view in ledger["media"] if view["artifact_id"] == "risotto-product-8196558749955")
    assert "[Pencils](#pencils)" in summary[2]
    record = profile.split("### Pencils\n", 1)[1].split("\n### ", 1)[0]
    assert pencils["artifact_id"] in record and pencils["record_id"] in record
    assert pencils["source_url"] in record and pencils["media_url"] in record
