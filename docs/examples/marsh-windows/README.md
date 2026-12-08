# Marsh windows

A visitor needs to choose between two fictional estuary walks. Make the entry times comparable while both details are collapsed. Let the visitor open either route to find its terrain and meeting point. Keep names and times visible through disclosure changes. Test the rendered page with ordinary keyboard controls at desktop and 320 px, at 200% type with reduced motion, and with scripts disabled.

[Open the original design study](index.html) · [Read the research and source records](../../../knowledge/aesthetics/organic-digital.md)

## Design application

The Wren Estuary artwork uses two irregular banks and a small islet to bound the opening composition. The channel between the larger shapes gives the contour a job. The schedule uses opaque rows and a native disclosure for each route. This translates the relationship in Ware’s wave-backed status rows and Parmalat’s combination of a shaped header with plain filter rows. The flat treatment was chosen after comparing CRES’s four overlapping fills with Cohere’s shaded approach.

A Glassmorphism reading of the same brief could preserve a visible softened backdrop behind a bounded translucent sheet. For this study, the outline belongs to the introduction and the route controls maintain distinct opaque surfaces with their own edges. The landforms, type choices, palette, route names, disclosures and reading order are proposed application decisions. The example uses no source artwork. The landforms are original CSS, and Georgia and the system font come from the local device. The metadata labels the schedule as fictional.

## Browser review

Using Chrome 158 and Playwright, Tab moves through the two route summaries. Enter opens the inland route and reveals its step-free terrain and upper bird hide. Shift+Tab followed by Space opens the outer route, closes the inland details and reveals the lower gate. Both times remain visible. Checks pass at 1280 px and 320 px, at 320 px with 200% text and reduced motion, and at 320 px with reduced motion and JavaScript disabled.

The first enlarged render fit horizontally but split several words into individual letters. The check now catches intraword wrapping, and the narrow container stacks each time below its own label when the row cannot support three columns. The test is a direct implementation review with the current guidance and the same-brief neighbor comparison above. A blinded comparison of independent skill runs remains outside this study.

Run `node docs/examples/marsh-windows/check.cjs` with Playwright on the Node module path and desktop Chrome installed. An optional argument names a directory for PNG captures.

[1280 px keyboard state](desktop.webp) · [320 px at 200% text](large-text.webp)
