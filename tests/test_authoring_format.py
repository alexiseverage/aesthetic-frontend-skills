import subprocess
import sys
from pathlib import Path
from shutil import copytree, ignore_patterns

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ROOT / "knowledge/aesthetics"
VALIDATE = ROOT / "scripts/validate_profile.py"
MINIMAL_PROFILE = """---
slug: sample-profile
label: Sample Profile
first_researched: "2026-12-08"
last_updated: "2026-12-08"
source: Museum print department
image_count: 1
evidence_level: limited
new_aesthetic: true
authoring_format: 1
---

# Sample Profile

## Current Synthesis — 2026-12-08

The printed rule joins the title to its locator. This example covers one print.

## Work and Claim Record (v1)

### Museum proof

- **Work ID:** `museum-proof`. Museum print department; maker unrecorded.
- **Inspected view:** `proof-front` · Still. Full sheet; checked 2026-12-08. [Museum record](https://example.org/proof)
- **Handling:** Link only pending separate display clearance.

### Claims

| ID and basis | Claim, source and scope | Confidence and limit |
|---|---|---|
| `rule-and-title` · Observed | The rule and title meet in `proof-front`. | High for this paper proof only. |
| `print-locator` · Proposed | Try the same relation in a directory sign. | Test whether people can find the shelf number with art hidden. |

## Dimension Synthesis

The rule groups the title and floor.

## Image Descriptions

The complete sheet.

## Analysis

One continuous line connects text and location.

## Connections

Compare lettering and orientation.

## Research Updates

- 2026-12-08: Logged the inspected proof and proposed a directory test.
"""


def validate(profile, *options):
    return subprocess.run(
        [sys.executable, str(VALIDATE), "--schema-mode", "strict", *options, str(profile)],
        capture_output=True,
        text=True,
        check=False,
    )


def test_legacy_profiles_report_adoption_gaps_without_failing():
    result = validate(PROFILES / "y2k.md")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "AUTHORING DIAGNOSTIC" in result.stdout
    assert "authoring_format: 1" in result.stdout


def test_substantive_revisions_require_an_explicit_version():
    result = validate(PROFILES / "y2k.md", "--require-authoring-format")
    assert result.returncode == 1, result.stdout + result.stderr
    assert "authoring_format: 1" in result.stdout


def test_probnaya_remains_exempt_when_the_authoring_gate_is_requested():
    result = validate(PROFILES / "probnaya.md", "--require-authoring-format")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "AUTHORING DIAGNOSTIC" not in result.stdout


def test_xlyk_remains_exempt_when_the_authoring_gate_is_requested():
    result = validate(PROFILES / "xlyk.md", "--require-authoring-format")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "AUTHORING DIAGNOSTIC" not in result.stdout


def test_versioned_profile_needs_current_synthesis_first_and_a_dated_update(tmp_path):
    profile = tmp_path / "sample-profile.md"
    profile.write_text(MINIMAL_PROFILE.replace(
        "## Current Synthesis — 2026-12-08",
        "## Earlier Synthesis\n\nAn older state.\n\n## Current Synthesis — 2026-12-07",
    ))

    result = validate(profile)

    assert result.returncode == 1, result.stdout + result.stderr
    assert "Current Synthesis must be the first section" in result.stdout
    assert "Research Updates must record the current synthesis date" in result.stdout


def test_fenced_template_does_not_count_as_a_versioned_profile(tmp_path):
    profile = tmp_path / "sample-profile.md"
    frontmatter, body = MINIMAL_PROFILE.split("\n---\n", 1)
    for fence, info in (("```", "markdown"), ("~~~~", "markdown")):
        profile.write_text(f"{frontmatter}\n---\n{fence}{info}\n{body}{fence}\n")

        result = validate(profile, "--require-authoring-format")

        assert result.returncode == 1, result.stdout + result.stderr
        assert "Provide one nonempty 'Current Synthesis" in result.stdout
        assert "Provide one 'Work and Claim Record (v1)' section" in result.stdout


def test_example_fence_can_contain_shorter_fences_before_the_real_synthesis(tmp_path):
    profile = tmp_path / "sample-profile.md"
    profile.write_text(MINIMAL_PROFILE.replace(
        "## Current Synthesis",
        "````markdown\n```\n## Example heading\n```\n   `````\n\n## Current Synthesis",
        1,
    ))

    result = validate(profile, "--require-authoring-format")

    assert result.returncode == 0, result.stdout + result.stderr


