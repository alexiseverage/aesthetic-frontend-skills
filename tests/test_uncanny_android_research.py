from synthesis_reader import read_july_brief


def test_android_reader_can_distinguish_a_hold_from_an_edit_and_a_perception_claim():
    opening, record, updates = read_july_brief("uncanny-android")
    assert "cut" in opening and "gaze" in opening
    assert "mori" in opening and "Mori" in record
    assert "Measured · Timed" in record and "Playable" in record
    assert "four" in updates
