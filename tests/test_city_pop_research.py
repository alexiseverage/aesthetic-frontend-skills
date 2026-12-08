from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_city_pop_reader_gets_the_artifact_based_account_before_research_history():
    profile = (ROOT / "knowledge/aesthetics/city-pop.md").read_text(encoding="utf-8")
    entry = (ROOT / "skills/aesthetic-literacy/aesthetics/city-pop.md").read_text(encoding="utf-8")

    current, marker, history = profile.partition("## Research History")
    assert marker, "The superseded account needs a separate history section"
    assert "32 unique" in current
    for work in ("Urban Sunset - Two Palm Trees", "Heaven Beach", "For You"):
        assert work in current
    assert 'image_count: 0' not in current
    assert 'image_count: 0' in history
    synthesis = current.split("## Dimension Synthesis", maxsplit=1)[1].split("## Image Descriptions", maxsplit=1)[0]
    assert all(artifact in synthesis for artifact in ("CP05", "CE09", "CL02"))
    reader_intro = entry.split("## 7-Dimension Profile", maxsplit=1)[0]
    assert "night" in reader_intro
    assert "photographic sleeves" in reader_intro
