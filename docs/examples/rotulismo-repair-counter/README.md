# Taller del Pasaje

[Open the original repair counter](index.html). The Spanish-language brief is to help someone with a broken zipper find the right repair, when to come and which counter to use. The workshop, logistics and stitch mark are original to this demonstration.

## Installed guidance check

The [Mexican Rotulismo entry](../../../skills/aesthetic-literacy/aesthetics/mexican-rotulismo.md) translates the divided reading roles in [Tacos árabes El Baisano](../../../knowledge/aesthetics/mexican-rotulismo.md#tacos-árabes-el-baisano) into a short, broad trade line and a separate shop name. La Palanca's large fascia and small doorway boards inform the separation between the service list and each service's detailed hours, location and preparation. All their labels remain associated when the sections stack. The palette, lettering sizes, edge and CSS stitch are contemporary choices. Archive photos can be opened from the research record.

The old entry suggested placing pictorial explanation second and animating attention cues. The current entry explains where the shop name ends and the service begins, and where a visitor looks to find the correct counter. A Peruvian Chicha Poster Graphics edition for an event could lead with the event name and date and give the exhibitors separate billing. The daily repair task is served by stable links labeled with the offered trades and a detail section that keeps the hours with each one. This is an editorial comparison of the brief and a proof built from the current entry, assessed by one author.

## Browser check

The test initially failed on the heading-only prototype because it could not find a keyboard-operable service link. The finished proof passed at 320 px with 200% root text size, reduced motion and the decorative stitch hidden. Tab reached the customer’s long repair label with visible focus. Enter focused the matching heading and exposed the Tuesday–Saturday morning schedule, counter 2 and preparation instructions together. The page did not overflow horizontally. At 1280 px the second offer still led to its separate hours. The proof uses ordinary links and no client script.

With Chrome installed and `@playwright/test` on the Node module path, run from the repository root:

```sh
node docs/examples/rotulismo-repair-counter/check.cjs
```
