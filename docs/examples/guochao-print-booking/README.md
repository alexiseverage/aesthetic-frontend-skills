# Guochao print-workshop booking

Choose the workshop that teaches participants to use bare paper to form a pattern, then preview the chosen time. This fictional workshop is an original standalone web task for [issue #183](https://github.com/alexiseverage/aesthetic-frontend-skills/issues/183). [Open the example](index.html).

The [catalog entry](../../../skills/aesthetic-literacy/aesthetics/guochao.md) supplies the design rule. The [CAFA × JD horse sheet and the Li-Ning Xi’an opening series](../../../knowledge/aesthetics/guochao.md) pair a variable central graphic with stable information positions. Here the two process diagrams share an illustration field, option structure and location for time and duration. The two-color session uses overlapping bands. A block with cutout areas identifies the single-color session. The same distinction is present in both live descriptions. The illustration, colors and session times are original design values.

An Art Deco pass on the same task could give both cards a common stepped border and use careful typography to establish the event's hierarchy. That treatment can preserve the controls and readable content. Its repeating frame expresses the brand or venue, while each graphic in this Guochao pass is specific to a different practice. Removing the diagrams should leave a usable form in either treatment.

## Task check

Run the check with `@playwright/test` and Google Chrome available.

```sh
node docs/examples/guochao-print-booking/check.cjs
```

The check starts at the first option, uses the arrow key to select the second workshop, and presses Enter on the preview button. It checks keyboard focus, checked state, the live Chinese and English preview with the 14:30 time, and document width. The test uses a 320 CSS pixel viewport, 200% text, hidden diagrams and reduced motion together. The source links remain in the research record. The example loads no third-party artwork, fonts or scripts, and the booking control previews locally.
