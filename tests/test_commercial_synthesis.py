"""Read the commercial graphics comparisons before their source histories (#319)."""

import json

from scripts.audit_media import audit
from scripts.validation_common import parse_frontmatter
from synthesis_reader import PROFILES, read_sections


def read_comparison(slug, date):
    lead, claims, history = read_sections(slug)
    assert date in history
    if slug != "harvest-market-chalkboard":
        assert "≥70%" in history
    return lead, claims.split("\n## ", 1)[0]


def test_wisconsin_ticket_states_are_distinct_from_web_behavior():
    lead, evidence = read_comparison("lotto", "2026-06-26")
    assert "Double Triple Dollars" in lead and "Wild Cherry Crossword" in lead
    assert "Wisconsin" in lead and "unverified" in lead
    assert " 20 " in lead
    assert "2776" in evidence and "2758" in evidence
    assert "US5925440A" in evidence
    demo = next(line for line in evidence.splitlines() if "`demo`" in line)
    assert "`cherry-covered`" in demo and "`cherry-open`" in demo
    assert "· Proposed" in demo and "keyboard" in demo
    editions = next(line for line in evidence.splitlines() if "`editions`" in line)
    assert "· Documented" in editions and "`wi-2768-rules`" in editions
    confidence = editions.split("|")[3]
    assert "High" in confidence and "issuer" in confidence and "only the pea" in confidence.lower()


def test_lotto_counts_distinct_issuer_designs_and_preserves_the_june_gap():
    lead, record, _ = read_sections("lotto")
    profile, _ = parse_frontmatter(lead)
    ledger = json.loads((PROFILES / "lotto/media-ledger.json").read_text())
    result = audit(ledger)
    assert not result["errors"]
    assert result["source_domains"] == {
        "wilottery.com": 15, "www.sceducationlottery.com": 9, "www.ohiolottery.com": 11,
    }
    assert profile["image_count"] == result["qualifying_unique_artifacts"] == 35
    assert result["full_media_records"] == 50
    assert result["duplicate_versions"] == 10
    assert result["unresolved_records"] == 4
    assert profile["evidence_level"] == "standard"
    for view in ledger["media"]:
        if view["review_status"] == "original" and view["detail_legible"]:
            assert f"`{view['record_id']}` · Still" in record
            assert view["media_url"] in record
    assert {"sc-1666-covered", "sc-1666-open", "sc-1723-covered"} in [
        set(group) for group in result["duplicate_groups"]
    ]
    limitation = profile["evidence_limitations"]
    assert "20" in limitation and "unverified" in limitation and "Wisconsin" in limitation
    review = json.loads((PROFILES / "lotto/research-disposition.json").read_text())
    assert review["disposition"] == "documented-limitation"
    assert "June" in review["remaining_work"]
    assert "e8404a9cf9bd8221dfdab6adb59d9a8b10b425a1/knowledge/aesthetics/lotto.md" in record
    assert "e5d319b0eb09c13efe2ba3569a4ca8b458875b5e/knowledge/aesthetics/lotto.md" in record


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


def test_november_source_summaries_link_to_the_game_production_correction():
    for slug in ("harvest-market-chalkboard", "tiki-polynesian-pop"):
        _, record, history = read_sections(slug)
        summary = next(line for line in record.splitlines() if "game production" in line)
        assert "(#research-updates)" in summary
        updates = history.split("## Research Updates")[1]
        assert "2026-12-29" in updates and "game production" in updates


def test_tiki_type_row_scopes_lettering_to_the_sign_and_vessel():
    _, record, _ = read_sections("tiki-polynesian-pop")
    row = next(line for line in record.splitlines() if line.startswith("| Type |"))
    assert "(#research-updates)" in row
    assert "(#san-francisco-bar)" in row and "(#kahiki-fireplace-mug)" in row
