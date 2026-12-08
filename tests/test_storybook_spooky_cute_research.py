import json
import subprocess
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
PROFILE = Path("knowledge/aesthetics/storybook-spooky-cute.md")
LEDGER = PROFILE.with_suffix("") / "media-ledger.json"


def test_storybook_spooky_cute_profile_reports_the_audited_edition_count():
    audit = subprocess.run(
        [sys.executable, "scripts/audit_media.py", str(LEDGER)],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert audit.returncode == 0, audit.stdout + audit.stderr
    result = json.loads(audit.stdout)
    metadata = yaml.safe_load((ROOT / PROFILE).read_text().split("---", 2)[1])
    assert metadata["image_count"] == result["qualifying_unique_artifacts"]
    assert len(result["source_domains"]) >= 3

    strict = subprocess.run(
        [sys.executable, "scripts/validate_profile.py", "--require-authoring-format", str(PROFILE)],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert strict.returncode == 0, strict.stdout + strict.stderr
