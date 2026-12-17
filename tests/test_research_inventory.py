"""Exercise the inventory command using the approved catalog revision."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "5be22c30c3ad4587174b5c0bd388a52b2a5424da"


def inventory(revision=BASELINE, *, repo=ROOT):
    return subprocess.check_output(
        [sys.executable, "scripts/research_inventory.py", "--revision", revision],
        cwd=repo,
        text=True,
    )


def test_audit_revision_reproduces_the_approved_inventory():
    report = json.loads(inventory())

    assert report["revision"] == BASELINE
    assert len(report["entries"]) == 426
    assert len(report["redirects"]) == 1
    assert len(report["queue"]) == 76
    assert sum(entry["evidence_level"] == "limited" for entry in report["entries"]) == 77
    assert report["counts"] == {
        "canonical": 426,
        "redirects": 1,
        "limited_profiles": 77,
        "checked_ledgers": 101,
        "research_queue": 76,
    }


def test_xlyk_remains_eligible_without_joining_the_deficit_queue():
    report = json.loads(inventory())
    entries = {entry["slug"]: entry for entry in report["entries"]}
    xlyk, y2k = entries["xlyk"], entries["y2k"]

    assert xlyk["declared_artifact_count"] == y2k["declared_artifact_count"] == 0
    assert xlyk["evidence_level"] == y2k["evidence_level"] == "limited"
    assert xlyk["label"] == "Xlyk"
    assert xlyk["status"] == "canonical"
    assert xlyk["application_eligible"] and xlyk["wiki_entry_eligible"]
    assert xlyk["research_exemption"]
    assert xlyk["recommended_next_step"] is None
    assert "xlyk" not in report["queue"]
    assert "y2k" in report["queue"]


def test_checked_ledger_counts_preserve_the_audited_disagreements():
    report = json.loads(inventory())
    entries = {entry["slug"]: entry for entry in report["entries"]}
    with_ledgers = [entry for entry in report["entries"] if entry["ledger"] is not None]
    differences = {
        entry["slug"]: (entry["declared_artifact_count"], entry["ledger"]["checked_artifact_count"])
        for entry in with_ledgers
        if entry["ledger"]["checked_artifact_count"] != entry["declared_artifact_count"]
    }

    assert len(with_ledgers) == 101
    assert differences == {
        "early-desktop-calling": (13, 11),
        "kigumi-timber-joinery": (23, 10),
        "otherworld-domestic": (30, 28),
        "wax-crayon-frottage": (26, 23),
    }
    assert entries["constructivism"]["declared_artifact_count"] == 11
    assert entries["constructivism"]["ledger"] is None
    assert entries["early-desktop-calling"]["ledger"]["source"].endswith(
        f"{BASELINE}/knowledge/aesthetics/early-desktop-calling/media-ledger.json"
    )


def test_editorial_and_publication_rights_work_are_separate_from_the_deficit():
    report = json.loads(inventory())
    entries = {entry["slug"]: entry for entry in report["entries"]}
    editorial = entries["city-pop"]
    markdown_only = entries["constructivism"]

    assert "generic-dimension-synthesis" in editorial["editorial_signals"]
    assert "city-pop" not in report["queue"]
    assert markdown_only["ledger"] is None
    assert markdown_only["rights_review"]["status"] == "review-selected-media"
    assert entries["xlyk"]["editorial_signals"] == []
    assert entries["xlyk"]["rights_review"]["remaining_work"] is None


def test_approved_queue_retains_reviewed_dispositions_and_sources():
    first = inventory()
    assert first == inventory(BASELINE[:8])
    report = json.loads(first)
    entries = {entry["slug"]: entry for entry in report["entries"]}
    reviews = [entries[slug]["review"] for slug in report["queue"]]

    assert all(review["disposition"] == "research" for review in reviews)
    assert all(review["rationale"] and review["remaining_work"] for review in reviews)
    assert len({review["source"] for review in reviews}) == 76
    assert entries["y2k"]["review"]["source"].endswith("/issues/151")
    assert entries["y2k"]["review"]["remaining_work"] == "Compare dated interfaces with later revival work."
    assert entries["y2k"]["sources"]["profile"].endswith(f"{BASELINE}/knowledge/aesthetics/y2k.md")
    assert entries["xlyk"]["review"] is None


def test_reviewed_limitation_exits_the_queue_and_retains_residual_work(tmp_path):
    def git(*args):
        subprocess.run(["git", *args], cwd=tmp_path, check=True, capture_output=True)

    git("init", "--quiet")
    for path in (
        "scripts/research_inventory.py",
        "scripts/audit_media.py",
        "scripts/validation_common.py",
        "docs/research-inventory-baseline.json",
    ):
        (tmp_path / path).parent.mkdir(exist_ok=True)
        shutil.copyfile(ROOT / path, tmp_path / path)
    manifest_path = Path("skills/aesthetic-literacy/references/aesthetic-manifest.json")
    manifest = json.loads(subprocess.check_output(
        ["git", "show", f"{BASELINE}:{manifest_path}"], cwd=ROOT,
    ))
    entries = [entry for entry in manifest["entries"] if entry["slug"] in {"xlyk", "y2k"}]
    current = json.loads((ROOT / manifest_path).read_text(encoding="utf-8"))
    entries.append(next(entry for entry in current["entries"] if entry["slug"] == "probnaya"))
    (tmp_path / manifest_path).parent.mkdir(parents=True)
    (tmp_path / manifest_path).write_text(json.dumps({"entries": entries}), encoding="utf-8")
    profile_dir = tmp_path / "knowledge/aesthetics"
    profile_dir.mkdir(parents=True)
    shutil.copyfile(ROOT / "knowledge/aesthetics/probnaya.md", profile_dir / "probnaya.md")
    for slug in ("xlyk", "y2k"):
        profile = subprocess.check_output(
            ["git", "show", f"{BASELINE}:knowledge/aesthetics/{slug}.md"], cwd=ROOT,
        )
        (profile_dir / f"{slug}.md").write_bytes(profile)
    review = {
        "disposition": "documented-limitation",
        "rationale": "Several early interfaces are only available as unreadable thumbnails.",
        "remaining_work": "Revisit if legible interface archives become available.",
    }
    relative_review_path = "knowledge/aesthetics/y2k/research-disposition.json"
    review_file = tmp_path / relative_review_path
    review_file.parent.mkdir()
    review_file.write_text(json.dumps(review), encoding="utf-8")
    git("add", "docs", "knowledge", "skills")
    git("-c", "user.email=test@example.com", "-c", "user.name=Test", "commit", "-m", "Review Y2K")
    review_file.write_text("{}", encoding="utf-8")

    first_report = inventory("HEAD", repo=tmp_path)
    (tmp_path / "docs/research-inventory-baseline.json").write_text("not JSON", encoding="utf-8")

    assert inventory("HEAD", repo=tmp_path) == first_report
    report = json.loads(first_report)
    y2k = next(entry for entry in report["entries"] if entry["slug"] == "y2k")

    exempt = {entry["slug"]: entry for entry in report["entries"] if entry["research_exemption"]}
    assert set(exempt) == {"xlyk", "probnaya"}
    for entry in exempt.values():
        assert entry["status"] == "canonical"
        assert entry["application_eligible"] and entry["wiki_entry_eligible"]
        assert entry["recommended_next_step"] is None
        assert entry["editorial_signals"] == []
        assert entry["review"] is None
    assert exempt["probnaya"]["rights_review"]["status"] == "review-selected-media"

    assert report["queue"] == []
    assert y2k["evidence_level"] == "limited"
    assert {key: y2k["review"][key] for key in review} == review
    assert y2k["review"]["source"].endswith(f"{report['revision']}/{relative_review_path}")
