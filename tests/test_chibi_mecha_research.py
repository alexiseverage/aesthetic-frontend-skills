from synthesis_reader import read_sections


def test_chibi_mecha_reader_can_compare_proportions_without_painted_eyes():
    lead, record, history = read_sections("chibi-mecha")
    assert "Ξ" in lead and "monochrome" in lead.lower()
    assert "Gurren Lagann" in lead and "leg" in lead.lower()
    assert "1000246923_2.jpg" in record and "1000246923_5.jpg" in record
    assert "goodsmile.com/en/product/5272/" in record
    assert "≥70%" in history and "2026-07-07" in history
