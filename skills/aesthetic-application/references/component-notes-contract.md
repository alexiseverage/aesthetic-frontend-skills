# Component Notes Contract

For a partial handoff, cover only the requested controls. Tie each note to the project’s tokens and the selected entry. For example, a Y2K settings brief asks for just two bullets about native controls.

```markdown
- **Playback quality** — Recess the native select in a 2px silver rim. Keep the selected value in `--ink` on `--panel` and the arrow visible. On keyboard focus, draw a 3px `--ink` outline 4px beyond the rim.
- **Save preferences** — Give the native button a raised capsule edge and a white label on solid `--accent`. Invert the bevel on press. Keep a 3px `--ink` keyboard focus outline 4px outside the capsule.
```

## Full handoff

Cover these twelve component categories with one concrete implementation note each.

| Component | Required note |
| --- | --- |
| Buttons | radius, border/fill behavior, hover/active motion |
| Cards | surface, shadow/depth, texture, internal spacing |
| Inputs | border, focus state, placeholder/type behavior |
| Navigation | density, active state, hierarchy, orientation |
| Hero/header | composition, type scale, visual anchor |
| Headings | display font/category, case, tracking, spacing |
| Dividers | line style, ornament, spacing role |
| Links | color, underline/decoration, hover behavior |
| Badges/tags | shape, fill, border, text treatment |
| Modals/overlays | backdrop, elevation, motion, containment |
| Alerts/notifications | color semantics plus aesthetic-preserving treatment |
| Icons | stroke/fill, geometry, motif boundaries |

If a component is irrelevant to the user's project, say so briefly and provide the nearest reusable pattern instead of inventing a component.
