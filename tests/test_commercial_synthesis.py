"""Read the commercial graphics comparisons before their source histories (#319)."""

from pathlib import Path


PROFILES = Path(__file__).resolve().parents[1] / "knowledge/aesthetics"


def read_comparison(slug, date):
    text = (PROFILES / f"{slug}.md").read_text(encoding="utf-8")
    current, history = text.split("## Research History")
    assert date in history and "#research-updates" in history
    assert "≥70%" not in current
    if slug != "harvest-market-chalkboard":
        assert "≥70%" in history
    lead, record = current.split("## Work and Claim Record (v1)")
    return lead, record.split("\n## ", 1)[0]


def test_wisconsin_ticket_states_are_distinct_from_web_behavior():
    lead, evidence = read_comparison("lotto", "2026-06-26")
    assert "Double Triple Dollars" in lead and "Wild Cherry Crossword" in lead
    assert "Wisconsin" in lead and "unverified" in lead
    assert " 20 " in lead
    assert "2776" in evidence and "2758" in evidence
    assert "US5925440A" in evidence and "· Proposed" in evidence


def test_market_units_have_a_place_beside_the_goods_unlike_a_cafe_list():
    lead, evidence = read_comparison("harvest-market-chalkboard", "2026-08-02")
    assert "Leucate" in lead and "Kyoto" in lead and "30 g" in lead
    assert "Blue Door" in lead and "17" in lead
    assert "commons-1060586" in evidence and "commons-90024194" in evidence
    assert "BDFStooBreakfast" in evidence and "· Inferred" in evidence


def test_box_titles_can_carry_the_theme_without_an_illustrated_scene():
    lead, evidence = read_comparison("board-game-box-art", "2026-07-08")
    assert "Take Time" in lead and "Ahoy" in lead and "TEN" in lead
    assert "32" in lead and "clock" in lead
    assert "Maud Chalmel" in evidence and "TEN_Rulebook.pdf#page=2" in evidence
    assert "BG32" in evidence and "LIBELLUD_TAKETIME_BOX_LEFT_ML" in evidence


def test_themed_service_is_read_alongside_the_appropriation_critique():
    lead, evidence = read_comparison("tiki-polynesian-pop", "2026-07-08")
    assert "Mai-Kai" in lead and "1956" in lead and "2009" in lead
    assert "Pasifika" in lead and "Burke" in lead and "Kahiki" in lead
    assert "History7.png" in evidence and "commons-172014429" in evidence
    assert "abolish-the-tiki-bar" in evidence and "· Documented" in evidence
