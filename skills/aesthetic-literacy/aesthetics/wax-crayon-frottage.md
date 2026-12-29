---
slug: wax-crayon-frottage
label: Wax Crayon Frottage
family: material-print-craft
era: 19th century–present
aliases: ["Wax relief rubbings", "Wax-crayon texture transfer"]
status: canonical
evidence_level: standard
related: ["kidcore", "paint-by-number"]
subsets: []
---

# Wax Crayon Frottage

## Scope

The visual grammar of rubbing paper over relief with a wax drawing stick. Veins, teeth, raised letters or repeated threads become variable deposits on a relatively flat sheet. The same paper shows substrate geometry, direction of the stroke and uneven pigment coverage.

See the [research profile](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/wax-crayon-frottage.md) for original evidence, relevant variants and limitations.

## 7-Dimension Profile

**Palette**: Use wax pigment in a limited set of clear colors over visible paper. Broken areas carry the paper hue and the rubbed relief creates lighter and denser bands within one color.

**Type**: Rubbing can capture raised or recessed characters as discontinuous letterforms. Reserve such lettering for the image or occasional strong specimen titles. Use clean text for all controls.

**Texture**: Keep two scales distinct. Paper tooth gives grains and incomplete deposit, and the object beneath creates a larger patterned signature. Added density lowers the amount of visible paper.

**Shape**: Read contours, ridges and negative areas as the impression of a physical object. Overlaid swatches can have soft sides or where a paper edge truncates the original.

**Motion**: The stills show different deposits and process photographs of hand movement. Use immediate state changes rather than assume a historical rubbing speed or pressure curve.

**Spatial**: Group small texture plates together and reserve a separate paper proof. A lighter field or a wide margin makes neighboring deposits and directions easier to compare.

**Cultural markers**: Attribute the craft, educational, documentary and art traditions individually. Their ways of depositing wax overlap, while their cultural purposes differ.

## Non-Negotiables

**Non-negotiables**:

- A legible transferred shape or substrate pattern that responds to a control or change of surface.
- Paper visible inside and around irregular wax deposit.
- Material or pressure changes that affect the impression itself.

## Connotation

**Mode:** contemporary revival.

An invitation to inspect and compare familiar materials. A pressure control can make visual variation tangible for learners without requiring freehand drawing skills.

## Related / Subsets

[Kidcore](kidcore.md) can share wax colors and classroom contexts while spanning a much wider set of childhood references. [Paint by Number](paint-by-number.md) separates bounded fill zones whose shapes are defined by an underlying drawing.

## Frontend / UI Guidance

Use labelled relief plates and wax choices, a native pressure range, and a proof area with a textual description. Different substrate choices change the geography of the impression. Increasing pressure fills more of the available pattern. Use a visible selected treatment on swatches and a real slider with focus, labelled values and a safe minimum.

## CSS Translation

Proposed tokens use table #e2c38b, paper #fff1d0, ink #292019 and active #2e3b70. Keep the small controls shaped like physical sample slips and large paper nearly flat. If using Canvas, combine deterministic relief and a fine tooth field, then preserve source paper in the areas below the deposit threshold. Keep controls legible if the simulated proof is hidden.

## Typography / Fonts

Use bold simple sans-serif headings, compact uppercase material legends and plain support labels. Preserve pressure values and substrate names in real text.

## Cultural / Ethical Notes

Explain that digital pressure is a demonstration control. A physical heritage rubbing can be subject to site permissions, collection care and cultural context. Work from new demonstration reliefs and credit artists and collections in the research.

## Anti-Patterns

- A diffuse noise film that never changes with the substrate.
- Continuous filled vectors or outlines that cannot break with the pressure.
- Colour as the only identifier of the selected wax.
