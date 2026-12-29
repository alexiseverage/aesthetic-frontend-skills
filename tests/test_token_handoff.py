"""Import the published Y2K JSON handoff (DTCG Format and Color Modules 2025.10)."""

import json
import re
from pathlib import Path

import pytest
from jsonschema import validate


def test_scoped_export_matches_the_verified_five_token_import():
    tests = Path(__file__).resolve().parent
    template = tests.parent / "skills/aesthetic-application/references/token-template.md"
    verified = tests / "workflow-pilot/results/json-handoff.tokens.json"
    example = re.search(r"^```json\n(.*?)^```$", template.read_text(), re.M | re.S)
    assert example, "Missing scoped JSON export"
    validate(json.loads(example[1]), {"const": json.loads(verified.read_text())})


@pytest.fixture
def tokens():
    skill = Path(__file__).resolve().parents[1] / "skills/aesthetic-application"
    example = (skill / "EXAMPLES.md").read_text()
    y2k = example.split("**DTCG 2025.10 JSON export**", 1)[1]
    return json.loads(re.search(r"^```json\n(.*?)^```$", y2k, re.M | re.S)[1])


@pytest.mark.parametrize(("name", "kind", "value"), [
    ("radius-lg", "dimension", {"value": 9999, "unit": "px"}),
    ("spacing-unit", "dimension", {"value": 8, "unit": "px"}),
    ("duration-base", "duration", {"value": 300, "unit": "ms"}),
    ("easing-standard", "cubicBezier", [0, 0, 0.2, 1]),
])
def test_y2k_example_preserves_dimension_and_motion_tokens(tokens, name, kind, value):
    assert tokens[name]["$type"] == kind
    # JSON Schema equality distinguishes numbers from booleans, unlike Python equality.
    validate(tokens[name]["$value"], {"const": value})


@pytest.mark.parametrize(("name", "hex_color"), [
    ("background", "FFFFFF"),
    ("surface", "E8E8F0"),
    ("primary", "C0C0C0"),
    ("accent", "00FFCC"),
    ("text-primary", "1A1A2A"),
])
def test_y2k_example_round_trips_opaque_srgb_palette(tokens, name, hex_color):
    assert tokens[name]["$type"] == "color"
    color = tokens[name]["$value"]
    assert color["colorSpace"] == "srgb"
    validate(color.get("alpha", 1), {"const": 1})
    components = color["components"]
    validate(components, {"type": "array", "minItems": 3, "maxItems": 3, "items": {
        "type": "number", "minimum": 0, "maximum": 1,
    }})
    assert bytes(round(channel * 255) for channel in components) == bytes.fromhex(hex_color)
