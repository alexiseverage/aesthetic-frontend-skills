# Aesthetic Artifact Schema Reference

This skill-local reference gives installed users the compact production schema without requiring the root `docs/` or `knowledge/` tree. It mirrors the repository RFC at `docs/refactor-rfc-aesthetic-artifact-model.md` but is intentionally short enough to load during normal agent work.

## Three artifacts

1. Canonical aesthetic entry: `aesthetic-literacy/aesthetics/<slug>.md`
   - Production-facing design guidance used by `aesthetic-literacy` and `aesthetic-application`.
   - Safe hot-path resource for ordinary app design.
   - Should be concise, concrete, and implementation-ready.
2. Structured research profile: root `knowledge/aesthetics/<slug>.md`
   - Source-grounded synthesis, evidence links, and dimension frequency analysis.
   - Use only when the user asks for provenance, maintenance, research, or source-backed uncertainty resolution.
3. Append-only research log: root `knowledge/aesthetics/<slug>/research-log.md` or adjacent maintainer files
   - Dated observations, corrections, and evidence changes.
   - Not part of the installed-user hot path.

## Canonical entry required frontmatter

```yaml
slug: lowercase-hyphen-slug
label: Human Label
family: taxonomy family
era: historical period or contemporary
aliases: []
status: canonical
evidence_level: limited | standard
related: []
subsets: []
```

Redirect entries may use a smaller schema with `redirect` or `superseded_by` pointing to the canonical target.

Canonical entries may declare `variants` for named directions that share the parent's entry and narrow its application. Each record supplies a lookup name and a short emphasis for the design brief.

```yaml
variants:
  - name: Outrun
    emphasis: Racing and night driving, with grid-road lines converging on a distant horizon and a stable foreground.
```

Use `aliases` for interchangeable names and `subsets` for narrower entries with their own canonical slugs. A variant name must have a single meaning across the installed index, including the parent's own aliases and compatibility redirects. Entries without named variants can omit the field.

## Optional discovery facets

Use `source_forms` for the kind of artifact a designer wants to draw from and `interface_tasks` for what a visitor needs to do. Each field accepts a list of reviewed terms. Assign a term only when the entry explains the relationship. Either field may be omitted. The generated index groups entries by term across their primary families.

| Brief question | Term | Basis for the assignment |
| --- | --- | --- |
| Which print process could give a small-run program its visual structure? | Print process | Risograph builds an image by passing a sheet through successive ink separations. |
| How might a printed publication organize a dense screen? | Printed publication | Airline Timetable Modernism uses service rows and legends. Desktop Publishing organizes a spread with margins, columns and page furniture. |
| Which software interface could inform our controls? | Software interface | Desktop Publishing has a pasteboard and tool palette, Logic Waveform Viewers have a cursor and signal lanes, and Web 2.0 Gloss highlights participation controls. |
| How could a personal homepage give a directory a recognizable author? | Personal homepage | Early Internet ties an annotated collection of links to its keeper. |
| How can we organize a collection of records? | Organize a collection | Early Internet groups links by a keeper’s interests. Entomological Specimen Drawers groups specimens in trays and keeps identification with each item. |
| How could users compare values at a glance? | Compare values | Airline Timetable Modernism aligns service times and days. Logic Waveform Viewers aligns signal values on one time axis. |
| How could a reader find a service for a particular day? | Find a service | Airline Timetable Modernism joins destination indexes to schedule rows and a validity key. |
| How could the landing page invite sign-up? | Invite sign-up | Web 2.0 Gloss reserves its gloss and emphasis for a participation control. |

## Canonical entry required body contract

Canonical entries should include or preserve these sections/labels:

- `## Scope`
- `## 7-Dimension Profile`
- `**Palette**:`
- `**Type**:`
- `**Texture**:`
- `**Shape**:`
- `**Motion**:`
- `**Spatial**:`
- `**Cultural markers**:`
- `**Non-negotiables**:` (place this required label under `## Non-Negotiables` when using a separate section)
- `## Connotation` or `**Connotation**:`
- `## Related / Subsets`
- `## Frontend / UI Guidance`
- `## CSS Translation`
- `## Typography / Fonts`
- `## Cultural / Ethical Notes`
- `## Anti-Patterns`

## Optional application guidance

Use `## Information Structure / Interaction` when the source organizes a comparison, sequence or state that the new interface should preserve. Use `## Image-Making / Art Direction` when producing or placing an image matters to the aesthetic. An entry can include either, both or neither.

Within each included section, give a concrete `**Source observation**:` and a separate `**Proposed adaptation**:`, each beginning on its labeled line. The first describes documented practice. The second gives a decision for the new product.

## Hot-path rule

For normal app-design work, load the canonical entry first and stay there unless the user explicitly asks for research depth. Do not load root research logs for routine token generation, CSS translation, or component styling. Root research resources are maintainer/provenance resources, not the default installed-user path.
