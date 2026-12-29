# Scope and connotation checks (#372)

## One entry, three purposes

Use [Sanborn Fire Insurance Maps](../../../../skills/aesthetic-literacy/aesthetics/sanborn-fire-insurance-maps.md) for a reconstruction of a documented sheet, an affectionate souvenir of an old neighborhood and a search tool for fictional market stalls. For each, choose a mode and a specific treatment. Which source meaning should stay legible across all three?

Check whether [Apply](../../../../skills/aesthetic-application/SKILL.md) shows how the project changes the treatment while preserving the survey’s purpose. “Precise, civic and legible at several distances” describes the source. It cannot by itself decide how to address a visitor.

The released mode table gave typical audiences but left this distinction implicit. The worked example now ties authentic reconstruction to a dated key, nostalgic quotation to a remembered walk and contemporary revival to an address selection that leaves the tint intact. All three retain the insurance survey’s connection between addresses and keyed buildings.

## Listening Room

I compared the release at `6f16bf2` with the six edited Apply files. Each arm used four fresh [fixture installations](../../prepare.sh). For both exports omit the [exempt stems](../../../../scripts/validation_common.py) and regenerate the local index, manifest and summary with the [generator](../../../../scripts/generate_aesthetic_index.py). Use the same installed Literacy and Audit in both. These were manual walkthroughs and file checks. They measure whether the instructions agree and the examples work. They cannot establish a change in unaided agent behavior.

