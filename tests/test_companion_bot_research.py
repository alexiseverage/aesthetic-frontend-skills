from synthesis_reader import read_sections


def test_companion_bot_reader_can_distinguish_a_response_from_idle_motion():
    lead, record, history = read_sections("companion-bot")
    assert "Qoobo" in lead and "idle" in lead.lower()
    assert "aibo" in lead and "stop" in lead.lower()
    assert "qoobo.info/" in record and "helpguide.sony.net/aibo/" in record
    assert "≥70%" in history and "2026-07-07" in history
