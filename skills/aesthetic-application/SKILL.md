---
name: aesthetic-application
license: MIT
description: >
  Apply a chosen aesthetic to a specific interface. Use when the user asks to 'make it
  look like X' or restyle an existing page, or asks for a developer handoff with design
  tokens, CSS variables, cultural markers, component notes, and flags. Use the installed
  aesthetic-literacy entry for the named direction. Apply also implements specific
  numbered findings from an aesthetic-audit report.
metadata:
  version: "1.0.0"
  layer: applied
  status: stable
  compatibility:
    agent_skills: true
    notes: "No non-portable allowed-tools frontmatter; uses skill-local markdown references only."
  hermes:
    tags:
      - design-tokens
      - css-variables
      - aesthetic-translation
      - component-spec
      - developer-handoff
      - dtcg
    related_skills:
      - aesthetic-literacy
      - aesthetic-audit
    activation_keywords:
      - make it look
      - apply this aesthetic
      - design tokens for
      - translate this aesthetic
      - aesthetic but accessible
      - CSS variables for
      - design spec
      - full spec
      - component notes
      - cultural markers
    depends_on:
      - aesthetic-literacy
    known_limits:
      - Leaves conflicting user requirements for the user to decide.
      - Does not cover component architecture, interaction design, or layout structure.
    eval_suite: tests/trigger-evals/aesthetic-application.json
---

# Aesthetic Application

## Summary

### Choose the requested output

Use the named aesthetic directly or carry forward the canonical slug, variant or emphasis, and project scope from Choose. Translate the entry into decisions about the requested surface.

- **Project edit.** For “make this page look Y2K” with write access, inspect the page, its components and theme conventions. Apply the defining cues within that scope, reuse existing components and tokens, and preserve working controls and content. Check the diff and exercise the affected behavior. Inspect a render when available. Summarize the actual edits and checks, including any visual uncertainty.
- **Selected audit fixes.** Match the requested numbers to the original report. If the report is missing, ask for the relevant findings. Carry forward its aesthetic, emphasis and scope. Edit only what the selected findings call for, check the affected components and their controls, and cite the original numbers in your summary. A requested repeat review goes to Audit with the original report and the updated surface.
- **Developer handoff.** Deliver only the requested items in the requested format. Leave project files untouched unless the user asks to save the handoff. Use any available project context to make the specification concrete.
- **Limited project access.** State which files or screenshots you could inspect. With read-only access, suggest changes tied to the observed surface. With no project material, ask for the relevant component, theme or screenshot, or provide a clearly labeled proposal. Distinguish suggested changes from edits and checks you performed.

## Compatibility / Tooling

This skill intentionally does not declare `allowed-tools` frontmatter. It is portable across Agent Skills-compatible runtimes and relies on reading this SKILL.md plus skill-local `references/` markdown files and the installed `aesthetic-literacy` dictionary. If an agent has file-reading tools, use them to load those files; otherwise ask the user to provide the relevant excerpt.

## When to Apply This Skill

Apply when:
- The user asks to "make it look like X", "apply this aesthetic", or "design tokens for X"
- The user needs a developer-handoff spec from an aesthetic direction
- The user asks for CSS variables, design tokens, or component notes grounded in an aesthetic
- The user has supplied grounded visual values that need to be formatted as tokens

Do NOT apply when:
- No aesthetic has been identified (run `aesthetic-literacy` disambiguation first)
- The user wants component architecture, accessibility remediation, or performance work unrelated to applying the chosen aesthetic

## Dependencies

Requires: `aesthetic-literacy` (7-dimension framework, dictionary, non-negotiables)  
Works with user-supplied grounded values from reference images when available; prefer explicit supplied values over dictionary approximations.

Skill-local references for installed users:
- `references/output-contract.md` — developer handoff shape and quality bar
- `references/token-template.md` — complete token table scaffold
- `references/css-translation-patterns.md` — CSS implementation patterns by aesthetic dimension
- `references/component-notes-contract.md` — scoped example and full component coverage

## Knowledge Base Path

Before producing tokens or component notes, load the canonical dictionary entry from the installed `aesthetic-literacy` skill:

- Discover the slug with `aesthetic-literacy/references/aesthetic-index.md` when needed.
- Load `aesthetic-literacy/aesthetics/<slug>.md` as the normal app-design source.
- For a full specification, load the [handoff contract](references/output-contract.md). For partial requests consult only the relevant section.

Do not load root research logs for normal app-design workflows. Root `knowledge/aesthetics/` profiles and append-only logs are provenance, maintenance, or research resources; load them only when the user explicitly asks for provenance, maintenance, or research detail, or when the canonical entry flags uncertainty that must be source-checked.

## 6-Step Application Workflow

Resolve the aesthetic, variant, mode and constraints before drafting. If the requested format excludes commentary, use these decisions to guide the output silently. For raw JSON, return just the object, without a preamble, Markdown fence or extra fields.

### Step 1 — Confirm the aesthetic

Name the aesthetic explicitly. Do not proceed ambiguously.

- If the user is vague ("make it look cool" / "futuristic feel"), apply the `aesthetic-literacy` disambiguation protocol first
- Resolve the request in the installed literacy index. Use an exact canonical label or slug directly, including entries listed among another entry's subsets. For example, “Web 2.0 Gloss” selects `web-2-gloss`. An alias selects its owning entry. A compatibility redirect leads to its target.
- For a match in **Named Variants**, load the parent entry. State the variant alongside the parent and show what its documented emphasis changes in the requested interface, such as the composition of a header or the behavior of a transition.
- Load `aesthetic-literacy/aesthetics/<slug>.md` and use it as the production guidance source
- If no canonical entry exists and the aesthetic is unknown or niche, state that this public package does not yet contain enough source-grounded guidance instead of inventing values
- State the confirmed aesthetic, any requested named variant, and the connotation mode chosen in Step 2.

