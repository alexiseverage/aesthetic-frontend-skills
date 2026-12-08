# Blue Note study-room session selector

The [original HTML fixture](blue-note-study-room/index.html) asks a visitor to choose the step-free Saturday session and find its entrance. It uses a fictional print study room and graphic book sections made in CSS. The [brief](briefs/blue-note-study-room.txt) gives the task and constraints. The test input was the compact [installed Blue Note entry](../../skills/aesthetic-literacy/aesthetics/blue-note-jazz-modernism.md) and the [installed Swiss International entry](../../skills/aesthetic-literacy/aesthetics/swiss-international.md). The editor read those two entries in a staged skill install and carried the result into the fixture. This is one direct editorial application and neighbor comparison.

## Construction and neighbor comparison

The baseline Blue Note entry called for a monochrome photo plus a limited accent, a syncopated title and a frontal album-cover structure. With a non-figural subject it would still allow an expressive title and specimen, but it leaves the decision of which edge or opening links them to the working information unspecified. The revised entry gives the repeating image field and its one change separate jobs. The cropped, red book section replaces one ruled book section in a two-row field. Its lower and left edges meet the top and start of the featured heading. The headline shares its color and remains dark enough to read on the paper field. The directions, date and availability stay in stable rows so the main design decision does not change who can use a session. For an earlier source that uses a very different arrangement, the revised entry describes the compact roster beneath Hermansader’s giant Jazz Messengers lettering.

On the same brief, a *Musica Viva*-informed Swiss International treatment could put both sessions into equal visual columns and place a common directional diagram below them. Each block would use the same hierarchy and share a top edge, with its own title, time and entrance. The original Blue Note fixture makes the artwork’s single visual exception bring forward the longer featured session. Both approaches can use a restrained palette, remain legible with the art hidden and give a correct entrance. Recognition and usability were reviewed against the visible relationship and actual task. A blinded style classification and an independent baseline render were outside this single run.

## Browser checks

Chrome at 1100 px showed the book-block art ending at the title line. Clicking the step-free row exposed its entrance below its own session data. At 320 px, with 200% root text, reduced motion requested, artwork hidden and scripts disabled, Tab reached the long bilingual summary. Its focus outline was visible. Enter exposed the courtyard and lift directions for Studio 2. The document had no horizontal overflow, and the earlier stairs-only appointment remained a separate choice. The CSS colors were measured as sRGB contrast ratios of 14.07:1 for text on paper and 6.20:1 for accent on paper. This exercise did not include a screen-reader session.

The test initially failed on the missing fixture, then passed after the fixture was added. Run [the Playwright check](check-blue-note-study-room.cjs) with Playwright on Node’s module path and `CHROME_BIN` set to the path of the installed Google Chrome binary. The optional argument is an existing directory for two screenshots.

```sh
node tests/workflow-pilot/check-blue-note-study-room.cjs
```
