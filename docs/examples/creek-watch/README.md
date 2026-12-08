# Creek Watch application proof

[Open the offline proof](index.html). This is an original fictional board with sample readings. A submitted reading remains in the current document and clears on reload. The page has no remote resources.

## Brief

Make a neighborhood creek board where visitors can compare two gauges and contribute a reading. Test the flow when the station name is long, at 320 px, with larger text and from the keyboard. The brief and proof serve as a direct application of the revised installed entry. There was no independent before-and-after agent comparison for this example.

## Design review

Yahoo Answers places a small blue action beside the question and above the replies. Digg places the vote action beside the quantity it can change. Creek Watch uses the same relationship at a different scale. The two white panels share an ordinary reading surface. The single raised action sits close to the gauge and level fields, and its result appears with the other readings. The historical controls and the prototype use different layouts, labels, and dimensions. [Research and historical views](../../../knowledge/aesthetics/web-2-gloss.md)

The same brief can support Frutiger Aero if the creek graphic becomes a luminous setting and the content floats above it on an opaque plane. On Vimeo’s 2008 home, the yellow join control is visible even though the landscape colors the entire page. Creek Watch puts the emphasis on the contribution and uses no landscape. A Y2K version could share a synthetic enclosure around the gauge readings and controls, as Swift 3D v3 frames the whole product range. On this board the treatment applies only to the action.

The observable failure is a submission whose result cannot be found in the same gauge list or requires color, animation or a shine effect to recognize. The focus outline, field error, textual confirmation and rendered row work independently of the effect. The prototype’s lighting, wrap behavior, validation range and immediate state transitions are contemporary proposals. The number field and list are illustrative, with no claim about actual gauge conditions or safety thresholds.

## Verification

Run `node docs/examples/creek-watch/check.cjs` from the repository with Chrome and `@playwright/test` available. The browser uses a temporary profile. The same keyboard sequence catches a missing water level, retains the selected gauge, adds the corrected value once and exposes a confirmation. It runs offline at 1120 px and at 320 px with 200% root text, forced colors and reduced motion, and checks for horizontal overflow. A separate offline pass with scripts disabled verifies the sample list is readable. Recording a reading requires JavaScript in this local example.
