#!/usr/bin/env python3
"""Validate relative links and image/screenshot references in markdown files."""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlparse

from markdown_it import MarkdownIt

REPO_ROOT = Path(__file__).resolve().parent.parent

MARKDOWN = MarkdownIt("commonmark", {"inline_definitions": True}).enable("table")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
SKIP_DIRS = {".git", ".pytest_cache", "__pycache__", ".ruff_cache", ".worktrees"}


def outside_fences(text: str) -> str:
    """Ignore examples delimited by backticks or tildes, including longer outer fences."""
    lines = []
    fence = ""
    for line in text.splitlines():
        marker = FENCE_RE.match(line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = ""
        elif marker and not (marker[1].startswith("`") and "`" in marker[2]):
            fence = marker[1]
            lines.append("")
        else:
            lines.append(line)
    return "\n".join(lines)


@dataclass
class MarkdownTargets:
    links: list[str]
    images: list[str]
    definitions: list[str]

    def destinations(self) -> set[str]:
        return set(self.links + self.images + self.definitions)


def markdown_targets(text: str) -> MarkdownTargets:
    """Keep each rendered link use separate from images and reference definitions."""
    targets = MarkdownTargets([], [], [])
    for block in MARKDOWN.parse(text):
        if block.type == "definition":
            targets.definitions.append(block.meta["url"])
        for token in block.children or ():
            if token.type == "link_open":
                targets.links.append(token.attrs["href"])
            elif token.type == "image":
                targets.images.append(token.attrs["src"])
    return targets


def markdown_anchors(text: str) -> set[str]:
    """GitHub section IDs for the plain ATX headings used in the research profiles."""
    anchors = set()
    for heading in re.findall(r"^#{1,6}[ \t]+(.+)$", outside_fences(text), re.MULTILINE):
        base = re.sub(r"[^\w -]", "", heading.strip().lower()).replace(" ", "-")
        anchor = base
        number = 0
        while anchor in anchors:
            number += 1
            anchor = f"{base}-{number}"
        anchors.add(anchor)
    return anchors


def markdown_paths(root: Path) -> list[Path]:
    if root.is_file():
        return [root]
    paths: list[Path] = []
    for path in root.rglob("*.md"):
        relative_parts = path.relative_to(root).parts
        if any(part in SKIP_DIRS for part in relative_parts):
            continue
        paths.append(path)
    return sorted(paths)


def should_check(target: str) -> bool:
    if not target or target.startswith("#") or target.startswith("mailto:"):
        return False
    parsed = urlparse(target)
    if parsed.scheme or parsed.netloc:
        return False
    return True


def target_error(source: Path, target: str, root: Path) -> str | None:
    path_part = unquote(target.split("#", 1)[0])
    if not path_part:
        return None
    target_path = Path(path_part)
    if target_path.is_absolute():
        return f"absolute filesystem path is not portable in {source}: {unquote(target)}"

    resolved_root = root.resolve()
    resolved = (source.parent / target_path).resolve()
    try:
        resolved.relative_to(resolved_root)
    except ValueError:
        return f"relative link escapes validation root in {source}: {unquote(target)}"
    if not resolved.exists():
        return f"broken relative link in {source}: {unquote(target)}"
    return None


def validate_file(path: Path, root: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    for target in sorted(markdown_targets(text).destinations()):
        if not should_check(target):
            continue
        error = target_error(path, target, root)
        if error:
            errors.append(error)
    return errors


def main() -> None:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO_ROOT
    paths = markdown_paths(root)
    if not paths:
        sys.exit(f"No markdown files found under {root}")

    errors: list[str] = []
    for path in paths:
        errors.extend(validate_file(path, root))

    if errors:
        for error in errors:
            print(f"  FAIL  {error}")
        print(f"\n{len(errors)} broken relative link(s) found across {len(paths)} markdown files checked")
        sys.exit(1)

    print(f"{len(paths)} markdown files checked; no broken relative links found")


if __name__ == "__main__":
    main()
