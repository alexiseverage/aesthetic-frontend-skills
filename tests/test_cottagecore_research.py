"""Readers can compare tagged quilting projects without counting gardens as makers."""

from synthesis_reader import read_sections


def test_cottagecore_palette_comparison_precedes_the_vocabulary_study():
    lead, record, history = read_sections("cottagecore")
    opening = lead.split("\n## ", 2)[1].lower()
    assert "quilt" in opening and "muted" in opening and "bright" in opening
    assert "keukenhof" in opening and "22" in lead
    for source in ("109834776831161425", "794423617739737051", "Keukenhof_Tulip_Gardens_2"):
        assert source in record
    assert "≥70%" in history and "commons-149232648" in history
    assert "2026-07-15" in history and "2026-11-12" in history
