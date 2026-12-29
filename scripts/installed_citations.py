#!/usr/bin/env python3
"""Check the exact outstanding package escapes and the migrated research citations."""

import argparse
import csv
import json
import subprocess
from collections import Counter
from pathlib import Path

from validate_links import LINK_RE, REPO_ROOT, markdown_anchors, should_check, target_error
from validation_common import RESEARCH_EXEMPTIONS

REVISION = "7dc483829105af89edf7b8d75594d5fafbb7439c"
BLOB = f"https://github.com/alexiseverage/aesthetic-frontend-skills/blob/{REVISION}/"
INVENTORY = REPO_ROOT / "docs/citations"


def references(skill):
    manifest = json.loads((skill / "references/aesthetic-manifest.json").read_text())
    for entry in manifest["entries"]:
        slug = entry["slug"]
        if slug in RESEARCH_EXEMPTIONS:
            continue
        path = skill / "aesthetics" / f"{slug}.md"
        for match in LINK_RE.finditer(path.read_text()):
            target = match[2]
            if target.startswith(BLOB) or (should_check(target) and target_error(path, target, skill)):
                yield entry["family"], slug, target


def pinned(released):
    target = released.removeprefix("../../../")
    # The released links named a missing heading in these two dated research profiles.
    if target in {
        "knowledge/aesthetics/arts-and-crafts.md#research-updates--2026-11-12",
        "knowledge/aesthetics/vienna-secession.md#research-updates--2026-11-12",
    }:
        target = target.partition("#")[0] + "#direct-visual-research--2026-11-12"
    return BLOB + target


def expected(inventory):
    for path in sorted(inventory.glob("*.tsv")):
        with path.open() as rows:
            for row in csv.DictReader(rows, delimiter="\t"):
                slug, released = row["entry"], row["released"]
                if slug in RESEARCH_EXEMPTIONS:
                    continue
                target = {"pending": released, "pinned": pinned(released)}[row["status"]]
                yield path.stem, slug, target


def git(*args):
    return subprocess.check_output(["git", *args], cwd=REPO_ROOT, text=True)


def destination_errors(references):
    """Check the public commit, even if the checkout has newer research."""
    citations = [target.removeprefix(BLOB) for _, _, target in references if target.startswith(BLOB)]
    paths = {target.partition("#")[0] for target in citations}
    if not paths:
        return
    files = set(git("ls-tree", "-r", "--name-only", REVISION, "--", *sorted(paths)).splitlines())
    for target in citations:
        path, _, fragment = target.partition("#")
        if path not in files:
            yield f"missing research file at {REVISION}: {target}"
        elif fragment and fragment not in markdown_anchors(git("show", f"{REVISION}:{path}")):
            yield f"broken research anchor at {REVISION}: {target}"


def validate(skill, inventory):
    wanted, found = Counter(expected(inventory)), Counter(references(skill))
    for reference in (found - wanted).elements():
        print("unexpected:", *reference)
    for reference in (wanted - found).elements():
        print("missing:", *reference)
    errors = list(destination_errors(found))
    for error in errors:
        print(error)
    pending = [slug for _, slug, target in found.elements() if not target.startswith(BLOB)]
    print(f"{len(pending)} pending in {len(set(pending))} entries, {found.total() - len(pending)} pinned")
    return wanted == found and not errors


def migrate(skill, inventory, families):
    changes = [(family, slug, target) for family, slug, target in expected(inventory)
               if family in families and not target.startswith(BLOB)]
    errors = list(destination_errors((family, slug, pinned(target)) for family, slug, target in changes))
    if errors:
        raise SystemExit("\n".join(errors))
    for family, slug, target in changes:
        path = skill / "aesthetics" / f"{slug}.md"
        data = path.read_bytes()
        old = f"]({target})".encode()
        if data.count(old) != 1:
            raise SystemExit(f"Review ambiguous reference in {path}: {target}")
        path.write_bytes(data.replace(old, f"]({pinned(target)})".encode()))
        print(family, slug, target)
    for family in families:
        ledger = inventory / f"{family}.tsv"
        ledger.write_text(ledger.read_text().replace("\tpending\n", "\tpinned\n"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", type=Path, nargs="?", default=REPO_ROOT / "skills/aesthetic-literacy")
    parser.add_argument("--inventory", type=Path, default=INVENTORY)
    parser.add_argument("--migrate", nargs="+", choices=sorted(p.stem for p in INVENTORY.glob("*.tsv")))
    args = parser.parse_args()
    if not validate(args.skill, args.inventory):
        return 1
    if args.migrate:
        migrate(args.skill, args.inventory, args.migrate)
        return int(not validate(args.skill, args.inventory))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
