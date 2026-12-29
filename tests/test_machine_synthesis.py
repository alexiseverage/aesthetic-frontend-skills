"""Source paths for scale, enclosure and anatomy in the #316 reviews."""

from pathlib import Path


PROFILES = Path(__file__).resolve().parents[1] / "knowledge/aesthetics"


def read_study(slug):
    text = (PROFILES / f"{slug}.md").read_text(encoding="utf-8")
    current, separator, history = text.partition("## Research History")
    assert separator and "2026-07-07" in history and "#research-updates" in history
    assert "≥70%" not in current and "≥70%" in history
    lead, record = current.split("## Work and Claim Record (v1)")
    claims, audit = record.split("## Direct Media Audit")
    assert "2026-11-" in claims and "· Observed" in claims and "· Inferred" in claims
    assert "· Timed" not in claims
    return lead, claims, audit


def test_reader_can_distinguish_fictional_scale_from_model_assembly():
    lead, record, audit = read_study("anime-mecha-realism")
    assert "Ingram" in lead and "pilot" in lead and "kit" in lead
    assert "8.02" in record and "· Documented" in record
    assert "846.pdf#page=3" in record and "about_01_mechanical03.png" in record
    assert all(key in record and key in audit for key in ("ME21", "ME30", "ME39"))


def test_reader_can_check_enclosure_variants_without_assuming_sensor_behavior():
    lead, record, audit = read_study("apple-core-tech")
    assert "Kuri" in lead and "temi" in lead and "Ballie" in lead
    assert "20" in lead and "seam" in lead
    assert "MFD_02_Product_01.jpg" in record and "temi3_White_45Degree.jpg" in record
    assert "AP16" in lead + record and "AP08" in audit
    assert "· Documented" in record and "· Playable" not in record


def test_reader_can_trace_the_biomechanical_branch_across_two_artists():
    lead, record, audit = read_study("biomechanical")
    assert "Giger" in lead and "Aitchison" in lead and "biopunk" in lead.lower()
    assert "2003" in record and "Andy Davies" in record
    assert "gigerbar_gruyeres_033.jpg" in record and "gearhead-mech" in record
    assert all(key in record and key in audit for key in ("BI39", "BI46", "BI31"))


def test_reader_can_check_the_berserga_exception_to_the_olive_palette():
    _, record, audit = read_study("anime-mecha-realism")
    assert "ME11" in record and "about_01_mecha11.png" in record
    assert "purple" in record and "olive" in record and "ベルゼルガ" in audit


def test_reader_reaching_a_disputed_november_record_can_follow_its_correction():
    for slug, keys in (
        ("anime-mecha-realism", ("ME01/06/11",)),
        ("apple-core-tech", ("AP16", "**AP10 —")),
    ):
        _, _, audit = read_study(slug)
        for key in keys:
            affected = [line for line in audit.splitlines() if key in line]
            assert affected and all("#research-updates" in line for line in affected)
