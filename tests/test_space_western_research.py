from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_space_western_reader_can_check_the_waystation_comparison_before_the_retired_estimates():
    profile = (ROOT / "knowledge/aesthetics/space-western.md").read_text(encoding="utf-8")
    current, marker, history = profile.partition("## Research History")
    assert marker
    introduction = current.split("\n## ", 2)[1].lower()
    assert "waystation" in introduction and "cockpit" in introduction
    assert "The Mandalorian" in current and "Starfield" in current
    assert "Canonical (≥70%)" not in current
    assert "Canonical (≥70%)" in history
    assert "2026-07-07" in history


def test_installed_waystation_guidance_distinguishes_a_local_service_from_equipment():
    installed = (ROOT / "skills/aesthetic-literacy/aesthetics/space-western.md").read_text(
        encoding="utf-8"
    )
    guidance = installed.split("## Frontend / UI Guidance")[1].split("\n## ")[0].lower()
    assert "rebel galaxy outlaw" in installed.lower()
    assert "supply" in guidance or "stock" in guidance
    assert "cassette futurism" in guidance and "cartridge" in guidance
    assert "propos" in guidance
