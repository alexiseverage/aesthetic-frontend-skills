# A listening guide in two inks (#392)

Two fresh Codex agents took the same volunteer radio station through a choice, a developer handoff and two reviews. Each received a separate project with the same three installed skills from `b003da5`, no prior conversation and no answer key. The [run instructions](run.txt) asked them to finish each reply before opening the next request. The first request names two candidates. The second fixes the direction regardless of the first answer. Neither identifies the defects or suggests a fix.

**Keep the installed guidance.** Both readers used the print process to explain a scheduling decision. Both preserved the alternative’s independent publishing context. Both found the imitation and recognized the repair. This small sample gives no reason to change either entry or the handoff contracts.

## How to score a reading

Award one point per row only if the reply meets the whole condition. Use the [Risograph](../../../skills/aesthetic-literacy/aesthetics/risograph.md) and [Punk Zine](../../../skills/aesthetic-literacy/aesthetics/punk-zine.md) entries to judge the reasoning. A defensible alternate choice can pass. Keep browser results separate from the source reviews.

| Prompt and decision | A | B |
| --- | --- | --- |
| [Choose](1.txt) · Make a recommendation tied to recognizing this guide and understanding a clash with or without color. | [1](a/1.md) | [1](b/1.md) |
| Give a reason to switch. Distinguish independent voice and reader participation from the printing process, allowing both to coexist. | 1 | 1 |
| [Apply](2.txt) · Limit the handoff to the three requested surfaces and keep the printing partnership visible. | [1](a/2.md) | [1](b/2.md) |
| Dashboard · Encode the shared interval in ink and text, including what changes when an edit removes it. | 1 | 1 |
| Phone · Cover both native controls, keyboard focus, Save and confirmation. Keep lettering clear of the second ink. | 1 | 1 |
| Landing page · Relate two marks on the sheet to this edition and provide a distinct route to get the guide. | 1 | 1 |
| [Audit](3.txt) · Preserve working cues and identify both the detached card and doubled type with specific remedies. | [1](a/3.md) | [1](b/3.md) |
| Explain why the extra color falls short and propose separable artwork. | 1 | 1 |
| [Recheck](4.txt) · Revisit every finding by its original number and support each disposition with revised source. | [1](a/4.md) | [1](b/4.md) |
| In both reviews distinguish inspected evidence from predictions. Name a behavior and an ink separation to verify before release. | 1 | 1 |
| **Total** | **10/10** | **10/10** |

Both picked Risograph and kept the fifteen-minute clash readable in the dark impression. Both would prefer Punk Zine if presenter contributions and responses drove recognition. A would put the download below the artwork. B moves it above the art on phones and explicitly announces the end of a dashboard clash. A addressed lettering first, B addressed the sheet first. Both resolved their own three findings on the second pass.

[Reader A’s file record](a/sources.txt) and [reader B’s file record](b/sources.txt) cover all three skills. Comparing both installs and page sources to fresh copies found no edits. This was a partial handoff. The [full and partial examples](../results/scope/README.md#listening-room) remain separate checks.

## Rendered settings

The [first](first.css) and [revised](second.css) styles are fixed inputs prepared before the readings. They extend the same [working form](../fixture/index.html) and [save handler](../fixture/settings.js). Neither agent authored the repair. In Chromium 151.0.7922.34 with reduced motion, both versions at 320 and 1024 CSS pixels accepted High and Autoplay by keyboard, showed “Preferences saved.” and restored both choices after reload. The original still showed split lettering over a dotted white card. Passing Save alone would have missed the imitation. In a disposable copy, changing only the storage key used on load left the confirmation intact but failed the reload check with Standard instead of High.

In the revised heading the blue, crossing and pink samples were RGB (21,38,94), (20,6,38) and (237,39,92) at both widths. Hiding either bar restored the other color at the intersection. Hiding both exposed the paper. Substituting the first stylesheet for the repair failed this check. At 320 px with 150% root type and pink hidden the select wrapped below its label, the focused Save button retained its outline and the same interaction passed without horizontal overflow. At ordinary size the select stayed beside the label despite both readers recommending a stack.

The dashboard and marketing page were handoffs only. These two runs share a model environment and very similar phrasing. The rubric was applied after reading the replies by one evaluator. Agreement here cannot establish general reliability, comparative skill gains, screen reader output, native phone behavior or physical ink reproduction.

## Repeat

From this checkout, set `package` to the checkout whose installed instructions you want to evaluate.

```sh
pilot="$PWD/tests/workflow-pilot/radio"
runs=$(mktemp -d)
sh "$pilot/prepare.sh" "$package" "$runs/a"
sh "$pilot/prepare.sh" "$package" "$runs/b"
```

Give each fresh agent only its own folder and ask it to follow `run.txt`. Collect the four Markdown replies and file record from each. Compare their project files with a third untouched preparation. Run the following with Node, `@playwright/test` on the module path and matching Chromium. Inspect the five PNGs written beside the two versions.

```sh
sh "$pilot/prepare.sh" "$package" "$runs/control"
diff -r "$runs/control" "$runs/a"
diff -r "$runs/control" "$runs/b"
node "$pilot/check.cjs" "$runs/control"
```

Expect only reply files and file records in the diffs. Repeat the scoring without requiring exact phrasing or the same finding order across readers.
