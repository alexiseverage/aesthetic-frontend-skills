"""A reader can follow the object comparison back to the credited works."""

from synthesis_reader import read_sections


def test_kidcore_distinguishes_organization_from_a_required_tray():
    lead, record, history = read_sections("kidcore")
    opening = lead.split("\n## ", 2)[1].lower()
    for term in ("panda", "sticker", "decora", "clowncore"):
        assert term in opening
    assert "112380380792769121" in record and "116155303851229199" in record
    assert "≥70%" in history and "2026-07-29" in history
    assert "html.duckduckgo.com" in history and "tumblr.com/tagged/decora-kei" in history


def test_kidcore_reader_can_follow_the_color_comparison_and_repeated_photo():
    _, record, _ = read_sections("kidcore")
    rows = record.split("### Claims")[1].splitlines()
    measured = next(row for row in rows if "· Measured" in row)
    for view in ("creamy-sauce-pinwheel-clip-detail", "cl04-full", "fed-113767078139251872-1"):
        assert f"`{view}`" in measured and f"`{view}` · Still." in record
    tapestry = record.split("### Turtle hanging")[1].split("\n### ")[0]
    assert "112815528157510823" in tapestry and "113102093960056888" in tapestry
    assert tapestry.count("**Work ID:**") == 1
