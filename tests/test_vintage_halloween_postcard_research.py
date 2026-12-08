"""Check that the public postcard profile counts card designs, not scans."""

import json
from pathlib import Path
import subprocess
import sys

import yaml


ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "knowledge/aesthetics/vintage-halloween-postcard.md"
LEDGER = PROFILE.with_suffix("") / "media-ledger.json"


def test_postcard_audit_counts_printed_designs_once():
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts/audit_media.py"), str(LEDGER)],
        capture_output=True,
        check=False,
        text=True,
    )
    audit = json.loads(result.stdout)
    assert result.returncode == 0, audit
    frontmatter = yaml.safe_load(PROFILE.read_text(encoding="utf-8").split("---", 2)[1])
    assert audit["qualifying_unique_artifacts"] == frontmatter["image_count"]
    groups = [set(views) for views in audit["duplicate_groups"]]
    assert {"thf-lantern-front", "thf-lantern-verso"} in groups
    assert {"nypl-flying-broom-front", "tuckdb-flying-broom-impression"} in groups
    assert not any({"newberry-hijk-front", "newberry-kqo2-front"} <= group for group in groups)
