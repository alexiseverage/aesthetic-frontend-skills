import json
import subprocess
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "knowledge/aesthetics/high-tech-architecture.md"
LEDGER = PROFILE.with_suffix("") / "media-ledger.json"


def test_building_service_and_structure_views_count_by_work():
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
    assert any(
        {"pompidou-services", "pompidou-section"} <= set(group)
        for group in result["duplicate_groups"]
    )
    assert {"pompidou", "lloyds", "sainsbury-centre"} <= set(result["dimension_support"]["spatial"])
