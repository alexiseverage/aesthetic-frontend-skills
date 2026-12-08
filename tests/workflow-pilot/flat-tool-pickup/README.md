# Juniper Tool Library pickup comparison

Reserve the courtyard pickup, reveal how to reach the entrance, then confirm the time without a mouse. The [installed Flat Design guidance](../../../skills/aesthetic-literacy/aesthetics/flat-design.md) draws on the Windows Phone tile’s association of label and target, the GOV.UK split between links and plain descriptions, and the WordPress active row across color schemes. The [research profile](../../../knowledge/aesthetics/flat-design.md) traces those relationships at the original views.

[Open the pure-flat specimen](index.html). Its native disclosure opens into the form and leaves the selected choice in place. Add `?variant=flat-2` to the local URL to try the Flat 2.0 edition. A bounded native dialogue overlaps the form only while the directions are open. The backdrop and shadow describe that temporary layer. The trigger, focus return, checked radio and reservation confirmation carry the same information without the shadow. A wide layout uses a single column with a readable measure. The time label and instructions wrap within each option at narrow widths.

## Review and verification

The hand-authored comparison checked the revised installed guidance directly, with the same data and task in the two editions. The design establishes hierarchy before the accent or a surface effect is applied. The selected radio remains distinct from its surrounding focus outline. Disabled inventory is ordinary text with an explicit “Fully booked” status. Submitting with no choice shows native validation and creates no reservation. Selecting another time before submission changes the choice; opening and closing directions retains it.

Chrome 158.0.8127.108 passed the scripted keyboard path in both editions at 320 CSS px and 200% root text size, with reduced motion and with forced colors enabled in a second pass. The check inspected native roles and names, focus, selection, status text and horizontal overflow. The local form demonstrates the confirmation state in memory. It has no reservation service. This is a specimen of the revised guide, with no independent participant or screen-reader speech review.

Calculated from the specimen's sRGB values, white on the commit button is 8.63:1, secondary text on the selected fill is 6.75:1, the resting row boundary against the page is 5.12:1, and the focus outline against the page is 6.72:1. Forced colors uses the browser’s system colors.

Run the check with Chrome and a resolvable `@playwright/test` installation.

```sh
node tests/workflow-pilot/check-flat-tool-pickup.cjs
```
