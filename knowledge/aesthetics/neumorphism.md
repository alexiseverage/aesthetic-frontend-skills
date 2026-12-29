---
slug: neumorphism
label: Neumorphism / Soft UI
first_researched: "2026-07-15"
last_updated: "2026-12-29"
authoring_format: 1
source: "Direct artifact and live-site inspection; source links and original analysis only"
image_count: 31
evidence_level: standard
new_aesthetic: false
aliases: ["neo-skeuomorphism", "soft UI", "neumorphic design"]
---

# Neumorphism / Soft UI

## Current Synthesis — 2026-12-29

In [Adam Giebl’s generator](#generator) choose Pressed. The pale square seems to sink into its own background. The shadow now sits inside the upper left edge, with light inside the opposite corner. In both settings the center matches the surrounding field. [Nugraha Jati Utama’s Omnimote](#omnimote) suggests a similar continuous surface in near black, even with vivid channel logos.

Relief can describe a panel while a different cue identifies its state. Open the middle row in [Themesberg’s accordion](#accordion). The whole panel still looks raised. A cross replaces a plus beside the expanded section.

Of [31 works](#direct-media-audit), 28 are Dribbble stills. Only three are live examples. A raised key in a rendering tells us little about its behavior or how easily a user can find it.

## Work and Claim Record (v1)

Reopened on 2026-12-29. The two interactive checks used headless Chromium at 1400×1000. Each site counts once in the [November list](#complete-artifact-observations). Compared settled states without measuring transitions.

### Generator

- **Work ID:** `live-neo-generator`. Adam Giebl, Neumorphism.io.
- **Inspected view:** `shape` · Interactive. [Shape selector](https://neumorphism.io/), initial Flat and fourth option Pressed with default gray and upper left light.
- **Handling:** Link only. No reuse of Giebl’s code or captures.

### Omnimote

- **Work ID:** `dribbble-25572938`. Nugraha Jati Utama, [Omnimote, Tablet App v2](https://dribbble.com/shots/25572938-Omnimote-Tablet-App-v2).
- **Inspected view:** `remote` · Still. [Complete tablet composition](https://cdn.dribbble.com/userupload/20629782/file/original-2014b8f038e28eb4e50d052083546788.webp?resize=1600x1200), 1600×1200 rendition fitted to screen.
- **Handling:** Link only. No clearance established for mockup or service marks.

### Accordion

- **Work ID:** `live-neo-themesberg`. Themesberg, Neumorphism UI.
- **Inspected view:** `components` · Interactive. [Default Accordion](https://demo.themesberg.com/neumorphism-ui/), Neumorphism Components row before and after click.
- **Handling:** Link only. No reproduction rights assumed for Themesberg’s demo.

### Naming account

- **Work ID:** `neo-account`. Michał Malewicz, *Neumorphism in user interfaces*.
- **Inspected view:** `comment` · Source text. [Opening paragraph](https://hype4.academy/articles/design/neumorphism-in-user-interfaces).
- **Handling:** Link and paraphrase only. Images uncleared.

### Contrast calculation

- **Work ID:** `channel-proposal`. Original selection example using the [November proposal](#proposed-frontend-application). Outside the count.
- **Inspected view:** `pairs` · Source text. Solid sRGB hex values for label #263f4b and focus #315b65, each against #e4e9ed. Calculated on 2026-12-29 using the [WCAG contrast formula](https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio).
- **Handling:** Original calculation. No screenshot sampled.

### Claims

| ID and basis | Claim, source and scope | Confidence and limit |
|---|---|---|
| `reversal` · Observed | In `shape` Flat has light outside the upper left and shade outside the lower right. Pressed reverses the pair inside the square. Both readouts show #e0e0e0 as background. | High for these settings. This is a preview selection, separate from physical button travel. |
| `keys` · Observed | In `remote` a fine light edge picks out the tops of the numbered keys against charcoal. The red power glyph and colored service badges stand apart. | High for this image. No activation observed. |
| `expansion` · Observed | In `components` the second row shows a plus when closed and a cross with a paragraph below when open. The pale highlight remains above the whole group. | High for both states. No duration inferred. |
| `word` · Documented | In `comment` Malewicz credits Jason Kelley with a suggested term in a discussion of an existing trend. | Strong for the attribution. The account alone cannot settle priority. |
| `continuity` · Inferred | The opposing edges in `shape` and `components` let the face share the surrounding material. The dark keys in `remote` suggest the same effect. | Moderate across the examples. A light theme is optional. |
| `selection` · Proposed | Give a selected channel in `remote` a check and Selected label. Put a separate outline around the focused channel. Use the colors in `pairs` on a pale variant. | Turn off shadows and move focus to another channel. The selected channel should remain clear. |
| `contrast` · Measured | For `pairs`, divide the lighter relative luminance plus 0.05 by the darker plus 0.05. The label gives 9.06:1 and the focus outline gives 6.10:1. | High for the two solid pairs rounded to two decimals. Actual edges, gradients and the original dark mockup remain untested. |

## Research History

The 2026-07-15 account follows. See the [dated corrections](#research-updates) before using its estimates.

> Origin: A late-2010s interface style that uses soft extrusion, same-surface controls, and light/dark shadow pairs to make components appear pressed into or raised from a background plane. Provenance is strong for the general description of the style, and the main implementation challenge is already evident in its visual logic: low contrast and weak affordance boundaries.

## Source / Evidence Links

- https://en.wikipedia.org/wiki/Neumorphism
- https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html
- https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion

## Dimension Synthesis

| Dimension | Canonical (≥70%) | Common (30–70%) | Variant / Avoid |
|---|---|---|---|
| Palette | monochrome or near-monochrome mid-tone surfaces with subtle light/dark shifts | pale grays, dusty pastels, cool neutral panels | high-contrast brutalist primaries or rich material texture |
| Type | lightweight clean sans, understated labels, subtle hierarchy | rounded geometric sans, thin utility numerals | loud display fonts that overpower the soft-surface premise |
| Texture | soft raised or inset surfaces formed through paired highlights and shadows | matte plastic feel, very light bevel implication | glass blur, chrome gloss, photo texture |
| Shape | rounded toggles, soft cards, pill controls, recessed input wells | circular knobs, sculpted switches, widget-like panels | sharp-corner industrial framing |
| Motion | gentle press and release, shadow-direction state shifts, low-amplitude interaction feedback | soft hover lift, subtle toggle travel | flashy transitions trying to compensate for weak affordances |
| Spatial | single continuous background plane with local protrusions and dents | small widget clusters, calculators, music-player panels | complex multi-section apps where same-surface logic collapses |
| Cultural markers | late-2010s Dribbble soft-UI trend, tactile minimalism, “buttons should feel pressable again” rhetoric | dashboard concepts, gadget-like widgets | any pastel interface lacking extrusion logic |

## Image Descriptions

No dedicated image corpus was collected during this pass. The profile is grounded in the style summary and accessibility references instead:

1. [https://en.wikipedia.org/wiki/Neumorphism] — strongest source in this pass; explicitly describes the style as GUI design where elements protrude from or dent into the background rather than float above it.
2. [https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html] — accessibility baseline because low-contrast same-surface controls are the style’s core risk.
3. [https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion] — baseline for keeping tactile motion cues optional and restrained.

## Analysis

Wikipedia’s summary already captures the load-bearing visual logic: neumorphic components belong to the same surface as the background and read as protrusions or dents rather than as floating cards. That supports a frontend translation based on paired shadows, monochrome surfaces, and a sculpted single-plane look.

Representative interface patterns are calculator pads, media-player widgets, thermostat-style controls, simple settings panels, and low-density personal dashboards. The style is strongest when applied to compact interfaces with a stable background plane and a small number of clearly separable controls.

Accessibility constraints are not incidental — they are the main practical limit. Because the style relies on low-contrast shadow differences, text and controls can become hard to parse, especially for users who need stronger figure/ground separation. Motion should also remain minimal and optional; a neumorphic press effect can reinforce affordance, but it should not be required for controls to make sense.

Anti-patterns for implementation: using neumorphism across large multisection applications, placing long-form content inside same-surface wells, relying on subtle shadows for critical-state meaning, and calling any soft card “neumorphic” without the single-plane extrusion logic. The cited evidence supports a constrained widget aesthetic, not a universally scalable design system.

## Connections

- `skeuomorphism` — conceptual ancestor; Neumorphism keeps tactile depth cues while dropping photoreal material mimicry.
- `claymorphism` — adjacent soft-3D trend, but Claymorphism reads puffier and more object-like where Neumorphism stays same-surface and ambient.
- `material-design` — both use depth cues, but Material’s elevation is systematic and legible at scale where Neumorphism’s is subtle and fragile.

## Research Updates

- 2026-07-15 — Initial limited research profile created from the style summary and accessibility references.
- 2026-12-29: Withdraw the [bands](#dimension-synthesis). The [July summary](#image-descriptions) had no inspected sample or trait counts. The [November audit](#direct-media-audit) supports a separate count. Rechecked the [generator](#generator) and [accordion](#accordion) without deriving a standard press duration.

## 2026-11-12 — Direct visual research update

Earlier sections are retained as research history. Current synthesis below supersedes unmeasured percentage language, zero-corpus claims and inferred motion in the earlier pass. Only the audited works below contribute to current metadata.

### Direct Media Audit

Inspected 33 complete media versions; **31 qualifying unique works**, 0 duplicate versions, and 2 other exclusions. Floor10 and working target30 met. Modalities: {"still": 28, "website": 3}. Source domains: {"dribbble.com": 28, "neumorphism.io": 1, "neumorphism-ui.andongmin.com": 1, "demo.themesberg.com": 1}.

No generated outputs, contact sheets, search thumbnails or uninspected queue items count. Analytical screenshots and downloaded originals remain private; source links and these original observations are the published evidence.

### Source-supported context

- [Hype4: Neumorphism in user interfaces](https://hype4.academy/articles/design/neumorphism-in-user-interfaces) — Creator history account, naming attribution and same-surface explanation. Accessed2026-11-12.
- [Themesberg tutorial](https://themesberg.com/blog/tutorial/neomorphic-elements-css-html-tutorial) — Paired CSS shadows and same-field relief; independent live accordion also inspected. Accessed2026-11-12.
- [Adam Giebl generator source](https://github.com/adamgiebl/neumorphism) — Creator repository and live generator; no source code reused. Accessed2026-11-12.

### Analysis and boundaries

Neumorphism / Soft UI makes controls appear raised from or recessed into a continuous same-color field through paired highlights and shadows. The inspected corpus includes pale, dark, blue and later hybrid interfaces. Rounded softness alone is insufficient: the control must read as belonging to the surrounding material.

Use a contained instrument, calculator, timer or compact settings group with a stable surface and explicit controls. Larger hybrid dashboards exist in the evidence, but that does not establish their usability or require the entire product to use relief.

### Claim map and confidence

| Dimension | Current synthesis | Evidence / limit |
| --- | --- | --- |
| Palette | Pale grey and cool lavender are common; dark charcoal, navy, muted blue and restrained saturated accents also occur. Keep the local surface between its highlight and shadow; a global near-monochrome rule is not necessary for every accent. | Direct observations below; strong within corpus, limited by documented source concentration |
| Type | Clean sans labels and prominent utility numerals appear alongside regular and bold headings. Faint thin labels are a recurring defect, not a requirement. Dark readable text on pale fields and light text on dark fields preserve clarity. | Direct observations below; strong within corpus, limited by documented source concentration |
| Texture | Paired opposing light/dark shadows create raised and inset relief on matching fields. Matte moulded plastic is a useful analogy. Photographic wood, glass blur and independent floating objects belong to adjacent or hybrid styles. | Direct observations below; strong within corpus, limited by documented source concentration |
| Shape | Rounded rectangles, discs, recessed tracks, sculpted toggles, keyboards and shaped wells. Keep actual control boundaries and generous targets; extreme pill rounding is optional. | Direct observations below; strong within corpus, limited by documented source concentration |
| Motion | Interacted sources show pressed/inset selection, switch travel and accordion expansion. No universal timing was measured. Immediate state changes are valid; any soft press animation must remain optional and cannot be the only feedback. | Three live source states below; exact timing unknown |
| Spatial | One continuous material plane with local relief; controls read as protrusions or dents. White/grey panels, dark surfaces and multi-panel hybrids occur, but stable illumination and local surface continuity carry the core cue. | Direct observations below; strong within corpus, limited by documented source concentration |
| Cultural markers | Late-2019/early-2020 creator soft-UI experiments, later tutorials and component libraries. Malewicz credits a Jason Kelley comment for the name and Plyuto as a catalyst; treat that as a creator account, not proof of sole invention. Accessibility debate is integral to the trend. | Context sources above; moderate whole-category coverage, not prevalence statistics |

### Proposed frontend application

Use explicit labels, selected text or symbols, visible keyboard focus and optional stronger control edges. Make the instrument useful before shading it. Choose contrast-tested foregrounds; the softness may live in decorative relief while controls retain distinct boundaries.

Proposed values: surface #e4e9ed; text #263f4b; relief 12px 12px 25px #bec7cf and -12px -12px 25px #fff; inset relief around 5px/11px; accent #315b65. These are contemporary implementation choices. Keep surface and field equal locally, add borders for stronger affordances, and avoid decorative animation where not needed.

Use a readable system/geometric sans with tabular timer numerals. Regular-to-bold labels are valid. Light weight is optional, never a reason to sacrifice legibility.

### Complete artifact observations

Source titles, makers and dates are metadata; visual statements are direct observations. Context interpretation is supported by the sources above. CSS values and interaction timing proposals are not historical measurements.

- **dribbble-26678790 — Smart Home Control Dashboard - 3D Interface by Nixtio on Dribbble** (Nixtio; See creator source; accessed 2026-11-12; excluded / original). [Source](https://dribbble.com/shots/26678790-Smart-Home-Control-Dashboard-3D-Interface); [inspected media](https://cdn.dribbble.com/userupload/45403863/file/9bbd1b0f81e4e12f11814f666e946fbb.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Smart-home concept: large 3D house, black floating cards and turquoise toggles, chiefly glossy 3D/dashboard imagery rather than same-surface paired-shadow relief. Retained boundary, excluded from defining neumorphism count.
- **dribbble-25572938 — Omnimote | Tablet App v2 by Nugraha Jati Utama on Dribbble** (Nugraha Jati Utama; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/25572938-Omnimote-Tablet-App-v2); [inspected media](https://cdn.dribbble.com/userupload/20629782/file/original-2014b8f038e28eb4e50d052083546788.webp?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Omnimote tablet: dark remote-control surface, softly raised number/directional keys and inset touchpad, white active glyphs/red power. One project; its other responsive screens are not separately counted.
- **dribbble-25120719 — Task Flow | Tablet App v2 by Nugraha Jati Utama on Dribbble** (Nugraha Jati Utama; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/25120719-Task-Flow-Tablet-App-v2); [inspected media](https://cdn.dribbble.com/userupload/17360145/file/original-925bcd2359f0c7faa916d71798b363ae.png?crop=0x0-2160x1620&resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. TaskFlow: pale blue-grey continuous dashboard, inset search and segmented tabs, raised notification cards, purple accents and dark navy text. Evidence that real information density and legible text can coexist with soft material hierarchy.
- **dribbble-25088184 — Neumorphism Text Editor by Filip Legierski on Dribbble** (Filip Legierski; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/25088184-Neumorphism-Text-Editor); [inspected media](https://cdn.dribbble.com/userupload/17258244/file/original-097664a589d99be5264a78450ed23dc7.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Text editor: pale pill-shaped toolbar, recessed selected bold control and raised adjacent segments, thin dark-grey glyphs and bright selected text. Contemporary hybrid adds fine outlines and blue accents without losing same-surface relief.
- **dribbble-26110186 — Slide up button⚡️ by Voicu Apostol on Dribbble** (Voicu Apostol; See creator source; accessed 2026-11-12; excluded / original). [Source](https://dribbble.com/shots/26110186-Slide-up-button); [inspected media](https://cdn.dribbble.com/userupload/43582816/file/still-d42d9384fb6abf4cafe43bd5602666a0.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Slide-up button: photographic wood, glass-like upper sheet and bright edge glow dominate. Boundary example of rich skeuomorphism/glass; excluded from same-surface neumorphism count. No motion inspected yet.
- **dribbble-24040129 — Home Security System App by Yi Li on Dribbble** (Yi Li; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/24040129-Home-Security-System-App); [inspected media](https://cdn.dribbble.com/userupload/14196330/file/original-1072c7ce9a4af7263fe1a49cc84e998f.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Security concept: grey-white panels, protruding dark circular device dial, softly recessed selector buttons and fine tick scales. Strong skeuomorphic hybrid, not every panel itself embossed. People/photos analytical only.
- **dribbble-14810651 — Music Player (Neumorphism) by Kate Lutsenko on Dribbble** (Kate Lutsenko; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/14810651-Music-Player-Neumorphism); [inspected media](https://cdn.dribbble.com/userupload/30022945/file/original-f0e8daf994fa15f9450619864707af8e.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Music player: blush-grey continuous surface, soft bright upper-left/dark lower-right relief, recessed search field and slightly raised circular controls. Dark main type contrasts with very pale secondary labels; their low contrast is an observed risk, not a requirement. Portrait is analytical only.
- **dribbble-11629433 — Radio Player App 🎛 | Neumorphic concept by Oleksandr Plyuto 🇺🇦 for heartbeat on Dribbble** (Oleksandr Plyuto 🇺🇦 for heartbeat; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/11629433-Radio-Player-App-Neumorphic-concept); [inspected media](https://cdn.dribbble.com/userupload/27397959/file/still-7214168a0fed231201487831c62efc81.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Radio concept: pale blue-grey molded object, raised tuning wheel around recessed green display, tiny ticks, vertical equalizer slots and green active switch. Skeuomorphic device variant; still image does not establish slider behavior or timing.
- **dribbble-10953543 — Crypto Wallet - Neumorphism Dark Mode by LOUISwithoutE on Dribbble** (LOUISwithoutE; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/10953543-Crypto-Wallet-Neumorphism-Dark-Mode); [inspected media](https://cdn.dribbble.com/userupload/26688884/file/original-4250649b73c0553bfd6a0432fe102240.jpg?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Dark wallet: charcoal continuous surface, strong inset fields and raised rectangular buttons, white primary labels and electric-blue confirmation. Dark neumorphism retains paired light/shadow edges; not restricted to white clay.
- **dribbble-10084381 — Neomorphism Guide 2.0 | Original 🔥 by Oleksandr Plyuto 🇺🇦 for heartbeat on Dribbble** (Oleksandr Plyuto 🇺🇦 for heartbeat; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/10084381-Neomorphism-Guide-2-0-Original); [inspected media](https://cdn.dribbble.com/userupload/26115222/file/original-26d3d848cfd79b3b7f906a6a0cb9b229.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Plyuto guide cover: smooth pale field, recessed circular basin and raised star/rounded polygons with soft same-family highlights. Source labels guide originality; cover is one authored material study, not proof every shape is an accessible control.
- **dribbble-9166523 — Neumorphism design by Kanhaiya Sharma on Dribbble** (Kanhaiya Sharma; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9166523-Neumorphism-design); [inspected media](https://cdn.dribbble.com/userupload/25659301/file/original-692b91f365979f95e87316d025521015.jpg?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Media controls: circle and rounded-square buttons share pale grey-blue ground, broad paired shadows, dark solid glyphs and a red selected heart. Long progress track uses subtle volume. Thin grey silhouette alone would be hard to perceive.
- **dribbble-9890709 — Neumorphism UI Trend 2020 by OTAKOYI on Dribbble** (OTAKOYI; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9890709-Neumorphism-UI-Trend-2020); [inspected media](https://cdn.dribbble.com/userupload/26008841/file/original-8c03d3a7d965605d807bbbc138897f40.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. OTAKOYI material explainer explicitly labels #ECF0F3 ground, #D1D9E6 / #FFF opposing shadows, ±18px offset and30px blur in this example. Raised rectangle, recessed rectangle and annular basin show distinct relief states. These values are source-specific, not universal tokens.
- **dribbble-9935709 — 💵 Banking App 💵 by Filip Legierski for Riotters on Dribbble** (Filip Legierski for Riotters; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9935709--Banking-App); [inspected media](https://cdn.dribbble.com/userupload/26030585/file/original-2cef6853c9438449526442658d29aa9b.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Banking concept: deep cobalt continuous surfaces, raised circular icons and recessed card marks, pale lavender progress ring and card. Colored neumorphism is possible without neutral grey; small secondary text remains faint.
- **dribbble-9856543 — Neumorphic Music App by John Carter on Dribbble** (John Carter; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9856543-Neumorphic-Music-App); [inspected media](https://cdn.dribbble.com/userupload/25991760/file/original-8899fe37baec107de539600dedd72347.png?resize=3542x3054). still, full-size, 3542×3054, accessed2026-11-12. Music phone/watch concept: off-white volumes, inset picture slots and raised square/diamond media controls, small blue-violet accents and dark compact sans labels. Multiple devices belong to one project, not separate counts.
- **dribbble-9841583 — Neumorphism UI // DropDown Menu by Cosimo Scarpa on Dribbble** (Cosimo Scarpa; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9841583-Neumorphism-UI-DropDown-Menu); [inspected media](https://cdn.dribbble.com/userupload/25986550/file/still-dcf03d3bc4fca1576ce439fb4865120e.png?resize=1122x842). still, full-size, 1122×842, accessed2026-11-12. Dropdown study: same-field pale rounded trigger emerges through broad soft paired shadows; dark text and lighter chevron. Only collapsed state inspected; no animated behavior claimed from this still.
- **dribbble-9836082 — Dark soft Keyboard by FengYuan on Dribbble** (FengYuan; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9836082-Dark-soft-Keyboard); [inspected media](https://cdn.dribbble.com/userupload/25976532/file/original-619425125b15d01fd300f99bf2063a1b.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Dark keyboard: tightly arrayed raised black-grey keys with soft highlights, pale letter glyphs and one blue shift outline. Strong repeated tactility; very faint peripheral icons show contrast risk.
- **dribbble-9836003 — Login Soft Home UI by Usman Farooq on Dribbble** (Usman Farooq; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9836003-Login-Soft-Home-UI); [inspected media](https://cdn.dribbble.com/userupload/25976372/file/original-acfe83f81f399a6b964b4047dcfced97.jpg?resize=1200x900). still, full-size, 1200×900, accessed2026-11-12. Soft home login: white raised tile buttons and inset inputs on pale slab, over lilac background; dark home glyph differentiates selection but some labels are low contrast. Layout is ordinary; surface relief is the style-bearing signal.
- **dribbble-9882902 — Soft UI Design- Neumorphism Deboss by Ravi Kumar on Dribbble** (Ravi Kumar; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9882902-Soft-UI-Design-Neumorphism-Deboss); [inspected media](https://cdn.dribbble.com/userupload/26004212/file/original-f5e705295abd4f4e4da6a7e7f66832c7.jpg?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Deboss study: light grey, charcoal and coral-red same-surface rounded pill recesses, labeled with source hex values. One comparative work demonstrates saturation/dark variants; exact shadows unknown.
- **dribbble-9901514 — Google Neumorphism or Soft UI in Adobe xd by Sahamil on Dribbble** (Sahamil; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9901514-Google-Neumorphism-or-Soft-UI-in-Adobe-xd); [inspected media](https://cdn.dribbble.com/userupload/26014964/file/still-212c0abf9f031f25667840c173ce63a2.gif?resize=800x600). still, full-size, 800×600, accessed2026-11-12. Google soft-icon study: pale lavender raised logo marks on rounded tiles; small directional highlights and opposite dark edges define volume. Extremely low same-color glyph contrast is an observed counterexample to accessible control design; one icon-set artwork.
- **dribbble-9889197 — Web Page Login UI - Soft Ui Elements by Manish Bajpai on Dribbble** (Manish Bajpai; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9889197-Web-Page-Login-UI-Soft-Ui-Elements); [inspected media](https://cdn.dribbble.com/userupload/26007197/file/still-e3129f033fff5057d0b71646b27abe4c.gif?resize=800x600). still, full-size, 800×600, accessed2026-11-12. Login concept: pale raised inputs/buttons beside saturated yellow-orange panel, black main heading and white panel heading. Neumorphic relief can occupy a bounded functional zone rather than cover every pixel.
- **dribbble-9921413 — Neomorphic Soft ui Whatsapp redesign by Mobirevo Agency on Dribbble** (Mobirevo Agency; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9921413-Neomorphic-Soft-ui-Whatsapp-redesign); [inspected media](https://cdn.dribbble.com/userupload/26024654/file/original-900891a174a7ae5ae52ef234e6956a3e.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Messaging redesign: mid-grey list items emerge through bright upper-left edge and dark lower-right shadow, white labels, green active tab and floating action. Portrait thumbnails are reference only; repeated rows establish same-surface hierarchy.
- **dribbble-9923997 — Neumorphic Credit Card Manager App Concept by Pratik Malvi on Dribbble** (Pratik Malvi; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9923997-Neumorphic-Credit-Card-Manager-App-Concept); [inspected media](https://cdn.dribbble.com/userupload/26025475/file/original-80c435505cb1ad0e8ecae75dd39625d5.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Credit manager: charcoal and cobalt screens use inset segmented controls, raised cards and white sans financial labels. Bright charts/selection accents coexist with reduced material palette; all three screens are one project.
- **dribbble-9988868 — Neumorphism icons by Rengised on Dribbble** (Rengised; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9988868-Neumorphism-icons); [inspected media](https://cdn.dribbble.com/userupload/26058754/file/original-ddcddb2bc8bfa8b1abd80bfe6ec696bb.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Icon collection: pale blue raised tiles with contrasting blue recessed symbol basins and raised symbol details. Substantive three-level relief study;18icons count as one artwork, no assumption that unlabelled symbols are usable.
- **dribbble-9978483 — Soft UI Design (Neumorphism Case Study) by Frank Huang on Dribbble** (Frank Huang; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9978483-Soft-UI-Design-Neumorphism-Case-Study); [inspected media](https://cdn.dribbble.com/userupload/26055731/file/original-4c7f6aa8f02e9dad230958a52eb6f196.jpg?resize=1280x800). still, full-size, 1280×800, accessed2026-11-12. Finding/map app: nested raised white concentric circles, dark central glyph and small square tool tiles. Primary text remains dark; one authored phone project includes multiple screens and portraits not reused.
- **dribbble-9373287 — Neumorphic UI (with code) by Carlos Toledo on Dribbble** (Carlos Toledo; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/9373287-Neumorphic-UI-with-code); [inspected media](https://cdn.dribbble.com/userupload/25752036/file/original-81e5c9aee125ded476ac43b399eccdb5.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Carlos Toledo player: soft white raised circles and slabs around a materially distinct black record and inset olive LCD. This hybrid is more literal device skeuomorphism than pure monochrome relief. Linked Webflow live source returned404, so only this complete creator still counts.
- **dribbble-10260830 — Neumorphism/Soft UI - Making It Accessible by Jake Delgado on Dribbble** (Jake Delgado; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/10260830-Neumorphism); [inspected media](https://cdn.dribbble.com/userupload/26179966/file/original-0d95c15626aa16fb9e71b6b901ec682d.png?resize=800x600). still, full-size, 800×600, accessed2026-11-12. Accessible soft-UI comparison: blue, black and light backgrounds each show flat, extruded and inset pill buttons with strong contrasting text. One creator comparison, not nine artifacts; useful counterexample to mandatory faint labels.
- **dribbble-10060733 — Neumorphism UI Design (Dark Mode) by Karen Chiu on Dribbble** (Karen Chiu; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/10060733-Neumorphism-UI-Design-Dark-Mode); [inspected media](https://cdn.dribbble.com/userupload/26089963/file/original-87fa403eefe4f81b650a9da556b99837.png?resize=1600x1200). still, full-size, 1600×1200, accessed2026-11-12. Karen Chiu dark stream summary: indigo-charcoal granular surface, softly recessed chart and track, raised statistic tiles, orange-red data accent and white headings. Dark relief plus texture, not every surface pure smooth white.
- **dribbble-10851093 — Neumorphism / Skeuomorphism / Soft UI Elements by Fawaz on Dribbble** (Fawaz; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/10851093-Soft-UI-elements); [inspected media](https://cdn.dribbble.com/userupload/26570402/file/original-f9e30e70aed5134910a5d753d9b195bf.png?resize=2400x1800). still, full-size, 2400×1800, accessed2026-11-12. Fawaz UI elements: raised cards and buttons, recessed input/toggle tracks, cyan/violet/pink accent fills inside long rounded slots. Darker-grey variant beside pale version is one comparison artwork. Clear solid labels separate text legibility from soft edges.
- **dribbble-8806635 — neumorphism experiment by Algirdas Jasaitis on Dribbble** (Algirdas Jasaitis; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/8806635-neumorphism-experiment); [inspected media](https://cdn.dribbble.com/userupload/25481724/file/b3a48ec8a1ceed57ab08b4257eb5237e.png?crop=281x211-1319x989&resize=1600x1200). still, full-size, 1038×778, accessed2026-11-12. Jasaitis experiment: pale-on-pale elevated buttons and toggle thumb over inset track, green status dot and broad pale green progress ring. Dark70% is clear while pale icons/track boundaries remain weak. One authored component study.
- **dribbble-10772889 — Daily UI 005 - Neumorphism Mobile Wallet UI Dark Mode by Carol Cheng on Dribbble** (Carol Cheng; See creator source; accessed 2026-11-12; qualifying). [Source](https://dribbble.com/shots/10772889-Daily-UI-005-Neumorphism-Mobile-Wallet-UI-Dark-Mode); [inspected media](https://cdn.dribbble.com/userupload/26453974/file/original-880a36fc9c0f86f4c24619d10ec1e453.png?resize=3096x2322). still, full-size, 3096×2322, accessed2026-11-12. Carol Cheng wallet: black-grey molded cards, recessed balance track and raised plus control; pale cyan and colorful gradient card variants. Dark labels/edges lose visibility in places; vivid accents do not automatically solve full-interface contrast.
- **live-neo-generator — Neumorphism.io** (Adam Giebl; Live version accessed2026-11-12; qualifying). [Source](https://neumorphism.io/); [inspected media](https://neumorphism.io/). website, interactive, 1400×1000, accessed2026-11-12. Default raised preview → pressed inset shape → blur1px; paired shadow surfaces and generated CSS visibly change. Grey continuous field, dark sans labels, rounded square. Animation cadence not measured.
- **live-neo-andongmin — Neumorphism UI switch** (Andongmin; Live version accessed2026-11-12; qualifying). [Source](https://neumorphism-ui.andongmin.com/en/components/switch); [inspected media](https://neumorphism-ui.andongmin.com/en/components/switch). website, interactive, 1400×1000, accessed2026-11-12. Live prices switch on → off: blue thumb travels right-to-left in pale inset track, with visible textual label and DOM checked-state change. Dark readable labels, pale same-field buttons; modern accessibility-oriented implementation, not historical origin evidence.
- **live-neo-themesberg — Themesberg Neumorphism UI** (Themesberg; Live version accessed2026-11-12; qualifying). [Source](https://demo.themesberg.com/neumorphism-ui/); [inspected media](https://demo.themesberg.com/neumorphism-ui/). website, interactive, 1400×1000, accessed2026-11-12. Closed → open Neumorphism Components accordion: plus becomes cross and paragraph expands below the row. Paired raised outer panel shadow, same lavender-grey field, fine separators and dark sans type. Functional expansion observed; exact easing/duration not measured.

### Limits and stop decision

31 unique works: 28 inspected creator still projects and three independent live interactions. Two glass/3D-house boundaries are excluded. One origin-linked Dribbble record and a Webflow site were unavailable; unviewed queue items do not count. The corpus is creator-platform biased and includes later hybrids; no prevalence percentages or measured interaction timing are claimed.

The target has been reached after material, palette, layout and boundary variation. Further examples reinforced the same distinctions. Remaining unknowns are stated rather than filled with invented precision; current support is sufficient for the bounded contemporary translation.

### Research Updates — 2026-11-12

Added a 31-work deduplicated audit and corrected the canonical seven-dimension guidance. Slug, label, family, aliases and related identities remain intact.
