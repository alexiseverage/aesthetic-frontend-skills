#!/usr/bin/env python3
"""Generate public aesthetic catalog artifacts from dictionary frontmatter."""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

from validation_common import named_variants, split_frontmatter

REPO_ROOT = Path(__file__).resolve().parent.parent
DICTIONARY_DIR = REPO_ROOT / "skills" / "aesthetic-literacy" / "aesthetics"
SKILL_PATH = DICTIONARY_DIR.parent / "SKILL.md"
INDEX_PATH = REPO_ROOT / "skills" / "aesthetic-literacy" / "references" / "aesthetic-index.md"
MANIFEST_PATH = (
    REPO_ROOT / "skills" / "aesthetic-literacy" / "references" / "aesthetic-manifest.json"
)


@dataclass(frozen=True)
class Entry:
    slug: str
    label: str
    family: str
    aliases: tuple[str, ...]
    redirect: str | None
    source_forms: tuple[str, ...]
    interface_tasks: tuple[str, ...]
    variants: tuple[tuple[str, str], ...]


def _string_list(value: object) -> tuple[str, ...]:
    if not isinstance(value, list):
        return ()
    return tuple(str(item) for item in value if isinstance(item, str) and item.strip())


SOURCE_FORMS = {"Personal homepage", "Print process", "Printed publication", "Software interface"}
INTERFACE_TASKS = {"Compare values", "Find a service", "Invite sign-up", "Organize a collection"}


def read_facet(record: dict, field: str, vocabulary: set[str], path: Path) -> tuple[str, ...]:
    if field not in record:
        return ()
    values = record[field]
    if not isinstance(values, list) or not all(isinstance(v, str) and v in vocabulary for v in values):
        raise ValueError(f"{path}: {field} must list reviewed terms from {sorted(vocabulary)}")
    if len(values) != len(set(values)):
        raise ValueError(f"{path}: duplicate term in {field}")
    return tuple(values)


def load_entries(dictionary_dir: Path = DICTIONARY_DIR) -> list[Entry]:
    entries: list[Entry] = []
    for path in sorted(dictionary_dir.glob("*.md")):
        frontmatter, _ = split_frontmatter(path)
        if frontmatter is None or "__frontmatter_type_error__" in frontmatter:
            raise ValueError(f"{path} is missing valid YAML frontmatter")

        slug = frontmatter.get("slug")
        label = frontmatter.get("label")
        family = frontmatter.get("family")
        if not isinstance(slug, str) or not isinstance(label, str) or not isinstance(family, str):
            raise ValueError(f"{path} must declare string slug, label, and family")
        redirect_value = frontmatter.get("redirect") or frontmatter.get("superseded_by")
        redirect = redirect_value if isinstance(redirect_value, str) and redirect_value.strip() else None
        entries.append(
            Entry(
                slug=slug,
                label=label,
                family=family,
                aliases=_string_list(frontmatter.get("aliases")),
                redirect=redirect,
                source_forms=read_facet(frontmatter, "source_forms", SOURCE_FORMS, path),
                interface_tasks=read_facet(frontmatter, "interface_tasks", INTERFACE_TASKS, path),
                variants=named_variants(frontmatter),
            )
        )
    return entries


FAMILY_LABELS = {
    "contemporary-lifestyle": "Contemporary Lifestyle",
    "digital-internet-native": "Digital / Internet-Native",
    "emerging-hybrid": "Emerging / Hybrid",
    "historical-design-movements": "Historical Design Movements",
    "material-print-craft": "Material / Print Craft",
    "speculative-robotics": "Speculative / Robotics",
    "technical-institutional": "Technical / Institutional",
    "vernacular-commercial": "Vernacular / Commercial",
}

