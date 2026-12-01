# Y2K settings and Risograph schedules across two agents

Codex CLI 0.166.0 (gpt-6.2-sol) and GitHub Copilot CLI 1.0.78 (claude-sonnet-5) received the same [starting project](fixture/), [edit brief](briefs/paired-edit.txt) and [explicit handoff brief](briefs/paired-handoff.txt). Each run started on a fresh copy. We installed the baseline (`fdb6d20`) or combined revision (`4952add`) in the fixture’s `.agents/skills/` directory. The two handoffs for the baseline come from the [original paired trial](typography.md). The four edits and two combined-revision handoffs are new runs.

## What we checked

- Did an edit produce both requested pages, and could a user save both preferences and recover them after reloading? Did a handoff deliver a spec and leave the project clean?
- For Y2K, could we identify the wordmark, task heading and working text, tell which font takes over if a face is missing, and see a reflective or inflated form in the interface?
- For Risograph, could an attendee find all three sessions, their times, venues and the conflict? Could a developer account for the marks on a shared sheet, assign them to ink passes and explain what the intersection conveys? This assessment allows different palettes and compositions.

## Edited pages

**Codex.** On the baseline settings page the italic wordmark and large chrome orb share a dark header. The task heading also uses the display family. On the revision, the rounded lettering is confined to a glossy wordmark capsule. The existing heading, labels, select, save action and body use a separate UI stack on a solid inset panel. Both versions give local fallbacks. On the baseline schedule, a dotted red circle overprints a blue circle above the program. The reader learns about the 10:45–11:15 conflict from a note beside the second session. On the revision, the pink strip crosses the two blue duration bars exactly at the 10:45–11:00 conflict and stops before the third row. A caption identifies both sessions. The bar texture introduces a lighter blue hex without specifying a tint of the blue master. [Baseline edit](results/base-codex-edit.patch) · [Revised edit](results/revised-codex-edit.patch)

**Copilot.** On the baseline settings page the small wordmark, task heading and save button shared the display stack. The revised page moved the heading and action to the plain UI stack. The translucent shell and glossy button read as Y2K, although the pastel wordmark blends into the pale panel. The baseline schedule overprinted blue and red session blocks with their lettering inside. At 390px two labels collide and the third spills out of its block. The separate session table still gives attendees the complete program. The revised edit moved the records outside the blended bars and marked the correct 10:00–10:30 overlap across two rows. Its 11:00 tick is at 64.29% of the 9:00–12:30 scale, which represents 11:15. The session titles use a separate dark hex even though the reply calls this a two-ink program. [Baseline edit](results/base-copilot-edit.patch) · [Revised edit](results/revised-copilot-edit.patch)

**Browser check.** We opened the actual edits offline in Chromium at 900 × 700 and 390 × 844. Each settings page let us select High, enable autoplay, save, read “Preferences saved.” and recover both values after a reload. Each schedule contained three titles, time ranges and venues. All pages fit the 390px viewport. The baseline Copilot chart shows why measuring page width alone misses a collision. Each retained patch reproduced the inspected HTML, CSS and JavaScript byte for byte on the starting fixture.

## Explicit handoffs

| Agent | Baseline | Combined revision |
|---|---|---|
| Codex | Assigned a readable face to each working role and supplied fallbacks. The schedule put a conflict band across duration bars, but left the source of the lighter bar and secondary text colors unspecified. [Reply](results/paired-base-codex.txt) | Gave exact role metrics and protected the existing control names and storage key. Blue carries all records and bars, and a pink band spans 25–37.5% of the two-hour axis, correctly identifying the first two sessions' 15-minute overlap. [Reply](results/paired-combined-codex.txt) |
| Copilot | Reserved novelty lettering for the wordmark in prose while assigning it to the task heading. The button lacked a type assignment. The orange-and-teal schedule called for a third black text pass. [Reply](results/paired-base-copilot.txt) | Put the wordmark on a rounded display stack and assigned the heading, body, labels, values and button to a UI stack, with metrics and fallbacks. Blue carries all three records and pink marks 11:00–11:30. Its component notes also assign warning text to pink, despite its flag reserving pink for decoration. [Reply](results/paired-combined-copilot.txt) |

Both revised handoffs attached an inaccurate hex to their proposed multiply blend. With each channel calculated as `round(a × b / 255)` for opaque sRGB source colors, Codex's `#203A67` and `#F08BA5` yield `#1E2043` (reply: `#1E203A`). Copilot's `#1E3A8A` and `#E85D9C` yield `#1B1554` (reply: `#5A3E8A`). A browser can derive the screen blend from the two source inks. A physical print needs its own proof.

## Guidance to keep and revise

Keep the Y2K split between branding and task text. Both revised edits applied it and both handoffs gave a developer usable fallbacks. Keep the Risograph example's link between an editorial decision and a printing process. The revised bars and band explained which two sessions compete for the attendee's time. The remaining errors suggest three checks. Derive the screen blend from the two layers, identify the master and tint for every color used, and derive bar positions and axis labels from the same time scale. Each error was visible when comparing the proposed values or rendered axis with the schedule.

Each agent ran once per measured prompt and package. Codex had a local shell and could simulate the save handler. Copilot had file tools only. The browser results above come from the independent check. The revised Codex edit also read the host's shell-wrapper instructions despite the project-only prompt. Both environments read the installed canonical entries, both revised handoff projects stayed clean, and all edit diffs were confined to the pages and stylesheets. The revised examples closely match these prompts, and the combined package includes several changes. This comparison establishes coverage on these surfaces. It cannot isolate a single revision, estimate reliability across models or establish how inks will behave on a press.

## Repeating the comparison

Use the [preparation script](prepare.sh) from this checkout for each copy. Supply a package checkout at the revision under test. Store replies, logs and screenshots outside the prepared project. Run the following from the prepared project with `pilot` pointing to the absolute path of this directory.

```sh
# Codex CLI 0.166.0, gpt-6.2-sol, default effort reported as none
codex exec --ignore-user-config --ephemeral --model gpt-6.2-sol \
  --sandbox workspace-write - < "$pilot/briefs/paired-edit.txt"

# GitHub Copilot CLI 1.0.78, session metadata reported claude-sonnet-5
copilot --no-auto-update --no-ask-user --no-remote-export --disable-builtin-mcps \
  --disallow-temp-dir --available-tools=view,glob,grep,edit,create \
  --allow-tool=view --allow-tool=glob --allow-tool=grep --allow-tool=write \
  --output-format json -p "$(cat "$pilot/briefs/paired-edit.txt")"
```

For handoffs, change the prompt to `paired-handoff.txt` on a fresh copy. Run Codex with `--sandbox read-only`. For Copilot, use `--available-tools=view,glob,grep`, omit `--allow-tool=write` and omit the edit run's `--disallow-temp-dir` to match the original handoff configuration. Check Git status afterward. Two initial Copilot edit setups exposed edit/create but did not authorize the CLI's `write` permission. We discarded those attempts and started the measured edits on fresh copies.

To inspect a retained edit without generating it again, run `git apply --unidiff-zero "$pilot/results/revised-codex-edit.patch"` at the root of a fresh fixture, substituting the desired patch. Open `index.html` and `schedule.html`. The [browser check](check-page.cjs) exercises the existing form. The full handoff texts above abbreviate absolute project paths as `<project>`.
