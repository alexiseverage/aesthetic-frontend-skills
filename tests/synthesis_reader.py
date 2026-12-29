"""Read current findings, their evidence and the dated account in order."""

from pathlib import Path


PROFILES = Path(__file__).resolve().parents[1] / "knowledge/aesthetics"


def read_sections(slug):
    text = (PROFILES / f"{slug}.md").read_text(encoding="utf-8")
    current, history = text.split("## Research History")
    assert "#research-updates" in history and "≥70%" not in current
    lead, record = current.split("## Work and Claim Record (v1)")
    return lead, record, history
