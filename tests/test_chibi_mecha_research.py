from synthesis_reader import read_july_brief


def test_chibi_mecha_reader_can_compare_proportions_without_painted_eyes():
    opening, record, _ = read_july_brief("chibi-mecha")
    assert "ξ" in opening and "monochrome" in opening
    assert "gurren lagann" in opening and "leg" in opening
    assert "1000246923_2.jpg" in record and "1000246923_5.jpg" in record
    assert "goodsmile.com/en/product/5272/" in record
