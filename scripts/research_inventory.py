#!/usr/bin/env python3
"""Report the catalog's research inventory and queue at a Git revision."""

import argparse
import io
import json
import re
import subprocess
import tarfile
from collections import Counter
from pathlib import Path

from audit_media import audit
from validation_common import RESEARCH_EXEMPTIONS, parse_frontmatter

REPO_ROOT = Path(__file__).resolve().parents[1]
PUBLIC_REPO = "https://github.com/alexiseverage/aesthetic-frontend-skills"
MANIFEST = "skills/aesthetic-literacy/references/aesthetic-manifest.json"
BASELINE_REVISION = "5be22c30c3ad4587174b5c0bd388a52b2a5424da"
# Keep the approved triage pinned independently of the catalog revision it reviews.
# This is the committed Git blob for docs/research-inventory-baseline.json.
BASELINE_REVIEWS_BLOB = "c523f00284ac1b0cf407bacf47898e19358a5f6b"
DISPOSITIONS = {"research", "synthesis", "rights-review", "documented-limitation", "no-further-action"}
EDITORIAL_PHRASES = {
    "generic-source-captions": "observed palette, layout, texture, iconography, and interaction conventions were used to ground the synthesis.",
    "generic-dimension-synthesis": "The listed full-artifact observations support the retained canonical guidance",
    "shared-seasonal-type-row": "Artifact-specific display lettering paired with readable body text.",
    "legacy-percentage-heading": "Canonical (≥70%)",
}


