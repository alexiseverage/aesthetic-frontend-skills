"""Read current findings, their evidence and the dated account in order."""

from pathlib import Path


PROFILES = Path(__file__).resolve().parents[1] / "knowledge/aesthetics"


def read_sections(slug):
    text = (PROFILES / f"{slug}.md").read_text(encoding="utf-8")
    current, history = text.split("## Research History")
    assert "#research-updates" in history and "≥70%" not in current
    lead, record = current.split("## Work and Claim Record (v1)")
    return lead, record, history


def read_corrected_study(slug, source_date, correction_target):
    lead, record, history = read_sections(slug)
    original, updates = history.split("\n## Research Updates\n")
    assert source_date in original and "≥70%" in original
    assert "2026-12-29" in updates and f"](#{correction_target})" in updates
    return lead, record.split("\n## ", 1)[0], updates


def read_lifestyle(slug, source_date, correction_target="dimension-synthesis"):
    lead, record, _ = read_corrected_study(slug, source_date, correction_target)
    return lead, record


def synthesis_body(lead):
    opening = lead.split("\n## ", 2)[1]
    assert opening.startswith("Current Synthesis")
    return opening.partition("\n")[2]


def read_current_synthesis(slug, source_date="2026-07-15", correction_target="dimension-synthesis"):
    lead, record, updates = read_corrected_study(slug, source_date, correction_target)
    return synthesis_body(lead), record, updates


def read_july_brief(slug, correction_target="research-history"):
    opening, record, updates = read_current_synthesis(slug, "2026-07-07", correction_target)
    return opening.lower(), record, updates
