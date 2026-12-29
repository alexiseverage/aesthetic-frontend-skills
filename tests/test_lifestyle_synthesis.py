"""Read the contemporary lifestyle comparisons before their July source packets (#303)."""

from synthesis_reader import read_sections


def read_comparison(slug):
    lead, record, history = read_sections(slug)
    assert "2026-07-08" in history and "≥70%" in history
    updates = history.split("## Research Updates")[1]
    assert "2026-12-29" in updates and "(#dimension-synthesis)" in updates
    return lead, record.split("\n## ", 1)[0]


def test_ballet_layers_connect_the_grey_jumper_to_the_pink_wrap():
    lead, record = read_comparison("balletcore")
    assert "Capezio" in lead and "RubiaWear" in lead and "grey" in lead
    assert "31" in lead and "Mendoza" in lead and "2022" in lead
    assert "BA01" in record and "11381_pnk_1" in record
    assert "BA32" in record and "5365_websize" in record
    assert "ballerinas-on-balletcore" in record and "2023" in record


def test_chalet_display_and_gown_reveal_allow_a_lighter_gingham_variant():
    lead, record = read_comparison("barbiecore")
    assert "chalet" in lead and "gingham" in lead and "boots" in lead
    assert "35" in lead and "1959" in lead and "2022" in lead
    assert "BB12" in record and "jfy51" in record
    assert "BB15" in record and "hbx96" in record and "Robert Best" in record
    assert "BB23" in record and "hpj96" in record and "Kyaw-Merschon" in record


def test_hosting_objects_and_rust_linen_are_distinct_from_the_trend_name():
    lead, record = read_comparison("coastal-grandmother")
    assert "31" in lead and "rust" in lead and "bowl" in lead
    assert "2003" in lead and "2022" in lead and "Nicoleta" in lead
    assert "jk-7388066218157" in record and "sedona-handtowel.png" in record
    assert "POT_767_ALT" in record and "hand-thrown" in record
    assert "Grimes" in record and "Scharkey" in record
