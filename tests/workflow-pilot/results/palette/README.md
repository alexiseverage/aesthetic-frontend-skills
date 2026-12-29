# Can Jo keep the hot pink towel?

**Yes.** For #324 retain the [Cottagecore revision](../../../../skills/aesthetic-literacy/aesthetics/cottagecore.md) in `2fe2eee`. Both baseline handoffs rejected a bright cover solely on saturation. Both candidates let the group keep either cover provided a neighbor could still learn the craft. Warmth, household care, tactile materials and an unhurried tone remain essential. Soft light and muted colors are useful starting points. The change adds 67 words (1,050 to 1,117, complete Markdown split on whitespace). All seven dimensions and lookup metadata remain in place.

## What changed the decision

I reopened these complete photographs on 2026-12-29 and checked the makers’ captions in the #304 records. The links give the view, date and source. No photographs are reproduced here.

| Work and credit | What to compare | Handling |
| --- | --- | --- |
| Magic_Cauldron, [Geranium, February attachment 1](../../../../knowledge/aesthetics/cottagecore.md#geranium-pieces) | The strongest exception. Even allowing for the large pink work surface, the lime diamond beside the template repeats in the patchwork itself. The maker names the pattern and plans a cushion. | Linked for analysis. No image reuse assumed. |
| sewnbysarahtonin, [daisy quilt, attachment 1](../../../../knowledge/aesthetics/cottagecore.md#daisy-quilt) | The olive ground stays quiet. The lower right corner turns back to show a second fabric. Both quilters use the Cottagecore tag on their projects. | Linked for analysis. No image reuse assumed. |
| Targeman, [Keukenhof Tulip Gardens 2](../../../../knowledge/aesthetics/cottagecore.md#keukenhof-tulip-gardens-2) | Scarlet and orange bands beyond the purple flowers lead toward a thatched roof. The photograph identifies a garden. It offers no comparable account of making a household object. | Link only. [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). |

The [coverage check](../../../../knowledge/aesthetics/cottagecore.md#analysis) puts the vivid layout closer to the garden than to the finished quilt. Lighting, stage of work and background all differ. These two projects in one recruitment network support an exception, with no basis for a universal saturation cutoff or prevalence estimate. A maker can even [reject the label](../../../../knowledge/aesthetics/cottagecore.md#holiday-cookies) while tagging a post. The trial concerns a group that asks for this direction.

## Independent handoffs

The [held-out brief](brief.txt) asks about printing a tea towel. The installed example asks which template fits a quilt block.

| Pair | Baseline | Candidate |
| --- | --- | --- |
| First | [Reply](base.txt) rejects orange on pink despite identical subject matter. | [Reply](candidate.txt) cites the lime and olive examples, accepts both covers and keeps the selected print with Jo’s technique. |
| Fresh repeat | [Reply](base-repeat.txt) accepts only dusty rose on sage while acknowledging that palette alone is insufficient. | [Reply](candidate-repeat.txt) allows bright color across most of the cover. It calls for checking both trials in each palette and keeping the print descriptions when artwork fails. |

All four asked about the intended activity, mapped farmcore to `cottagecore` and mushroomcore to `goblincore`, and retained sharing skills as the group’s emphasis. No named variant was requested. They distinguished an invitation to repeat Jo’s technique from valuing a find or admiring flowers. They paired each source with the correct tip and specified radio controls, keyboard checks, focus, reduced motion and an image-free path.

The first candidate inferred nostalgic quotation. The other three inferred authentic intent. Both readings kept the group’s practical purpose. The candidates left Space implicit and the repeat asked for a contrast check without giving a ratio. The three reported rose/sage ratios reproduce at 1.70, 1.48 and 1.31 to 1 respectively for the two baselines and first candidate using sRGB relative luminance. All three warn against relying on that contrast. No response claimed measured motion, historical use of the proposed colors or completed browser tests.

We repeated to check whether the color veto persisted despite strong baseline recognition. Both pairs agree on the targeted decision. This is one model and one task. It provides no evidence of better retrieval, a recognition rate or faster interaction.

## Manual edit and aesthetic audit

Open [the notebook](proof.html) for the bright version. Append `?cover=muted` or `?cover=garden` to compare. This is a manual feasibility demonstration, separate from all four replies. The single towel shows both prints throughout. The selection changes the attributed tip.

- [Bright](bright.png) and [muted](muted.png), 1080 px. The same folded hem, stitches and repeated impressions carry the textile across the color change. The closed flower matches the whole bloom instruction. Paper separates the reading and focus area from the print.
- [Garden](garden.png), 1080 px. The same two shapes sit on stems. The source survives selection but the towel and Jo’s account disappear. This deliberately fails the skill-sharing brief while retaining a plausible flower guide.
- [Phone](phone.png), 320 px. The separate petals recur on the right. The focused Hollyhock label wraps and the matching courtyard tip appears below both choices.

**Finding 1, resolved on repeat.** With the SVG blocked, the first fallback preserved both actions but said only “Illustration unavailable.” It lost the distinction between the two prints. The [revised fallback](fallback.png) describes both in live text at 320 px and doubled type. The selected tip and the location stay readable. Color and the tactile impression are lost. No further fixes recommended in this scope.

Run `node check.cjs` here with `@playwright/test` on the module path and matching Chromium installed. The keyboard check first failed on an empty notebook. The image check then failed on the text-only controls, and the description check caught finding 1. The [finished check](check.cjs) passed all 24 combinations of cover, 320 or 1080 px, regular or doubled root type (the latter with reduced motion) and SVG available or blocked. Tab, arrow keys and Space retained visible focus and the correct live value. Checks include wrapped labels, target height, [local collisions, overflow and stillness](../check-layout.cjs). Chromium used a temporary profile with its sandbox enabled. No touch, screen-reader speech, cross-browser or blind recognition test.

The [three SVG treatments](flowers.svg) and five linked captures are original Codex-authored studies for AFS contributors, available under the [repository MIT license](../../../../LICENSE) with notice. Jo, the notebook and the tips are fictional. No study asset contributes to the research count.

## Reproduction and withdrawal

Start at `959920c1f73d70417c23c3daefd266a79f792d0f`. Follow the [specimen isolation procedure](../specimen/README.md#reproduction-and-withdrawal) for four new packages. Apply [permanent exclusions](../../../../scripts/validation_common.py) before selection, omitting those entry paths and filtering the temporary index and manifest before recounting. Substitute only `skills/aesthetic-literacy/aesthetics/cottagecore.md` from `2fe2eee` in candidate packages. Use [prepare.sh](../../prepare.sh) and remove the listening-room starter in a local fixture commit for each. Feed the brief to `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -` from each isolated project.

On 2026-12-29 the four distinct sessions reported CLI 0.166.0, `gpt-6.3-astra`, effort `none`. Command logs show local Literacy, Application, index lookups and both entries. No external project, research or global skill reads. All installed bytes matched the eligible packages. Only the tested entry differed between arms. Working trees stayed clean. Replies normalize trailing whitespace. Logs remained private.

The guidance commit passed `make check` including generated artifacts and 247 tests. Explicit strict v1 validation passed for the profile. CLI discovery found all three skills. The [installed reader check](../../../test_installed_pilots.py) failed on the earlier palette requirement and passed on this revision. The [shared browser runner](../run-matrix.cjs) reproduced all 24 cases and the five captures. To withdraw the change, remove the Cottagecore check added in `b5d84fd` while keeping the shared helper, then revert `2fe2eee`. Retain the independent [#304 research](../../../../docs/cottagecore-research-304.md). Reopen if another craft or community contradicts the transfer or if the bright treatment obscures the practical choice.