def test_timed_claim_needs_a_playable_or_interactive_view(tmp_path):
    profile = tmp_path / "sample-profile.md"
    record = MINIMAL_PROFILE.replace(
        "rule-and-title` · Observed", "rule-and-title` · Observed · Timed",
    )
    profile.write_text(record)

    result = validate(profile)

    assert result.returncode == 1, result.stdout + result.stderr
    assert "rule-and-title: Timed claims require a Playable or Interactive view" in result.stdout

    profile.write_text(record.replace("· Still. Full sheet", "· Playable. 0:15–0:20 at 1×"))
    result = validate(profile, "--require-authoring-format")
    assert result.returncode == 0, result.stdout + result.stderr


def test_claim_view_ids_are_resolved_and_counted_prevalence_names_its_sample(tmp_path):
    profile = tmp_path / "sample-profile.md"
    profile.write_text(MINIMAL_PROFILE.replace(
        "rule-and-title` · Observed", "rule-and-title` · Observed · Prevalence",
    ).replace("in `proof-front`.", "in 70% of works (`uninspected-view`)."))

    result = validate(profile)

    assert result.returncode == 1, result.stdout + result.stderr
    assert "rule-and-title: unknown inspected view 'uninspected-view'" in result.stdout
    assert "rule-and-title: Prevalence requires a numerator/denominator and a named sample" in result.stdout


def test_worked_profile_uses_the_same_gate_as_a_catalog_contribution():
    profile = ROOT / "docs/examples/risograph-authoring/profile/risograph.md"
    result = validate(profile, "--require-authoring-format")
    assert result.returncode == 0, result.stdout + result.stderr


def test_pull_request_gate_covers_promotions_and_skips_redirects_and_legacy_edits(tmp_path):
    copytree(ROOT / "scripts", tmp_path / "scripts", ignore=ignore_patterns("__pycache__"))
    copytree(ROOT / "docs/schemas", tmp_path / "docs/schemas")
    profiles = tmp_path / "knowledge/aesthetics"
    profiles.mkdir(parents=True)
    entries = tmp_path / "skills/aesthetic-literacy/aesthetics"
    entries.mkdir(parents=True)
    sample = profiles / "sample-profile.md"
    legacy = MINIMAL_PROFILE.replace("authoring_format: 1\n", "")
    sample.write_text(legacy)
    legacy_profile = profiles / "old-profile.md"
    legacy_profile.write_text(legacy.replace("slug: sample-profile", "slug: old-profile"))
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "add", "knowledge"], check=True)
    subprocess.run(
        ["git", "-C", str(tmp_path), "-c", "user.email=author@example.org",
         "-c", "user.name=Author", "commit", "-qm", "Legacy profiles"],
        check=True,
    )
    legacy_profile.write_text(legacy_profile.read_text() + "\n")
    (entries / "sample-profile.md").write_text("---\nslug: sample-profile\nstatus: canonical\n---\n")
    (entries / "old-name.md").write_text("---\nslug: old-name\nredirect: sample-profile\n---\n")
    fresh = profiles / "fresh-profile.md"
    fresh.write_text(legacy.replace("slug: sample-profile", "slug: fresh-profile"))
    subprocess.run(["git", "-C", str(tmp_path), "add", "skills", str(fresh)], check=True)
    command = [sys.executable, str(tmp_path / "scripts/validate_profile.py"), "--authoring-base", "HEAD"]

    result = subprocess.run(command, capture_output=True, text=True, cwd=tmp_path)
    assert result.returncode == 1, result.stdout + result.stderr
    assert "FAIL  sample-profile.md" in result.stdout
    assert "FAIL  fresh-profile.md" in result.stdout
    assert "old-name.md" not in result.stdout
    assert "old-profile.md" not in result.stdout

    sample.write_text(MINIMAL_PROFILE.replace("new_aesthetic: true", "new_aesthetic: false"))
    fresh.write_text(MINIMAL_PROFILE.replace("slug: sample-profile", "slug: fresh-profile"))
    result = subprocess.run(command, capture_output=True, text=True, cwd=tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
