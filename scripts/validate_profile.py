#!/usr/bin/env python3
"""
validate_profile.py — Validate aesthetic knowledge profile frontmatter.

Usage:
    python scripts/validate_profile.py
    python scripts/validate_profile.py knowledge/aesthetics/y2k.md
    python scripts/validate_profile.py --allow-missing-frontmatter notes/plain.md
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path
from typing import Any

try:
    from jsonschema import Draft7Validator, FormatChecker
except ImportError:
    sys.exit("Error: jsonschema is required. Install it with: pip install jsonschema")

try:
    import yaml  # noqa: F401 - imported to preserve clear dependency failure with validation_common
except ImportError:
    sys.exit("Error: pyyaml is required. Install it with: pip install pyyaml")

from authoring_record import work_record_errors
from validation_common import RESEARCH_EXEMPTIONS, is_redirect, missing_body_markers, parse_frontmatter, split_frontmatter

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = REPO_ROOT / "docs" / "schemas" / "aesthetic-profile.schema.json"
PROFILES_DIR = REPO_ROOT / "knowledge" / "aesthetics"
DICTIONARY_DIR = REPO_ROOT / "skills" / "aesthetic-literacy" / "aesthetics"
TARGET_BODY_SECTIONS = (
    ("## Dimension Synthesis", ("## Dimension Synthesis",)),
    ("## Image Descriptions", ("## Image Descriptions", "no image corpus was collected")),
    ("## Analysis", ("## Analysis",)),
    ("## Connections", ("## Connections",)),
    ("## Research Updates", ("## Research Updates",)),
)
SYNTHESIS_HEADING = re.compile(r"Current Synthesis — (\d{4}-\d{2}-\d{2})")


def load_schema() -> dict[str, Any]:
    if not SCHEMA_PATH.exists():
        sys.exit(f"Schema not found at {SCHEMA_PATH}")
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def schema_errors(data: dict[str, Any], schema: dict[str, Any]) -> list[str]:
    validator = Draft7Validator(schema, format_checker=FormatChecker())
    errors: list[str] = []
    for error in sorted(validator.iter_errors(data), key=lambda item: list(item.path)):
        path = ".".join(str(part) for part in error.path)
        if path:
            errors.append(f"Field '{path}': {error.message}")
        else:
            errors.append(error.message)
    return errors


def parse_iso_date(value: Any) -> date | None:
    if not isinstance(value, str):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def cross_field_errors(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    evidence_level = data.get("evidence_level")
    image_count = data.get("image_count")
    if isinstance(image_count, int):
        if evidence_level == "standard" and image_count < 10:
            errors.append("standard evidence requires image_count >= 10")
        if evidence_level == "limited" and image_count >= 10:
            limitations = data.get("evidence_limitations")
            if not isinstance(limitations, str) or not limitations.strip():
                errors.append("limited evidence with image_count >= 10 requires explicit evidence_limitations")

    first_researched = parse_iso_date(data.get("first_researched"))
    last_updated = parse_iso_date(data.get("last_updated"))
    if first_researched and last_updated and last_updated < first_researched:
        errors.append("last_updated must be on or after first_researched")
    return errors


def target_schema_warnings(body: str) -> list[str]:
    return [f"Missing target body section: '{section}'" for section in missing_body_markers(body, TARGET_BODY_SECTIONS)]


def without_fenced_code(body: str) -> str:
    visible_lines: list[str] = []
    open_fence = ""
    for line in body.splitlines():
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if open_fence:
            if match and match[1].startswith(open_fence) and not match[2].strip():
                open_fence = ""
        elif match and (match[1][0] == "~" or "`" not in match[2]):
            open_fence = match[1]
        else:
            visible_lines.append(line)
    return "\n".join(visible_lines)


def authoring_errors(frontmatter: dict[str, Any], body: str) -> list[str]:
    sections = re.split(r"^## (.+)$", body, flags=re.M)
    headings = sections[1::2]
    contents = dict(zip(headings, sections[2::2]))
    syntheses = [heading for heading in headings if heading.startswith("Current Synthesis")]
    errors: list[str] = []
    heading = syntheses[0] if syntheses else ""
    synthesis = SYNTHESIS_HEADING.fullmatch(heading)
    if len(syntheses) != 1 or not synthesis or not contents[heading].strip():
        errors.append("Provide one nonempty 'Current Synthesis — YYYY-MM-DD' section")
    else:
        if heading != headings[0]:
            errors.append("Current Synthesis must be the first section")
        current_date = parse_iso_date(synthesis[1])
        if not current_date:
            errors.append("Current Synthesis must have a valid ISO date")
        else:
            first = parse_iso_date(frontmatter.get("first_researched"))
            latest = parse_iso_date(frontmatter.get("last_updated"))
            if first and latest and not first <= current_date <= latest:
                errors.append("Current Synthesis date must be within the profile's research dates")
        updates = contents.get("Research Updates", "")
        if not re.search(rf"^- {synthesis[1]}: \S", updates, flags=re.M):
            errors.append("Research Updates must record the current synthesis date")
    record_heading = "Work and Claim Record (v1)"
    if headings.count(record_heading) != 1:
        errors.append(f"Provide one '{record_heading}' section")
    else:
        errors.extend(work_record_errors(contents[record_heading]))
    return errors


def validate_file(
    path: Path,
    schema: dict[str, Any],
    *,
    allow_missing_frontmatter: bool,
    schema_mode: str,
    require_authoring_format: bool,
) -> tuple[bool, int]:
    frontmatter, body = split_frontmatter(path)
    if frontmatter is None:
        print(f"  SKIP  {path.name} — no YAML frontmatter found" if allow_missing_frontmatter else f"  FAIL  {path.name}")
        if not allow_missing_frontmatter:
            print("          no YAML frontmatter found")
        return allow_missing_frontmatter, 0
    if "__frontmatter_type_error__" in frontmatter:
        print(f"  FAIL  {path.name}")
        print(f"          YAML frontmatter must be an object, got {frontmatter['__frontmatter_type_error__']}")
        return False, 0

    errors = schema_errors(frontmatter, schema)

    slug = frontmatter.get("slug")
    if isinstance(slug, str) and slug != path.stem:
        errors.append(f"Field 'slug': value '{slug}' does not match filename '{path.stem}'")

    errors.extend(cross_field_errors(frontmatter))
    legacy_authoring = (
        slug not in RESEARCH_EXEMPTIONS and "authoring_format" not in frontmatter
    )
    adoption_message = "Use authoring_format: 1 for new or substantively revised profiles"
    if legacy_authoring and require_authoring_format:
        errors.append(adoption_message)
    if slug not in RESEARCH_EXEMPTIONS and frontmatter.get("authoring_format") == 1:
        body = without_fenced_code(body)
        errors.extend(authoring_errors(frontmatter, body))

    warnings: list[str] = []
    if schema_mode != "legacy":
        warnings = target_schema_warnings(body)
        if schema_mode == "strict":
            errors.extend(warnings)
            warnings = []

    if errors:
        print(f"  FAIL  {path.name}")
        for error in errors:
            print(f"          {error}")
        return False, 0

    if legacy_authoring and schema_mode != "legacy":
        print(f"  AUTHORING DIAGNOSTIC  {path.name} — {adoption_message}")

    if warnings:
        print(f"  WARN  {path.name}")
        for warning in warnings:
            print(f"          {warning}")
        return True, len(warnings)

    print(f"  OK    {path.name}")
    return True, 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate aesthetic profile frontmatter")
    parser.add_argument(
        "--allow-missing-frontmatter",
        action="store_true",
        help="Skip markdown files without YAML frontmatter instead of failing them",
    )
    parser.add_argument(
        "--require-authoring-format",
        action="store_true",
        help="Require the current authoring format for explicitly selected new or substantially revised profiles",
    )
    parser.add_argument(
        "--authoring-base",
        metavar="REVISION",
        help="Require the authoring format for new profiles and canonical entries, and preserve prior opt-ins",
    )
    parser.add_argument(
        "--schema-mode",
        choices=("legacy", "warn", "strict"),
        default="legacy",
        help="Target schema enforcement: legacy default, warn-only audit, or strict failures",
    )
    parser.add_argument("paths", nargs="*", help="Profile markdown files to validate")
    args = parser.parse_args()
    if args.require_authoring_format and not args.paths:
        parser.error("--require-authoring-format needs the paths of the new or substantively revised profiles")
    if args.authoring_base and args.paths:
        parser.error("--authoring-base selects repository paths automatically")
    if (args.authoring_base or args.require_authoring_format) and args.allow_missing_frontmatter:
        parser.error("Authoring checks need profile frontmatter")
    return args


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=REPO_ROOT, capture_output=True, text=True, check=True,
    ).stdout


def authoring_paths(revision: str) -> list[Path]:
    """Select tracked additions, promotions and changed, already-versioned profiles."""
    base = git("rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}").strip()
    changes = git(
        "diff", "--name-status", "-z", "--no-renames", "--diff-filter=AM", base, "--",
        str(PROFILES_DIR.relative_to(REPO_ROOT)), str(DICTIONARY_DIR.relative_to(REPO_ROOT)),
    ).rstrip("\0").split("\0")

    paths: set[Path] = set()
    for status, filename in zip(changes[::2], changes[1::2]):
        path = REPO_ROOT / filename
        if path.suffix != ".md" or path.parent not in (DICTIONARY_DIR, PROFILES_DIR):
            continue
        previous = {}
        if status == "M":
            previous, _ = parse_frontmatter(git("show", f"{base}:{filename}"))
            previous = previous or {}
        if path.parent == PROFILES_DIR:
            if status == "A" or "authoring_format" in previous:
                paths.add(path)
        elif status == "A" or is_redirect(previous):
            current, _ = split_frontmatter(path)
            if current and not is_redirect(current):
                paths.add(PROFILES_DIR / path.name)
    return sorted(paths)


def main() -> None:
    args = parse_args()
    schema = load_schema()

    require_authoring = bool(args.authoring_base or args.require_authoring_format)
    if args.authoring_base:
        try:
            paths = authoring_paths(args.authoring_base)
        except subprocess.CalledProcessError as error:
            sys.exit(f"Cannot compare authoring changes against {args.authoring_base}: {error.stderr.strip()}")
        if not paths:
            print("No new canonical entries, new profiles or changed versioned profiles.")
            return
    elif args.paths:
        paths = [Path(p) for p in args.paths]
    else:
        if not PROFILES_DIR.exists():
            sys.exit(f"Profiles directory not found: {PROFILES_DIR}\nRun scripts/doctor.sh to check your setup.")
        paths = sorted(PROFILES_DIR.glob("*.md"))
        if not paths:
            print("No profiles found in knowledge/aesthetics/ — nothing to validate.")
            return

    failed = 0
    warning_count = 0
    for path in paths:
        if not path.exists():
            print(f"  ERROR {path} — file not found")
            failed += 1
            continue
        valid, warnings = validate_file(
            path,
            schema,
            allow_missing_frontmatter=args.allow_missing_frontmatter,
            schema_mode="strict" if require_authoring else args.schema_mode,
            require_authoring_format=require_authoring,
        )
        warning_count += warnings
        if not valid:
            failed += 1

    total = len(paths)
    passed = total - failed
    print(f"\n{passed}/{total} profiles valid", end="")
    if failed:
        print(f", {failed} failed")
        sys.exit(1)
    if warning_count:
        print(f", {warning_count} target-schema warning(s)")
    else:
        print()


if __name__ == "__main__":
    main()
