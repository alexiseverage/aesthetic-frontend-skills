# Risograph authoring example

The [profile](profile/risograph.md) uses the existing Risograph identity to show a focused, versioned research revision. It links Radim Pesko’s *Rabbit Duck Turtle* cover and spread under one work. The [installed entry](entry/risograph.md) teaches how two impressions can show where a tool meets a rack marker. The [publication record](publication-preview.json) links that proposal and its original proof to the research while retaining permissions per reproduction. The files can be copied as examples. Install the entry as Risograph only in a disposable project for this trial.

## Installed design outcome

On 2026-12-08, one fresh Codex CLI 0.166.0 session used `gpt-6.2-sol`, low reasoning effort and the [held-out brief](../../../tests/workflow-pilot/briefs/risograph-authoring.txt). The session read only the installed catalog for design guidance. It resolved “spot-color print” to `risograph`, read the entry and its neighbor, and left the install untouched. It used the specific ink relationship on an unfamiliar task, pairing the dark tool-and-slot directions with an accent that aligns the two original pictograms. Its application recognized Punk Zine / DIY as a separate treatment that could use visible paper joins or contributor annotation. This is one transfer check. The five paired pilots provide the comparative evidence.

Chrome 158.0.8127.108 verified Tab focus and two Space toggles. At 320 CSS px and 200% root text size, both tool-slot records stayed readable in English and Spanish with the second ink off and artwork hidden. Reduced motion preserved the same controls and content. At the hook intersection the browser sampled composite RGB `82, 43, 50`, base-only `86, 99, 140`, and accent-only `235, 105, 79`. The darker region disappeared as either pass was withdrawn. Browser checks covered names, keyboard focus and visible layout. They did not include user testing or screen-reader speech.

[Saved handoff](../../../tests/workflow-pilot/results/risograph-authoring/handoff.md) · [Runnable patch](../../../tests/workflow-pilot/results/risograph-authoring/installed.patch) · [Desktop proof](../../../tests/workflow-pilot/results/risograph-authoring/rack-desktop.webp) · [One-ink phone proof](../../../tests/workflow-pilot/results/risograph-authoring/rack-phone.webp)

## Portable publication outcome

The renderer links the observed glyph-junction claim to the exact cover and spread IDs and their publisher record. The spread is legible as a citation with a locator and caption. Its display and download are absent. The preview shows Tapiruss’s cleared equipment photograph and the [original tool return diagram](rack-proof.png) with credit, distinct licensing and alt text. Chrome decoded the two approved assets offline, followed the claim to the work, kept the correction route visible, and fit the view at 320 CSS px and 200% root text. The diagram and screen blend illustrate a proposal. Physical print results remain untested.

[Narrow publication preview](../../../tests/workflow-pilot/results/risograph-authoring/wiki-phone.webp)

## Repeat the checks

From the repository root, use a new path for the temporary project. The example profile validates separately and the installed catalog retains the published slug, aliases and neighbors for lookup.

```sh
project=/tmp/afs-authoring-project
preview=/tmp/afs-authoring-preview.html
screenshots=/tmp/afs-authoring-screenshots
sh tests/workflow-pilot/prepare.sh . "$project"
cp docs/examples/risograph-authoring/entry/risograph.md "$project/.agents/skills/aesthetic-literacy/aesthetics/risograph.md"
git -C "$project" apply --unidiff-zero "$PWD/tests/workflow-pilot/results/risograph-authoring/installed.patch"
python3 scripts/validate_profile.py --require-authoring-format docs/examples/risograph-authoring/profile/risograph.md
python3 scripts/validate_dictionary.py --schema-mode strict "$project/.agents/skills/aesthetic-literacy/aesthetics"
python3 scripts/render_risograph_preview.py "$preview" \
  --profile docs/examples/risograph-authoring/profile/risograph.md \
  --edition docs/examples/risograph-authoring/publication-preview.json
mkdir -p "$screenshots"
node tests/workflow-pilot/check-risograph-authoring.cjs "$project" "$preview" "$screenshots"
```

The runner uses Chrome and `@playwright/test` from the Node module path. Use a fresh starter and submit the held-out brief to Codex with `--ignore-user-config --ephemeral --sandbox workspace-write -m gpt-6.2-sol -c model_reasoning_effort=low` for a new installed session. Use the patch to replay the recorded design.
