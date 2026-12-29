---
slug: "side-scan-sonar-waterfalls"
label: "Side-Scan Sonar Waterfalls"
family: "technical-institutional"
era: "Marine acoustic survey records and contemporary digital waterfall displays"
aliases: ["Side-scan waterfall displays"]
status: "canonical"
evidence_level: "standard"
related: ["wireframe-modeling-workbench"]
subsets: []
---

# Side-Scan Sonar Waterfalls

## Scope

The side-scan waterfall arranges successive acoustic returns along track. Port and starboard extend out from a central water-column band. The contact’s near-facing return and its farther acoustic shadow tell the reader more together than an isolated silhouette. [Research profile](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/side-scan-sonar-waterfalls.md)

## 7-Dimension Profile

**Palette**: Use a single sequential intensity ramp. Black-and-white and amber are both plausible. Display polarity varies, so give the reader a return and shadow key.

**Type**: Range ticks repeat outwards from the track. Distinguish along-track station from cross-track range with labels and units.

**Texture**: Bottom sediment appears as fine grain, stripes and broad changes of density. Keep a quieter water column distinct from the textured bed.

**Shape**: A small high-return ridge can precede an extended weak-return patch. The relationship reverses horizontally on opposite sides of the track.

**Motion**: Rows can accumulate during acquisition. A teaching replay can step or scrub between stations and hold still for contact review. Source plates alone do not specify speed.

**Spatial**: Keep port, nadir and starboard in one aligned frame. Put the contact marker off the feature and maintain room for its adjacent shadow.

**Cultural markers**: This is a view of reflected acoustic energy. Identify synthetic lines and keep interpretation distinct from measurement and target identification.

## Non-Negotiables

**Non-negotiables**:

- Keep track direction and port/starboard ranges distinct.
- Preserve the adjacent return and outward shadow.
- Retain station and side in a marked contact record.

## Connotation

**Connotation**: A survey operator’s reading surface. Ambiguous returns are normal and the tonal scale belongs to the instrument and its display settings.

## Related / Subsets

A modeling workbench offers alternate object projections. This two-sided strip is formed by successive acoustic pings and cannot promise a photograph-like overhead view.

## Frontend / UI Guidance

Scrub an acoustic survey line, inspect a bright return and its shadow, and log the contact. Generate a deterministic intensity field and map it to a restrained ramp.

## Information Structure / Interaction

**Source observation**: The Monrovia display shows two textured swaths either side of a broad dark band. The North Star record contains a bright sloping edge beside a dark wedge among continuous sediment ripples.

**Proposed adaptation**: Scrub the survey by station and locate a contact relative to the nadir. An entry in the log should return the reader to that station with the same contact visible.

## CSS Translation

Generate a deterministic intensity field and map it to a restrained ramp. Use a separate HTML scale and overlay for contact marks. Preserve both channels at phone width.

## Typography / Fonts

Use tabular numerals for stations and range ticks. A simple condensed sans suits channel labels. Keep the log’s side, range and station together.

## Cultural / Ethical Notes

Use synthetic data for interface studies. Retain the survey source and its interpretive limits for real imagery, especially heritage records.

## Anti-Patterns

- A sweeping circular radar display.
- A glowing hull on an empty seabed.
- Putting an acoustic shadow on the transducer-facing side.
