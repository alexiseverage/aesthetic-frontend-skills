"""Verify that the public Y2K research can be audited against its linked works."""

import json
import subprocess
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "knowledge/aesthetics/y2k.md"
LEDGER = PROFILE.with_suffix("") / "media-ledger.json"


def test_y2k_cites_both_period_and_revival_works_with_one_audited_count():
    profile = PROFILE.read_text(encoding="utf-8")
    assert "[media ledger](y2k/media-ledger.json)" in profile
    assert profile.index("## Current Synthesis") < profile.index("## Research Updates")

    result = subprocess.check_output(
        [sys.executable, "scripts/audit_media.py", str(LEDGER)],
        cwd=ROOT,
        text=True,
    )
    audit = json.loads(result)
    metadata = yaml.safe_load(profile.split("---", 2)[1])
    assert audit["floor_met"]
    assert audit["qualifying_unique_artifacts"] == metadata["image_count"]

    records = json.loads(LEDGER.read_text(encoding="utf-8"))["media"]
    excluded = {record["record_id"] for record in audit["excluded_records"]}
    for era in ("period", "revival"):
        eligible = [record for record in records
                    if record["era"] == era and record["record_id"] not in excluded]
        assert len({record["creator"] for record in eligible}) >= 2
        assert any(record["media_url"] in profile for record in eligible)
