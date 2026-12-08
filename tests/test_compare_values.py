import json
from pathlib import Path


REFERENCES = Path(__file__).resolve().parents[1] / "skills/aesthetic-literacy/references"


def test_compare_values_offers_reviewed_ways_to_compare_quantities_across_families():
    manifest = json.loads((REFERENCES / "aesthetic-manifest.json").read_text())
    choices = {
        entry["slug"]: entry["family"]
        for entry in manifest["entries"]
        if entry["status"] == "canonical" and "Compare values" in entry.get("interfaceTasks", [])
    }
    assert choices.items() >= {
        "logic-waveform-viewers": "technical-institutional",
        "isotype": "historical-design-movements",
        "financial-newspaper-editorial": "vernacular-commercial",
    }.items()
