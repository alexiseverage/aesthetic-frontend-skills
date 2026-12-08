# Southbank Tool Library loan desk

The [brief](briefs/material-loan-desk.txt) asks a visitor to open a tool's details, confirm its bay and time, cancel or reserve it, and see the reservation in text. The build uses an original name, palette and fixtures. The two readings of the installed guidance use the same brief, text, HTML, data and controls. Baseline comes from the [prior installed entry](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/5be22c30c3ad4587174b5c0bd388a52b2a5424da/skills/aesthetic-literacy/aesthetics/material-design.md). Revised uses the [current entry](../../skills/aesthetic-literacy/aesthetics/material-design.md). This is a paired implementation check by the same author. Independent agent and reviewer comparisons remain open.

| Reading | Handoff | Render |
|---|---|---|
| Baseline | Roles identify primary and supporting content. Quiet green plus individual card shadows separate the records. A centered dialog fades in and repeats tool and bay with one primary action. | [1080 px, open detail](material-loan-desk/baseline-detail.webp) |
| Revised | Tone groups resting rows. Opening a tool draws its outline and launches details beside it at wide widths. The same tool title and bay recur in the temporary sheet while the list remains visible. Reduced motion settles immediately. | [1080 px, open detail](material-loan-desk/revised-detail.webp) · [320 px, 200% text, grayscale, reduced motion](material-loan-desk/revised-narrow.webp) |

## Construction and comparison

Both readings keep the tools aligned, provide an accessible dialog, repeat the bay inside it, show a written result and restore focus. Baseline card edges are clearest at rest. In the open comparison, the revised outline remains visible on the Hand drill row, and the side sheet leaves both the row name and bay in view. That relationship is visible even after the animation settles.

A Flat Design interpretation of the same brief could use solid surface fills, rules and type weight, then reveal the details inline below the active row. That preserves the record through adjacency and makes individual rows easy to scan. The Material variant makes temporary focus an explicit surface relationship. The resting list remains legible while a bounded modal separates review and commitment. This is a reading of the two installed directions, without a third render.

On wide screens, the detail sheet starts slightly closer to the list and settles during one 180 ms transition. At narrow widths it uses a small vertical move. The background remains fixed. The example uses the archived M1 standard CSS curve and a task-specific duration. The archive and the [research record](../../knowledge/aesthetics/material-design.md#claims) ground the choices separately from timing at retail products.

## Verified behavior

[Playwright probe](check-material-loan-desk.cjs) ran with Chrome, Playwright 1.62.1, a temporary browser profile and Chrome's sandbox enabled. Both variants allowed opening by keyboard, reading the bay and time, canceling with Escape, recovering focus, reserving the long-named tool and reopening it to see that it was already reserved. The revised test paused an entrance, interrupted it with Escape and opened a different row. The new sheet showed the current selection. At 320 CSS px with 200% root text, grayscale and reduced motion, the long title wrapped and the dialog could scroll to its action. The same activation posted the written confirmation. The test observes semantics, focus, the reduced-motion style and the flow through actual browser controls. It did not include a screen-reader session.

Open [index.html](material-loan-desk/index.html) for the revised variant and append `?version=baseline` for the prior reading. The reservation is a browser-session fixture. Run `node tests/workflow-pilot/check-material-loan-desk.cjs` with Playwright on Node's module path and `CHROME_BIN` pointing to Chrome. An optional existing output directory receives the original render captures. The fixture and its captures are original application assets and add zero product evidence.
