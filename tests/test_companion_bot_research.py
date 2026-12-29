from synthesis_reader import read_sections


def test_companion_bot_reader_can_distinguish_a_response_from_idle_motion():
    lead, record, history = read_sections("companion-bot")
    assert "Qoobo" in lead and "idle" in lead.lower()
    assert "aibo" in lead and "stop" in lead.lower()
    assert "qoobo.info/" in record and "helpguide.sony.net/aibo/" in record
    assert "≥70%" in history and "2026-07-07" in history


def test_paro_photo_and_distributor_account_stand_apart_from_manual_lead():
    lead, record, _ = read_sections("companion-bot")
    paro = record.split("### PARO\n")[1].split("\n### ")[0]
    assert "`paro-view` · Still" in paro and "homepage-section7-white.jpg" in paro
    assert "`paro-account` · Source text" in paro and "About" in paro
    manual = next(line for line in lead.splitlines() if "PARO%20Manual-2015-09.pdf" in line)
    assert "lead" in manual.lower()
    assert "`paro-guide`" not in record
    assert "`paro-account`" in record.split("### Claims")[1]
