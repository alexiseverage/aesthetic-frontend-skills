"""The stationary case should be legible before the earlier frequency estimates."""

from synthesis_reader import read_corrected_study


def test_reader_can_compare_stationary_sign_table_and_chip_evidence():
    lead, record, _ = read_corrected_study("casino", "2026-06-26", "dimension-synthesis-1")
    opening = lead.split("\n## ", 2)[1].lower()
    for cue in ("sign", "table", "chip", "motion"):
        assert cue in opening
    circus = record.split("### Circus Circus")[1].split("\n### ")[0]
    assert "Circus_Circus_Hotel-Casino_sign.jpg" in circus
    assert "Circus_Circus_Hotel-Casino_sign_at_night.jpg" in circus
    assert "DelLagoCasinoBlackjackTable.jpg" in record
    assert "Spielbank_berlin_jetons.jpg" in record
    assert "20-reference" in lead and "34" in opening
