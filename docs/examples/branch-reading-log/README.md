# Alder Branch reading log

[Open the offline example](index.html). The branch, rules and sample progress are fictional. The session resets on reload.

## Installed guidance check

A card at a fictional branch must let families record five days of reading or listening over a week, show when the count is ready, and provide a paper route. The [installed entry](../../../skills/aesthetic-literacy/aesthetics/autumn-library-reading-challenge.md) places the qualifying unit beside each mark and keeps the next action visible. Champaign’s tiered marks, Strathcona’s qualifying-day language and Jessamine’s explicit hand-in routes informed these choices. The rules, dates, exact palette, type, text and controls are new design values. [Research profile](../../../knowledge/aesthetics/autumn-library-reading-challenge.md)

Against the same brief, Classroom Bulletin Board Halloween would use a shared display and repeatable assignment spaces to guide a teacher-led group. This branch log keeps each family’s count private and shows what to bring to the desk. Borrowing remains a separate task. The paper copy needs neither a patron identifier nor an app. The comparison uses one rendered design and the two entries copied into a fresh installation with the repository’s workflow-pilot setup.

Begin with three example days. Attempt October 8 with 14 minutes. It does not change the count. Log it with 15 minutes, then try the same date again. The count must stay at four and the date stays available for correction. Log October 9 with 25 minutes. The status must reach five days and retain the October 14 return instruction. The print view must retain every date and the same qualification rule.

## Browser check

With Chrome and Playwright available, run the following from the repository root.

```sh
node docs/examples/branch-reading-log/check.cjs
```

The test uses native select options, with keyboard focus traversal, typing and submission. It checks duplicate handling, threshold validation, entered dates and text feedback. It repeats at 320 CSS pixels with 200% text, forced colors and reduced motion, and inspects the equivalent print view with JavaScript and the network disabled. A standalone assistive-technology walkthrough was outside this check.

The example is an original AFS design specimen under the repository license. It contains no third-party media, fonts, scripts or real reader data.
