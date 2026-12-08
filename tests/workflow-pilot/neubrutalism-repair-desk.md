# North Yard Repair Day

A visitor reserves a drop-off time for a neighborhood repair day by choosing a ticket, reading its intake category, and confirming the time. The [held-out brief](briefs/neubrutalism-repair-desk.txt) was applied to two readings of the installed entry. The previous and revised readings share one original browser-only form, including its copy, layout, controls and states. No reservation leaves the browser.

| Installed guidance | Handoff for the same task | Render |
| --- | --- | --- |
| [Earlier Neubrutalism entry](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/5be22c30c3ad4587174b5c0bd388a52b2a5424da/skills/aesthetic-literacy/aesthetics/neubrutalism.md) | Give the header, choices, information panel and action heavy structure. A black offset repeats across those surfaces, and colored fills identify the currently selected choice and primary action. | [1120px view](neubrutalism-repair-desk/baseline-wide.webp) |
| [Revised Neubrutalism entry](../../skills/aesthetic-literacy/aesthetics/neubrutalism.md) | Keep each appointment and its category in one outlined ticket. Give the selected ticket a filled radio and the word Selected. Use a horizontal rule for arrival details and the only hard offset for Reserve drop-off. | [1120px view](neubrutalism-repair-desk/revised-wide.webp) · [320px, 200% text, grayscale](neubrutalism-repair-desk/revised-narrow.webp) |

## Same-brief comparison

In the earlier reading, the repeated raised faces give the event headline, options, arrival details, and reserve control similar depth. The revised reading uses enclosure for the options and the 6px opaque offset for the commitment. The desk reads as a single step with a visibly distinct action, even at rest. Both versions keep confirmation and the native radio behavior. This is a same-author comparison of rendered guidance. Independent agent and participant reviews remain open.

A Flat Design reading could use a strong filled submit face, shared horizontal rules, and the same clear radio selection and written confirmation. A raw web Brutalist reading could use headings and plain native controls, or a stark unshadowed rule and contrasting button as in [Plainstate](../../knowledge/aesthetics/neubrutalism.md#plainstate-web-brutalism-demo). In Neubrutalism the offset on the submit makes its bounded silhouette read like a part with a press state. The neighbor comparison is analytical. Neither alternative was rendered.

The proposal uses a 2px option outline and a 3px reserve outline. The ink contrast on paper, lavender, mint and orange is 15.74:1, 12.83:1, 14.19:1 and 8.39:1 respectively. The separate blue focus ring has 6.93:1 contrast against paper. CSS uses a zero-duration change and suppresses movement in reduced motion. The color roles, offset and press are design choices for this desk. [Control evidence](../../knowledge/aesthetics/neubrutalism.md#compared-implemented-controls)

## Browser verification

Chrome with an isolated profile passed the [Playwright probe](check-neubrutalism-repair-desk.cjs) for both desktop readings. Tab reached the preselected radio, ArrowDown selected the long-label appointment, and Tab and Enter reserved it. Focus stayed on the submit control and the status named the correct time. The revised view repeated the task at 320 CSS px with 200% text, grayscale and reduced motion. Labels wrapped within their outlines, explicit state stayed legible, and the document fit without horizontal scrolling. The check exercised the browser controls and status text. It did not include a screen-reader session.

Open [the desk](neubrutalism-repair-desk/index.html) and append `?reading=baseline` for the earlier visual reading. Set `CHROME_BIN` to the Chrome executable with Playwright on Node's module path. Run `node tests/workflow-pilot/check-neubrutalism-repair-desk.cjs`. An optional existing output directory receives the original renders. The desk and renders are application assets and add zero evidence to the research corpus.
