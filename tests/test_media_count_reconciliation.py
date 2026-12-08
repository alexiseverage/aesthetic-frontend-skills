import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def audit_ledger(slug):
    result = subprocess.run(
        [
            sys.executable,
            "scripts/audit_media.py",
            f"knowledge/aesthetics/{slug}/media-ledger.json",
        ],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)


def test_reproductions_of_the_same_illustration_are_grouped_across_pages():
    result = audit_ledger("otherworld-domestic")
    assert {"riddell-family", "riddell-title", "riddell-cover"} in [
        set(group) for group in result["duplicate_groups"]
    ]
