#!/usr/bin/env python3
"""Shared helpers for repository validation scripts."""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path
from typing import Any

import yaml

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---(?:\n|$)", re.DOTALL)
SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RESEARCH_EXEMPTIONS = {
    slug: "Permanent named exception to research and enrichment policy."
    for slug in ("xlyk", "probnaya")
}


def split_frontmatter(path: Path) -> tuple[dict[str, Any] | None, str]:
    return parse_frontmatter(path.read_text(encoding="utf-8"))


def parse_frontmatter(text: str) -> tuple[dict[str, Any] | None, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None, text
    data = yaml.safe_load(match.group(1))
    if data is None:
        data = {}
    if not isinstance(data, dict):
        return {"__frontmatter_type_error__": type(data).__name__}, text[match.end() :]
    return data, text[match.end() :]


def is_string_list(value: Any) -> bool:
    return isinstance(value, list) and all(isinstance(item, str) for item in value)


def is_redirect(frontmatter: dict[str, Any]) -> bool:
    return "redirect" in frontmatter or "superseded_by" in frontmatter


def normalize_identity(value: str) -> str:
    """Normalize public names across case, whitespace, and punctuation variants."""
    normalized = unicodedata.normalize("NFKC", value).casefold()
    words = "".join(
        character if character.isalnum() else " " for character in normalized
    ).split()
    return " ".join(words)


def named_variants(frontmatter: dict[str, Any]) -> tuple[tuple[str, str], ...]:
    variants = frontmatter.get("variants", [])
    if not isinstance(variants, list):
        raise ValueError("Field 'variants' must be an array of name/emphasis records")
    if variants and ("redirect" in frontmatter or "superseded_by" in frontmatter):
        raise ValueError("Only canonical entries may declare named variants")
    result = []
    for index, variant in enumerate(variants):
        if not isinstance(variant, dict):
            raise ValueError(f"Field 'variants[{index}]' requires a name and emphasis")
        name, emphasis = variant.get("name"), variant.get("emphasis")
        if not isinstance(name, str) or not normalize_identity(name):
            raise ValueError(f"Field 'variants[{index}].name' requires a searchable name")
        if not isinstance(emphasis, str) or not emphasis.strip():
            raise ValueError(f"Field 'variants[{index}].emphasis' requires a non-empty description")
        result.append((name.strip(), emphasis.strip()))
    return tuple(result)


def missing_body_markers(body: str, markers: tuple[tuple[str, tuple[str, ...]], ...]) -> list[str]:
    """Return canonical marker names whose accepted variants are absent from markdown body."""
    missing: list[str] = []
    for canonical, alternatives in markers:
        if not any(alternative in body for alternative in alternatives):
            missing.append(canonical)
    return missing
