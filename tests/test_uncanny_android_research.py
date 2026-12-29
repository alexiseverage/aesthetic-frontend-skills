from synthesis_reader import read_sections


def test_android_reader_can_distinguish_a_hold_from_an_edit_and_a_perception_claim():
    lead, record, history = read_sections("uncanny-android")
    assert "cut" in lead.lower() and "gaze" in lead.lower()
    assert "Mori" in lead and "Mori" in record
    assert "Measured · Timed" in record and "Playable" in record
    assert "2026-07-07" in history and "≥70%" in history
    assert "four" in history.split("## Research Updates")[1]
