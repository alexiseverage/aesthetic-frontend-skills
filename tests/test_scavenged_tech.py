"""Readers can trace a repair and its counterexample back to the makers."""

from synthesis_reader import read_sections


def test_reader_can_compare_a_substitution_with_intact_hardware_before_the_july_estimates():
    lead, record, history = read_sections("post-apocalyptic-scavenged-tech")
    finding = lead.split("\n## ", 2)[1].lower()
    assert "repair" in finding and "intact" in finding
    assert "strap" in finding and "pip-boy" in finding
    assert "cosplay-guide-ellie.pdf#page=9" in record
    assert "thewandcompany.com/fallout-pip-boy/" in record
    assert "· Inferred" in record and "· Documented" in record
    assert "2026-07-07" in history and "≥70%" in history
    assert "2026-12-29" in history and "#dimension-synthesis-1" in history
