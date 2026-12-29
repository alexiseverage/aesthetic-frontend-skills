#!/usr/bin/env python3
"""Validate relative links and image/screenshot references in markdown files."""

from __future__ import annotations

import re
import string
import sys
from collections.abc import Iterator
from pathlib import Path
from urllib.parse import unquote, urlparse

REPO_ROOT = Path(__file__).resolve().parent.parent

# Inline links and reference definitions capture either an angle-delimited
# destination or a bare one. Keep escapes intact until we know its boundaries.
SPACE = r"[ \t]*(?:\n[ \t]*)?"
ESCAPE_RE = re.compile(rf"\\([{re.escape(string.punctuation)}])")
LABEL = r"\[(?:\\.|[^\]\\])*\]"
ANGLE = r"<((?:\\.|[^<>\\\n])+)>"
# A bare inline path may include a parenthesized filename like guide(v1).md.
BARE = r"((?:\\.|[^()\\\s]|\((?:\\.|[^()\\\s])*\))+)"
TITLE = r"""(?:"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|\((?:\\.|[^)\\])*\))"""
# An odd number of backslashes before the opening bracket makes it literal.
LINK_RE = re.compile(
    rf"(?<!\\)(?:\\\\)*{LABEL}\({SPACE}(?:{ANGLE}|{BARE})(?:\s+{TITLE})?{SPACE}\)"
)
REFERENCE_RE = re.compile(r"^ {0,3}" + rf"{LABEL}:{SPACE}(?:{ANGLE}|(\S+))", re.M)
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


def markdown_targets(text: str) -> Iterator[str]:
    """Yield each inline destination and reference definition outside fenced examples."""
    prose = outside_fences(text)
    for pattern in (LINK_RE, REFERENCE_RE):
        for match in pattern.finditer(prose):
            yield ESCAPE_RE.sub(r"\1", match[1] or match[2])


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
        return f"absolute filesystem path is not portable in {source}: {target}"

    resolved_root = root.resolve()
    resolved = (source.parent / target_path).resolve()
    try:
        resolved.relative_to(resolved_root)
    except ValueError:
        return f"relative link escapes validation root in {source}: {target}"
    if not resolved.exists():
        return f"broken relative link in {source}: {target}"
    return None


def validate_file(path: Path, root: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    for target in markdown_targets(text):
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
