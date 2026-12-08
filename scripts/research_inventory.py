#!/usr/bin/env python3
"""Report the catalog's research inventory and queue at a Git revision."""

import argparse
import io
import json
import re
import subprocess
import tarfile
from pathlib import Path

from audit_media import audit
from validation_common import parse_frontmatter

REPO_ROOT = Path(__file__).resolve().parents[1]
PUBLIC_REPO = "https://github.com/alexiseverage/aesthetic-frontend-skills"
MANIFEST = "skills/aesthetic-literacy/references/aesthetic-manifest.json"
BASELINE_REVISION = "5be22c30c3ad4587174b5c0bd388a52b2a5424da"
# Keep the approved triage pinned independently of the catalog revision it reviews.
# This is the committed Git blob for docs/research-inventory-baseline.json.
BASELINE_REVIEWS_BLOB = "c523f00284ac1b0cf407bacf47898e19358a5f6b"
DISPOSITIONS = {"research", "synthesis", "rights-review", "documented-limitation", "no-further-action"}
RESEARCH_EXEMPTIONS = {"xlyk": "Permanent named exception to research and enrichment policy."}
EDITORIAL_PHRASES = {
    "generic-source-captions": "observed palette, layout, texture, iconography, and interaction conventions were used to ground the synthesis.",
    "generic-dimension-synthesis": "The listed full-artifact observations support the retained canonical guidance",
    "shared-seasonal-type-row": "Artifact-specific display lettering paired with readable body text.",
    "legacy-percentage-heading": "Canonical (≥70%)",
}


def git(*args):
    return subprocess.run(
        ["git", *args], cwd=REPO_ROOT, check=True, capture_output=True
    ).stdout


def source_url(commit, file_path):
    return f"{PUBLIC_REPO}/blob/{commit}/{file_path}"


def checked_ledger(snapshot, paths, commit, slug, declared_count):
    for file_path in (
        f"knowledge/aesthetics/{slug}/media-ledger.json",
        f"knowledge/media-audits/{slug}.json",
    ):
        if file_path in paths:
            counts = audit(json.load(snapshot.extractfile(file_path)))
            return {
                "source": source_url(commit, file_path),
                "checked_artifact_count": counts["qualifying_unique_artifacts"],
                "matches_declared_count": counts["qualifying_unique_artifacts"] == declared_count,
                "modalities": counts["modalities"],
                "validation_errors": counts["errors"],
            }
    return None


def editorial_signals(body):
    signals = [signal for signal, phrase in EDITORIAL_PHRASES.items() if phrase in body]
    if not re.search(r"https?://", body):
        signals.append("no-literal-external-url-in-profile")
    return signals


def rights_work(declared_count, ledger):
    if declared_count > 0 or (ledger and ledger["checked_artifact_count"] > 0):
        return {
            "status": "review-selected-media",
            "remaining_work": "Check credit and permission for each selected reproduction before display or reuse.",
        }
    return {"status": "no-declared-or-checked-corpus", "remaining_work": None}


def recommended_step(profile, review, ledger, signals):
    if review is not None:
        return review["remaining_work"]
    if profile["evidence_level"] == "limited":
        return "Review the limitation and record a disposition with feasible sources and next steps."
    if ledger and (ledger["validation_errors"] or not ledger["matches_declared_count"]):
        return "Review ledger errors and work identity against the profile before publishing a count."
    if signals:
        return "Review flagged passages against the cited work and distinguish current synthesis from history."
    return "Review representative works, scope, and attribution before publication."


def baseline_review(approved, profile):
    count = profile["image_count"]
    if profile["evidence_level"] != "limited":
        rationale = "The approved baseline research ticket awaits a reviewed disposition."
    elif count == 0:
        rationale = "The limited profile declares zero inspected works."
    elif count < 10:
        rationale = f"The limited profile declares {count} works against a minimum of ten."
    else:
        rationale = profile["evidence_limitations"]
    return {
        "disposition": "research",
        "rationale": rationale,
        "remaining_work": approved["remaining_work"],
        "source": f"{PUBLIC_REPO}/issues/{approved['issue']}",
    }


