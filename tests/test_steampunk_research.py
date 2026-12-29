from pathlib import Path

from synthesis_reader import read_sections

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
    assert (
        "https://github.com/alexiseverage/aesthetic-frontend-skills/blob/"
        "7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/steampunk.md"
    ) in scope


def test_reader_can_follow_the_finish_comparison_and_check_motion_separately():
    lead, record, history = read_sections("steampunk")
    assert "Pachydermos" in lead and "Olifant" in lead and "gauge" in lead.lower()
    assert "tombanwell.com/pachyderm-olifant" in record and "steamgallery-015s.jpg" in record
    assert "Papplewick_steampunk_hatvideo.webm" in record and "· Timed" in record
    assert "steampunk-freitas-th3-detail" in history and "steampunk-freitas-th3-full" in history


def test_readers_can_check_the_size_of_each_alternate_oxford_view():
    _, record, _ = read_sections("steampunk")
    for number, size in (
        ("096", "968×648"), ("094", "633×798"), ("095", "968×648"),
        ("079", "968×648"), ("062", "648×968"),
        ("055", "968×648"), ("038", "648×968"),
    ):
        view = next(line for line in record.splitlines() if f"`ox-{number}`" in line)
        assert f"steamgallery-{number}s.jpg" in view and size in view
