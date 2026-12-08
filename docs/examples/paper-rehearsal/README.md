# Paper rehearsal

[Open the read-only simulation](index.html). During a tabletop rehearsal, check that the three paper stations have enough sheets. Load the scripted exception, identify which table is out of range, and read the current count, expected count and trend. Restore the routine view when finished. The tables and counts are fictional.

## Installed guidance check

The [High-performance HMI entry](../../../skills/aesthetic-literacy/aesthetics/high-performance-hmi.md) informs the relationship between three stable rows, the tick against the expected band, and the exception that appears in both the summary and the affected row. The [Ashley Valley close-up](../../../knowledge/aesthetics/high-performance-hmi.md#ashley-valley-oxidation-ditch-display) shows the useful detail to compare at full size. A triangle points to the current reading beside a tall gauge, while a thin trend and neighboring readouts make other values comparable. The [HFES study illustration](../../../knowledge/aesthetics/high-performance-hmi.md#functional-overview-display-in-the-hfes-comparison) shows the same comparison in two settled states. The rehearsal uses a horizontal scale, a warm brown accent, written direction and a focusable detail heading. These are original web decisions.

A [Flat Design](../../../skills/aesthetic-literacy/aesthetics/flat-design.md) version of the brief could use the same rectangular rows, compact text and low ornament. A simple list of three values still leaves the expected range to recall. The rehearsal makes the relationship visible in each row and gives the changed item a route to its labeled detail. The check fails if the reader cannot find Assembly and read 26 sheets against the expected 12–20, with “Rising” beside the recent counts. This is a comparison of design choices on the same brief, with one implemented proof.

## Browser check

The keyboard test initially failed against the heading-only page because the routine status was absent. The finished proof passed the routine view, scripted exception, keyboard drill-down and reset in Chrome at 1,200 px. At 320 px with 200% root text size, forced colors, reduced motion and range graphics hidden, Tab and Enter led to the corresponding detail with visible focus and no horizontal overflow. With JavaScript disabled the routine values stayed readable.

With Chrome installed and `@playwright/test` on the Node module path, run from the repository root:

```sh
node docs/examples/paper-rehearsal/check.cjs
```
