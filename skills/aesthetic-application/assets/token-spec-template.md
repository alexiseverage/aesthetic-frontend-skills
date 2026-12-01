# Token Specification Template

A flat, system-agnostic table of all token values. Translate into your project's token system (CSS custom properties, Tailwind config, DTCG JSON, Sass variables, Swift/Android tokens, etc.).

| Token | Category | Value | Notes |
|---|---|---|---|
| `background` | Color | `#XXXXXX` | Page / canvas background |
| `surface` | Color | `#XXXXXX` | Card, panel, elevated layer |
| `primary` | Color | `#XXXXXX` | Primary interactive / brand color |
| `secondary` | Color | `#XXXXXX` | Secondary brand or supporting color |
| `accent` | Color | `#XXXXXX` | Highlight, call-to-action |
| `text-primary` | Color | `#XXXXXX` | Body and heading text |
| `text-secondary` | Color | `#XXXXXX` | Muted / supporting text |
| `radius-sm` | Shape | `Xpx` | Small corner radius (e.g. badges, inputs) |
| `radius-md` | Shape | `Xpx` | Medium corner radius (e.g. cards) |
| `radius-lg` | Shape | `Xpx` | Large corner radius (e.g. modals, panels) |
| `duration-fast` | Motion | `Xms` | Micro-interactions, hover transitions |
| `duration-base` | Motion | `Xms` | Standard transitions |
| `easing-standard` | Motion | `cubic-bezier(X, X, X, X)` | Default easing curve |
| `spacing-unit` | Spacing | `Xpx` | Base unit (grid baseline) |
| `spacing-xs` | Spacing | `Xpx` | Extra-small gap / padding |
| `spacing-sm` | Spacing | `Xpx` | Small gap / padding |
| `spacing-md` | Spacing | `Xpx` | Medium gap / padding |
| `spacing-lg` | Spacing | `Xpx` | Large gap / padding |
| `spacing-xl` | Spacing | `Xpx` | Extra-large section spacing |
| `layout-columns` | Layout | `grid-template-columns: value` | Primary column structure; populate from supplied reference analysis if available |
| `layout-sidebar-width` | Layout | `Xpx` | Sidebar width if applicable; omit if no sidebar present |
| `layout-content-max` | Layout | `Xpx` | Max content container width |
| `layout-min-width` | Layout | `Xpx` | Minimum layout width before breakpoint |

Complete the [typography rows](../references/token-template.md#typography-tokens) for each text role on the surface.

_Layout tokens are populated only when supplied reference analysis includes layout values from UI screenshots. Omit this section if no layout data is available._

> **Output format note**: The token table above is the primary, format-agnostic output. If the developer explicitly requests DTCG JSON, CSS custom properties, or Tailwind config, translate the table into the requested format. For DTCG JSON, use the [2025.10 Format Module](https://www.designtokens.org/tr/2025.10/format/) and the [Y2K export](../EXAMPLES.md).
