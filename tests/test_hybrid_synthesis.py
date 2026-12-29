"""Find material, mark, lighting and social evidence before historical bands (#310)."""

import re

from synthesis_reader import read_corrected_study


def read_hybrid(slug, source_date, target):
    lead, record, updates = read_corrected_study(slug, source_date, target)
    opening = lead.split("\n## ", 2)[1]
    assert opening.startswith("Current Synthesis")
    return opening.partition("\n")[2], record, updates


def test_clay_depth_survives_a_dark_field():
    lead, record, updates = read_hybrid("claymorphism", "2026-07-15", "dimension-synthesis")
    assert "Milan" in lead and "Marcuz" in lead and re.search(r"\b31\b", lead)
    assert "cl-30" in record and "35168963" in record
    assert "cl-04" in record and "34961945" in record
    assert "Malewicz" in record and "Pitch" in record
    assert "#analysis" in updates and "#image-descriptions" in updates


def test_same_surface_relief_and_state_feedback_have_different_evidence():
    lead, record, updates = read_hybrid("neumorphism", "2026-07-15", "dimension-synthesis")
    assert "Omnimote" in lead and "Pressed" in lead and "Themesberg" in lead
    assert re.search(r"\b28\b", lead) and re.search(r"\b31\b", lead)
    assert "dribbble-25572938" in record and "20629782" in record
    assert "live-neo-generator" in record and "live-neo-themesberg" in record
    assert "Kelley" in record and "focus" in record and "contrast" in record
    assert "#image-descriptions" in updates


def test_body_placement_and_interview_accounts_remain_distinct():
    lead, record, updates = read_hybrid("cybersigilism", "2026-07-08", "july-dimension-synthesis")
    assert "Durbin" in lead and "Rose" in lead and "0p4qu3" in lead
    assert re.search(r"\b42\b", lead) and re.search(r"\b51\b", lead) and "Dazed" in lead
    assert "CS-1899901" in record and "89c786a4" in record
    assert "CS-1881693" in record and "46ed5d84" in record
    assert "DZ-1396079" in record and "1396079.jpg" in record
    assert "Aingelblood" in record and "Baltzer-Jaray" in record
    assert "#july-image-descriptions" in updates


def test_distributor_cover_and_trailer_belong_to_one_series_and_daylight_to_the_synopsis():
    lead, record, updates = read_hybrid("scandi-noir", "2026-07-08", "dimension-synthesis")
    assert "Trom" in lead and "Insomnia" in lead and re.search(r"\b29\b", lead) and "MHz" in lead
    assert "SN17" in record and "SN33" in record and "TTROMM" in record
    assert "VCoDCjslBSo" in record and "2026-11-12" in record
    assert "SN30" in record and "insomnia_1.jpg" in record and "midnight sun" in record
    assert "#analysis" in updates and "#image-descriptions" in updates


def test_solarpunk_connects_shared_work_to_technology_without_counting_every_cover():
    lead, record, updates = read_hybrid("solarpunk", "2026-07-15", "dimension-synthesis")
    assert "Ona Abram Gil" in lead and "Commando Jugendstil" in lead and "Antonelli" in lead
    assert re.search(r"\b28\b", lead) and re.search(r"\b39\b", lead) and re.search(r"\b40\b", lead)
    assert "SP31" in record and "issue-8/" in record
    assert "SP04" in record and "Vignetta_SP_08" in record
    assert "SP23" in record and "Issue-17-Cover.jpg" in record
    assert "2008" in record and "2014" in record and "Flynn" in record
    assert "#full-media-observations" in updates and "#historical--origin-notes" in updates
