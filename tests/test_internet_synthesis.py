"""Read production, performance and place alongside their evidence (#307)."""

from synthesis_reader import read_corrected_study


def test_reposts_and_promotions_are_distinct_from_illustration_practice():
    lead, evidence, updates = read_corrected_study("ai-slop-synthetic-corporate-art", "2026-07-08", "dimension-synthesis")
    assert "#image-descriptions" in updates and "#facebook-alegria" in updates
    assert "Jones" in lead and "Twilight Tunnel" in lead
    assert "Alegria" in lead and "Faithful" in lead and "18" in lead
    assert "AS01" in evidence and "Koebler" in evidence and "7.04.02-PM.png" in evidence
    assert "AW09" in evidence and "Dance" in evidence and "8.png" in evidence
    assert "BUCK" in evidence and "Herrera" in evidence and "2017" in evidence


def test_persona_and_fashion_are_attributed_separately_from_the_styled_shoot():
    lead, evidence, updates = read_corrected_study("clowncore", "2026-07-29", "dimension-synthesis")
    assert "#image-descriptions" in updates and "#direct-media-audit" in updates
    assert "Kamran" in lead and "Camposarcone" in lead and "Loftis" in lead
    assert "24" in lead and "30" in lead and "Dazed" in lead
    assert "CL06" in evidence and "@kamranmc" in evidence and "1298798.jpg" in evidence
    assert "CL12" in evidence and "114352-am.jpg" in evidence and "2022" in evidence
    assert "CL25" in evidence and "Spangenberg" in evidence and "IMG_6663.jpg" in evidence


def test_dream_memory_and_weirdcore_collage_can_share_dreams_as_subject():
    lead, evidence, updates = read_corrected_study("dreamcore-weirdcore", "2026-07-08", "july-dimension-synthesis")
    assert "#bowl-collage" in updates and "#july-image-descriptions" in updates
    assert "YY Wang" in lead and "pool" in lead and "Yunbomu" in lead and "bowl" in lead
    assert "Moore" in lead and "Weirdcore" in lead and "32" in lead
    assert "YY-CoolPool" in evidence and "Cool-Pool-01" in evidence and "Khan" in evidence
    assert "YY-Exhibit" in evidence and "image-133" in evidence
    assert "YB-yunbomu-art-itsnicethat-11" in evidence and "itsnicethat-11.jpg" in evidence
    assert "YY-Exhibit2" in evidence and "YY-Yesterday" in evidence
    assert "glass" in evidence and "metal" in evidence