def reviewed_disposition(snapshot, paths, commit, slug):
    file_path = f"knowledge/aesthetics/{slug}/research-disposition.json"
    if file_path not in paths or slug in RESEARCH_EXEMPTIONS:
        return None
    review = json.load(snapshot.extractfile(file_path))
    if not isinstance(review, dict):
        raise ValueError(f"{file_path} must contain a review object")
    disposition = review.get("disposition")
    rationale = review.get("rationale")
    work = review.get("remaining_work")
    if not isinstance(disposition, str) or disposition not in DISPOSITIONS:
        raise ValueError(f"{file_path} has an unknown disposition")
    if not isinstance(rationale, str) or not rationale.strip():
        raise ValueError(f"{file_path} must have a review rationale")
    follow_up_required = disposition != "no-further-action" or "remaining_work" not in review
    if not (isinstance(work, str) and work.strip()) and (follow_up_required or work is not None):
        raise ValueError(f"{file_path} must specify remaining_work")
    return {
        "disposition": disposition,
        "rationale": rationale,
        "remaining_work": work,
        "source": source_url(commit, file_path),
    }


def inventory(revision):
    commit = git("rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}")
    commit = commit.decode("ascii").strip()
    archive = git("archive", commit, "--", MANIFEST, "knowledge")
    baseline_reviews = json.loads(git("cat-file", "blob", BASELINE_REVIEWS_BLOB))
    entries, redirects, queue = [], [], []
    with tarfile.open(fileobj=io.BytesIO(archive)) as snapshot:
        paths = set(snapshot.getnames())
        manifest = json.load(snapshot.extractfile(MANIFEST))
        for entry in sorted(manifest["entries"], key=lambda entry: entry["slug"]):
            slug = entry["slug"]
            canonical_file = f"skills/aesthetic-literacy/aesthetics/{slug}.md"
            if entry["status"] == "redirect":
                redirects.append({**entry, "source": source_url(commit, canonical_file)})
                continue
            profile_file = f"knowledge/aesthetics/{slug}.md"
            profile, body = parse_frontmatter(snapshot.extractfile(profile_file).read().decode("utf-8"))
            exemption = RESEARCH_EXEMPTIONS.get(slug)
            declared_count = profile["image_count"]
            ledger = checked_ledger(snapshot, paths, commit, slug, declared_count)
            signals = editorial_signals(body) if not exemption else []
            review = reviewed_disposition(snapshot, paths, commit, slug)
            if review is None and slug in baseline_reviews:
                review = baseline_review(baseline_reviews[slug], profile)
            entry = {
                **entry,
                "declared_artifact_count": declared_count,
                "evidence_level": profile["evidence_level"],
                "stated_limitation": profile.get("evidence_limitations"),
                "profile_last_updated": profile["last_updated"],
                "ledger": ledger,
                "editorial_signals": signals,
                "rights_review": rights_work(declared_count, ledger),
                "application_eligible": True,
                "wiki_entry_eligible": True,
                "research_exemption": exemption,
                "review": review,
                "recommended_next_step": recommended_step(profile, review, ledger, signals) if not exemption else None,
                "sources": {
                    "canonical": source_url(commit, canonical_file),
                    "profile": source_url(commit, profile_file),
                },
            }
            entries.append(entry)
            needs_research = review["disposition"] == "research" if review else profile["evidence_level"] == "limited"
            if needs_research and not exemption:
                queue.append(slug)

    return {
        "revision": commit,
        "audit_baseline_revision": BASELINE_REVISION,
        "manifest_source": source_url(commit, MANIFEST),
        "counts": {
            "canonical": len(entries),
            "redirects": len(redirects),
            "limited_profiles": sum(entry["evidence_level"] == "limited" for entry in entries),
            "checked_ledgers": sum(entry["ledger"] is not None for entry in entries),
            "research_queue": len(queue),
        },
        "entries": entries,
        "redirects": redirects,
        "queue": queue,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD", help="Git commit or ref (default: HEAD)")
    args = parser.parse_args()
    try:
        report = inventory(args.revision)
    except subprocess.CalledProcessError as error:
        parser.error(error.stderr.decode("utf-8").strip())
    except (KeyError, OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
