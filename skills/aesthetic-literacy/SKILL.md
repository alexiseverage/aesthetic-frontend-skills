---
name: aesthetic-literacy
license: MIT
description: >
  Choose a design direction from a loose brief, compare nearby aesthetics, or explain
  a named aesthetic such as Y2K, vaporwave, brutalism, cottagecore, or dark academia.
  Use the catalog and its seven dimensions to identify the defining cues. For a
  requested interface edit or design handoff use aesthetic-application. For a
  fidelity review of an existing design use aesthetic-audit.
metadata:
  version: "1.0.0"
  layer: foundation
  status: stable
  compatibility:
    agent_skills: true
    notes: "No non-portable allowed-tools frontmatter; uses skill-local markdown references only."
  hermes:
    tags:
      - aesthetic-movements
      - design-era
      - visual-culture
      - aesthetic-dictionary
      - period-style
      - semiotics
      - connotation
    related_skills:
      - aesthetic-application
      - aesthetic-audit
    activation_keywords:
      - aesthetic
      - look and feel
      - style like
      - Y2K
      - vaporwave
      - brutalist
      - cottagecore
      - dark academia
      - retro
      - vintage
      - era
      - period style
      - design movement
      - vibe
    known_limits:
      - Does not cover component implementation, layout, or accessibility decisions.
      - Limited to dictionary entries and skill-local references present in the package.
    eval_suite: tests/trigger-evals/aesthetic-literacy.json
---

# Aesthetic Literacy

## Summary

Gives an agent a structured framework for understanding named aesthetic movements as semiotic systems — not just visual preferences. Provides a 7-dimension decomposition model (palette, type, texture, shape, motion, spatial conventions, cultural markers) and a curated dictionary of aesthetics organized by family. Enables identification, characterization, disambiguation, and connotation-aware application of any named visual aesthetic.

When the user settles on a direction, name the canonical label and slug, their
chosen variant or emphasis, and the surface they asked about. If they also asked
for an edit or specification, carry those choices into Apply
(`aesthetic-application`). If they asked to review existing work, carry them into
Audit (`aesthetic-audit`). A request for a choice or comparison can end here.

## Compatibility / Tooling

This skill intentionally does not declare `allowed-tools` frontmatter. It is portable across Agent Skills-compatible runtimes and relies on reading this SKILL.md plus skill-local `references/` and `aesthetics/` markdown files. If an agent has file-reading tools, use them to load the referenced files; otherwise ask the user to provide the relevant excerpt.

## When to Apply This Skill

Apply when:
- A user names an aesthetic ("Y2K", "brutalist", "cottagecore") and wants to understand it formally
- A user uses a vague descriptor ("retro", "cozy", "clean") that needs mapping to a concrete aesthetic
- A user asks about the difference between two related aesthetics
- A design aesthetic needs to be characterized before tokens or assets are produced
- Another workflow needs to reason about aesthetic identity before producing an application spec

Do NOT apply when the request is purely about component implementation, layout structure, or accessibility. Those are outside the scope of this skill.

## The 7-Dimension Framework

Every aesthetic is a system expressible along 7 formal dimensions. Consider all seven when reasoning. Match the answer to the question. For a font question, explain the relevant type roles and give the distinguishing cue. Reserve a full breakdown for a full characterization. Never reduce an aesthetic to one dimension alone (typically palette).

| # | Dimension | What it covers |
|---|---|---|
| 1 | **Palette** | Core hue family, saturation level, value range, contrast behavior, characteristic combinations |
| 2 | **Type** | Type category (serif/sans/mono/display), historical style, weight distribution, case convention, letter-spacing norms |
| 3 | **Texture** | Surface quality (smooth, noisy, glossy, matte, aged, digital artifact), technique (CSS gradient, SVG filter, backdrop-filter, image overlay) |
| 4 | **Shape** | Border-radius personality, geometry (rectilinear/curved/geometric/organic), silhouette energy, UI element proportions |
| 5 | **Motion** | Timing character (snappy/slow/elastic/linear), easing personality, animation types present (fade/slide/spring/morph), reduced-motion behavior |
| 6 | **Spatial Conventions** | Density (sparse/dense), whitespace use, layering / z-axis depth, grid structure (strict/free/radial), content hierarchy approach |
| 7 | **Cultural Markers** | Iconographic vocabulary, motifs, symbols, textual register — elements that signal membership in the aesthetic community |

### Non-Negotiables

Each aesthetic has 2–4 non-negotiable dimensions or properties. Removing them destroys the aesthetic identity even if other dimensions are correct. Identify the defining relationships relevant to the question. Separate what the source depicts from how it organizes attention. Explain how that relationship could guide a different task, marking proposals as such.

Y2K makes imagined technology legible through construction. Give the control an inset face, a raised edge, or a housing that organizes the task. Rounded chrome capsules and angular consoles with flat-color bevels can both express this relationship. [Y2K entry](aesthetics/y2k.md)

### Connotation Layer

Every aesthetic carries cultural connotations beyond its visual properties, shaped by:
- **Origin context**: When and where did the aesthetic emerge? What cultural moment produced it?
- **Contemporary connotation**: How is it read today — authentic period document, nostalgic quotation, or ironic pastiche?
- **Audience resonance**: Who recognizes it and what do they associate with it?
- **Fatigue risk**: Has saturation reduced the aesthetic's cultural signal?

