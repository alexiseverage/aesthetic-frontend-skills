"""Trace historical ornament and film claims to the right media (#313)."""

import re

from synthesis_reader import read_current_synthesis, read_sections, synthesis_body


def test_chinoiserie_preserves_manufacture_and_critical_context_across_media():
    lead, record, updates = read_current_synthesis("chinoiserie", "2026-07-08")
    assert "Meissen" in lead and "cotton" in lead and "export" in lead
    assert "32" in lead and "stereotypes" in lead
    assert "cma-99563" in record and "1919.186" in record
    assert "aic-57141" in record and "Canot" in record and "Oberkampf" in record
    assert "Shenstone" in record and "Monstrous Beauty" in record
    assert "13" in updates and "32" in updates


def test_gothic_revival_locates_the_armchair_and_separates_the_two_pugins():
    lead, record, updates = read_current_synthesis("gothic-revival", "2026-07-08", "dimension-synthesis-1")
    assert "Wyatt" in lead and "Edward" in lead and "Greek" in lead
    assert "36" in lead and "40" in lead
    assert "VA-O58190" in record and "W.151-1978" in record and "2006AU5805" in record
    assert "MET-208192" in record and "Minton" in record and "1994.371" in record
    assert "MET-208131" in record and "1993.134" in record
    assert "Wyatt" in updates and "40" in updates


def test_caligari_advertising_and_set_still_do_not_supply_playback_evidence():
    lead, evidence, history = read_sections("german-expressionist-horror")
    record = evidence.split("\n## ", 1)[0]
    lead = synthesis_body(lead)
    assert "Marmorhaus" in lead and "Meyer" in lead and "Goldwyn" in lead
    assert "16" in lead and "Nosferatu" in lead
    assert "german-expressionist-horror-lacma-caligari-set" in record and "M82_287_1e" in record
    assert "commons-119531649" in record and "commons-59458595" in record
    assert "nosferatu-film-1922" in record and "2006" in record and "paused" in record
    playback = re.search(r"`([a-z0-9-]+)` · Playable", record)
    assert playback and "00:04" in record and "00:31" in record
    timed = [row for row in record.splitlines() if "· Observed · Timed" in row]
    assert timed and all(f"`{playback[1]}`" in row for row in timed)
    original, updates = history.split("\n## Research Updates\n")
    assert "2026-08-02" in original and "≥70%" not in original
    assert "2026-12-29" in updates and "](#earlier-dimension-synthesis-2026-08-02)" in updates
    assert "](#exclusions-and-remaining-access-gaps)" in updates
    assert "01:26:12" in updates and "paused" in updates
    assert all("01:26:12" not in row for row in timed)
