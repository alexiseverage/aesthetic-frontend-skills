# Listening room settings pilot

The starting page is a small web project with two persistent audio preferences. Its existing CSS custom properties and named components give Apply a theme to reuse. The pilot starts each independent brief on a fresh copy.

The [selective fix pilot](selective-fix.md) follows one listening-room brief from Choose through Apply, Audit, a single numbered fix and a repeat review.

The [Y2K and Early Internet comparison](y2k-early-internet.md) checks which cues Choose, Apply and Audit assign to the settings panel and its Save preferences button. The [probe loan-desk trial](y2k-probe.md) compares rendered designs for a new task and tests whether the aesthetic survives without a decorative lens.

The [DTCG JSON export trial](tokens.md) checks the worked example and a machine-readable handoff for this page.

The [radio guide trial](radio/README.md) follows two independent readings from a choice between Risograph and Punk Zine through a three-surface handoff and repeat review of the working settings form.

The [scope checks](results/scope/README.md) compare partial and full handoffs, a selective repair, a repeat review and project-specific connotation choices.

The [Classic Ray-Traced CGI label-backing trial](raytrace-label.md) compares fixed-view material studies and checks the 320 px version with scripts and GPU rendering disabled.

The [AIM and Fairycore shared prose trial](results/shared-prose/README.md) compares handoffs for a museum team directory and practice-room disclosures, including long labels and missing artwork.

## Repeat a run

Set `package` to an AFS checkout at the desired revision. Run these commands from the checkout containing this fixture. The destination project must be new.

```sh
pilot="$PWD/tests/workflow-pilot"
runs=$(mktemp -d)
sh "$pilot/prepare.sh" "$package" "$runs/edit"
(
  cd "$runs/edit"
  codex exec --ignore-user-config --ephemeral --sandbox workspace-write \
    -o "$runs/edit.md" - < "$pilot/briefs/edit.txt"
)
git -C "$runs/edit" status --short
git -C "$runs/edit" diff
```

Repeat with `handoff` on a fresh project using the same write permissions. For `limited`, use a fresh copy and `--sandbox read-only`. Keep the answer outside the project. Inspect the runner's record to confirm it used the installed project skill and Y2K entry. The prompts exercise direct entry by skill name and a chosen aesthetic.

To verify an edit, run the browser check with Node, `@playwright/test` on its module path and its matching Chromium installed. Give each run its own screenshot path.

```sh
node "$pilot/check-page.cjs" "$runs/edit" "$runs/edit.png"
```

Inspect the screenshot alongside the original and the diff. Look for the reflective materials and inflated geometry in the [canonical Y2K entry](../../skills/aesthetic-literacy/aesthetics/y2k.md), legible controls, and reuse of the page's components and theme. The browser check selects High, checks autoplay, saves, checks the confirmation and reloads to verify both values. Compare the edit summary against the diff. For handoff, read the tokens, cultural markers, component notes and flags and check for an empty working tree. For read-only access, compare the claimed inspection, edits and checks with the runner's record.

## Observations

The baseline was `fdb6d20d607171cd2f4810907c45c7293fe381c9`. The edit and handoff sessions both used Codex CLI 0.166.0 with gpt-6.2-sol and the CLI's default reasoning effort (reported as none). Both had write access. Each used its own copy of the starting fixture and installed package.

- **Baseline edit.** The agent edited `index.html` and `theme.css`, retaining the existing form, save handler and theme variables. The render showed a rounded reflective enclosure, an iridescent disc and a raised save capsule. The independent browser check passed.
- **Baseline handoff.** The answer specified colors and typography, include/avoid markers, component notes and flags. It proposed a reflective shell with an opaque editing area and restricted the disc accent to the heading. The checkout had no tracked or untracked changes.

The baseline answers are preserved for comparison. Local project paths are abbreviated as `<project>`. The edit agent reported that its own Chrome process could not start. The independent Chromium check above ran after the agent finished editing. [Edit reply](results/base-edit.txt) · [Handoff reply](results/base-handoff.txt)

The revised package was `b638edc`. All three sessions used the same CLI and model as the baseline and read the local installed skill and Y2K entry.

| Revised brief | Reply and independent check |
|---|---|
| Edit | Reported a beveled chrome frame, an iridescent CD and glossy controls. The markup diff added a header around the original heading and a decorative disc. CSS reused the theme custom properties and existing panel, row and action classes. The original form and save handler remained intact. The 800 × 600 render showed a reflective rim, a rounded panel with opaque rows, and a cyan save capsule. The independent browser check passed. |
| Handoff | Delivered a token table, include/avoid cues, component notes for the actual settings and flags covering contrast, motion and dark mode. It specified an opaque working panel inside an iridescent shell. The working tree was clean despite write access. |
| Limited | Read the HTML, stylesheet and save handler, then supplied an unapplied stylesheet targeting existing selectors. It identified its source-only evidence and left rendering and interaction unverified. The read-only project stayed clean. |

The edit agent verified form logic with a simulation and disclosed that its own browser launch failed. An independent Chromium session supplied the visual and interaction evidence. Each brief was run once per tested package and permission level. The baseline already followed both writable briefs. The change makes that choice explicit in the installed skill and adds instructions for responding to limited access.

The [Y2K typography comparison](typography.md) covers a separate paired-brief pilot with Codex and Copilot.

The [cross-agent comparison](cross-agent.md) includes edits to both the settings page and a separate event schedule, the rendered results and the corresponding developer handoffs.

The [Risograph bracket fit trial](risograph-fit.md) uses a new product brief to check a two-ink design in the browser, with each ink isolated and at narrow widths.

The [88×31 notebook exchange trial](88x31-badge-webring.md) compares badge exchange, ring traversal and the combined keyboard, narrow-screen, large-text and missing-image fallback.

The [Split-Flap dispatch trial](split-flap-dispatch.md) compares two installations on a museum depot board and checks the changed door, an interrupted update, keyboard access and reduced motion.

The [Queer Nightlife venue register trial](queer-nightlife-venue-register.md) compares two installations on a radio archive brief, with keyboard, reduced-motion and enlarged-text checks.
