# Token Template

Use this installed-user template when producing a system-agnostic token specification. Fill every required row with concrete values. If the project asks for CSS custom properties, DTCG JSON, Tailwind config, Sass, Swift, or Android resources, translate this table into that target format after the table is complete.

For DTCG JSON, export the requested tokens using the [2025.10 Format Module](https://www.designtokens.org/tr/2025.10/format/). Use nested groups for dotted table paths, such as a `color` group with an `accent` token. Give each token its DTCG type and value.

- Encode dimensions and durations as objects with a numeric `value` and a `unit`. Use `px` or `rem` for dimensions and `ms` or `s` for durations.
- Encode easing as `cubicBezier` with four numeric coordinates in CSS order. Both x coordinates must be between 0 and 1 inclusive.
- Convert hex colors to `color` objects with `colorSpace` set to `srgb` and three normalized components. Include `alpha` for opacity below 1.

See the [worked JSON export](../EXAMPLES.md) for literal values and a font fallback stack.

## Color tokens

| Token | Value | Role | Notes |
| --- | --- | --- | --- |
| `color.background` | `#` | Page/app background |  |
| `color.surface` | `#` | Cards, panels, elevated surfaces |  |
| `color.text` | `#` | Primary text |  |
| `color.text-muted` | `#` | Secondary text |  |
| `color.primary` | `#` | Main action / brand signal |  |
| `color.secondary` | `#` | Secondary UI signal |  |
| `color.accent` | `#` | Aesthetic accent / highlight |  |

## Typography tokens

For each text role the surface uses, name its component or copy and specify the family stack in fallback order. Reuse a stack across roles where appropriate. A settings handoff might use the following rows.

| Text role | Family stack | Weight | Size / line height | Tracking | Casing |
| --- | --- | --- | --- | --- | --- |
| Display or wordmark | Preferred display family, local alternative, generic | | | | |
| Task or section heading | | | | | |
| Body and feedback | | | | | |
| Field label | | | | | |
| Control value or action | | | | | |

## Shape, motion, spacing

| Token | Value | Notes |
| --- | --- | --- |
| `radius.small` | px |  |
| `radius.medium` | px |  |
| `radius.large` | px |  |
| `motion.duration-fast` | ms |  |
| `motion.duration-medium` | ms |  |
| `motion.easing-primary` | named or cubic-bezier |  |
| `space.1` | px/rem |  |
| `space.2` | px/rem |  |
| `space.3` | px/rem |  |
| `space.4` | px/rem |  |
| `space.5` | px/rem |  |
| `space.6` | px/rem |  |

## Optional layout tokens

| Token | Value | Notes |
| --- | --- | --- |
| `layout.max-width` | px/rem |  |
| `layout.grid-gap` | px/rem |  |
| `layout.panel-depth` | shadow/elevation value |  |
| `layout.density` | sparse / standard / dense |  |
