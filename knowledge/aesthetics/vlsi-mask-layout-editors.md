---
slug: vlsi-mask-layout-editors
label: VLSI Mask Layout Editors
first_researched: "2026-11-30"
last_updated: "2026-11-30"
source: directly inspected software, diagrams, and archival artifacts
image_count: 15
evidence_level: standard
new_aesthetic: false
aliases: ["Integrated circuit mask layout editors"]
---

# VLSI Mask Layout Editors

## Scope and classification

Mask design represents the shapes used to manufacture a circuit. Layers share one coordinate system and an instance can repeat an entire cell.

## Source / Evidence Links

The [artifact ledger](vlsi-mask-layout-editors/media-ledger.json) identifies the inspected work, source, version and observations for each example.

## Direct Media Audit

15 qualifying independent works. Technology variants of the same circuit excluded. Several independent layouts come from one lab gallery. Die-scale renders support repetition and density; editor captures support selection and layer controls.

## Dimension Synthesis

**Palette.** Give materials stable swatches and distinct hatch patterns wherever layers overlap. See KLayout hierarchical cell descent, Magic layout editor, MTIA-style compute die. Moderate confidence in this interpretation.

**Type.** Use short layer names beside their swatches and compact instance labels at the drawing edge. See KLayout hierarchical cell descent, Magic layout editor, MTIA-style compute die. The sampled artifacts support this reading.

**Texture.** Filled, outlined and hatched regions expose intersections without concealing lower masks. See KLayout hierarchical cell descent, Convolution layer, GCD block. Moderate confidence in this interpretation.

**Shape.** Orthogonal polygons, crossing stripes and contact cuts describe different fabrication roles. See MTIA-style compute die, JPEG encoder, Convolution layer. The sampled artifacts support this reading.

**Motion.** Visibility and instance selection change immediately while the underlying geometry stays registered. See Ethernet MAC. Moderate confidence in this interpretation.

**Spatial.** Keep an overview of repeated cells and a magnified local view at the same orientation. See KLayout hierarchical cell descent, Magic layout editor, MTIA-style compute die. The sampled artifacts support this reading.

**Cultural markers.** Describe a gate where a gate stripe crosses active material. A metal crossing on a different layer has a different meaning. See KLayout hierarchical cell descent, Magic layout editor, MTIA-style compute die. The sampled artifacts support this reading.

## Image Descriptions

- **KLayout hierarchical cell descent.** The selected cell is bright in its original position within grey wiring. The left instance tree and right layer hatch samples refer to different aspects of that same field. [Original](https://www.klayout.de/klayout_screenshot1_descend.png)
- **Magic layout editor.** The editor places a palette of patterned materials next to a multicolored transistor layout. A smaller circuit instance shares the canvas but has a different scale. [Original](https://woset-workshop.github.io/PDFs/2021/a04-slides.pdf#page=2)
- **MTIA-style compute die.** Sixteen repeated rectangles contain a band of cyan blocks above dense orange circuitry. Larger divisions remain legible at die scale. [Original](https://sheldonucr.github.io/vsclab-chip-gallery/)
- **Dual RAM layout.** A fine network of orthogonal outlines sits beneath regularly spaced bright contacts. Lines alternate in orientation and continue beyond the denser field. [Original](https://sheldonucr.github.io/vsclab-chip-gallery/)
- **JPEG encoder.** Cyan horizontal rails cross patterned magenta verticals. Repeated green outlines terminate at the margins. [Original](https://sheldonucr.github.io/vsclab-chip-gallery/)
- **Cortex-M0 layout.** Concentric patterned rings enclose a core of intersecting lines. A distinct concentration of cyan appears near the lower edge. [Original](https://sheldonucr.github.io/vsclab-chip-gallery/)
- **Convolution layer.** The white layout view gives magenta tracks emphasis. The scale bar and outer diagonal hatching place the colored geometry in a measured plane. [Original](https://sheldonucr.github.io/vsclab-chip-gallery/)
- **Ethernet MAC.** At whole-block scale individual cells merge into a green field. Sparse edge connections extend into a black margin, illustrating the need for magnification. [Original](https://sheldonucr.github.io/vsclab-chip-gallery/)
- **GCD block.** Green rows fill the central rectangle while thin right-angle paths reach isolated locations at its outer edge. The die boundary stays distinct. [Original](https://sheldonucr.github.io/vsclab-chip-gallery/)
- **Mini-Jalapeno tiled design.** The hierarchy is visible as sixteen near-identical pale squares. Tiny interconnect marks concentrate at the seams and at the left boundary. [Original](https://sheldonucr.github.io/vsclab-chip-gallery/)
- **Ibex core.** A continuous rectangular routing grid spans irregular dense pink islands. Open black regions reveal the grid beneath the denser net shapes. [Original](https://sheldonucr.github.io/vsclab-chip-gallery/)
- **UART blocks.** A framed sub-block sits within the larger layout. Two concentrations on the left meet a region of comparatively open horizontal tracks. [Original](https://sheldonucr.github.io/vsclab-chip-gallery/)
- **FIR filter.** Vertical strips separate repeated regions. Yellow edge pins and a fine enclosing frame identify boundaries at the outer scale. [Original](https://sheldonucr.github.io/vsclab-chip-gallery/)
- **PM32 layout.** A pale hatched surround carries a scale. Violet vertical paths and dark blue horizontal tracks remain distinguishable where they overlap. [Original](https://sheldonucr.github.io/vsclab-chip-gallery/)
- **JKU IQ modulator.** Banks of repeated small rectangles surround two closely matched horizontal structures. Wide translucent routes and patterned fills expose layers at their crossings. [Original](https://raw.githubusercontent.com/iic-jku/open-source-chip-gallery/main/sky130A-iqmod-ttsky25b/sky130A-iqmod-ttsky25b_white.png)

## Analysis

A decorative motherboard trace or an unregistered stack of transparent panels loses the fabrication geometry. Describe a gate where a gate stripe crosses active material. A metal crossing on a different layer has a different meaning.

## Connections

Select a repeated cell and isolate mask layers to inspect its transistor gates. See the [canonical entry](../../skills/aesthetic-literacy/aesthetics/vlsi-mask-layout-editors.md) for related systems and implementation guidance.

## Research Updates

2026-11-30 — Initial corpus and application study. Several independent layouts come from one lab gallery. Die-scale renders support repetition and density; editor captures support selection and layer controls.
