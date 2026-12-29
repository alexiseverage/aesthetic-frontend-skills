"""Trace the departure from a period machine and a neighboring invention."""

from synthesis_reader import read_sections


def test_reader_can_compare_the_same_part_across_machine_designs():
    lead, record, history = read_sections("dieselpunk")
    opening = lead.split("\n## ", 2)[1].lower()
    assert "americans all" in opening and "track" in opening
    assert "mastadon" in opening and "leg" in opening
    assert "sherman" in opening and "grasmere" in opening
    for source in ("513802.jpg", "soviet-mastadon-heavy-walker", "m4a9-t-sherman", "the-grasmere-commission"):
        assert source in record
    assert "2026-07-07" in history and "≥70%" in history
