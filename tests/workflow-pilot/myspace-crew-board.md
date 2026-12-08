# Night Relay crew board

On an unfamiliar volunteer radio brief, give someone arriving for the 22:15 slot a way to find the crew, open their handoff and identify the entrance. Let two crews show different visual tastes in a shared tool. The [original board](myspace-crew-board/index.html) uses fictional crews and CSS-drawn patterns. There are no sampled profile graphics, proprietary controls or portraits.

## Installed guidance review

The [installed MySpace Chaos entry](../../skills/aesthetic-literacy/aesthetics/myspace-chaos.md) gives a stable shared action a visibly authored treatment, with the flexible styling scoped to each crew’s header. The shared schedule, anchor focus and handoff disclosure still look and behave consistently. The note remains in its owning crew’s article as the page collapses to a single column. Terramodo’s retained contact labels and Andrus’s deliberately quiet treatment supported the choice. Marteria’s overlaid banner gave the observable failure to avoid: a contributor’s skin obscuring a shared action or its meaning. [Research and inspected views](../../knowledge/aesthetics/myspace-chaos.md#work-and-claim-record-v1)

On the same brief, [Early Internet](../../skills/aesthetic-literacy/aesthetics/early-internet.md) would lead with a keeper’s own annotated paths through the schedule and onward links to other notebooks. [Y2K](../../skills/aesthetic-literacy/aesthetics/y2k.md) could present a single imagined receiver, with a recessed readout for comparing times and a station-wide finish. All three can deliver the entrance instruction. The MySpace treatment makes the identity and choices of each contributing crew visible inside a shared system. This is an editorial comparison of design decisions and one implemented proof. Comparative recognition and completion rates were outside this check.

## Browser result

The check begins on the schedule and uses Tab and Enter to follow the complete long name to the late crew. It uses Tab and Enter again to open the crew’s disclosure. “Use the side entrance on Alder Lane.” appears beside the 22:15 door check. It asserts a visible focus outline, that the note starts hidden and that the page fits its viewport. The check failed on the missing file before implementation and passed at 1100 CSS px and at 320 CSS px with the root at 200% text size. Both passes used reduced motion, scripting disabled, and no loaded images, media or web fonts. The task stays silent and no animation carries information.

Run with Playwright Test available to Node and Chrome installed. The script creates and removes an isolated Chrome profile. Pass an optional file prefix to capture the original board at each width after completing the task.

```sh
node tests/workflow-pilot/check-myspace-crew-board.cjs
```
