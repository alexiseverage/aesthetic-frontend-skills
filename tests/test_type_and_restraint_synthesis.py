"""Read the media distinctions before the earlier frequency estimates (#314)."""

from synthesis_reader import read_current_synthesis


def test_fashion_restraint_survives_a_bright_ground_and_warm_retail_space():
    lead, record, updates = read_current_synthesis("1990s-minimalism")
    assert "Klein" in lead and "Sander" in lead and "Pawson" in lead
    assert "31" in lead and "2009" in lead
    assert "mn-30" in record and "97.36.3" in record
    assert "mn-35" in record and "Todd Eberle" in record
    assert "mn-02" in record and "2025PH2689" in record
    assert "mn-19" in record and "LNI 386" in record and "Ludwig Reiter" in record
    assert "mn-30" in updates and "strap" in updates


def test_type_experiments_predate_the_mac_and_the_labels_have_a_speaker():
    lead, record, updates = read_current_synthesis("new-wave-typography")
    assert "Weingart" in lead and "Greiman" in lead and "Hofmann" in lead
    assert "Swiss Punk" in lead and "1984" in lead and "31" in lead
    assert "nw-26" in record and "1997-19-140" in record
    assert "nw-25" in record and "1997-19-286" in record
    assert "nw-24" in record and "1997-19-144" in record
    assert "Pacific Wave" in lead and "nw-03" in record and "2011EN9649" in record
    assert "Keith Tam" in record and "hybrid imagery" in record
    assert "anti-grid" in updates


def test_tea_utensils_preserve_the_korean_comparison_and_distinguish_decoration():
    lead, record, updates = read_current_synthesis("wabi-sabi-slow-living", "2026-07-08")
    assert "mizusashi" in lead and "Fuji" in lead and "Korean" in lead
    assert "chanoyu" in lead and "slow living" in lead and "30" in lead
    assert "WS37" in record and "`ws37`" in record and "2008.166" in record
    assert "WS05" in record and "`ws05`" in record and "1923.408" in record
    assert "WS31" in record and "`ws31`" in record and "1996.4" in record
    assert "분청사기 완" in record and "WS05" in updates and "WS31" in updates
