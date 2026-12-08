import json
from pathlib import Path
import subprocess
import sys

import pytest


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


@pytest.mark.parametrize(
    ("slug", "works"),
    [
        ("early-desktop-calling", 13),
        ("kigumi-timber-joinery", 23),
        ("otherworld-domestic", 30),
        ("wax-crayon-frottage", 26),
    ],
)
def test_published_ledger_counts_works_even_when_they_share_a_pdf_page(slug, works):
    result = audit_ledger(slug)
    assert result["errors"] == []
    assert result["qualifying_unique_artifacts"] == works


@pytest.mark.parametrize("invalid_link", [["riddell-family"], {"record": "riddell-family"}])
def test_malformed_duplicate_link_is_reported_without_aborting_the_audit(tmp_path, invalid_link):
    ledger = json.loads((ROOT / "knowledge/aesthetics/otherworld-domestic/media-ledger.json").read_text())
    duplicate = next(record for record in ledger["media"] if record["review_status"] == "duplicate")
    duplicate["duplicate_of"] = invalid_link
    ledger_path = tmp_path / "media-ledger.json"
    ledger_path.write_text(json.dumps(ledger))

    result = subprocess.run(
        [sys.executable, "scripts/audit_media.py", str(ledger_path)],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 1, result.stdout + result.stderr
    assert result.stdout, result.stderr
    report = json.loads(result.stdout)
    assert f"{duplicate['record_id']}: duplicate_of must refer to an original, nongenerated record" in report["errors"]
    assert report["qualifying_unique_artifacts"] == 30
