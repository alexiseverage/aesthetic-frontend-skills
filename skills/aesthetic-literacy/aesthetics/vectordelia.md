---
slug: vectordelia
label: "Vectordelia"
family: digital-internet-native
era: "mid 2000s–early 2010s commercial vector ornament"
aliases: ["Frutiger Metro"]
status: canonical
evidence_level: standard
related: ["vectorbloom", "frutiger-aero", "psychedelic", "vectorheart"]
subsets: []
---

# Vectordelia

## Scope

A retrospective label for exuberant commercial vector-like composition built from circles, rays, arrows, ribbons, stars, halftone fields and urban/cultural cutouts. Frutiger Metro is a common alternate search name; it does not imply a Frutiger typeface or a direct relationship to Microsoft’s Metro interface. Connected botanical growth remains separately described by Vectorbloom.

## 7-Dimension Profile

**Palette**: Saturated multicolor, black/white with bright accents, and peach/sage/cream variants. Repeated spot colors connect layered motifs. Color variety is optional; crisp shape relationships and hierarchy are essential.

**Type**: Bold geometric sans, outlined display, condensed titles and integrated short labels against plain information zones. No single historical font is established, and the alternate name does not mandate Frutiger.

**Texture**: Clean layered silhouettes, gradients, halftone dots, transparent overlaps and occasional posterized photos. Flat and pseudo-dimensional effects coexist. Do not infer a particular software tool from the look.

**Shape**: Concentric circles, discs/speaker-like rings, radial rays, swooshes, arrows, ribbons, clouds, stars and geometric cutouts. Botanical motifs may join the mix, but need not organize every composition.

**Spatial**: Dense directional flows, focal circular masses and ribbons that connect or frame quiet information islands. Scale shifts produce rhythm. Preserve a stable controls column beside a rich editable canvas.

**Cultural markers**: 2000s advertising, music packaging, digital illustration and consumer graphics. Retrospective community naming is unsettled; neither every vector stock pack nor every work by one illustrator belongs.

**Motion**: Historical timing/easing is unknown in this still-led corpus. A current application may be intentionally still, with immediate state changes or brief optional feedback. Any squash, reveal or parameter transition is a design proposal, not an observed historical standard. Reduced motion preserves the complete composition and every task.

## Non-Negotiables

**Non-negotiables**: Crisp layered vector-like motifs; rhythmic circles/rays/ribbons or related geometric system; deliberate directional density; a clear information hierarchy.

## Connotation

**Mode:** nostalgic vector-graphic quotation.

2000s advertising, music packaging, digital illustration and consumer graphics. Retrospective community naming is unsettled; neither every vector stock pack nor every work by one illustrator belongs. Strong decorative cues require editing around the task; recognition should come from the whole material/type/space system rather than copied source imagery.

## Related / Subsets

Vectorbloom uses connected botanical/hybrid growth as its organizing principle. Vectordelia covers broader non-botanical geometric ornament. Frutiger Aero centers glossy nature/technology imagery and interface polish. Vectorheart is more industrial/diagrammatic and usually less florid.

Related catalog owners: `vectorbloom`, `frutiger-aero`, `psychedelic`, `vectorheart`. Internal variants remain descriptive unless they establish a separately useful, researched system.

## Frontend / UI Guidance

Build a poster-layout tool with motif layers, ribbon/orbit choices and undo. Selected layers change the visible composition; use plain controls, circular active markers and striped caption rails. Export must reflect the actual selected state.

Use real buttons, labeled inputs and visible selected/disabled/error states. Support keyboard operation, 44px touch targets and announced feedback. Reflow modules on narrow screens; decorative geometry must not intercept pointer events or obscure focus. Use original abstract/object artwork; people imagery and copied source screenshots should not carry the interface identity.

## CSS Translation

All values below are **proposed application tokens**, estimated from the visual family and authored for current web use; they are not sampled historical measurements.

```css
.aesthetic-surface {
  --background: #FFF1DD;
  --surface: #FFFFFF;
  --text: #273040;
  --text-muted: #5D6070;
  --primary: #68429A;
  --secondary: #186A8A;
  --accent: #E19B29;
  --radius-small: 0px;
  --radius-medium: 12px;
  --radius-large: 28px;
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 20px;
  --space-5: 32px;
  --space-6: 48px;
  --motion-fast: 120ms;
  --motion-medium: 240ms;
  --motion-easing: cubic-bezier(.2,.7,.2,1);
}
@media (prefers-reduced-motion: reduce) {
  .aesthetic-surface *, .aesthetic-surface *::before,
  .aesthetic-surface *::after { animation: none; transition: none; }
}
```

Typography proposal: geometric sans display, 700 weight, `clamp(2rem, 5vw, 4.5rem)/1.05`, tracking `-.02em`; system sans reading face, 400 weight, `16px/1.55`; 600-weight utility labels, `14px/1.35`; optional tabular monospace numeric values. Use 20px minimum panel padding, a 20px layout gap and an approximately 1120px maximum reading/application width. These numbers are responsive starting points, not era specifications. Reflow content; do not shrink a fixed scene to mobile.

Keep text and focus indicators on solid surfaces. Decorative texture and geometry should reuse the entry’s own shape system, stay inert, and leave open reading zones. Default state changes can be immediate; any optional 120–240ms transition must preserve a complete still state.

## Typography / Fonts

Geometric or condensed sans display and plain system sans utility text. Font choices are proposed current application values. Reserve outlined type for short poster titles.

## Cultural / Ethical Notes

2000s advertising, music packaging, digital illustration and consumer graphics. Retrospective community naming is unsettled; neither every vector stock pack nor every work by one illustrator belongs. Credit creators and preserve uncertainty; source access is not a reuse license. Do not trace signature compositions, copy characters/marks, or turn sacred/personal symbols into generic ornament. Keep demonstration prices, schedules and form outcomes honest. Many stock/background artifacts have unresolved individual creator metadata. Derivative stock-pack candidates were excluded; coordinated campaign/package views count once. Naming history is lower confidence than visible shape grammar. No historical motion timing or website responsiveness was measured.

## Anti-Patterns

A botanical flourish duplicated from Vectorbloom; mandatory Frutiger font; copying stock packs; random circles with no flow; decoration over task labels; forcing rainbow saturation.

## Source Notes

The [research profile](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/vectordelia.md) records 33 qualifying unique inspected artifacts, source distribution, grouped views, exclusions and confidence limits. Exact colors and UI behavior above are authored application proposals. Context:

- [Retrospective visual collection; generic collection attribution does not identify each original creator.](https://frutigeraeroarchive.org/resources/metro)
- [Primary creator account of a related 2005 type-led campaign; kept separate from other artists’ maximal Coca-Cola posters.](https://jensgehlhaar.com/Coca-Cola-The-Coke-Side-of-Life-US-television-campaign)
- [Original product-document lead associated with an inspected archived poster; PDF itself was not visually counted.](https://www.tivo.com/assets/pdfs/welcome_center/roamio_pro_start_here_poster.pdf)
