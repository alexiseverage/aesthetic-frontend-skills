# Classic Ray-Traced CGI label-backing trial

The [held-out observatory brief](briefs/raytrace-label.txt) asks volunteers to choose a label backing beside a task lamp. It names polished brass and matte slate and sets a 120 KiB budget. Neither run received the [kiln bench scene](raytrace-bench/index.html), its images or its code. The revised installed entry describes a different use case, comparing kiln finishes of identical curvature.

On 2026-12-08, two fresh sessions started from separate copies of the same listening-room fixture, using Codex CLI 0.166.0, `gpt-6.2-sol`, low reasoning effort, the same prompt and `--ignore-user-config --ephemeral --sandbox workspace-write`. The baseline was local integration revision `168142b8ab5ddd994c8b058e0975b4fb5c9e1bea`. The revised package replaced only the [Classic Ray-Traced CGI entry](../../skills/aesthetic-literacy/aesthetics/classic-ray-traced-cgi.md). Both read the project-local skills and catalog entry. Each agent output is preserved as rendered. Handoff links point to the saved changes, which include each renderer and its original WebP assets.

| Output | Handoff and source | Desktop | 320 px, scripts off | 320 px, scripts off and 200% text |
| --- | --- | --- | --- | --- |
| Baseline | [Handoff](results/raytrace-label/baseline.md) · [Patch](results/raytrace-label/baseline.patch) | [Preview](results/raytrace-label/baseline-desktop.webp) | [Fixed view](results/raytrace-label/baseline-fixed.webp) | [Long-label proof](results/raytrace-label/baseline-large-type.webp) |
| Revised | [Handoff](results/raytrace-label/revised.md) · [Patch](results/raytrace-label/revised.patch) | [Preview](results/raytrace-label/revised-desktop.webp) | [Fixed view](results/raytrace-label/revised-fixed.webp) | [Long-label proof](results/raytrace-label/revised-large-type.webp) |

## Installed trial findings

Both designs used an explicit tube lamp, matching beveled swatches, a checker ground and an original CPU render. A sharp reflected strip appears on the brass, while the slate has a dimmer, broader response. Both identify matte slate as the better choice for suppressing glare in the pictured setup and qualify the result in HTML. The bright strip is readable in both phone-size stills. The labels themselves were never used as historical evidence. The paired view and material response do the explanatory work. A Y2K chrome treatment can use similar highlights and reflective finishes, but a chrome border alone does not explain which backing scatters the lamp's light.

| Check | Baseline | Revised |
| --- | --- | --- |
| Scene construction | One shared lamp. Perspective camera remains fixed per view. The closer view moves the camera for both swatches. | One shared tube with two user-selectable heights. The orthographic camera and swatch geometry stay fixed across both. |
| Keyboard and low-resource case | At 320 px, Tab and Enter load the closer view and return to the initial still. With scripts off, the default still, material descriptions and verdict remain usable. | At 320 px, Tab and arrow keys reach either lamp position and return to the initial still with scripts off. Both views include material descriptions and the verdict. |
| Total page assets | 44,371 bytes including both WebP views. | 22,548 bytes including both WebP views. |
| Long label at 200% text | The two-column legend exceeds the viewport by 23 px. | The viewport has no horizontal overflow. A long word crosses the swatch column divider, so the legend still needs work. |

The revised install yielded a second observation of the material response with the camera undisturbed, and that control also works in the low-resource view. The baseline already met the main material-choice task and provided a convenient closer view with scripts enabled. This pair provides evidence of a more useful second view and lower asset weight, without establishing a general quality gain. Neither handoff inferred historical movement or shader settings. The verification exercised browser keyboard operation and reflow. Screen readers and physical samples were outside this trial.

## Original kiln bench

The [working example](raytrace-bench/index.html) compares polished glaze with unglazed clay. The [desktop view](results/raytrace-label/bench-desktop.webp) shows the lamp reflection, checkerboard and surface grain. The [320 px proof](results/raytrace-label/bench-phone.webp) uses the grazing light with scripts and GPU disabled, reduced motion requested, a long finish name and 200% text size. Both finishes and the decision stay legible without horizontal overflow. The two low-resource images, HTML and CSS total 14,499 bytes, within the 80 KiB budget. The [research chapter](../../knowledge/aesthetics/classic-ray-traced-cgi.md#optional-3d-chapter-kiln-finish-bench) records the original scene settings and asset credit.

## Repeat the checks

For a fresh pair, use [prepare.sh](prepare.sh) with the baseline and revised packages in separate directories. From each directory run `codex exec --ignore-user-config --ephemeral --sandbox workspace-write -m gpt-6.2-sol -c model_reasoning_effort=low -o HANDOFF.md -` with the [held-out brief](briefs/raytrace-label.txt) as standard input. To replay the saved renders, create two baseline fixture copies and apply the relevant patch using `git apply --unidiff-zero` from each fixture root. No external resources are needed to open the resulting `index.html` files.

With `@playwright/test` on Node's module path, run `node tests/workflow-pilot/check-raytrace-label.cjs BASELINE_PROJECT REVISED_PROJECT SCREENSHOT_DIRECTORY` and `node tests/workflow-pilot/check-raytrace-bench.cjs SCREENSHOT_PREFIX`. The recorded run used Playwright 1.62.1 and Chrome 158.0.8127.108 with GPU disabled, Chrome sandboxing enabled and a temporary profile. The paired check exits nonzero on the preserved baseline large-text overflow. The bench check passes. The saved screenshots are WebP conversions of the runner's PNG output.

To regenerate a bench asset from the original Python scene, run `python3 render.py overhead 720 > overview.ppm` in `raytrace-bench`, then `cwebp -q 84 overview.ppm -o overhead.webp`. Repeat for `grazing` and for width `320` with the `-small.webp` suffix. The renderer and codec run offline. The viewing page requires only the finished stills.
