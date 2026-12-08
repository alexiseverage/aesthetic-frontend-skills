# Rain Archive sample reader

[Open the original fictional archive bench](index.html). Select the windward roof tray and identify which sample needs review and why. Return to the covered tray. The correct readout for the windward tray is **R-027, Review required**. Its seal code differs from the intake log.

## Evidence trace

| Observed work and view | Decision in the reader |
|---|---|
| The Blade Runner 2049 [morgue playback](../../../knowledge/aesthetics/fictional-user-interface-diegetic.md#blade-runner-2049-morgue-optical-reader) shows different forms inside one enclosed field at 00:00.7, 00:03 and 00:06. | Keep the bench label and enclosure fixed. The inset reading belongs to a specific tray selection. A raised border and quieter host page give the device a readable extent. |
| The In Other Waters [suit excerpt](../../../knowledge/aesthetics/fictional-user-interface-diegetic.md#in-other-waters-dive-suit) shows a specimen result occupying a local panel at 00:48 after a blank panel at 00:45. Outside the fiction, a review quote fills the picture at 00:51. | Keep ID, disposition and reason together in the readout. The proposed bench uses a flat graphic, two trays and an immediate text swap. The inset uses an original quiet strip beside native text and controls. |
| In Oblivion, the [cockpit HUD](../../../knowledge/aesthetics/fictional-user-interface-diegetic.md#oblivion-bubbleship-cockpit-hud) sits on fictional cockpit glass. Its placement and the maker’s account identify the intended operator. | In a [Tactical Sci-Fi Utility UI](../../../skills/aesthetic-literacy/aesthetics/tactical-sci-fi-utility-ui.md) interpretation of the brief, the same ID can sit in a persistent viewer-facing overlay above a scene. At the archive bench it remains in the tray reader. Identify who reads the display and which device carries it, including when it is a HUD. |

The [installed entry](../../../skills/aesthetic-literacy/aesthetics/fictional-user-interface-diegetic.md) teaches the relationship between a device, selection and local status. The proof fails if the illustration changes and the user still sees the other sample, or if the result drops its ID or explanation after reflow. This is a concrete task and design comparison with one implemented proof.

The sample labels, materials, CSS illustration and all interface timing are author decisions. The proof runs as still HTML and CSS. The archived production links are citations. See the [research record](../../../knowledge/aesthetics/fictional-user-interface-diegetic.md) for attribution, view locators, reproduction decisions and residual uncertainty. For a sourced correction, include the work ID, exact view or timestamp and a supporting link in the [issue tracker](https://github.com/alexiseverage/aesthetic-frontend-skills/issues).

## Browser check

The test initially failed on the missing tray selector. Tab reaches the checked native radio with visible focus. Down changes to the windward tray, where the inset shows the ID, disposition and reason together. Up returns to the covered tray. Chrome passed this sequence at desktop size and at 320 CSS pixels with 200% root text, forced colors, reduced motion and the illustration hidden. A separate 320-pixel run verified both selections with JavaScript disabled. The test checks visible content and focus. Screen-reader speech was outside the check.

With Chrome and `@playwright/test` on the Node module path, run from the repository root.

```sh
node docs/examples/rain-archive/check.cjs
```
