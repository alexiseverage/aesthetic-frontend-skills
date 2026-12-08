# Orchard Bench

[Open the exhibit results example](index.html). This is an original local design using synthetic entry identifiers, judging criteria and results. It can be opened directly in a browser.

## Brief

A visitor standing at a small orchard exhibition has a paper tag number. Give them a lightweight results page where they can find the cultivar, see the comparison class and read the reported outcome for that exact tag. A second tag is still awaiting judging. The visitor should be able to tell those states apart from the words on the page.

## Installed guidance review

The earlier installed entry already asked for class and lot hierarchy and visible results. Its suggested prize-table hero, physical judging card and fair-hall materials left room for ornament to dominate the lookup. The revised entry uses the class-to-specimen hierarchy from the Iowa State Fair photograph and the repeated identifiers on the Thurston County Fair tag. Orchard Bench keeps the shared class and criteria in the page structure. The index repeats each tag number in a descriptive link, the destination repeats the identifier and class, and each outcome is stated in text. “Awaiting judging” occupies the same location as the posted placing, so a visitor can compare equivalent fields.

The same event brief can support three neighboring surfaces. Pumpkin Patch Field Trip would help a chaperone keep a group together through a station change and pickup. School Fall Festival would help a family find the next open station or use its ticket. Harvest Market Chalkboard would help a shopper compare what can be purchased and its price. A visitor with orchard tag 042 needs the class and judging status on the matching record.

This was a direct application and neighbor comparison using the installed guidance. A separate baseline agent run was outside this proof. [Installed entry](../../../skills/aesthetic-literacy/aesthetics/harvest-fair-vernacular.md) · [Research and source credits](../../../knowledge/aesthetics/harvest-fair-vernacular.md)

## Browser verification

With Chrome and `@playwright/test` available, run `node docs/examples/orchard-bench/check.cjs` from the repository root. The check uses a temporary browser profile and Chrome's own sandbox.

The browser followed both numbered links by keyboard, focused each destination heading and returned to the index. Both entries retained their printed tag numbers, class and text status at 1200 px and at 320 CSS px with 200% root text, forced colors, reduced motion and scripts disabled. The long specimen name stayed within the viewport and the page had no horizontal scroll.

The original proof comprises HTML, CSS and fictional content. The research references remain linked in the profile. File a reproducible correction against the catalog and cite the source, page or view. [Catalog issue tracker](https://github.com/alexiseverage/aesthetic-frontend-skills/issues)
