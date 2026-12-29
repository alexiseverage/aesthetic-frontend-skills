"""Read the four digital comparisons before the dated source packets (#309)."""

import re

from synthesis_reader import read_corrected_study


def read_digital(slug):
    lead, record, updates = read_corrected_study(slug, "2026-07-15", "dimension-synthesis")
    opening = lead.split("\n## ", 2)[1]
    assert opening.startswith("Current Synthesis")
    return opening.partition("\n")[2], record, updates


def test_outrun_emphasis_keeps_the_rainy_cover_separate_from_game_playback():
    lead, record, updates = read_digital("synthwave")
    assert "Outrun" in lead and "2012" in lead and "2017" in lead
    assert "rain" in lead and "grid" in lead and "three trailers" in lead
    assert "sy-34" in record and "a2758942870" in record
    assert "David Legnon" in record and "a3444055909" in record
    assert "sy-38" in record and "neondrivegame.com" in record
    assert "27" in updates and "grid" in updates


def test_glitch_process_distinguishes_the_print_format_and_decoded_loop():
    lead, record, updates = read_digital("glitch")
    assert "Temkin" in lead and "Menkman" in lead and "Stearns" in lead
    assert "1965" in lead and "three GIFs" in lead and "Chrome" in lead
    assert "gl-01" in record and "glitchometry_20.jpg" in record
    assert "gl-32" in record and "Bascii.png" in record
    assert "gl-30" in record and "38712577055" in record
    assert "· Measured · Timed" in record and "180 ms" in record
    assert "gl-30" in updates and "27" in updates


def test_calculator_keys_transfer_the_layout_but_only_a_live_task_shows_response():
    lead, record, updates = read_digital("skeuomorphism")
    assert "Panther" in lead and "Workbench" in lead and "Designcember" in lead
    assert re.search(r"\b33\b", lead)
    assert "2 + 2" in lead
    assert "SK01" in record and "Ian Young" in record
    assert "SK03" in record and "Jonathan Westin" in record
    assert "SK36" in record and "· Interactive" in record
    assert "204×271" in updates and "SK01" in updates


def test_aero_calendar_and_utility_predate_the_name_and_live_revival():
    lead, record, updates = read_digital("frutiger-aero")
    assert "Songsmith" in lead and "calendar" in lead
    assert re.search(r"\b33\b", lead)
    assert "2009" in lead and "2018" in lead and "revival" in lead
    assert "FA01" in record and "FA14" in record and "Gazze" in record
    assert "Sofi Xian" in record and "Froyo Tam" in record
    assert "FA36" in record and "· Interactive" in record
    assert "FA01" in updates and "sliders" in updates