Connotation modes (use these terms explicitly):
- **Authentic**: Applied in its original spirit — earnest, not knowing
- **Nostalgic quotation**: Affectionate backward glance; warmth without irony
- **Ironic pastiche**: Self-aware quotation; the knowingness is part of the message
- **Contemporary revival**: Formal vocabulary from a historical period, updated execution — neither pastiche nor parody

## Aesthetic Dictionary

Dictionary entries are co-located with this skill in the `aesthetics/` subdirectory. Load the relevant file when characterizing a specific aesthetic.

**Lookup by slug**: `aesthetics/<slug>.md` (relative to this SKILL.md)

For a known slug, open its file directly and follow any redirect. Otherwise search the matching rows in `references/aesthetic-index.md`. An exact canonical label or slug selects its own entry, including a subset with a canonical slug. An alias selects its owning entry, and a redirect points to its successor. A named variant selects its parent and supplies an emphasis to carry into the application brief. Load `aesthetics/<slug>.md` for the selected entry.

Do not load root research logs for normal app-design workflows. Root `knowledge/aesthetics/` resources are provenance, maintenance, or research materials; use them only when the user explicitly asks for provenance, maintenance, or research detail, or when a canonical entry flags uncertainty that must be source-checked.

Skill-local references for installed users:
- `references/aesthetic-index.md` — generated lookup by slug, label, family, alias, redirect, or named variant. The discovery tables group reviewed entries by source form and interface task.
- `references/artifact-schema.md` — compact artifact model and canonical-entry schema
- `references/canonical-entry-example.md` — copyable canonical-entry shape

<!-- BEGIN generated family summary -->
| Family | Full Entries | Representative Slugs |
|---|---|---|
| **Contemporary Lifestyle** | 30 | balletcore, cottagecore, dark-academia, warm-minimalism |
| **Digital / Internet-Native** | 76 | desktop-publishing, early-internet, vaporwave, y2k |
| **Emerging / Hybrid** | 21 | glassmorphism, neubrutalism, organic-digital, solarpunk |
| **Historical Design Movements** | 96 | bauhaus, memphis, swiss-international |
| **Material / Print Craft** | 118 | brazilian-cordel-woodcut, cyanotype, harm-reduction-zine, risograph |
| **Speculative / Robotics** | 19 | cassette-futurism, cyberpunk, space-western, steampunk |
| **Technical / Institutional** | 54 | airline-timetable-modernism, bloomberg-terminal-monochrome, high-performance-hmi, sports-scorebug |
| **Vernacular / Commercial** | 86 | chicano-lowrider-art, konbini-utility, lotto |

500 full entries across 8 families.

**Compatibility redirects (3)**

- `juggalo` → `lot-choir`
- `quiet-luxury` → `warm-minimalism`
- `thuggalo` → `hem-cipher`
<!-- END generated family summary -->

Each entry specifies: palette, type, texture, shape, motion, spatial conventions, cultural markers, non-negotiables, connotation, and subsets/related aesthetics (where applicable). Fatigue notes appear where applicable.

---

## Disambiguation Protocol

When aesthetic cues are vague or overlapping:

1. **Extract cues**: List the mood/descriptor words the user gave ("warm", "retro", "cozy", "clean")
2. **Map to clusters**: Identify which aesthetics in the dictionary are compatible with those cues
3. **Identify the axis of ambiguity**: What single question would resolve the ambiguity? (Often: era/decade, warmth vs. coolness, earnest vs. ironic)
4. **Ask ONE targeted question**: Never ask multiple disambiguation questions at once
5. **Confirm and proceed**: After the answer, name the aesthetic you're working with and continue

## Examples

Load [EXAMPLES.md](EXAMPLES.md) when uncertain about output format, ideal response structure, or to review anti-patterns.

## Gotchas

- **Consider all seven dimensions.** For Y2K, explain how shape, surface or lighting, and type work together to make the imagined device legible.
- **Don't conflate neighboring aesthetics.** Vaporwave and synthwave share palette adjacency but differ in origin, cultural loading, and formal properties. Conflating them produces a hybrid with neither aesthetic coherence nor cultural clarity.
- **Keep the requested variant in the brief.** An Outrun station selector selects Synthwave (`synthwave`) with the racing and grid-road emphasis. Carry the station selector and variant into Apply or Audit. A request for the broader Synthwave aesthetic leaves the choice of scene open. Use the entry's Related / Subsets section for comparison when the requested name has no indexed match.
- **Don't skip disambiguation for vague descriptors.** "Retro" spans at least 5 distinct aesthetics. Ask one targeted question before producing any design decisions.
- **Always run a connotation audit before confirming a historical aesthetic.** Art Deco may read as "timeless luxury" or "Gilded Age excess" depending on execution context. Surface the ambiguity first.

Do NOT run disambiguation when the aesthetic is named explicitly and unambiguously.

## Knowledge Base Lookup

Before characterizing any aesthetic for routine app design, load the canonical dictionary entry at `aesthetics/<slug>.md` and use its production guidance as the hot-path source of truth.

Only check root `knowledge/aesthetics/<slug>.md` when the user asks for provenance, maintenance, or research, or when you are explicitly updating the repository's research artifacts. If a research profile is loaded for that purpose, its dimension analysis may supersede dictionary frequencies, but distill any design guidance back through the canonical entry instead of dumping research notes into the user-facing answer.

Slug format: lowercase-hyphenated (e.g., `dark-academia`, `frutiger-aero`, `neubrutalism`).

If a canonical entry does not exist and the aesthetic is unknown or niche, state that this public package does not yet contain enough source-grounded guidance instead of inventing values.
