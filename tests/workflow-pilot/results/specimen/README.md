# Can you see where the mount grips the stone?

For #326, retain the [specimen paragraph](../../../../skills/aesthetic-literacy/aesthetics/wunderkammer.md#frontend--ui-guidance) in `c846b13`. In both trials it changed where an illustrator ends a stroke and what a reviewer checks at the smallest size. Both baselines already distinguished the objects and kept their histories readable. The installed entry grew from 1,389 to 1,469 words (+80, complete Markdown split on whitespace). No change to lookup, the seven dimensions or the interaction instructions.

## Commission

The [record for WU03](../../../../knowledge/aesthetics/wunderkammer.md#cup-with-cover) identifies Hans van Amsterdam’s *Cup with cover*. Narrow bright mounts cross a dark carved shell. The Met identifies the materials as gilded silver and coconut shell. The still cannot establish the order of fabrication. [WU12](../../../../knowledge/aesthetics/wunderkammer.md#augsburg-cabinet) supplies the unequal framing. Neither object establishes a historical illustration method or browser behavior.

Deliver two original, transparent 320 × 180 vector plates for a fictional handling collection. Draw the entire river flint in profile, about 260 units across, under the same high light. Vary the chipped outlines. Curve the hatch marks with the stone and end them at the brass. Leave a thin bright edge on each band. Show one collar on R-17 and two on R-71 with stone showing between them. Leave out age stains, surface scratches and inscriptions. The hatching describes form. No wear needs simulating. Use a live monospace inventory number and serif name beneath each drawer drawing.

Reduce the plates to 128 × 72 CSS px. Hide lettering and remove color. Reject a plate if a viewer cannot point to the stone on both sides of each band. Then block the drawings and switch between specimens. The drawer, display plate and ownership slip must still identify the same item.

## Paired handoffs

The [held-out brief](brief.txt) asks about flints. The new installed example uses a seed. The earlier [collection trial](../shared-prose/collections/README.md) concerned a room and a cup directory.

| Run | Baseline | Candidate |
| --- | --- | --- |
| First | [Handoff](base.txt) asks for separate layers, matching scale, different fractures and a collar count without captions. | [Handoff](candidate.txt) adds curved hatching that stops at the metal, reserved edge highlights, no fake wear and a grip check at drawer scale. |
| Repeat | [Handoff](base-repeat.txt) asks for editable masters, matching lighting, enlarged mount details and a count without color. | [Handoff](candidate-repeat.txt) repeats the material boundary, highlight and grip check. It preserves the exposed stone between collars. |

We repeated because the first baseline already tested recognition. All four answers resolved Kunst- und Wunderkammer to `wunderkammer`, kept furniture scale as an emphasis, and chose unequal compartments and a larger inspection recess over Dark Academia’s scholarly setting. They kept the workshop assignments and uncertain earlier ownership, keyboard operation and an image-free comparison. None asserted historical timings, typefaces or a period engraving process for these stones.

The candidates omitted the baselines’ separate enlarged detail request. The repeat also left the focus outline implicit. Keep the larger recess and the installed focus instruction. No evidence of improved retrieval or faster visitor performance. These are two pairs with one model and one brief.

## Render and fidelity audit

The [working study](proof.html) is a manual implementation of the commission, separate from the agents’ answers. It demonstrates a single inspection task and uses the scalable originals for both sizes. It provides no separate detail crop. The original keyboard check failed on a shell with no selectors. The artwork check then failed on the text-only implementation. The finished controls add the drawings, visible selection and a separate white focus ring.

- [Caption-free drawers](blind.png) show one bright band above and two below. At drawer size the narrowest hatch lines blend into tone, but exposed flint remains visible up to each edge. This is a visual inspection with known answers, not a blind user study.
- [Desktop](1080.png) shows R-71 selected, its two bands and its South workshop slip with the gap intact. [Phone](phone.png) shows R-17, a single band and North workshop. The plate and slip share the larger frame. The two smaller drawers stay available.
- [Enlarged phone without images](320.png) still shows the R-71 label, pressed selection and matching provenance. Without the drawings the cabinet survives through its nested recess and classified working drawers. The visual contrast of stone against fitted metal is lost. Turning this into a reading page would lose the comparison between the two compartments.

Run `node check.cjs` here with `@playwright/test` on the module path and matching Chromium installed. The [check](check.cjs) uses a temporary browser profile with Chromium’s sandbox enabled. The #332 rerun with the [shared layout check](../check-layout.cjs) passed all eight combinations at 1080 and 320 px, ordinary and doubled root type (the latter with reduced motion), with SVG requests allowed and aborted. Tab and Enter selected both records. Shift+Tab and Space returned to R-17. Checks cover focus, 44 px minimum button height, one pressed choice, the selected drawing or its fallback, heading and live status, wrapped words, local text and image overlaps, overflow and stillness. No device touch, screen-reader speech or cross-browser trial.

## Credits and handling

Reviewed 2026-12-29. The museum links are references. No museum pixels appear in the study or the captures.

| Item | Credit and source | Use in this pilot |
| --- | --- | --- |
| WU03, lead image 2200561 | Hans van Amsterdam, object maker. [The Metropolitan Museum of Art](https://www.metmuseum.org/art/collection/search/193595), image provider. Photographer unlisted. | Lead image marked public domain. [Link](https://collectionapi.metmuseum.org/api/collection/v1/iiif/193595/2200561/main-image) only. No local copy, crop or display. |
| WU12, image 2533576 | Augsburg cabinet, southern Germany. [The Metropolitan Museum of Art](https://collectionapi.metmuseum.org/api/collection/v1/iiif/195335/2533576/main-image), image provider. Photographer unverified. | Terms unverified. Link only. No display, download, crop or redistribution assumed. |
| [R-17](R-17.svg) | AFS contributors, original Codex-authored SVG, single mount | [Repository MIT license](../../../../LICENSE), including display, adaptation and redistribution with the notice. |
| [R-71](R-71.svg) | AFS contributors, original Codex-authored SVG, double mount | [Repository MIT license](../../../../LICENSE), including display, adaptation and redistribution with the notice. |

The four captures above reproduce only this original demonstration under the same repository terms. The drawings, workshop names and histories are invented and add no evidence to the museum sample.

## Reproduction and withdrawal

Start at `fd65eaf72fec25dc18b8155741c9a1cd0dcc6efd`. For each arm and repetition export `skills/` to a separate temporary package. Apply the [permanent exclusions](../../../../scripts/validation_common.py) first. Omit those entry paths from the export, filter their rows out of the local index and records out of the manifest, then recalculate the full-entry count in both temporary files. Only for the candidate substitute `skills/aesthetic-literacy/aesthetics/wunderkammer.md` from `c846b13`. Keep all other files identical. Do not change the shipped lookup artifacts.

Use [prepare.sh](../../prepare.sh) with each package and a fresh destination. Remove the three listening-room starter files in the temporary destination and commit that empty fixture. From there feed the linked brief to `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -`. Keep logs, answers, reference material and this study outside the installations. On 2026-12-29 all four distinct sessions reported CLI 0.166.0, `gpt-6.3-astra`, effort `none`. Command logs showed project Literacy, Application, index matches and both entries with no global skill, research or example reads. All destinations stayed clean. Installed bytes matched their eligible packages and only the target entry differed between arms. Stored answers normalize trailing whitespace.

Strict v1 validation passed for the profile. The ordinary repository checks include generated lookup checks and 230 tests. Skills discovery found all three skills. To withdraw the guidance, revert only `c846b13`. Keep the independent evidence in `9571a41`, the #322 slip and #327 task mapping. Reopen if the fitting becomes ambiguous at actual drawer scale or the new guidance displaces necessary identification or access instructions.
