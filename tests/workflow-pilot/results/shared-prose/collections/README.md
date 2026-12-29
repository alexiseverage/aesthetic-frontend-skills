# Which details stay together?

In the [first pilot](../README.md), a botanical stem helped identify the room that owned a set of instructions. For #322 we asked what a reader could still identify when a label wraps or an illustration disappears. We retained three revisions to the responsive paragraph. All five entries keep their interaction instructions.

| Held-out brief | Baseline | Candidate | Decision | Installed words |
| --- | --- | --- | --- | --- |
| [Library request](dungeon.txt) | [First](dungeon-base.txt) · [Repeat](dungeon-base-repeat.txt) | [First](dungeon-candidate.txt) · [Repeat](dungeon-candidate-repeat.txt) | Revise Dungeon Synth Sleeve Culture | 1,387 → 1,400 (+13) |
| [Planetarium](dolphin.txt) | [Original](dolphin-base.txt) | [Trial](dolphin-candidate.txt) | Revise New Age Dolphin Fantasy | 1,454 → 1,471 (+17) |
| [Crew roster](pirate.txt) | [First](pirate-base.txt) · [Repeat](pirate-base-repeat.txt) | [First](pirate-candidate.txt) · [Repeat](pirate-candidate-repeat.txt) | Defer [Piratecore change](pirate-trial.txt) | 1,357 unchanged (trial +10) |
| [Costume exhibition](vampire.txt) | [Original](vampire-base.txt) | [Trial](vampire-candidate.txt) | Keep Vampire Goth, [trial wording](vampire-trial.txt) | 1,363 unchanged (trial +10) |
| [Museum loans](cabinet.txt) | [Original](cabinet-base.txt) | [Trial](cabinet-candidate.txt) | Revise Wunderkammer | 1,371 → 1,385 (+14) |

## Decisions

**Dungeon Synth Sleeve Culture.** Both arms chose the painted emphasis, distinguished edition packaging from the functional raster of 8-Bit / Pixel and recorded the edition and track position without inventing a real match. Both baselines already retained identifiers on phones. Both candidates turned the narrow code spine into a horizontal heading for **that edition’s tracks**, keeping the position alongside a wrapped title. [DS31 and DS33](../../../../../knowledge/aesthetics/dungeon-synth.md) show panel hierarchy and copy numbering. Using a spine for an edition code is a proposal. Repeat prompted by the first candidate leaving request confirmation implicit. The repeat added inline confirmation and warned against color-only selection, though it omitted the other edition’s explicit absence. Retain that useful baseline cue in the example.

**New Age Dolphin Fantasy.** Both chose the orca variation and distinguished impossible marine lighting from Frutiger Aero’s software surfaces. Both kept time, age and room attached to each screening. Only the candidate gave the scene a waterline that also defines the schedule edge and retained an orca against a moon after losing the backdrop. The baseline’s CSS waves alone could serve any maritime programme. [Lassen’s DO14 and DO01](../../../../../knowledge/aesthetics/new-age-dolphin-fantasy.md) show why the split works and why it remains optional. The candidate mentions contrast but omits the baseline’s explicit focus reminder. Keep the installed outline guidance. The reported solid text pair reproduced at 13.50:1.

**Piratecore.** Both pairs distinguished gathered cloth and repeated hardware from Vampire Goth’s formal framing. The [scarlet ensemble PI02](../../../../../knowledge/aesthetics/piratecore.md) supports the bright New Romantic interpretation. A candidate tied a sash around a selected clasp but also added an unsolicited join step. On repeat the baseline already aligned crews and shifts, wrapped the duty and fastened a labelled selection band. The alternative added no clear comparison gain. Revisit if a real roster loses the selected duty at narrow widths.

**Vampire Goth.** Both used a quiet center, gold sides, a selected clasp and a language directly beneath each wrapped title. Both kept keyboard focus without images. Both distinguished tailoring from Gothic Revival architecture. [VA02](../../../../../knowledge/aesthetics/vampire-goth.md) supports the gold exception. Stating the order in which margins narrow yielded no new decision. The candidate’s 13.76:1 reading pair reproduced.

**Wunderkammer.** Both resolved Cabinet of curiosities to the room-scale interpretation, differentiated a display from Dark Academia’s study and supported filtering and inspecting similar cups. Both preserved the gap in ownership. The candidate repeated the inventory number **and title** on the provenance slip, beside the selection on desktop and immediately beneath it within the same frame on phones. The baseline kept return position more explicitly. Keep the choices available. [WU01 and WU12](../../../../../knowledge/aesthetics/wunderkammer.md) inform the framing. Repeating identifiers is a modern safeguard. An illustration commission and reproduction clearances belong to #326.

## Nine shared passages

At the starting revision each entry contained the same nine passages (362 words). Decisions apply to all five except where specified.

