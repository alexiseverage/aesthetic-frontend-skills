"""Check the dimension names readers see against the named findings in research."""

import re
from pathlib import Path

import pytest

from scripts.validation_common import RESEARCH_EXEMPTIONS

ROOT = Path(__file__).resolve().parents[1]
ENTRIES = ROOT / "skills/aesthetic-literacy/aesthetics"
PROFILES = ROOT / "knowledge/aesthetics"


def passages(entry):
    profile = entry.read_text().partition("## 7-Dimension Profile\n")[2].partition("\n## ")[0]
    return dict(re.findall(r"^\*\*(Motion|Spatial)\*\*: (.+)$", profile, re.M))


def dimension_tables(profile):
    # Compare rows within a single table. Historical and revised accounts can coexist.
    for table in re.findall(r"^(?:\|.*(?:\n|$))+", profile.read_text(), re.M):
        rows = {}
        for line in table.splitlines():
            label, *cells = (value.strip() for value in line.strip("|").split("|"))
            rows[label] = cells
        if "Motion" in rows and "Spatial" in rows:
            yield rows


@pytest.mark.parametrize("slug, layout, feedback, limit", [
    ("bauhaus", "Asymmetric information groups", "immediate state changes",
     "No historical assembly speed or easing is established"),
    ("chinoiserie", "edges and preserve open reserves", "Optional interface transitions",
     "No ceremonial reveal, parallax speed or drifting branch timing was measured"),
], ids=["bauhaus", "chinoiserie"])
def test_layout_and_feedback_follow_the_named_research_findings(slug, layout, feedback, limit):
    installed = passages(ENTRIES / f"{slug}.md")
    tables = dimension_tables(PROFILES / f"{slug}.md")
    findings, = [table for table in tables if "Finding" in table.get("Dimension", [])]
    column = findings["Dimension"].index("Finding")
    assert installed == {name: findings[name][column] for name in ("Motion", "Spatial")}
    assert layout in installed["Spatial"]
    assert feedback in installed["Motion"]
    assert limit in installed["Motion"]


def test_review_verbatim_motion_spatial_inversions():
    suspects = []
    for profile in PROFILES.glob("*.md"):
        if profile.stem in RESEARCH_EXEMPTIONS:
            continue
        entry = ENTRIES / profile.name
        if not entry.exists():
            continue
        installed = passages(entry)
        if len(installed) != 2 or installed["Motion"] == installed["Spatial"]:
            continue
        for rows in dimension_tables(profile):
            if installed["Motion"] in rows["Spatial"] and installed["Spatial"] in rows["Motion"]:
                suspects.append(profile.name)
                break
    assert not suspects, f"Review possible verbatim Motion/Spatial swaps in {sorted(suspects)}"
