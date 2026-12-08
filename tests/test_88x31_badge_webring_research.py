import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def test_badge_research_audits_page_context_and_playable_originals():
    result = subprocess.run(
        [
            sys.executable,
            "scripts/audit_media.py",
            "knowledge/aesthetics/88x31-badge-webring/media-ledger.json",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr or result.stdout

    audit = json.loads(result.stdout)
    assert audit["modalities"]["website"] >= 3
    assert audit["modalities"]["video"] >= 3
    assert audit["modalities"]["still"] >= 3
