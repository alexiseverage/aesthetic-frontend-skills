---
slug: steampunk
label: Steampunk
family: speculative-robotics
era: Victorian/Edwardian retrofuture; contemporary revival
aliases: ["steam punk", "Victorian retrofuture", "clockwork automatons"]
status: canonical
evidence_level: standard
related: ["dieselpunk", "art-nouveau", "arts-and-crafts"]
subsets: []
---

# Steampunk

## Scope

Steampunk imagines industrial-era invention through legible mechanical assembly. In Eric Freitas’s *Perth*, offset dial rings identify separate readings above exposed gears and weights. The Grasmere clock groups its dial and pendulum in a riveted cabinet. Black locomotive plate and Frank John-Lorenz’s red enamel fire engine widen the palette. [Research profile](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/steampunk.md)

## 7-Dimension Profile

**Palette**: Warm brass/copper and aged ivory contrasted with dark metal, wood or leather; black machinery and red enamel are legitimate variants. Use metal as a differentiated material rather than an all-over copper tint.

**Type**: Victorian-influenced display serifs, instrument numerals, engraved labels and cabinet nameplates. Separate explanatory text from decorative inscriptions; exact source typefaces vary.

**Texture**: Patinated metal, visible fasteners, pipe joints, wood, glass and exposed mechanisms communicate assembly. Decorative gears should connect to an understandable instrument or construction.

**Shape**: Round gauges, interrupted dial rings, pistons, riveted cases and branching clock frameworks. A complete engineered silhouette matters more than scattered gear icons.

**Motion**: Mechanical relationships may inspire direct valve, needle, hinge or winding controls. Still objects establish no universal ticking speed; any transition timing is proposed. Immediate states are valid, and reduced motion preserves every control.

**Spatial**: Compose around a dominant instrument, with nested case, dial, mechanism and service controls. Use complete workshop or cabinet logic rather than a generic dashboard covered with brass.

**Cultural markers**: Alternate Victorian machinery, inventor/maker culture and speculative industrial craft. Real modern technology, combustion hot rods or generic post-apocalyptic salvage do not become Steampunk merely through a filename or bronze finish.

## Non-Negotiables

**Non-negotiables**: alternate industrial-era invention + legible mechanical assembly + differentiated handcrafted materials + an engineered instrument or machine silhouette.

## Connotation

An inventor’s workshop in which even an imagined machine has a plausible assembly and a purpose the reader can recognize.

## Related / Subsets

Dieselpunk shares retro-industrial speculation, with a center of gravity in combustion-era machinery. Arts and Crafts shares an emphasis on joints, materials, and visible making.

Metadata related slugs: `dieselpunk`, `art-nouveau`, `arts-and-crafts`.
No canonical subsets are currently defined for this entry.

## Frontend / UI Guidance

Give the screen a dominant instrument. Seat the reading within a bezel, group its controls and maintenance information near it, and use a material change to show where the instrument ends and the cabinet begins.

## Information Structure / Interaction

**Source observation**: The Grasmere cabinet sets the dial above a long pendulum opening. John-Lorenz’s manometer puts a scale and needle inside a bolted bezel.

**Proposed adaptation**: Tie the dial to a labeled setting. Keep the current value and any error visible as text beside the control. An immediate update works with keyboard input and reduced motion.

## CSS Translation

- Use different surface tokens for the cabinet, bezel and scale. A dark cabinet and light scale give the reading a clear focal point.
- Use borders and restrained inset shadows where parts meet. Put numerals and labels on an opaque surface with strong contrast.
- Give the control a regular focus outline and a persistent label. If the needle transitions between values, use `prefers-reduced-motion` to switch directly to the new reading.

## Typography / Fonts

Use an engraved-style display serif for the instrument name and tabular numerals for moving values. Keep labels and help text in a readable text face.

## Cultural / Ethical Notes

Credit individual makers and exhibitions when discussing contemporary Steampunk. A Victorian machine can provide historical context for a contemporary work. Check attribution and reproduction terms before reusing work or photographs.

## Anti-Patterns

- All-over brass or scattered gears with no visible relation to an instrument.
- Textured scales that make values hard to read.
- Dial animations that delay or obscure state changes.

## Evidence Lens

The dated audit counts 19 still works and concentrates on Eric Freitas’s clocks and contemporary fabricated machines. It supports visible form and material. Historical claims about the community and claims about motion require evidence beyond those stills.