# Prefer familiar examples while taking their family membership from the dictionary.
REPRESENTATIVES = {
    "airline-timetable-modernism", "balletcore", "bauhaus", "bloomberg-terminal-monochrome",
    "brazilian-cordel-woodcut", "cassette-futurism", "chicano-lowrider-art", "cottagecore",
    "cyberpunk", "cyanotype", "dark-academia", "desktop-publishing", "early-internet",
    "glassmorphism", "harm-reduction-zine", "high-performance-hmi", "konbini-utility",
    "lotto", "memphis", "neubrutalism", "organic-digital", "risograph", "solarpunk",
    "space-western", "sports-scorebug", "steampunk", "swiss-international", "vaporwave",
    "warm-minimalism", "y2k",
}


def render_skill(entries: list[Entry], skill: str) -> str:
    by_family: dict[str, list[str]] = defaultdict(list)
    redirects = []
    for entry in entries:
        if entry.redirect is None:
            by_family[entry.family].append(entry.slug)
        else:
            redirects.append(entry)

    lines = [
        "| Family | Full Entries | Representative Slugs |",
        "|---|---|---|",
    ]
    for family, slugs in sorted(by_family.items()):
        label = FAMILY_LABELS.get(family, family)
        examples = sorted(REPRESENTATIVES.intersection(slugs)) or sorted(slugs)[:4]
        lines.append(f"| **{label}** | {len(slugs)} | {', '.join(examples)} |")

    lines.extend(["", f"{len(entries) - len(redirects)} full entries across {len(by_family)} families."])
    if redirects:
        lines.extend(["", f"**Compatibility redirects ({len(redirects)})**", ""])
        lines.extend(f"- `{entry.slug}` → `{entry.redirect}`" for entry in redirects)

    begin = "<!-- BEGIN generated family summary -->"
    end = "<!-- END generated family summary -->"
    before, found_begin, rest = skill.partition(begin)
    _, found_end, after = rest.partition(end)
    if not found_begin or not found_end or begin in rest or end in after:
        raise ValueError("SKILL.md must contain one marked family summary")
    return before + "\n".join([begin, *lines, end]) + after


