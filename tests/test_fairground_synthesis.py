"""Reader's path from a poster comparison to the original records (#315)."""

from pathlib import Path


def test_reader_can_distinguish_a_local_date_from_an_act_caption_and_trace_the_print_evidence():
    profile = Path(__file__).resolve().parents[1] / "knowledge/aesthetics/fairground-carnival-poster-art.md"
    current, history = profile.read_text(encoding="utf-8").split("## Research History")
    assert "≥70%" not in current and "≥70%" in history
    assert "2026-07-08" in history and "#research-updates" in history
    lead, record = current.split("## Work and Claim Record (v1)")
    assert "Diavolo" in lead and "Wells" in lead and "31" in lead
    works, claims = record.split("### Claims")
    assert "CHPL-87" in works and "NFCA-56586" in works and "THF-111390" in works
    assert any("· Observed" in row and "Wells" in row for row in claims.splitlines())
    assert any("· Documented" in row and "letterpress" in row for row in claims.splitlines())
