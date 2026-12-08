# Dockside Cup replay trial

The spectator needs to check who leads, the time remaining, and which team has possession while reviewing three moments in a fictional futsal match. Open the [original replay](sports-scorebug/index.html). The court and graphic system are original HTML and CSS with no broadcast footage, club marks, or people imagery.

The [installed Sports Scorebug entry](../../skills/aesthetic-literacy/aesthetics/sports-scorebug.md) keeps both team labels with their scores and assigns time and possession to separate text fields. The interception transfers possession from Harbor Athletic to Northbank Sporting Club while the score stays 2–1. The equalizer sets the settled score to 2–2 and returns possession to Harbor for the restart. The score has priority along the court’s upper edge. The buttons select a recorded moment and leave focus on the selected control. The replay waits for a selection.

On this brief, an application of [High-Performance HMI](../../skills/aesthetic-literacy/aesthetics/high-performance-hmi.md) would emphasize arriving feed health, loss of signal, source selection, and operator interventions. The authored proof instead makes the three questions answerable at a glance beside the field of play. The comparison is editorial and uses one implemented design.

| Moment | Harbor Athletic | Northbank Sporting Club | Period | Time left | Possession |
|---|---|---|---|---|---|
| Harbor build-up | 2 | 1 | 2 | 06:42 | Harbor Athletic |
| Northbank interception | 2 | 1 | 2 | 06:37 | Northbank Sporting Club |
| Northbank equalizer | 2 | 2 | 2 | 06:31 | Harbor Athletic |

The [browser check](sports-scorebug/check.cjs) opened each state by keyboard in Chrome 158 at 1024 × 800 px and at 320 × 640 px, including with the root font size doubled at the narrow width. It checked settled scores, period and clock, selected button state, keyboard focus, the announcement text, the viewport bounds of the score area, fixed team-field positions within that area and no horizontal overflow. The browser also selected the previous moment and checked that the opening score remained readable with scripts disabled. Reduced motion was enabled. The replay has no animated state changes. The programmatic announcement check reads the live region’s content and does not cover screen-reader speech. The snapshots and timing values are a design proposal. The [research profile](../../knowledge/aesthetics/sports-scorebug.md) identifies what was actually seen in edited telecasts.

With Playwright available on Node’s module path and Google Chrome installed, repeat the check with:

```sh
node tests/workflow-pilot/sports-scorebug/check.cjs
```