def render_index(entries: list[Entry]) -> str:
    def table_cell(text: str) -> str:
        return " ".join(text.splitlines()).replace("|", r"\|")

    full_entries = [entry for entry in entries if entry.redirect is None]
    redirects = [entry for entry in entries if entry.redirect is not None]
    by_family: dict[str, list[Entry]] = defaultdict(list)
    for entry in full_entries:
        by_family[entry.family].append(entry)

    lines = [
        "# Aesthetic Index",
        "",
        "<!-- Generated by scripts/generate_aesthetic_index.py; do not edit by hand. -->",
        "",
        "Skill-local lookup index for installed users. Use this file to find the canonical slug, then load `../aesthetics/<slug>.md` for the complete dictionary entry. Keep root `knowledge/aesthetics/` research profiles out of normal app-design workflows unless provenance, maintenance, or research detail is explicitly requested.",
        "",
        f"- Full entries: {len(full_entries)}",
        f"- Redirect entries: {len(redirects)}",
        f"- Families: {len(by_family)}",
        "",
        "## Lookup rules",
        "",
        "1. Look for an exact canonical slug or label, then check aliases, redirects, and the named variants table. Related entries and canonical subsets have their own slugs.",
        "2. Load `aesthetics/<slug>.md` relative to `aesthetic-literacy/SKILL.md` before characterizing or applying that aesthetic.",
        "3. For redirects, follow the target slug and load the target entry instead.",
        "4. For a named variant, load its parent's entry and carry the variant name and emphasis into the design brief.",
        "5. Do not load root research logs for routine app design; use them only for provenance, maintenance, or research tasks.",
        "",
    ]

    for family in sorted(by_family):
        family_entries = sorted(by_family[family], key=lambda entry: entry.slug)
        lines.extend([f"## {family}", ""])
        lines.append("| Slug | Label | Aliases |")
        lines.append("| --- | --- | --- |")
        for entry in family_entries:
            aliases = ", ".join(entry.aliases) if entry.aliases else "—"
            lines.append(f"| `{entry.slug}` | {entry.label} | {aliases} |")
        lines.append("")

    lines.extend([
        "## Browse by source form or interface task", "",
        "These optional pilot assignments cover reviewed entries. For the full catalog, browse the families above.", "",
    ])
    for heading, field in (("Source form", "source_forms"), ("Interface task", "interface_tasks")):
        by_term: dict[str, list[Entry]] = defaultdict(list)
        for entry in full_entries:
            for term in getattr(entry, field):
                by_term[term].append(entry)
        lines.extend([f"| {heading} | Reviewed entries |", "| --- | --- |"])
        for term, matches in sorted(by_term.items()):
            links = ", ".join(
                f"[{entry.label}](../aesthetics/{entry.slug}.md)"
                for entry in sorted(matches, key=lambda entry: entry.label.casefold())
            )
            lines.append(f"| {term} | {links} |")
        lines.append("")

    variants = sorted(
        (name, entry.slug, emphasis)
        for entry in full_entries
        for name, emphasis in entry.variants
    )
    if variants:
        lines.extend(["## Named Variants", "", "| Variant | Parent slug | Emphasis |", "| --- | --- | --- |"])
        for name, parent, emphasis in variants:
            lines.append(f"| {table_cell(name)} | `{parent}` | {table_cell(emphasis)} |")
        lines.append("")

    if redirects:
        lines.extend(["## Redirects / Superseded Entries", ""])
        lines.append("| Slug | Label | Target |")
        lines.append("| --- | --- | --- |")
        for entry in sorted(redirects, key=lambda item: item.slug):
            lines.append(f"| `{entry.slug}` | {entry.label} | `{entry.redirect}` |")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def render_manifest(entries: list[Entry]) -> str:
    """Render the stable public catalog contract in deterministic slug order."""
    ordered_entries = sorted(entries, key=lambda entry: entry.slug)
    full_entries = [entry for entry in ordered_entries if entry.redirect is None]
    redirects = [entry for entry in ordered_entries if entry.redirect is not None]
    records: list[dict[str, object]] = []
    for entry in ordered_entries:
        record: dict[str, object] = {
            "slug": entry.slug,
            "label": entry.label,
            "family": entry.family,
            "status": "redirect" if entry.redirect is not None else "canonical",
            "aliases": list(entry.aliases),
        }
        if entry.redirect is not None:
            record["redirect"] = entry.redirect
        if entry.source_forms:
            record["sourceForms"] = list(entry.source_forms)
        if entry.interface_tasks:
            record["interfaceTasks"] = list(entry.interface_tasks)
        if entry.variants:
            record["variants"] = [
                {"name": name, "emphasis": emphasis} for name, emphasis in entry.variants
            ]
        records.append(record)

    manifest = {
        "schemaVersion": 1,
        "fullEntryCount": len(full_entries),
        "redirectCount": len(redirects),
        "familyCount": len({entry.family for entry in full_entries}),
        "entries": records,
    }
    return json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"


def _display_path(path: Path) -> str:
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="fail if any generated artifact is stale"
    )
    parser.add_argument("--skill-path", type=Path, help=argparse.SUPPRESS)
    parser.add_argument("--index-path", type=Path, help=argparse.SUPPRESS)
    parser.add_argument("--manifest-path", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()

    entries = load_entries()
    artifacts = {
        args.index_path or INDEX_PATH: render_index(entries),
        args.manifest_path or MANIFEST_PATH: render_manifest(entries),
    }
    if args.skill_path is not None or (args.index_path is None and args.manifest_path is None):
        skill_path = args.skill_path or SKILL_PATH
        artifacts[skill_path] = render_skill(entries, skill_path.read_text(encoding="utf-8"))
    if args.check:
        stale = []
        for path, rendered in artifacts.items():
            current = path.read_text(encoding="utf-8") if path.exists() else ""
            if current != rendered:
                stale.append(path)
            else:
                print(f"{path.name} is current")
        if stale:
            for path in stale:
                print(f"{path.name} is stale; run scripts/generate_aesthetic_index.py")
            sys.exit(1)
        return

    for path, rendered in artifacts.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(rendered, encoding="utf-8")
        print(f"wrote {_display_path(path)}")


if __name__ == "__main__":
    main()
