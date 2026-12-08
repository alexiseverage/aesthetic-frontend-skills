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
