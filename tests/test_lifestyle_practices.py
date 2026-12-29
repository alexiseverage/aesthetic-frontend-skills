"""Find a practice, its exception and the scope of the evidence before early estimates (#305)."""

from synthesis_reader import read_sections


def read_practice(slug):
    lead, record, history = read_sections(slug)
    assert "2026-07" in history and "≥70%" in history
    updates = history.split("## Research Updates")[-1]
    assert "2026-12-29" in updates and "](#" in updates
    return lead, record.split("\n## ", 1)[0]


def test_commonplace_book_predates_online_study_and_the_named_exterior():
    lead, record = read_practice("dark-academia")
    assert "Tumblr" in lead and "2014" in lead and "13" in lead
    assert "commonplace" in lead and "Elisa Theresa" in lead and "blue" in lead
    assert "commons-11825444" in record and "Osborn b205" in record
    assert "commons-94264929" in record and "2019" in record and "2020" in record
    assert "Adriaansen" in record and "iph-2022-2047" in record


def test_gear_features_survive_a_plain_shell_and_wearers_differ_on_use():
    lead, record = read_practice("gorpcore")
    assert "Losdos" in lead and "Beta" in lead and "navy" in lead
    assert "32" in lead and "Chen" in lead and "Jones" in lead
    assert "cotopaxi-7958380544061" in record and "AzureandAster" in record
    assert "arcteryx-beta" in record and "Black-Sapphire" in record
    assert "2017" in record and "Crossley" in record and "2023" in record


def test_repeating_edges_link_the_map_skirt_to_a_narrower_gold_palette():
    lead, record = read_practice("maximalism")
    assert "map" in lead and "gold" in lead and "cushion" in lead
    assert "Gucci" in lead and "22" in lead and "30" in lead
    assert "gucci-vogue-ss2016" in record and "Milligan" in record
    assert "gucci-fw17-look-65" in record and "065-imaxtree" in record
    assert "gucci-decor-0" in record and "DiaryHeroArticle_Decor" in record
