from synthesis_reader import read_july_brief


def test_cute_tech_reader_can_distinguish_a_face_at_rest_from_social_feedback():
    opening, record, _ = read_july_brief("cute-tech")
    assert "otamatone" in opening and "mouth" in opening
    assert "companion-bot" in opening and "gaze" in opening
    assert "otamatone.jp/" in record and "· Timed" in record
