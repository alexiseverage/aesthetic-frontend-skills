from pathlib import Path


PROFILES = Path(__file__).resolve().parents[1] / "knowledge/aesthetics"


def read_study(slug):
    profile = (PROFILES / f"{slug}.md").read_text(encoding="utf-8")
    current, marker, history = profile.partition("## Research History")
    assert marker and "2026-07-15" in history
    assert f"\n# {slug.title()}\n" in current
    assert "≥70%" not in current and "≥70%" in history
    lead, record, evidence = current.partition("## Work and Claim Record (v1)")
    assert record and "2026-11-12" in evidence
    return lead, evidence


def test_bauhaus_reader_can_trace_workshop_diversity_before_the_text_only_account():
    lead, evidence = read_study("bauhaus")
    assert "33" in lead and "Breuer" in lead and "Stölzl" in lead
    assert "2006AU9915" in evidence and "2019LJ4045" in evidence


def test_vaporwave_reader_can_distinguish_release_art_from_sampled_playback():
    lead, evidence = read_study("vaporwave")
    assert "32" in lead and "cover" in lead and "Blank Banshee" in lead
    assert "Infinite Login" in lead and "00:20" in lead
    assert "· Playable" in evidence and "· Timed" in evidence


def test_glass_reader_can_separate_visible_layering_from_a_browser_proposal():
    lead, evidence = read_study("glassmorphism")
    assert "PlantFashion" in lead and "blur" in lead
    assert "backdrop-filter" in lead and "propos" in lead.lower()
    assert "· Interactive" in evidence and "· Proposed" in evidence
