import json
from pathlib import Path
import subprocess
import sys

import yaml


ROOT = Path(__file__).resolve().parents[1]
RESEARCH = Path("knowledge/aesthetics")


def test_decora_public_validators_accept_audited_decora_media():
    profile = RESEARCH / "decora-kei.md"
    ledger = RESEARCH / "decora-kei/media-ledger.json"
    audit = subprocess.run(
        [sys.executable, "scripts/audit_media.py", str(ledger)],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert audit.returncode == 0, audit.stdout + audit.stderr
    result = json.loads(audit.stdout)
    record = yaml.safe_load((ROOT / profile).read_text().split("---", 2)[1])
    assert record["image_count"] == result["qualifying_unique_artifacts"]
    assert len(result["source_domains"]) >= 3

    validate = subprocess.run(
        [sys.executable, "scripts/validate_profile.py", "--require-authoring-format", str(profile)],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert validate.returncode == 0, validate.stdout + validate.stderr
