# Risograph bracket fit trial

The [held-out brief](briefs/risograph-fit.txt) asks a community tool library to help borrowers select a window-box bracket. It supplies both ranges and a two-ink budget and leaves the palette, artwork and construction to the agent. The entry's worked example is a mailer closure guide. No exemplar interface or showcase was supplied to either run. This follows the [earlier schedule pilot](risograph-schedule.md) on a different product and includes working proofs.

On 2026-12-08, two fresh sessions used Codex CLI 0.166.0, `gpt-6.2-sol`, low reasoning effort, the same prompt, and separate copies of the same starter fixture. Both used `--ignore-user-config --ephemeral --sandbox workspace-write`. The baseline was [`5be22c3`](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/5be22c30c3ad4587174b5c0bd388a52b2a5424da). The revised install changed only the [Risograph entry](../../skills/aesthetic-literacy/aesthetics/risograph.md). Both sessions read the project-local index and entry and left `.agents/skills` untouched. Each produced one design from scratch. The saved handoffs change only the local file links. The patches preserve the agent-written pages as tested.

| Output | Handoff and source | Desktop | 320 px | 320 px, one ink | 320 px, one ink, larger type |
|---|---|---|---|---|---|
| Baseline | [Handoff](results/risograph-fit/baseline.md) · [Patch](results/risograph-fit/baseline.patch) | [Preview](results/risograph-fit/baseline-desktop.png) | [Preview](results/risograph-fit/baseline-phone.png) | [Proof](results/risograph-fit/baseline-one-ink.png) | [Stress test](results/risograph-fit/baseline-large-type.png) |
| Revised | [Handoff](results/risograph-fit/revised.md) · [Patch](results/risograph-fit/revised.patch) | [Preview](results/risograph-fit/revised-desktop.png) | [Preview](results/risograph-fit/revised-phone.png) | [Proof](results/risograph-fit/revised-one-ink.png) | [Stress test](results/risograph-fit/revised-large-type.png) |

## Browser findings

Both cards displayed the two ranges and their shared interval at 320 px with reduced motion requested. With coral hidden, each retained the names, range values, scale, label and action in navy. Tab reached the width field and the button. Enter submitted missing, negative, boundary, fractional and unsupported values. Both returned the right results at 180, 260, 280.5, 300, 420 and 421 mm and gave a correction for blank and negative input. Rendered focus outlines and live-region markup were present. No screen reader session was run.

At one solid point where the band crosses the Short bar, the review runner sampled the composite and then hid each ink using its CSS variable. The baseline's isolated plot has a transparent backdrop, so coral alone reads at its raw value. The revised plot gives the multiply layer the stock as an explicit backdrop. The predicted color in that case uses the stock-normalized product of the observed single-ink colors.

| Output | Stock only | Navy only | Coral only | Predicted overprint | Observed overprint |
|---|---|---|---|---|---|
| Baseline | `#f8eedb` | `#202640` | `#ef7963` | `#1e1219` | `#1e1219` |
| Revised | `#f7efda` | `#202849` | `#ec6e54` | `#1f121c` | `#1f121c` |

Both render the intersection from the two layers. In the revised output, the stock also affects the secondary ink where it has no navy behind it. These are sRGB screen samples, with no calibrated ink or paper measurements.

At 320 px with coral removed, the runner substituted “Short bracket for shallow cast-iron window boxes with flared sides” and set the root text size to 200%. Both proofs overflowed horizontally. The baseline exceeded the viewport by 72 px and the revision by 20 px. Both crowded the 260 and 300 ruler ticks, and the revised two-column label block also crowded the Long label. A future page can wrap the display heading, let each bracket label use a full row, and omit duplicated axis numerals when they cannot clear each other. Written ranges already carry those values. These observations were recorded after the runs, and the retained pages include the failures.

## Editorial outcome

Both designs transferred the print relationship to a different task. A shared sheet supports rules, labels and two explicitly budgeted impressions. The coral band conveys a numerical relationship, while the text gives the same answer on its own. A Punk Zine / DIY version could give contributors' annotations and visibly pasted joins the editorial role. Here the ink separations and the ruler make the association visible. Neither handoff presented display type or color values as facts about historical prints.

The revision made the stock participate in the screen proof and reduced horizontal overflow under the combined stress test. The baseline's original planter diagram showed precisely where to take the measurement. The revised page gave that instruction in text and made its screened chart the main illustration. Task completion and the core two-ink proof were already achieved in the baseline. This single pair provides no evidence of a general quality gain or a complete accessibility pass.

## Repeat the trial

Prepare two fresh copies with [prepare.sh](prepare.sh). Supply the baseline checkout for one copy and the same checkout with the revised Risograph Markdown substituted for the other. From each copy, pass [the same brief](briefs/risograph-fit.txt) to `codex exec --ignore-user-config --ephemeral --sandbox workspace-write -m gpt-6.2-sol -c model_reasoning_effort=low -o HANDOFF.md -`. To replay the saved pages, apply the corresponding patch to each fresh fixture with `git apply --unidiff-zero` from the fixture root.

Run `node tests/workflow-pilot/check-risograph-fit.cjs PROJECT SCREENSHOT_PREFIX baseline` and repeat with `revised` and its project. The runner requires `@playwright/test` on Node's module path and Google Chrome. The recorded check used Playwright 1.62.1 and Chrome 158.0.8127.108, with browser sandboxing and a temporary profile. Both saved outputs currently exit nonzero on the final large-type reflow check. The per-page CSS selectors sample the saved outputs. For a new design, locate equivalent ink shapes before rerunning the proof check.