| Passage | Review |
| --- | --- |
| Connotation | Keep. Distinguish proposed typography, dimensions and layouts from object evidence. |
| Buttons, cards and fields | Keep. Piratecore’s test added no dependable benefit. Preserve opaque surfaces, persistent labels, selection edges, focus and errors. |
| Dividers, links, dialogs and feedback | Keep. The waterline can bound the schedule without displacing links, named icons, Escape, focus return or live feedback. |
| Responsive layout | Revise only the three cases above. Retain touch sizing, readable form text, wrapping and labelled scrollers. |
| Flags | Keep the limits on dark themes, accessibility claims and popularity. |
| Generic themed components | Keep the test for recognition after removing artwork. |
| Historical overclaim | Keep proposed motion and modern behavior separate from still evidence. |
| Source copying | Keep the requirement for original assets. No new commissioning process follows from the trials. |
| Inaccessible states | Keep the warnings about touch, color, overlays, motion, loading and errors. |

All trials resolved the requested aliases, compared the intended neighbors and retained the requested emphasis within the parent. We found no new unsupported historical timing, attribution or frequency claim. The handoffs are proposals and their individual omissions matter. All entries retain local font fallbacks and reduced-motion instructions. A second reviewer agreed with the three composition gains and the absence of a compelling gain for either costume entry.

## Supplementary render and audit

The [original working examples](proof.html) isolate three decisions from the handoffs, using fictional records, original CSS mountains and an inline vector orca. No music, external art or historical reproduction. These are manual checks of feasibility, separate from the paired evidence. The examples omit full search, storage and programme browsing. The single screening uses a disclosure to exercise keyboard access. The handoffs keep the complete schedule visible.

Run `node check.cjs` here with `@playwright/test` and matching Chromium available. The [check](check.cjs) launches a sandboxed temporary browser. It exercises Tab and Enter, checks focus and settled values and checks individual text rectangles for overlap and overflow. Eight runs passed at 1080 and 320 px, each with art present and with cover and background removed, at ordinary size and 200% root type. The enlarged cases also requested reduced motion. We inspected the [desktop](1080.png) and [enlarged phone](320.png) renders.

- The matching spine changes orientation. The request confirms NF-28, B3 and the long title. The other edition explicitly lacks the track.
- The moon, orca and waterline remain above the title and the exposed 11 am screening details without the gradient.
- After moving from C-31 to C-37, the visible selection and provenance slip agree on the engraved cup. The other plates remain reachable. The ownership gap stays in the slip without imagery.

**Finding 1, resolved.** At 320 px and doubled text the first proof stranded the final letter of “Observatory”. Letting the position take only its content width and reclaiming some horizontal padding kept the word intact. This fix belongs to the proof. No cross-browser or screen-reader speech claim follows.

**Finding 2, resolved.** After reordering the plates, C-37 showed C-31’s Pier collection history because each plate used its position in the list. The proof now looks up the history by inventory number. The [reorder check](check.cjs) moves C-31 to the end before loading the controls and verifies each title and ownership record.

## Reproduction and rollback

Start at `963f402`. For each candidate substitute only its installed entry from `35a41b0` or apply the linked trial wording for the two unchanged entries. On 2026-12-29 each arm and repeat used [prepare.sh](../../../prepare.sh) in a separate new project. Remove the three listening-room files and commit the clean fixture. Feed the linked prompt to `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -`. All 14 distinct sessions used CLI 0.166.0, `gpt-6.3-astra` and reasoning effort `none`. Logs show project Literacy, Application, index and both entries, with no research or outside example inputs. All projects stayed clean. Saved replies normalize trailing whitespace.

We applied the [permanent exclusions before comparing files or rows](../../../../../docs/current-synthesis-301.md#checks). Each baseline matched the eligible export. Only its target file changed in each candidate, and adopted files matched the trials. Ordered eligible manifest records and index lines matched across all pairs and fresh exports of `963f402`, `c126a2b`, `35a41b0` and `d7935b3`. The research commits `75b50ef` and `c126a2b` use dated observations already in the profiles. They add no new inspection, counts or dispositions.

We counted complete installed Markdown by splitting on whitespace. To withdraw one recommendation, reverse only its responsive paragraph from `35a41b0`. From the repository root, set `slug` to `dungeon-synth`, `new-age-dolphin-fantasy` or `wunderkammer`. Inspect the patch before applying it.

```sh
slug=wunderkammer
entry="skills/aesthetic-literacy/aesthetics/$slug.md"
git diff 35a41b0^ 35a41b0 -- "$entry"
git diff 35a41b0^ 35a41b0 -- "$entry" | git apply --reverse
```

We tested each reversal independently after #327. Each body matched `963f402` and each entry kept its current frontmatter, including Wunderkammer’s “Organize a collection” task from `4653398`. Restoring the whole file would drop that task. Keep the evidence and trial record.

The repository checks are separate from these editorial decisions. On review, strict v1 validation passed for all three revised profiles, `make check` passed generated artifact checks and 226 tests, and `skills add . -l --full-depth` found the three public skills.
