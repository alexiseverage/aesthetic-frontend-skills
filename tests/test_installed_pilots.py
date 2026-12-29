"""A designer can make the pilot decisions from installed entries alone."""

from pathlib import Path


ENTRIES = Path(__file__).resolve().parents[1] / "skills/aesthetic-literacy/aesthetics"


def section(entry, heading):
    return entry.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0].lower()


def test_cottagecore_allows_both_palettes_while_preserving_the_household_craft():
    entry = (ENTRIES / "cottagecore.md").read_text(encoding="utf-8")
    required = section(entry, "Non-Negotiables")
    assert "low-saturation" not in required and "muted" not in required
    assert "domestic" in required and "handmade" in required and "slow" in required
    palette = section(entry, "7-Dimension Profile").split("**palette**")[1].split("**")[0]
    assert "magic_cauldron" in palette and "bright" in palette
    assert "sewnbysarahtonin" in palette and "muted" in palette
    guidance = section(entry, "Frontend / UI Guidance")
    assert "template" in guidance and "maker" in guidance and "garden" in guidance


def test_bedtime_choice_survives_an_interrupted_or_missing_gesture():
    entry = (ENTRIES / "companion-bot.md").read_text(encoding="utf-8")
    motion = section(entry, "7-Dimension Profile").split("**motion**")[1].split("**")[0]
    assert "qoobo" in motion and "idle" in motion and "stroke" in motion
    assert "aibo" in motion and "stop" in motion
    guidance = section(entry, "Frontend / UI Guidance")
    assert "cute-tech" in guidance and "bedtime" in guidance and "nightly" in guidance
    assert 'aria-pressed="true"' in guidance and 'aria-pressed="false"' in guidance
    assert "immediat" in guidance and "text" in guidance
    assert "cancel" in guidance and "rest" in guidance and "suggest" in guidance
    assert "keyboard" in guidance and "reduced motion" in guidance