### Step 2 — Establish connotation intent

Choose and state one of the four connotation modes:

| Mode | What it means | When to use |
|---|---|---|
| **Authentic** | Pure, period-accurate expression | Niche audiences, cultural products, self-aware contexts |
| **Nostalgic quotation** | Evokes but updates — contemporary usability, recognizable aesthetic DNA | Consumer products, lifestyle brands |
| **Ironic pastiche** | Knowing exaggeration for wit or commentary | Editorial, creative projects |
| **Contemporary revival** | Filtered through current design sensibility, fresh interpretation | Modern tech products with heritage positioning |

The entry’s Connotation describes what the source means to its audience. Keep its specific language and cultural context even when it suggests a mode. Choose the mode for this project from the user’s stated intent or infer it from the purpose and audience. Explain the inference when the format allows. Ask if uncertain.

For example, Sanborn Fire Insurance Maps convey civic precision through surveys made for insurance underwriting. Keep streets, parcels, keyed footprints and the address index connected. A reconstruction of a dated sheet uses **authentic** mode and follows that edition’s key. An affectionate neighborhood souvenir uses **nostalgic quotation** and borrows the sheet’s lettering for a walk through familiar addresses. A fictional market finder uses **contemporary revival** and circles the chosen stall’s address while preserving the construction tint and its local key.

### Step 3 — Gather constraints

Use the brief and available project evidence to establish relevant constraints:

- **Contrast**: Check the actual foreground against its backing in the affected state. In a handoff, name the conflicting pair and offer an alternative with both contrast ratios and the applicable AA threshold. Keep the requested values distinct from the proposal. If the backing is uncertain, say what needs rendering to verify it.
- **Project edits**: Preserve readable text and visible keyboard focus. If a required color would break either or conflict with the brief, keep the working treatment and ask which constraint can change before editing that pair.
- **Dark mode**: Does the aesthetic have a natural dark mode variant? Or does dark mode fundamentally alter the aesthetic?
- **Platform**: Web, iOS, Android, print? (Motion and font capabilities differ significantly.)
- **Blending**: Is this a hybrid of multiple aesthetics? Name both parents. Identify the dimension that creates conflict.

### Step 4 — Make concrete per-dimension decisions

Map the entry’s defining relationships to working parts of the requested surface. What stays fixed, what changes after an action, and what can someone read or do as a result? Check whether the relationship could work with ordinary copy on another task. Keep this reasoning internal for a restricted output.

For an Outrun station selector, carry Synthwave’s racing emphasis into converging lane rules under the choices. Move a marker between lanes on selection. Keep station labels and the checked state steady and readable.

Consider all seven dimensions. Supply concrete values for the requested decisions only.

| Dimension | Implementation choices |
|---|---|
| **Palette** | Hex values with role assignment (background, surface, primary, secondary, accent) |
| **Typography** | Family and fallback stack, weight, size, line height, tracking and casing for each text role the surface uses |
| **Texture** | CSS property + value (or "none") |
| **Shape** | Border-radius values (px), geometry style note |
| **Motion** | Duration range (ms), easing (named or cubic-bezier), preferred animation type |
| **Spatial conventions** | Baseline spacing unit (px), scale (4px / 8px / 12px etc.), density descriptor |
| **Cultural markers** | 3–5 signals to include; 2–3 signals to avoid |

### Step 5 — Resolve conflicts

For blends, name each conflicting dimension and choose the parent or combined treatment that serves the brief. If the constraints make a decision impossible, preserve the working treatment and identify the precise user decision needed before delivering that part. Continue independent work. Keep proposed values separate from observed measurements.

### Step 6 — Deliver the requested result

For edits and repairs, compare the default and changed states, including focus, long labels and reduced motion where relevant. Check whether the defining cue survives without a decorative image. Verify the actual task, including persistence if relevant. Report observed results and any limits. Keep repairs scoped to the requested finding numbers.

For handoffs, use only the requested format. Check derived values independently, including color blends, contrast and the position of time labels against the full interval. Parse raw JSON before returning it. For a full specification use the [four-section contract](references/output-contract.md). For notes alone, see the [two-control example](references/component-notes-contract.md).

## Developer Handoff Format

Use this directory for a full specification. For partial requests follow only the requested links.

### 1. Token Specification

Use the [token table](references/token-template.md) or the requested export format.

### 2. Cultural Markers

Use the [signal counts](references/output-contract.md) for full specifications.

### 3. Component Notes

See [scoped and full coverage](references/component-notes-contract.md).

### 4. Flags

Use the [quality checks](references/output-contract.md) to distinguish verified constraints from open decisions.

## Gotchas

Never infer that a whole aesthetic fails contrast. Check actual pairs. A request for component notes alone needs no token table.

## Examples

Load [EXAMPLES.md](EXAMPLES.md) when uncertain about output format, token table structure, or how to handle blend conflicts. Contains a complete Y2K spec, brutalist+WCAG resolution, and Art Deco blend example.

## References

Load [REFERENCES.md](REFERENCES.md) when you need token format specs, accessibility thresholds, or font sourcing:
- W3C DTCG JSON token format → DTCG Format Specification
- WCAG contrast thresholds → WCAG 2.1 SC 1.4.3; WebAIM Contrast Checker
- Font sourcing → Google Fonts, Fonts In Use
