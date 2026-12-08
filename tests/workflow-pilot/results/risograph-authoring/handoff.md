# Tilo Repair Café return rack

The installed index resolves “spot-color print” to **Risograph** (`risograph`). I chose the entry’s contemporary revival mode and its working community handout emphasis for this fictional café.

## Installed sources

- `.agents/skills/aesthetic-literacy/SKILL.md`
- `.agents/skills/aesthetic-literacy/references/aesthetic-index.md`
- `.agents/skills/aesthetic-literacy/aesthetics/risograph.md`
- `.agents/skills/aesthetic-literacy/aesthetics/punk-zine.md`
- `.agents/skills/aesthetic-application/SKILL.md`
- `.agents/skills/aesthetic-application/references/output-contract.md`

## Design decisions

| Dimension | Applied choice |
| --- | --- |
| Palette | One visible stock `#f7f0df` connects the sheet. Opaque `#202744` carries copy, slot codes and focus. The base drawing uses `#56638c` and the second impression uses `#f05840` at .86 opacity. Dividers use `#817b72`. |
| Type | System UI with sans-serif fallback. Body defaults to 1rem/1.5. The 900-weight title scales from 2.5rem to 6rem with .98 line height. Tool headings use 800 weight and 1.13 line height. Slot numerals are tabular and stay beside the full tool instructions. |
| Texture | Flat paper and crisp ink edges. Isolated multiply blending adds density only where the stripe crosses the drawing. |
| Shape | Square locator frames and independently drawn silhouettes for a wrench and hook, and a screwdriver and bin. Open stock defines the hole and recess details. |
| Motion | Stationary sheet and immediate ink switching, with zero animation or transition duration in every motion preference. |
| Space | A 1rem base gap, wider 2rem desktop record gutters, ruled records and an outer locator column. Below 52em each record stacks into a single column. |
| Cultural markers | Small-run café imprint, exposed stock, a spot-ink pass and an inspectable base proof. Torn-paper seams, mismatched lettering and photocopy damage belong to a different print vocabulary. |

The entry makes visible stock, a specific job for each ink and actual intersection the defining cues. On each plate, the coral stripe crosses the tool and its rack marker at the return height. The wrench plate picks out the wrench head and hook stem. The screwdriver plate aligns the shaft with the bin lip. The two SVGs share a viewBox. Multiply darkens the intersecting pixels, and the darker area disappears when either SVG pass is hidden. The paper and all instructions sit outside the ink blend.

On this rack, Punk Zine / DIY would foreground hand-assembled instructions, for example cut-paper arrows and handwritten volunteer annotations. Risograph makes the two aligned impressions do the connecting work. A concrete failure is a darker overlap that survives removal of the base SVG. That would indicate a painted third shape instead of the intersection.

## Verification handoff

Open `index.html` in the replay project. The default checked box shows the combined proof. Tab to the checkbox and confirm the dark outline around its label, then press Space twice to check the base-only and combined proofs. The base proof should retain the full English and Spanish directions for hook **A3** and bin **B12**.

- Hide the base SVGs in the inspector and confirm the coral stripes lose their darker intersections. Restore the base SVGs, then hide both `.plate` elements and confirm each complete tool name and its destination still share a list item.
- At 320 CSS px, set text to 200% and confirm the two records stack without sideways scrolling, truncation or detached codes. Repeat with second ink off and art hidden.
- With reduced motion emulated, toggle the box again. Content and layout should match the default motion preference, with instantaneous switching.
- The page language is English and each Spanish text segment declares `lang="es"`. The large locator repeats the code visually and is hidden from assistive technology because the instructions already announce it in both languages.