# Fixed reviews from #289 at 1d0000a. Later dispositions change the live queue only.
EDITORIAL_COHORTS = {
    "research": """
        casino chibi-mecha companion-bot cottagecore cute-tech dieselpunk kidcore nanopunk
        post-apocalyptic-scavenged-tech space-western steampunk uncanny-android
    """.split(),
    "synthesis": """
        1990s-minimalism ai-slop-synthetic-corporate-art anime-mecha-realism apple-core-tech
        art-deco art-nouveau arts-and-crafts atomic-age balletcore barbiecore bauhaus biomechanical
        board-game-box-art brutalism cassette-futurism chinoiserie claymorphism clowncore
        coastal-grandmother cyberpunk cybersigilism dark-academia dreamcore-weirdcore
        fairground-carnival-poster-art frutiger-aero german-expressionist-horror glassmorphism
        glitch gorpcore gothic-revival harvest-market-chalkboard lotto maximalism mecha-kaiju
        neumorphism new-wave-typography scandi-noir skeuomorphism solarpunk streamline-moderne
        swiss-international synthwave tiki-polynesian-pop vaporwave vienna-secession wabi-sabi-slow-living
    """.split(),
    "shared_prose": """
        aim-classic-instant-messenger aol-channel-desktop cubicle-era-groupware dungeon-synth fairycore
        flash-portal-vernacular ivy-league-prep mermaidcore new-age-dolphin-fantasy palm-beach-prep
        piratecore princesscore psychonaut-vault-web vampire-goth wunderkammer
    """.split(),
    "copy": """
        cassette-futurism chibi-mecha cute-tech nanopunk post-apocalyptic-scavenged-tech
        space-western uncanny-android
    """.split(),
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


COPY_MARKERS = {
    "malformed-dimension": ("7-Dimension Profile", re.compile(
        r"Common extensions include Adjacent aesthetics|Variant treatments include Mainstream adaptations"
    )),
    "stray-css": ("CSS Translation", re.compile(r"\(Adjacent aesthetics can borrow this dimension")),
    "stray-punctuation": (None, re.compile(r"\.,")),
}


def prose_blocks(body):
    """Yield headings and paragraphs, with None at code boundaries to break adjacency."""
    paragraph = []
    fence = None
    for line in body.splitlines():
        if fence:
            if fence.fullmatch(line):
                fence = None
            continue

        opening = re.match(r"^ {0,3}(```+|~~~+)", line)
        heading = re.match(r"^ {0,3}#{1,6}\s+", line)
        if line.strip() and not opening and not heading:
            if not paragraph and line.expandtabs(4).startswith("    "):
                yield None
            else:
                paragraph.append(line)
            continue

        if paragraph:
            yield "\n".join(paragraph)
            paragraph = []
        if opening:
            marks = opening.group(1)
            fence = re.compile(rf" {{0,3}}{marks}{marks[0]}*[ \t]*")
            yield None
        elif heading:
            yield line.lstrip()

    if paragraph:
        yield "\n".join(paragraph)


def scan_installed(slug, body, findings, passages):
    section, previous = "", None
    for block in prose_blocks(body):
        if block is None:
            previous = None
            continue
        if block.startswith("#"):
            section = block.lstrip("# ").strip()
            previous = None
            continue
        matches = {"adjacent-duplicate": 0} if block == previous else {}
        for kind, (heading, pattern) in COPY_MARKERS.items():
            if heading is None or section == heading:
                if match := pattern.search(block):
                    matches[kind] = match.start()
        for kind, position in matches.items():
            findings.append({
                "slug": slug, "section": section, "kind": kind,
                "excerpt": block[max(0, position - 50):position + 120],
            })
        for line in block.splitlines():
            if len(line.split()) >= 15:
                passages.setdefault(line, set()).add(slug)
        previous = block


def editorial_summary(snapshot, entries):
    findings, passages = [], {}
    for entry in entries:
        slug = entry["slug"]
        path = f"skills/aesthetic-literacy/aesthetics/{slug}.md"
        installed = snapshot.extractfile(path).read().decode("utf-8")
        scan_installed(slug, parse_frontmatter(installed)[1], findings, passages)

    eligible = {entry["slug"] for entry in entries}
    cohorts = {name: sorted(eligible.intersection(slugs)) for name, slugs in EDITORIAL_COHORTS.items()}
    totals = Counter(item["kind"] for item in findings)
    return {
        "cohorts": cohorts,
        "counts": {
            **{name: len(slugs) for name, slugs in cohorts.items()},
            "distinct": len(set().union(*cohorts.values())),
            **{kind: totals[kind] for kind in ("adjacent-duplicate", *COPY_MARKERS)},
        },
        "findings": findings,
        "shared_passages": [
            {"excerpt": line[:170], "slugs": sorted(slugs), "words": len(line.split())}
            for line, slugs in passages.items() if len(slugs) > 1
        ],
    }


def inventory(revision, *, editorial=False):
    commit = git("rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}")
    commit = commit.decode("ascii").strip()
    sources = [MANIFEST, "knowledge"]
    if editorial:
        sources.append("skills/aesthetic-literacy/aesthetics")
        for slug in RESEARCH_EXEMPTIONS:
            sources.extend((f":(exclude)**/aesthetics/{slug}.md", f":(exclude)knowledge/aesthetics/{slug}",
                            f":(exclude)knowledge/media-audits/{slug}.json"))
    archive = git("archive", commit, "--", *sources)
    baseline_reviews = json.loads(git("cat-file", "blob", BASELINE_REVIEWS_BLOB))
    entries, redirects, queue = [], [], []
    with tarfile.open(fileobj=io.BytesIO(archive)) as snapshot:
        paths = set(snapshot.getnames())
        manifest = json.load(snapshot.extractfile(MANIFEST))
        candidates = manifest["entries"]
        if editorial:
            candidates = [entry for entry in candidates if entry["slug"] not in RESEARCH_EXEMPTIONS]
        for entry in sorted(candidates, key=lambda entry: entry["slug"]):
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

        extra = {"editorial": editorial_summary(snapshot, entries)} if editorial else {}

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
        **extra,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD", help="Git commit or ref (default: HEAD)")
    parser.add_argument("--editorial", action="store_true",
                        help="Exclude research exceptions and report advisory copy findings")
    args = parser.parse_args()
    try:
        report = inventory(args.revision, editorial=args.editorial)
    except subprocess.CalledProcessError as error:
        parser.error(error.stderr.decode("utf-8").strip())
    except (KeyError, OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
