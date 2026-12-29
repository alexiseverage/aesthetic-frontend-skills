"""A reader can check the change on screen separately from the account of it."""

from synthesis_reader import read_july_brief


def test_growth_is_distinct_from_a_layout_change_and_a_static_structure():
    opening, record, _ = read_july_brief("nanopunk")
    assert "nanohive" in opening and "pink" in opening
    assert "vironics" in opening and "overlap" in opening
    assert "buckminsterfullerene" in opening
    for source in ("1995320/extras/", "3700510/extras/", "Buckminsterfullerene-2D-skeletal.png"):
        assert source in record
