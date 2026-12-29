"""Trace the departure from a period machine and a neighboring invention."""

from synthesis_reader import read_july_brief


def test_reader_can_compare_the_same_part_across_machine_designs():
    opening, record, _ = read_july_brief("dieselpunk")
    assert "americans all" in opening and "track" in opening
    assert "mastadon" in opening and "leg" in opening
    assert "sherman" in opening and "grasmere" in opening
    for source in ("513802.jpg", "soviet-mastadon-heavy-walker", "m4a9-t-sherman", "the-grasmere-commission"):
        assert source in record
