import json
import subprocess
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "knowledge/aesthetics/pumpkin-patch-field-trip.md"
LEDGER = PROFILE.with_suffix("") / "media-ledger.json"


def test_profile_counts_the_bus_map_once_and_keeps_the_distinct_rotation_sheet():
    audit = subprocess.run(
        [sys.executable, "scripts/audit_media.py", str(LEDGER)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    result = json.loads(audit.stdout)
    frontmatter = yaml.safe_load(PROFILE.read_text().split("---", 2)[1])
    assert frontmatter["image_count"] == result["qualifying_unique_artifacts"]
    assert {"johnson-bus-original", "johnson-bus-display"} in map(set, result["duplicate_groups"])
    assert {"griffin-map", "griffin-rotation"} <= set(result["dimension_support"]["spatial"])
