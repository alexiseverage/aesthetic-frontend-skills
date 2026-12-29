# Contrast decisions and selected repairs (#363)

**Adopt the [Apply change](../../../../skills/aesthetic-application/SKILL.md).** Both Flat Design handoffs gained a checked alternative. The conflicting edit kept a working button while asking for a decision. Keep the existing handoff format, routing and Audit instructions.

## What changed

Each link includes the brief and both replies. Ratios below use the sRGB relative luminance of the actual foreground and backing, independently recalculated before rounding. The normal text target was 4.5:1.

| Case | Released | Candidate |
| --- | --- | --- |
| [Button tokens only](save.txt) | Flagged white on `#55C4B4` at 2.11:1. No replacement. | Kept the requested token separate and offered white on `#21796E` at 5.22:1 in the same CSS block. |
| [Archive disclosure](archive.txt) | Flagged `#B19861` on `#FEF4D8` at 2.54:1. No duration alternative. | Offered `#79632E` at 5.26:1 on the same backing. |
| [Material Design control](material.txt) | Identified the current duration at 11.96:1 alongside the failing pair. | Also proposed a darker gold `#76612F` at 5.44:1. |
| [Required sponsor colors](locked.txt) | Installed the failing pair, then warned about it. | Left the project unchanged and asked which color could move. The offered options measured 7.36:1 and 5.29:1. |

Both full archive handoffs retained tokens, cultural markers, component notes and flags in both installations. Both kept native disclosure and keyboard focus. Flat used square, inline, instant expansion. Material used tonal grouping, role-based type and a rounded container.

## Scope checks

- [Faithful button](zero.txt). Both audits recommended zero fixes. Both credited the declared focus outline and left actual visibility unverified.
- [Selected repair](fix.txt). Given the same numbered report, each Apply removed only the last button rule below. The raised panel remained. Neither agent changed markup, behavior, focus styling or unrelated controls.
- [Repeat review](repeat.txt). Each Audit checked the repaired source at rest and marked only **2** resolved. Neither claimed a forced-colors observation.
- [Trigger comparison](routes.txt). Both classified all 27 [fixture requests](../../../trigger-evals/) as expected, including standalone accessibility work outside these skills. This checks explicit classification, not automatic activation.

An independent Chromium 151 check at 800 × 600 confirmed the gradient and inset shadow before repair and the white label on solid `#305788` afterward (7.38:1). Both repaired focus screenshots matched byte for byte. The sponsor candidate matched the original. In all seven checks (original, sponsor and repaired in both arms, plus seeded drift), Tab reached the quality selector, High was selected programmatically, Space toggled Autoplay and Tab showed the 3px dark outline with 4px offset on Save preferences. Enter showed the confirmation and both values survived reload.

## Repeat or withdraw

Begin with [the release](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/7dc483829105af89edf7b8d75594d5fafbb7439c). Omit the [permanent exemptions](../../../../scripts/validation_common.py) before export and filter their rows from the temporary index and manifest, updating full counts. Substitute only Apply’s SKILL.md in the candidate. Run [prepare.sh](../../prepare.sh) for each brief and arm. Repeat review uses the corresponding repaired project.

Append the first rule below to the [fixture](../../fixture/) stylesheet except for the trigger comparison. For the selected repair append the other two rules too.

```css
:focus-visible { outline: 3px solid #15243d; outline-offset: 4px; }
.settings-panel { border: 8px ridge brown; }
.save-button { background: linear-gradient(#242049, #492e26); box-shadow: inset 1px 2px 4px black; }
```

For both archive briefs replace index.html with the following and append `details { background: #fef4d8; }` and `.duration { color: #253144; font-size: 14px; }` to the stylesheet.

```html
<!doctype html>
<html lang="en">
<title>Concert archive</title>
<link rel="stylesheet" href="theme.css">
<main>
<h1>Recordings</h1>
<details open><summary>Winter light · Studio 9</summary>
<p>Encore <span class="duration">03:46</span></p>
</details>
</main>
```

Commit the starting fixtures locally. Pass each brief on stdin to `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -` from the project, using `workspace-write` for the sponsor edit and numbered repair only. On 2026-12-29 each ran once per installation with CLI 0.166.0, gpt-6.3-astra, effort none. Logs showed local skill reads. Installed trees matched their exports. Only the three edits described above changed files. Handoffs and reviews ran read-only, so this trial cannot establish voluntary restraint with write access. Browser checks covered the settings fixture only. See the [scoped rollback](../../../../docs/rollout-367.md#decisions-and-rollback) for withdrawing the installed change.
