from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROFILES = ROOT / "knowledge/aesthetics"
ENTRIES = ROOT / "skills/aesthetic-literacy/aesthetics"


def test_split_flap_motion_separates_playable_observations_from_proposed_timing():
    profile = (PROFILES / "split-flap-departure-boards.md").read_text(encoding="utf-8")
    entry = (ENTRIES / "split-flap-departure-boards.md").read_text(encoding="utf-8")
    earlier_study = profile.index("## Dimension Synthesis")
    assert profile.index("## Current Synthesis — ") < earlier_study
    record = profile.split("## Work and Claim Record (v1)\n", 1)[1].split("\n## ", 1)[0]

    for claim, anchor in [
        ("selective-update", "secaucus-hoboken-display"),
        ("whole-word-unit", "shima-isobe-platform-display"),
        ("horizontal-hinge", "philadelphia-30th-street-board"),
    ]:
        row = next(line for line in record.splitlines() if f"`{claim}`" in line)
        assert "· Observed" in row and f"](#{anchor})" in row
        assert "–" in row and " s" in row, "A timed observation needs a playable interval"
        assert "#melbourne-airport-still" not in row

    still_row = next(line for line in record.splitlines() if "`settled-construction`" in line)
    assert "](#melbourne-airport-still)" in still_row and "cannot establish" in still_row
    proposal = next(line for line in record.splitlines() if "`departure-bulletin`" in line)
    assert "· Proposed" in proposal and "180 ms" in proposal
    assert "## Motion chapter" in entry and "180 ms" in entry and "proposed" in entry


def test_an_entry_can_keep_the_short_motion_dimension_without_a_detailed_chapter():
    entry = (ENTRIES / "airline-timetable-modernism.md").read_text(encoding="utf-8")
    assert "**Motion**:" in entry
    assert "## Motion chapter" not in entry
