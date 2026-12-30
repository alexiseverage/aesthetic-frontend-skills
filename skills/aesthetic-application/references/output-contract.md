# Aesthetic Application Output Contract

This contract is the installed-user handoff shape for `aesthetic-application`. It keeps token/spec output predictable when a user asks for a developer handoff. For project edits, use the edit workflow in SKILL.md.

## Inputs to resolve first

- Confirmed canonical slug from `aesthetic-literacy/references/aesthetic-index.md` or a direct `aesthetics/<slug>.md` load.
- For a named variant, record the requested name and its documented emphasis alongside that slug. Reflect the emphasis in the requested output.
- Canonical dictionary entry loaded from `aesthetic-literacy/aesthetics/<slug>.md`.
- Preserve the entry’s cultural meaning. Choose authentic, nostalgic quotation, ironic pastiche or contemporary revival according to the brief’s intent and audience.
- Platform and constraints: web/native/print, dark mode, reduced motion, and known accessibility requirements.

Do not load root research logs for routine app design. Use root `knowledge/aesthetics/` only for provenance, maintenance, or research requests, or when the canonical entry explicitly marks a high-risk ambiguity.

## Scope

For a partial handoff, return only what the user requested. Keep their names, approved values and format. Use the inputs above to guide the choices even when the output has no place for a rationale. A raw token export contains only the requested tokens. A request for component notes alone needs no separate token table.

## Required output sections

Include all four sections in a full handoff.

1. Token Specification
   - Color roles with hex values.
   - Typography for the actual text roles, including family and fallback stack, weight, size, line height, tracking and casing.
   - Shape, motion, spacing, and optional layout tokens.
2. Cultural Markers
   - Include 3–5 concrete signals.
   - Avoid 2–3 anti-signals.
3. Component Notes
   - Buttons, cards, inputs, navigation, hero/header, headings, dividers, links, badges/tags, modals/overlays, alerts/notifications, and icons.
4. Flags
   - WCAG contrast risks, reduced-motion risks, dark-mode gaps, aesthetic fatigue risk, and decisions awaiting user input.

## Quality bar

- Values must be implementable: `#C0C0C0`, `border-radius: 24px`, `cubic-bezier(...)`, not vague mood prose.
- Every dimension should map back to the canonical entry's 7-dimension profile.
- CSS and token suggestions should preserve non-negotiables before decorative variants.
- Cultural markers should explain what to include and what to avoid so the output does not collapse into a generic theme.

## Format and coverage

Use the [token table](token-template.md) and [component coverage](component-notes-contract.md) for a full handoff. Translate values into the requested system. For DTCG JSON use the [2025.10 Format Module](https://www.designtokens.org/tr/2025.10/format/) and the [typed Y2K example](../EXAMPLES.md). Keep JSON free of prose and Markdown fences.

For text contrast, check actual foreground and backing pairs against the applicable AA threshold (4.5:1 normal, 3:1 large). Give checked alternatives where needed. Identify uncertain backing, missing dark-mode treatments and reduced-motion fallbacks.
