"""Exercise advisory reporting through the revision-pinned inventory command."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LITERACY = Path("skills/aesthetic-literacy")


def editorial(repo, revision="HEAD"):
    return json.loads(subprocess.check_output(
        [sys.executable, "scripts/research_inventory.py", "--editorial", "--revision", revision],
        cwd=repo,
    ))


def catalog(repo, entries):
    def git(*args):
        subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)

    git("init", "--quiet")
    for name in ("scripts/research_inventory.py", "scripts/validation_common.py",
                 "scripts/audit_media.py", "docs/research-inventory-baseline.json"):
        (repo / name).parent.mkdir(exist_ok=True)
        shutil.copyfile(ROOT / name, repo / name)
    # Substitute a synthetic policy. Neither exception has a readable profile or installed file.
    with (repo / "scripts/validation_common.py").open("a") as policy:
        policy.write('\nRESEARCH_EXEMPTIONS = {"skip-one": "test", "skip-two": "test"}\n')
    manifest = repo / LITERACY / "references/aesthetic-manifest.json"
    manifest.parent.mkdir(parents=True)
    records = [{"slug": slug, "status": "canonical"} for slug in (*entries, "skip-one", "skip-two")]
    manifest.write_text(json.dumps({"entries": records}))
    profiles = repo / "knowledge/aesthetics"
    installed = repo / LITERACY / "aesthetics"
    profiles.mkdir(parents=True)
    installed.mkdir()
    for slug, (body, history) in entries.items():
        (installed / f"{slug}.md").write_text(f"# {slug}\n\n{body}")
        (profiles / f"{slug}.md").write_text(
            "---\nimage_count: 10\nevidence_level: standard\nlast_updated: '2026-07-15'\n---\n" + history
        )
    git("add", "docs", "skills", "knowledge")
    git("-c", "user.email=test@example.com", "-c", "user.name=Test", "commit", "-m", "Fixture")


def test_exclusions_apply_before_reading_or_counting_entries(tmp_path):
    catalog(tmp_path, {"sample": ("## Scope\n\nA clean example.", "")})
    report = editorial(tmp_path)
    assert report["counts"]["canonical"] == 1
    assert [entry["slug"] for entry in report["entries"]] == ["sample"]
    assert report["editorial"]["findings"] == []


def test_installed_findings_locate_the_committed_passages(tmp_path):
    body = """## 7-Dimension Profile

**Type**: Narrow labels. Common extensions include Adjacent aesthetics can borrow this dimension only if the core non-negotiables remain intact. Variant treatments include Mainstream adaptations may simplify this cue.

## Related / Subsets

Contrast the printed label
with its digital neighbor.

Contrast the printed label
with its digital neighbor.

## Frontend / UI Guidance

Pair dark green., large labels and inset controls.

## CSS Translation

- Color roles: reserve common variants (Adjacent aesthetics can borrow this dimension only if the core non-negotiables remain intact.) for depth or emphasis.
"""
    catalog(tmp_path, {"sample": (body, "")})
    (tmp_path / LITERACY / "aesthetics/sample.md").write_text("Uncommitted cleanup.")
    findings = editorial(tmp_path)["editorial"]["findings"]
    assert [(item["kind"], item["section"]) for item in findings] == [
        ("malformed-dimension", "7-Dimension Profile"),
        ("adjacent-duplicate", "Related / Subsets"),
        ("stray-punctuation", "Frontend / UI Guidance"),
        ("stray-css", "CSS Translation"),
    ]
    assert all(item["slug"] == "sample" and item["excerpt"] in body for item in findings)
    assert ".," in findings[2]["excerpt"]


def test_shared_safeguards_and_dated_research_remain_review_signals(tmp_path):
    safeguard = "Keep text readable and controls usable at narrow widths with reduced motion and enlarged text enabled."
    body = f"## Scope\n\n{safeguard}\n\n## Guidance\n\n{safeguard}\n\n```css\n/* ., */\n```"
    history = "## 2025 study\n\n| Canonical (≥70%) |\n\n## 2026 correction\n\nFrequency unknown."
    catalog(tmp_path, {"first": (body, history), "second": (f"## Guidance\n\n{safeguard}", "")})
    report = editorial(tmp_path)
    assert report["editorial"]["findings"] == []
    assert report["editorial"]["shared_passages"] == [
        {"excerpt": safeguard, "slugs": ["first", "second"], "words": 16}
    ]
    assert "legacy-percentage-heading" in report["entries"][0]["editorial_signals"]


def test_reviewed_revision_reproduces_fixed_cohorts_and_copy_findings():
    reviewed = "1d0000a89db8485698b84c9e6506c3d5fd7572b4"
    report = editorial(ROOT, reviewed)
    assert report["revision"] == reviewed
    assert report["counts"]["canonical"] == 498
    summary = report["editorial"]
    assert summary["counts"] == {
        "research": 12, "synthesis": 46, "shared_prose": 15, "copy": 7, "distinct": 73,
        "malformed-dimension": 42, "adjacent-duplicate": 7, "stray-css": 7, "stray-punctuation": 7,
    }
    cohorts = summary["cohorts"]
    assert "cassette-futurism" in cohorts["synthesis"]
    assert "space-western" in cohorts["research"]
    assert {item["slug"] for item in summary["findings"]} == set(cohorts["copy"])
    shared = [item for item in summary["shared_passages"] if item["slugs"] == cohorts["shared_prose"]]
    assert len(shared) == 9
    assert sum(item["words"] for item in shared) == 362
    assert sum("legacy-percentage-heading" in entry["editorial_signals"] for entry in report["entries"]
               if entry["slug"] in cohorts["synthesis"]) == 44


def test_partial_repair_leaves_one_broken_join_and_ignores_fenced_examples(tmp_path):
    body = """## 7-Dimension Profile
**Type**: Narrow labels. Variant treatments include Mainstream adaptations may simplify this cue.

```text
A sample before correction.

Pair dark green., large labels and inset controls.
```
"""
    catalog(tmp_path, {"sample": (body, "")})
    findings = editorial(tmp_path)["editorial"]["findings"]
    assert [item["kind"] for item in findings] == ["malformed-dimension"]


def test_indented_code_breaks_adjacency_and_stays_out_of_shared_prose(tmp_path):
    code = "This example repeats across both entries but its punctuation belongs to the code being shown here today.,"
    body = f"## Scope\n\nStart here.\n\n    {code}\n\nStart here."
    catalog(tmp_path, {"first": (body, ""), "second": (body, "")})
    summary = editorial(tmp_path)["editorial"]
    assert summary["findings"] == []
    assert summary["shared_passages"] == []


def test_fences_allow_padding_and_close_only_with_enough_matching_marks(tmp_path):
    body = (
        "## Guidance\n\n```css\n/* ., */\n```  \n\n"
        "Keep these together.\n\nKeep these together.\n\n"
        "```css\n/* ., */\n```\n\n"
        "   ~~~~text\n~~~\n\nAn example.,\n\n  ~~~~~\t\n"
        "Check this join.,\n"
    )
    catalog(tmp_path, {"sample": (body, "")})
    findings = editorial(tmp_path)["editorial"]["findings"]
    assert [(item["kind"], item["excerpt"]) for item in findings] == [
        ("adjacent-duplicate", "Keep these together."),
        ("stray-punctuation", "Check this join.,"),
    ]
