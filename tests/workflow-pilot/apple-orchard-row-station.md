# Apple Orchard Educational pocket field station

## Brief

A visitor at the wash station has been sent to observe Reine des reinettes. Their destination is closed. Find the supervised alternative, avoid the staff lane, and write a cultivar-specific observation. A harvest estimate must not imply permission to pick. The printed row strip and low-resource text route must agree. The place, dates and access details are fictional fixtures, not orchard operating information.

## Comparison

Open the [baseline](apple-orchard-row-station/baseline.html) and [revision](apple-orchard-row-station/revised.html) with the same shared style sheet. This is one controlled, maintainer-authored application probe using the pre-revision and revised installed guidance, not an independent blind agent trial or a field study. The baseline entry matches the pinned audit revision, and both mocks were built with the same brief, literal data and styles. Both have the same cultivars, dates, route, restriction, observation field and no-script support. The baseline follows the earlier map-and-lesson-rail guidance by grouping conditions in a shared notice and putting the route alongside the plan. The revision keeps conditions with each named row and makes the closed row point directly to the supervised alternative.

| Check | Baseline | Revision |
|---|---|---|
| Cultivar recognition and task | Map and guide repeat cultivar names and row numbers. General notice gives both current conditions. | Same names and numbers. “Closed today” stays next to Row 8B with a direct link to Row 8C. An estimate cannot be mistaken for the label on a color swatch. |
| Route, including no diagram | The map’s equivalent prose appears in its own section. Reader can complete the task by joining it to the notice and Cortland observation field. | The wash station, path, staff boundary and observation appear inside the alternative row itself. The map is optional. |
| Near neighbor on this brief | Corn Maze Wayfinding could add a bypass from 8B to 8C but need not say which specimen awaits or where the observation goes. | The link names Cortland as well as the row. The same record answers what can be observed on arrival. A market board would prioritize price or stock instead. |

The tested improvement is adjacency and actionable fallback, not a new claim about orchard signage, field contrast or visitor behavior. The baseline already supplies enough content. The proposed behavior is still, deliberate and independent of JavaScript. Every label and boundary in the plan is original HTML, not a source image.

## Verification

Run the [Playwright check](check-apple-orchard-row-station.cjs) against a local Chrome. At 320 CSS px, 200% text, reduced motion, grayscale, no diagram and scripts disabled, the closed-row link should be the first focusable action. Enter should reach the open, labeled alternative, and the next Tab should reach the Cortland input. The same article must carry the route and staff-only boundary. The reproduction does not evaluate the actual farm, outdoor reading distance, or how a real system would receive updates.


Chrome completed the revised route and note at the stated stress settings. The baseline did not meet the stronger adjacency assertion because its current status is in a shared notice outside Row 8B. This difference is visible in the original [baseline render](apple-orchard-row-station/baseline-desktop.webp), [revised render](apple-orchard-row-station/revised-desktop.webp), and [text-only render after the keyboard task](apple-orchard-row-station/revised-text-only.webp). The text-only capture is tall at the enlarged text size, but it does not scroll sideways.
