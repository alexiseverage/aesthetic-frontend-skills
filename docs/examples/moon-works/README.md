# Moon Works

[Open the visitor route proof](index.html). Moon Works is a fictional boardwalk attraction. Give visitors a quick way to find the quiet exit from the loading platform and a way to preview its marker if they want to see a scene.

## Installed guidance review

The earlier [Haunted Dark Ride](../../../skills/aesthetic-literacy/aesthetics/haunted-dark-ride.md) guidance already protected safety instructions from moving scenery. Its mechanical reveal and construction requirements favored overt fairground decoration. The revised guidance uses the separate lane and mural at Spook-A-Rama and the contained lighting in the Disneyland séance to give the ordinary route and the show distinct jobs. The effect combines an original flat-edged bay, a shutter and a single disk. Nothing in the fixture derives from a ride character, logo or recognizable set arrangement. [Source record](../../../knowledge/aesthetics/haunted-dark-ride.md)

On the same brief a Gothic Revival treatment might make an architectural doorway and its proportions the strongest anchor for directions. Moon Works uses the fixed route sign and a separate scene which changes only on request. It avoids making the fictional room the wayfinding system. If the visitor must open the preview to locate the East Ramp or the exit link moves when the scene opens, the treatment fails. This is a direct application and neighbor comparison using the installed entry.

## Browser verification

Run `node docs/examples/moon-works/check.cjs` from the repository root with Chrome and `@playwright/test` available. The check uses an offline local fixture and Chrome’s sandbox in a temporary profile.

The unimplemented proof first failed to load. The completed proof passed on Chrome at 1200 CSS px and at 320 CSS px with 200% root text, forced colors, reduced motion and JavaScript disabled. The first Tab lands on the route link. Enter focuses the destination heading and the exact ramp text is visible. The optional preview remains closed until chosen. Enter opens and closes it by keyboard while focus, the route link and the scenic frame stay in place. A separate narrow check confirmed that reduced motion keeps the illustrated state change and removes the 180 ms transition. With forced colors the illustration is hidden and the same instructions and result remain available. Both sizes fit the viewport without horizontal scrolling.

The proof comprises original HTML, CSS and fictional content. It uses no external assets. File a reproducible correction with a source and view locator. [Catalog issue tracker](https://github.com/alexiseverage/aesthetic-frontend-skills/issues)
