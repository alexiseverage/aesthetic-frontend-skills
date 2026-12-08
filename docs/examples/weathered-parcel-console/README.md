# Weathered parcel intake console

[Open the original console](index.html). Find which parcel should stay in the tray and disclose the reason. The answer is **P-27, Hold at intake**. Its label and manifest disagree. P-14 is ready for collection. No changes are made to external records.

Two installed bays still share the same insert and format. The older bezel has a small edge scar. The differently finished replacement is unmarked. Compare those with the matching readout positions and widths. A separate service plate explains what changed instead of asking a chip to tell a literal maintenance history.

| Research detail | Product decision |
|---|---|
| McQuarrie’s [Falcon in the hangar](../../../knowledge/aesthetics/used-future-weathering.md#falcon-in-the-hangar--concept-painting) uses a small zone of buildup alongside broad, lightly detailed plates. | Concentrate marks on the rim. Keep the inner status face quiet. |
| Cobb’s [annotated transporter](../../../knowledge/aesthetics/used-future-weathering.md#nostromo-transporter-frame--annotated-concept) names what changed. It is a note separate from the object surface. | Make “Replacement bezel” a small equipment-history label. “Hold at intake” stays in the current parcel readout. |
| The [Moon rover](../../../knowledge/aesthetics/used-future-weathering.md#moon--sarang-rover-marked-01) keeps a large contrasting number distinct from small brighter fittings and wheel marks. | Keep P-14 and P-27 distinct in text and preserve ID, long destination, disposition and note as a unit. |

On the same hold-or-collect task, a [Space Western](../../../skills/aesthetic-literacy/aesthetics/space-western.md) treatment could foreground route and departure along a frontier network and still use clean hardware. This proof omits travel staging and makes the contrast between the original and replaced housing teach the aesthetic. A texture-only treatment of this console is weaker if all edges are equally marked or the distress overlaps status. Matching inserts must keep the same reading order, even when the bezels differ.

This is one original implementation and a reasoned neighbor comparison, not a blind baseline/revision trial. Geometry, marks, colors and interaction are proposed. There are no external assets, people images, copied motifs, animation or scripts. Removing the decorative finish does not move a control or change a decision.

## Browser check

The regression test first failed when no intake controls were present. It tests visible parcel status, keyboard focus, opening and closing the correct disclosure, and zero requests for external assets. The narrow run uses 320 CSS pixels, 200% root text, reduced motion and forced colors. It checks the strong text contrast and the absence of decorative wear in that mode. All runs disable JavaScript. This tests the task and layout, not screen-reader speech.

With Chrome and `@playwright/test` on the Node module path, run from the repository root.

```sh
node docs/examples/weathered-parcel-console/check.cjs
```
