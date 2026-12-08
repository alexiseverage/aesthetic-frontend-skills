import json
import re
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "knowledge/aesthetics/futurism.md"


def test_futurism_installed_guidance_is_grounded_in_auditable_print_and_painting():
    metadata, profile = PROFILE.read_text(encoding="utf-8").split("---", 2)[1:]
    frontmatter = yaml.safe_load(metadata)
    first_section = profile.split("\n## ", maxsplit=1)[1].splitlines()[0]
    assert first_section == f"Current Synthesis — {frontmatter['last_updated']}"

    ledger = json.loads((PROFILE.with_suffix("") / "media-ledger.json").read_text(encoding="utf-8"))
    originals = [
        record for record in ledger["media"]
        if record["review_status"] == "original" and record["qualifying_example"]
    ]
    work_ids = {record["artifact_id"] for record in originals}
    assert len(work_ids) == frontmatter["image_count"] >= 10
    assert {"manifesto", "experimental-print", "painting"} <= {
        record["source_form"] for record in originals
    }
    assert all(f"`{work_id}`" in profile for work_id in work_ids)
    assert any(record.get("duplicate_of") for record in ledger["media"])

    entry = ROOT / "skills/aesthetic-literacy/aesthetics/futurism.md"
    guidance = entry.read_text(encoding="utf-8")
    assert "## Information Structure / Interaction" in guidance
    assert re.search(
        r"\[Research profile\]\(https://github\.com/alexiseverage/aesthetic-frontend-skills/blob/"
        r"[0-9a-f]{40}/knowledge/aesthetics/futurism\.md(?:#[^)]+)?\)",
        guidance,
    )
