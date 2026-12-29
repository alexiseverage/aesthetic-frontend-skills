# Narrow conflict review in Three-Way Merge Editors (#361)

**Adopt the [concert program exercise](../../../../skills/aesthetic-literacy/aesthetics/three-way-merge-editors.md#frontend--ui-guidance).** Both released handoffs explained how to accept a change. Neither specified how to move by keyboard among the draft, both alternatives and the result at the same line. Both revised handoffs supplied that path and separated inspection from acceptance.

## Walk the proposed interactions

Start with the shared reading. Follow the stated keys to inspect each version, accept one choice and review it. Check that the same conflict stays in view, the result and count change together, and the other readings remain available. A stack or a switched view can satisfy the check.

| New brief | Released guidance | Final exercise |
| --- | --- | --- |
| [340px museum label sheet](label.txt) | [Tab to Use curator](label-base.txt), Enter to accept, then Tab to Next unresolved. The sources are visible. The keyboard sequence covers the actions only. | [Start at the draft](label-final.txt). Down three times reaches the result via both alternatives. Up twice returns to the curator. Enter accepts “Floodplain” and drops the count from two to one. Focus stays at the caption until the editor explicitly moves to the date. |
| [380px stage console sidebar](cue.txt) | [Tab between two Use buttons](cue-base.txt). Both choices remain inspectable, but there is no corresponding step to the draft or result. | [Tab to Draft at Q12](cue-final.txt), Down to Lighting, Enter to accept. One unresolved becomes zero. Down visits Direction’s “Fade amber”, then Down reaches the result. Neither step reverses the deletion. |

Every museum reply kept the independent credit and matched draft line 6 to curator line 7 and translator line 6. In the console, Q12 retained a review position outside the script after deletion. Q13 still reads “Doors”. All replies kept visible focus distinct from the accepted choice and used source labels alongside color. All distinguished a two-pane comparison of independent texts from changes to a common draft. That shared draft explains why deletion and revision compete.

The [first exercise](first-exercise.txt) produced the same gain on the [label](label-revised.txt) and [console](cue-revised.txt). It left the second dispute unnamed. We identified the ticket price as the remaining conflict and made source labels explicit, then reran both briefs for the final column.

These are prompted handoffs, one run per brief and version. We checked the proposed interaction sequences by reading them. We did not measure unaided recognition, rendered fit or actual keyboard operation. All six used stacked readings. Switching views remains an untested option. The prompts raised the two-pane control directly. None attributed the proposed keys, dimensions or fictional examples to the [inspected software](../../../../knowledge/aesthetics/three-way-merge-editors.md#image-descriptions).

## Original concert program demonstration

[Open the source locally](program.html) and use Tab or Shift+Tab through Draft, Venue, Director and Result. Enter on Venue accepts “Music at the quay” at line 8. The proof at line 9 updates, the ticket price stays unresolved, and focus remains on Venue. Moving past the rejected Director wording to Result leaves the choice intact. Returning to Director and pressing Enter replaces the choice without subtracting a second conflict. The venue and sequence already reflect the two independent edits. This fixture exercises just the headline, with fictional copy and no imported media.

[Before acceptance](before.png) · [After inspecting the result](after.png) · [Longer headline at 200% type](large.png)

With Node, `@playwright/test` 1.62.1 and its Chromium installed, run `node check.cjs` from this directory. The [check](check.cjs) regenerates the renders. The static first pass let us reach Result but left it unresolved after Enter. With the event handler, Chromium 151.0.7922.34 passed both choices and keyboard inspection at widths of 320, 340 and 380 CSS pixels with reduced motion. At 320px with 200% root type the first layout split “Headline” and “intercontinental” across lines. Adjusting type and side padding kept both words whole in the saved render. Vertical scrolling remains necessary, with no horizontal overflow. These observations concern the exercise only. We did not render the paired handoffs, test assistive technology or measure recognition with readers.

## Repeat or withdraw

Start from [the reviewed release](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/7dc483829105af89edf7b8d75594d5fafbb7439c). Omit [permanent exemptions](../../../../scripts/validation_common.py) before exporting entries, remove their rows from the temporary index and manifest and update both full counts. Replace only the Three-Way Merge Editors Frontend / UI Guidance body in each candidate export. Hold research links at the release version throughout the trial.

Run [prepare.sh](../../prepare.sh) separately for each brief and version with the same listening room fixture. Pass each linked brief unchanged on stdin from the new project to `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -`. All six runs on 2026-12-29 used CLI 0.166.0, gpt-6.3-astra, effort none. Logs showed reads of the local Apply skill and the named Literacy entry only. Each project stayed clean and its installed files matched its export. Saved replies normalize the final newline.

To withdraw the exercise, restore the prior installed guidance and retain these observations. Follow the [scoped rollback](../../../../docs/rollout-367.md#decisions-and-rollback) to preserve the migrated citation.
