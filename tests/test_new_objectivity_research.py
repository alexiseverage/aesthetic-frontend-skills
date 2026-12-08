import json
import subprocess
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


def test_new_objectivity_current_evidence_distinguishes_verism_from_observation():
    profile = ROOT / "knowledge/aesthetics/new-objectivity.md"
    _, metadata, body = profile.read_text(encoding="utf-8").split("---", 2)
    frontmatter = yaml.safe_load(metadata)
    assert body.split("\n## ", maxsplit=1)[1].splitlines()[0] == (
        f"Current Synthesis — {frontmatter['last_updated']}"
    )
    assert "## Earlier Research — 2026-07-15" in body

    ledger_path = profile.with_suffix("") / "media-ledger.json"
    records = json.loads(ledger_path.read_text(encoding="utf-8"))["media"]
    works = {
        record["artifact_id"]: record
        for record in records
        if record["review_status"] == "original" and record["qualifying_example"]
    }
    assert len(works) == frontmatter["image_count"] >= 10
    assert {"no-kanoldt-still-life-i", "no-grosz-grey-day"} <= works.keys()
    assert any(record.get("duplicate_of") for record in records)
    assert all(record["handling"].startswith("Link only.") for record in works.values())

    result = subprocess.run(
        [sys.executable, ROOT / "scripts/audit_media.py", ledger_path],
        capture_output=True,
        check=True,
        text=True,
    )
    audit = json.loads(result.stdout)
    assert audit["qualifying_unique_artifacts"] == frontmatter["image_count"]
    groups = [set(group) for group in audit["duplicate_groups"]]
    assert {"no-grosz-grey-day-view", "no-grosz-grey-day-mannheim"} in groups
    assert not any({"no-hoech-glasses-view", "no-renger-glasses-view"} <= group for group in groups)

    entry = ROOT / "skills/aesthetic-literacy/aesthetics/new-objectivity.md"
    _, metadata, guidance = entry.read_text(encoding="utf-8").split("---", 2)
    installed = yaml.safe_load(metadata)
    assert installed["aliases"] == ["Neue Sachlichkeit", "New Objectivity", "Verism"]
    assert installed["evidence_level"] == frontmatter["evidence_level"]
    assert "## Information Structure / Interaction" in guidance
