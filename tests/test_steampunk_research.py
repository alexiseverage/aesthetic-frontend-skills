from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_steampunk_reader_gets_the_direct_media_account_before_research_history():
    profile = (ROOT / "knowledge/aesthetics/steampunk.md").read_text(encoding="utf-8")
    entry = (ROOT / "skills/aesthetic-literacy/aesthetics/steampunk.md").read_text(encoding="utf-8")

    current, marker, history = profile.partition("## Research History")
    assert marker, "The superseded synthesis belongs in research history"
    introduction = current.split("## Direct Media Audit", maxsplit=1)[0]
    assert "19 qualifying" in introduction
    assert "Perth" in introduction
    assert "John-Lorenz" in introduction
    assert "Canonical (≥70%)" not in current
    assert "Canonical (≥70%)" in history

    scope = entry.split("## 7-Dimension Profile", maxsplit=1)[0]
    assert "Perth" in scope
    assert "red enamel" in scope
    assert "mechanical assembly" in scope
    assert "../../../knowledge/aesthetics/steampunk.md" in scope
