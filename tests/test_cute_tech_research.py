from synthesis_reader import read_sections


def test_cute_tech_reader_can_distinguish_a_face_at_rest_from_social_feedback():
    lead, record, history = read_sections("cute-tech")
    assert "Otamatone" in lead and "mouth" in lead.lower()
    assert "Companion-Bot" in lead and "gaze" in lead.lower()
    assert "otamatone.jp/" in record and "· Timed" in record
    assert "≥70%" in history and "2026-07-07" in history
