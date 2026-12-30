#!/usr/bin/env python3
"""Compare a public AFS catalog with a historical or current release."""

import argparse
import io
import json
import re
import subprocess
import tarfile
from pathlib import Path

from validate_links import markdown_anchors
from validation_common import RESEARCH_EXEMPTIONS, parse_frontmatter

RELEASE = "7dc483829105af89edf7b8d75594d5fafbb7439c"
REPOSITORY = "alexiseverage/aesthetic-frontend-skills"
MANIFEST = "skills/aesthetic-literacy/references/aesthetic-manifest.json"
ENTRIES = "skills/aesthetic-literacy/aesthetics"
EXCLUDED = {f"{ENTRIES}/{slug}.md" for slug in RESEARCH_EXEMPTIONS}


def git(*args):
    return subprocess.check_output(["git", *args])


def commit(revision):
    return git("rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}").decode().strip()


def latest_release():
    try:
        release = json.loads(subprocess.check_output(["gh", "api", f"repos/{REPOSITORY}/releases/latest"]))
    except (OSError, subprocess.CalledProcessError, ValueError) as exc:
        raise ValueError("check GitHub access and gh authentication") from exc
    tag = release.get("tag_name") if isinstance(release, dict) else None
    if (not isinstance(tag, str) or not re.fullmatch(r"catalog-\d{4}-\d{2}-\d{2}(-\d+)?", tag)
            or release.get("draft") is not False or release.get("prerelease") is not False):
        raise ValueError("expected a stable catalog tag from GitHub")
    print(f"Latest stable release {tag}")
    try:
        depth = ["--depth=1"] if git("rev-parse", "--is-shallow-repository").strip() == b"true" else []
        git("fetch", "--no-tags", *depth, f"https://github.com/{REPOSITORY}.git", f"refs/tags/{tag}")
        return commit("FETCH_HEAD")
    except subprocess.CalledProcessError as exc:
        raise ValueError(f"cannot fetch or resolve {tag}") from exc


def files(revision):
    if revision:
        skip = [f":(exclude){path}" for path in sorted(EXCLUDED)]
        archive = git("archive", revision, "skills", "README.md", *skip)
        with tarfile.open(fileobj=io.BytesIO(archive)) as package:
            return {
                item.name: package.extractfile(item).read().decode()
                for item in package
                if item.isfile() and (item.name == MANIFEST or item.name.endswith(".md"))
            }
    paths = [Path("README.md"), Path(MANIFEST), *sorted(Path("skills").rglob("*.md"))]
    return {p.as_posix(): p.read_text(encoding="utf-8") for p in paths
            if p.as_posix() not in EXCLUDED and p.is_file()}


def records(manifest):
    return {item["slug"]: item for item in manifest["entries"]
            if item["slug"] not in RESEARCH_EXEMPTIONS}


def subsets(entry):
    return [s for s in entry.get("subsets", []) if s not in RESEARCH_EXEMPTIONS]


def manifest_changes(original, current):
    released = json.loads(original[MANIFEST])
    candidate = json.loads(current[MANIFEST])
    old, new = records(released), records(candidate)
    canonical = sum(record["status"] == "canonical" for record in old.values())
    print(f"Released scope {canonical} canonical, {len(old) - canonical} redirects")
    breaks = []
    if type(candidate.get("schemaVersion")) is not int or candidate["schemaVersion"] != 1:
        breaks.append("schemaVersion must remain 1")
    existing = [slug for slug in new if slug in old]
    expected = [slug for slug in old if slug in new]
    for before, after in zip(expected, existing):
        if before != after:
            breaks.append(f"relative order changed at {before} → {after}")
            break
    for slug, record in old.items():
        if slug not in new:
            breaks.append(f"missing slug {slug}")
            continue
        for field in ("label", "family", "status", "aliases", "variants", "redirect"):
            before, after = record.get(field), new[slug].get(field)
            if before != after:
                breaks.append(f"{slug} {field} {before!r} → {after!r}")
        for field in ("sourceForms", "interfaceTasks"):
            before, after = record.get(field, []), new[slug].get(field, [])
            if before != after:
                print(f"Discovery {slug} {field} {before!r} → {after!r}")
    return breaks


def markdown_changes(original, current):
    breaks = []
    for path, text in original.items():
        if not path.endswith(".md") or text == current.get(path):
            continue
        if path not in current:
            breaks.append(f"missing {path}")
            continue
        metadata, body = parse_frontmatter(text)
        edited, updated = parse_frontmatter(current[path])
        if path.endswith("/SKILL.md") and metadata["name"] != (edited or {}).get("name"):
            breaks.append(f"{path} changed skill name {metadata['name']}")
        if path.startswith(ENTRIES + "/"):
            before, after = subsets(metadata), subsets(edited or {})
            if before != after:
                breaks.append(f"{Path(path).stem} subsets {before} → {after}")
        if path.startswith("skills/") and body != updated and not path.endswith("/aesthetic-index.md"):
            print(f"Guidance changed in {path}")
        for section in sorted(markdown_anchors(body) - markdown_anchors(updated)):
            breaks.append(f"{path} lost section #{section}")
    return breaks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    baseline = parser.add_mutually_exclusive_group()
    baseline.add_argument("--baseline", default=RELEASE, help="local revision (default: historical release)")
    baseline.add_argument("--latest", action="store_true", help="fetch the latest stable release via gh")
    parser.add_argument("--revision", help="candidate revision (default: working tree)")
    args = parser.parse_args()
    # Fetching the latest stable tag replaces FETCH_HEAD, a valid candidate ref.
    revision = commit(args.revision) if args.revision else None
    try:
        base = latest_release() if args.latest else commit(args.baseline)
    except ValueError as exc:
        parser.error(f"unavailable latest baseline, {exc}")
    except subprocess.CalledProcessError:
        parser.error(f"unavailable baseline {args.baseline!r}, fetch the release commit first")
    print(f"Release {base}")
    print("Candidate", revision or f"working tree at {commit('HEAD')}")
    try:
        original = files(base)
    except subprocess.CalledProcessError:
        parser.error(f"unavailable baseline {base}, cannot read the released tree")
    if MANIFEST not in original:
        parser.error(f"unavailable baseline {base}, missing {MANIFEST}")
    current = files(revision)
    breaks = manifest_changes(original, current) + markdown_changes(original, current)
    if breaks:
        print("Separate migration review required")
        for change in breaks:
            print(" -", change)
        return 1
    print("No compatibility breaks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
