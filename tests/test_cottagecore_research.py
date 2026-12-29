"""Readers can compare tagged quilting projects without counting gardens as makers."""

from synthesis_reader import read_sections


def test_cottagecore_palette_comparison_precedes_the_vocabulary_study():
    lead, record, history = read_sections("cottagecore")
    opening = lead.split("\n## ", 2)[1].lower()
    assert "quilt" in opening and "muted" in opening and "bright" in opening
    assert "keukenhof" in opening and "22" in lead
    for source in ("109834776831161425", "794423617739737051", "Keukenhof_Tulip_Gardens_2"):
        assert source in record
    assert "≥70%" in history and "commons-149232648" in history
    assert "2026-07-15" in history and "2026-11-12" in history


def test_separate_post_captions_resolve_under_the_work_they_describe():
    _, record, _ = read_sections("cottagecore")
    for work in record.split("\n### "):
        for line in work.splitlines():
            if " · Still." in line and "`fed-" in line:
                post = line.split("`")[1].rsplit("-", 1)[0]
                assert f"`{post}-caption` · Source text." in work, post

    batting = next(line for line in record.splitlines() if "batting" in line)
    assert "`fed-110753327571537490-caption`" in batting
    chart = next(line for line in record.splitlines() if "Allison Mitchell" in line)
    assert "`fed-112435555216008989-1` · Still" in chart
    basket = record.split("### Cut flower basket")[1].split("\n### ")[0]
    assert "unresolved" in basket.lower() and "exclusion" in basket


def test_garden_photographs_are_distinct_from_the_growers_account():
    _, record, _ = read_sections("cottagecore")
    claims = record.split("### Claims")[1].splitlines()
    garden = next(row for row in claims if "`garden` · Observed" in row)
    assert "`keukenhof-2-full`" in garden and "`fed-117611384978721987-1`" in garden
    assert "-caption" not in garden
    assert any(
        "· Documented" in row and "`fed-117611384978721987-caption`" in row
        for row in claims
    )
