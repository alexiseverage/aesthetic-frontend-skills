"""Read the current material comparisons before the July estimates (#311)."""

import re

from synthesis_reader import read_corrected_study


def read_ornament(slug):
    lead, record, updates = read_corrected_study(slug, "2026-07-15", "dimension-synthesis")
    opening = lead.split("\n## ", 2)[1]
    assert opening.startswith("Current Synthesis")
    summary = opening.partition("\n")[2]
    assert re.search(r"\b30\b", summary)
    return summary, record, updates


def test_deco_repetition_crosses_colorways_and_storage():
    lead, record, _ = read_ornament("art-deco")
    assert "Martine" in lead and "Frankl" in lead
    assert "1925" in lead and "1960s" in lead
    assert "AD01" in record and "2006AL1420" in record
    assert "AD22" in record and "151371" in record and "7faa3158" in record


def test_nouveau_frame_can_be_a_curve_or_a_rectangle():
    lead, record, _ = read_ornament("art-nouveau")
    assert "Bruant" in lead and "Majorelle" in lead and "Hoffmann" in lead
    assert "Modernisme" in lead and re.search(r"\b20\b", lead)
    assert "AN01" in record and "E.226-1921" in record
    assert "AN02" in record and "1999-1-to-4-1900" in record
    assert "AN07" in record and "M.40-1972" in record and "vs-10" in record


def test_workshop_credits_and_ticket_process_correct_a_woodcut_reading():
    lead, record, updates = read_ornament("arts-and-crafts")
    assert "Webb" in lead and "Trellis" in lead and "Crane" in lead
    assert "1887" in lead and "Morris" in lead
    assert "ac-01" in record and "John Garrett and Son" in record
    assert "ac-16" in record and "Jeffrey" in record and "1862" in record and "1864" in record
    assert "ac-02" in record and "O1024286" in record and "2006AC9526" in record
    assert "woodcut" in updates and "process engraving" in updates


def test_secession_exhibition_dates_and_workshop_neighbors_remain_distinct():
    lead, record, updates = read_ornament("vienna-secession")
    assert "Roller" in lead and "1897" in lead and "Wiener Werkstätte" in lead
    assert "Hoffmann" in lead and "Moser" in lead
    assert "vs-01" in record and "2006AU3151" in record and "digital_archive_exhibition/36" in record
    assert "vs-10" in record and "M.40-1972" in record and "AN07" in record
    assert "vs-31" in record and "Jorit Aust" in record and "1898" in record
    assert "1902" in updates and "1903" in updates and "vs-01" in updates


def test_plain_chair_has_a_qualified_attribution_and_a_production_range():
    lead, record, _ = read_ornament("arts-and-crafts")
    assert "Sussex" in lead and "ac-26" in record and "G55-Sussex" in record
    assert "1869" in record and "1920s" in record and re.search(r"likely|probably", record)
