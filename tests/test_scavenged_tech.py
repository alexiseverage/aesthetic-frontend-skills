"""Readers can trace a repair and its counterexample back to the makers."""

import json

from synthesis_reader import PROFILES, read_july_brief, read_sections


def test_reader_can_compare_a_substitution_with_intact_hardware_before_the_july_estimates():
    opening, record, _ = read_july_brief("post-apocalyptic-scavenged-tech", "dimension-synthesis-1")
    assert "repair" in opening and "intact" in opening
    assert "strap" in opening and "pip-boy" in opening
    assert "cosplay-guide-ellie.pdf#page=9" in record
    assert "thewandcompany.com/fallout-pip-boy/" in record
    assert "· Inferred" in record and "· Documented" in record


def test_readers_can_distinguish_a_patch_or_reused_plate_from_a_known_break():
    slug = "post-apocalyptic-scavenged-tech"
    _, record, _ = read_sections(slug)
    caption = next(line for line in record.splitlines() if "`joel-pack-text` · Source text" in line)
    assert "patch" in caption and "front pocket" in caption
    assert "whether" in caption and "holes" in caption
    decision = json.loads((PROFILES / slug / "research-disposition.json").read_text(encoding="utf-8"))
    rationale = decision["rationale"].lower()
    assert "guerrilla" in rationale and "reuse" in rationale
    assert "unknown" in rationale and "without prior failure" not in rationale