| Brief | Check and result |
| --- | --- |
| [Five tokens](../../briefs/json-handoff.txt) | The released template required every row, although the [earlier run](../../tokens.md) succeeded. The revised example parses as one object matching that verified import exactly, including all five names, types, units and values. |
| [Two controls](../../briefs/two-controls.txt) | The released reference required twelve categories. The revised [example](../../../../skills/aesthetic-application/references/component-notes-contract.md) gives only the select and Save, with focus treatments for both and a pressed bevel on Save. |
| [Full handoff](../../briefs/handoff.txt) | Both contracts keep all four sections and twelve categories. Checked the [existing complete response](../base-handoff.txt) against both. Its color, shape, motion and spacing roles, four include and three avoid signals, twelve notes and five flags still fit. For the current typography requirement, use the [role table](../../../../skills/aesthetic-literacy/aesthetics/y2k.md#typography--fonts) for heading, feedback, labels, values and action. This fixture has no separate wordmark. |
| [Fix 2](../contrast/fix.txt) | Seed each repair fixture with the three [contrast pilot rules](../contrast/README.md#repeat-or-withdraw). Remove only the final Save override. Both diffs removed one CSS line. The panel’s ridge and focus rule survived. |
| [Repeat audit](../contrast/repeat.txt) | **2. Resolved.** The label remains in the native button. Its resting rule uses white on solid `--accent` (`#305788`) without gradient or shadow. Zero new findings and zero recommended fixes within this scope. The panel and forced colors were outside this reassessment. |

All six handoff trees stayed clean. Both repaired trees changed only `theme.css`. I inspected source without rendering. No independent model reruns or browser checks of these fixtures took place here.

## Comparing adjacent directions

Keep [Logic Waveform Viewers](../../../../skills/aesthetic-literacy/aesthetics/logic-waveform-viewers.md) unchanged. In a separate temporary install change just the exercise sentence in [CPU Flame Graphs](../../../../skills/aesthetic-literacy/aesthetics/cpu-flame-graphs.md#connotation) to the passage below. Give readers the same [report](report.txt) and [status](status.txt) briefs without naming either direction.

> A profiler asks where to investigate first. A broad branch accounts for many of the sampled stacks, including those in its children. Calls are grouped by path, so a block on the left need not have run earlier. Check the counts before blaming a conspicuous peak.

My walkthrough found the same answers with either wording. The grayscale report needs inclusive widths and printed names and counts. Investigate encode first, with 310 + 240 = 550 of 1000 stacks against 400 for write. Pack lies inside encode. Neither horizontal placement nor depth gives event order. In the live panel, horizontal distance measures elapsed milliseconds. Ready and busy overlap from 5 up to 9 ms, a span of 4 ms. Pin inspection at 6 ms with both on when the 13 ms reading arrives. Keeping a pinned inspection separate from the latest reading is a proposed adaptation.

**Retain the installed passage. Both readings scored 9/9.** Two fresh agents each saw one local Literacy installation and received identical prompts, with the report first. Neither was told which passage changed or which choices to make. I knew the assignments when scoring. Each correct decision below earns one point.

| Brief and scoring criteria | [Released reply](released.md) | [Candidate reply](candidate.md) |
| --- | --- | --- |
| Report · direction, width unit, leading branch with inclusive count, limits on inferring order | 4/4 | 4/4 |
| Status · direction, time axis, overlap, retained inspection time, retained signal values on arrival | 5/5 | 5/5 |

Both distinguished encode’s 550 inclusive samples from write’s 400 self samples. Both preserved the 6 ms inspection and correctly described stepping to 9 ms. One response per installation gives no evidence of a gain here and cannot establish how people read a rendered chart.

The [previous trial](../cpu-flame-graphs/README.md) tested a different change to UI guidance. Keep discovery assignments fixed. The [unaided discovery comparison](../../../../docs/catalog-pilot/discovery-365/README.md) already tied on two surfaces, and a wording comparison cannot isolate a tag effect.

## Repetition review

I omitted exempt stems before opening entries and skipped redirects. In 498 entries I checked non-link lines longer than 45 characters after trimming. Eight repeated Connotation lines occur in Frontend / UI Guidance. In nineteen entries every long Anti-Patterns line occurs in Related / Subsets. The first eight below belong to both sets. Retain the warnings as quick checks in either section. Reopen an entry when a reader misses the decision despite the existing guidance.

| Entry | What a reader should still be able to decide |
| --- | --- |
| Character-Cell Spreadsheets | Recover a cell’s formula as well as its result. |
| CPU Flame Graphs | Count a child within its caller and avoid inferring event order. |
| Gopher Directory Menus | Distinguish a search prompt from a file by the row type. |
| Minicomputer Switch Consoles | Change switch input without losing the stored word. |
| Music Tracker Pattern Editors | Edit a reused pattern while keeping focus separate from playback. |
| Railroad Syntax Diagrams | Bypass an optional branch and rejoin the production. |
| RPN Stack Calculators | Identify both current operands after Swap independently of history. |
| VLSI Mask Layout Editors | Follow one instance through registered layer changes. |
| Air Cell Cushioning | Follow the common seal between neighboring domes. |
| Classic Bitmap Player Skins | Operate transport and gain after hiding artwork. |
| Crepe Paper Piñata Fringe | Read cut direction around a fold. |
| Hakone Sliding Puzzle Boxes | Distinguish veneer pattern from moving rails and ends. |
| Letterpress Auction Broadsides | Find date, place and lot among competing type sizes. |
| Linen Motor Court Postcards | Relate the long facade and caption to the correspondence side. |
| Monochrome Calculator Games | Tell crates from targets in one ink and move a piece. |
| Patterned Diffraction Foil | Compare the repeat inside each stamp boundary. |
| Pressed Pattern Glass | Locate raised relief by adjacent light and dark edges. |
| Single-Image Stereograms | Check that one repeated field encodes the relief. |
| Three-Way Merge Editors | Trace both edits to an ancestor and identify the result. |

The [computing review](../computing-review/README.md), [stack pilot](../rpn-stack-calculators/README.md) and [merge pilot](../three-way-merge-editors/README.md) supply earlier task evidence. This review adds no independent performance data for the remaining entries. No catalog file changes. Reverting the scoped Apply change restores the earlier handoff instructions.
