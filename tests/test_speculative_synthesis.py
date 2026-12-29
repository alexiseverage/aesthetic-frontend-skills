"""Reading order and source paths in the speculative robotics reviews (#317)."""

from pathlib import Path


PROFILES = Path(__file__).resolve().parents[1] / "knowledge/aesthetics"


def read_study(slug):
    text = (PROFILES / f"{slug}.md").read_text(encoding="utf-8")
    current, history = text.split("## Research History")
    assert "≥70%" not in current and "≥70%" in history
    assert "2026-07-07" in history and "#research-updates" in history
    lead, evidence = current.split("## Work and Claim Record (v1)")
    assert "2026-11-12" in evidence
    return lead, evidence


def test_removable_media_can_be_traced_to_a_prop_apart_from_real_hardware():
    lead, evidence = read_study("cassette-futurism")
    assert "Cobb" in lead and "cartridge" in lead and "terminal" in lead
    assert "RA-164-on-Crew_Data_Stick" in evidence and "VT640-1.jpg" in evidence
    assert "· Inferred" in evidence


def test_interface_claims_are_scoped_to_the_game_and_its_creators():
    lead, evidence = read_study("cyberpunk")
    assert "2077" in lead and "Rigley" in lead and "21" in lead
    assert "Uzarowska" in lead and "Andrews" in lead and "Gonzalez" in lead
    assert "mfr-cyberpunk-2077-0025.jpg" in evidence and "· Observed" in evidence


def test_scale_comparison_has_a_counterexample_and_separate_playback_evidence():
    lead, evidence = read_study("mecha-kaiju")
    assert "aircraft" in lead and "Gundam" in lead and "Shin Godzilla" in lead
    assert "mk-07" in evidence and "mk-14" in evidence and "mk-22" in evidence
    assert "· Playable" in evidence and "· Timed" in evidence
