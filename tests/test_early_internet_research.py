import json
from pathlib import Path

import yaml

from scripts.audit_media import audit


ROOT = Path(__file__).resolve().parents[1]


def test_early_internet_evidence_counts_distinct_homepages_across_hosts():
    profile = ROOT / "knowledge/aesthetics/early-internet.md"
    ledger = profile.with_suffix("") / "media-ledger.json"
    metadata = yaml.safe_load(profile.read_text(encoding="utf-8").split("---", 2)[1])
    data = json.loads(ledger.read_text(encoding="utf-8"))
    result = audit(data)

    assert not result["errors"]
    assert result["qualifying_unique_artifacts"] == metadata["image_count"]
    assert result["floor_met"]
    exclusions = {record["record_id"] for record in result["excluded_records"]}
    works = [record for record in data["media"] if record["record_id"] not in exclusions]
    assert len({record["original_host"] for record in works}) >= 3
    assert all(record["date_basis"] for record in works)
