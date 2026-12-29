"""Follow the four postwar and machine-age comparisons into dated evidence (#312)."""

import re

from synthesis_reader import read_current_synthesis


def test_swiss_programme_logic_survives_both_rotation_and_the_photographic_crop():
    lead, record, updates = read_current_synthesis("swiss-international")
    assert "Beethoven" in lead and "Giselle" in lead and re.search(r"\b28\b", lead)
    assert "ng-1955a" in record and "1955a.jpg" in record
    assert "ng-1955b" in record and "1955b.jpg" in record
    assert "agi-giselle" in record and "Hofmann" in record
    assert re.search(r"\b34\b", updates) and "programme" in updates


def test_streamline_readers_can_check_the_chair_material_against_the_museum():
    lead, record, updates = read_current_synthesis("streamline-moderne")
    assert "Silver Jubilee" in lead and "blender" in lead and "Airline" in lead
    assert "vam-O58656" in record and "vam-o58656" in record
    assert "2006AU4432" in record and "Teichman" in record
    assert "1939" in record and "1934" in record
    assert "leather" in updates and "vinyl" in updates and re.search(r"\b31\b", updates)
    construction = " ".join(
        row.lower() for row in record.splitlines()
        if "· Documented" in row and "`airline-record`" in row
    )
    assert "plywood" in construction and "seat" in construction and "upright" in construction
    assert "mortise" in construction and "tenon" in construction
    assert "side" in updates.lower() and "laminat" in updates.lower()


def test_atomic_poster_and_portable_tv_stay_distinct_from_the_tree_lighting_sample():
    lead, record, updates = read_current_synthesis("atomic-age")
    assert "Nitsche" in lead and "RCA" in lead and "Tri-Lite" in lead
    assert re.search(r"\b30\b", lead) and re.search(r"\b32\b", lead)
    assert re.search(r"\b27\b", lead) and "Wisconsin" in lead
    assert "aa-30" in record and "Condell" in record
    assert "aa-19" in record and "John Eckland" in record
    assert "evergleam-color-wheel" in record and "whs-trilite" in record
    assert "2005.165.1.1A-C" in record and re.search(r"\b62\b", updates)


def test_brutalist_readers_can_separate_the_frame_from_the_skin_and_later_web_use():
    lead, record, updates = read_current_synthesis(
        "brutalism", correction_target="earlier-dimension-synthesis-2026-07-15"
    )
    assert "Weaver" in lead and "Chatham" in lead and re.search(r"\b28\b", lead)
    assert "precast" in lead and "web" in lead.lower()
    assert "commons-155954015" in record and "Bubgar" in record and "Breuer" in record
    assert "commons-177748951" in record and "OathOn" in record
    assert "Ashley-Smith" in record and "02443" in record
    assert "2014" in record and "2025" in record
    assert re.search(r"\b28\b", updates) and "brick" in updates
