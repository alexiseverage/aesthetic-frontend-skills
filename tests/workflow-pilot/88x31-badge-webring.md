# 88×31 Badge & Webring Culture notebook exchange trial

The [held-out brief](briefs/88x31-badge-webring.txt) asks for three independent bicycle repair notebooks, an original badge for each and a working ring. It supplied the names and order, without a reference site or exemplar. The [revised entry](../../skills/aesthetic-literacy/aesthetics/88x31-badge-webring.md) uses observing logs as its worked example.

On December 8, 2026, two fresh Codex CLI 0.166.0 sessions ran `gpt-6.2-sol` with low reasoning effort, identical prompts and copies of the same starter. The baseline installed package and fixture match [396dfe2](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/396dfe2), with the original badge entry from the audit. The second install substituted only the revised entry. Its required Non-negotiables label was restored after the trial, with the surrounding guidance preserved. Each session read its own installed catalog and entry, left the package alone and wrote one design. The handoff records omit temporary file links. The saved patches contain the page edits and only original application art.

| Output | Handoff and source | Desktop | Phone | Enlarged text, no images |
| --- | --- | --- | --- | --- |
| Baseline | [Handoff](results/88x31-badge-webring/baseline.md) · [Patch](results/88x31-badge-webring/baseline.patch) | [1200 px](results/88x31-badge-webring/baseline-desktop.png) | [320 px](results/88x31-badge-webring/baseline-phone.png) | [320 px at 200%](results/88x31-badge-webring/baseline-fallback.png) |
| Revised | [Handoff](results/88x31-badge-webring/revised.md) · [Patch](results/88x31-badge-webring/revised.patch) | [1200 px](results/88x31-badge-webring/revised-desktop.png) | [320 px](results/88x31-badge-webring/revised-phone.png) | [320 px at 200%](results/88x31-badge-webring/revised-fallback.png) |

## Browser task check

In Chrome 158.0.8127.108 with Playwright 1.62.1, both designs loaded three native 88×31 PNG badges in the member list. Using Tab, Enter and Space, the reviewer runner followed Next and Previous through full loops, opened the member disclosure, and jumped directly to Library Cargo Bike Workbench. Both exposed the current member in text and markup, kept focus visible and stayed within the viewport at all tested settings. The runner repeated the same task at 320 CSS px with root font size at 200%, image loads blocked by Content Security Policy and reduced motion requested. Both used still assets, with no dedicated animation to disable. The revised output additionally offered each current badge as a PNG attachment. The runner triggered and verified the Cargo Bike badge download by keyboard, including in the combined stress condition.

## Design comparison

The baseline gave each notebook a task-specific workshop drawing and grouped badge links together in an open shelf. The revised build featured the current notebook's badge above the ring controls, repeated the mark beside its name in the directory and exposed a “Link back” download. An Early Internet treatment of the same repair archive could lead with a keeper's annotated repair index. Both trial designs read as a ring because each of the three member pages continues to distinct notebook authors, and the revised build also makes their badge exchange actionable.

At 320 CSS px and 200% root text, both could improve the legibility of the large heading and missing-image placeholders. The baseline broke “Garden” in the heading. The revised build produced 13 mid-word breaks in the heading, disclosure or member links, including “Workbench,” even though it fit the viewport. Its oversized padding and list indentation leave very little room for full names at that setting. This pair found more explicit badge exchange but a weaker large-text reading layout. The preserved results contain those flaws. No screen reader session or broader usability evaluation was performed.

## Repeat the checks

Run [prepare.sh](prepare.sh) against the baseline package to make two fresh fixtures. In the second fixture replace only `.agents/skills/aesthetic-literacy/aesthetics/88x31-badge-webring.md` with the revised entry. From each fixture, feed the same [brief](briefs/88x31-badge-webring.txt) to `codex exec --ignore-user-config --ephemeral --sandbox workspace-write -m gpt-6.2-sol -c model_reasoning_effort=low -o HANDOFF.md -`. To replay the saved outputs, apply each patch from the corresponding fresh fixture with `git apply --unidiff-zero`.

Run `node tests/workflow-pilot/check-88x31-badge-webring.cjs PROJECT SCREENSHOT_PREFIX` for each fixture with Google Chrome installed and `@playwright/test` on Node's module path. The runner uses a temporary browser profile and retains Chrome's sandbox.
