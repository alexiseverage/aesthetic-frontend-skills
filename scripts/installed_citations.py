#!/usr/bin/env python3
"""Check standalone skill links and verify public citations against their cited Git trees."""

import argparse
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote

from validate_links import REPO_ROOT, markdown_anchors, markdown_paths, markdown_targets, should_check, target_error
from validation_common import FRONTMATTER_RE, RESEARCH_EXEMPTIONS

BLOB = "https://github.com/alexiseverage/aesthetic-frontend-skills/blob/"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=REPO_ROOT, text=True)


def decoded_destination(target):
    """Split first so an encoded # remains part of the filename."""
    path, _, fragment = target.partition("#")
    return unquote(path), unquote(fragment)


def has_section(text, fragment):
    # The closing YAML delimiter would otherwise create a Setext heading.
    return fragment in markdown_anchors(FRONTMATTER_RE.sub("", text, count=1))


def destination_errors(revision, citations):
    """Check the cited commit, even if the checkout has newer research."""
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        yield f"expected a pinned revision: {BLOB}{revision}/{citations[0]}"
        return
    try:
        files = set(git("ls-tree", "-r", "-z", "--name-only", revision).rstrip("\0").split("\0"))
    except subprocess.CalledProcessError:
        yield f"cannot verify citations without commit {revision}. Fetch the cited revision first."
        return
    for target in citations:
        path, fragment = decoded_destination(target)
        if path not in files:
            yield f"missing research file at {revision}: {target}"
        elif fragment and not has_section(git("show", f"{revision}:{path}"), fragment):
            yield f"broken research anchor at {revision}: {target}"


def local_error(source, target, skill):
    error = target_error(source, target, skill)
    if error:
        return error
    path, fragment = decoded_destination(target)
    destination = source.parent / path if path else source
    if fragment and destination.suffix == ".md" and not has_section(destination.read_text(), fragment):
        return f"broken local anchor in {source}: {target}"


def validate(root):
    errors = []
    citations = defaultdict(Counter)
    paths = [path for path in markdown_paths(root) if path.stem not in RESEARCH_EXEMPTIONS]
    if not paths:
        print(f"No markdown files found under {root}")
        return False
    single_skill = (root / "SKILL.md").is_file()
    for path in paths:
        skill = root if single_skill else root / path.relative_to(root).parts[0]
        targets = markdown_targets(path.read_text())
        uses = Counter(targets.links)
        for target in sorted(targets.destinations()):
            if target.startswith(BLOB):
                revision, _, destination = target.removeprefix(BLOB).partition("/")
                # Verify even unused definitions, which contribute zero reader links.
                citations[revision][destination] += uses[target]
            elif should_check(target) or target.startswith("#"):
                if error := local_error(path, target, skill):
                    errors.append(error)

    for revision, counts in citations.items():
        errors.extend(destination_errors(revision, sorted(counts)))
        if counts.total():
            print(f"{counts.total()} citations at {revision}")
    for error in errors:
        print(error)
    return not errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=REPO_ROOT / "skills",
                        help="directory of installed skills or a single skill directory")
    args = parser.parse_args()
    return int(not validate(args.root))


if __name__ == "__main__":
    raise SystemExit(main())
