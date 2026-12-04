---
slug: "monochrome-calculator-games"
label: "Monochrome Calculator Games"
family: "digital-internet-native"
era: "TI-83 Plus and TI-84 Plus monochrome homebrew era"
aliases: ["TI graphing calculator games"]
status: canonical
evidence_level: standard
related: ["rpn-stack-calculators"]
subsets: []
---

# Monochrome Calculator Games

## Scope

Games built for a small graphing-calculator LCD compress a playfield, menu and score into very few pixels. Dither, collision and inversion replace most colour distinctions.

## 7-Dimension Profile

**Palette**: Use two effective ink states on a pale LCD field. Dither produces intermediate density without requiring additional sprite colours.

**Type**: Build a compact uppercase menu and stable numeric counters. Keep adjacent labels clear at the display's original density.

**Texture**: Use hard pixel edges and limited repeating bit patterns to separate solid walls, ground and movable objects.

**Shape**: Give objects chunky orthogonal silhouettes and separate target, crate and cursor using distinct interiors.

**Motion**: Use discrete movement per key press. Archived animated screenshots show instantaneous grid and menu changes; the web controls need no delayed transitions.

**Spatial**: Keep navigation close to the playfield, number the stage, and reserve a fixed line for status.

**Cultural markers**: TI homebrew archives credit programmers and describe calculator compatibility. A generic pixel arcade lacks the small self-contained display and key legend.

## Non-Negotiables

**Non-negotiables**: Use hard pixel edges and limited repeating bit patterns to separate solid walls, ground and movable objects. Give objects chunky orthogonal silhouettes and separate target, crate and cursor using distinct interiors.

## Connotation

**Mode:** Contemporary translation of a documented source form. School and hobbyist calculator programs fit a game into a device also used for maths. The play area and fixed key legends carry the identity even without a chassis logo.

## Related / Subsets

Compare [Rpn Stack Calculators](rpn-stack-calculators.md). Do not use multicolour fantasy-console sprites or rely on a decorative keypad that cannot move anything.

## Frontend / UI Guidance

Reserve inverse video for the fixed status line and keep the direction keys individually operable on the web. Keep position, move count and outcome in text; let a focused direction key accept arrows and offer the same moves with direct taps.

## Information Structure / Interaction

**Source observation**: Title prompt switches to white-space puzzle field, brick-pattern platforms, small manipulable squares and a distinct exit. [Reference](https://www.ticalc.org/archives/files/fileinfo/147/14712.html)

**Proposed adaptation**: Push a freight crate onto its marked bay using a keyboard or four touch keys.

## CSS Translation

Draw tile borders at integer-like pixel steps. Use a small checker for walls, a stripe for the crate and an empty outlined bay so density communicates role.

## Typography / Fonts

Build a compact uppercase menu and stable numeric counters. Keep adjacent labels clear at the display's original density.

## Cultural / Ethical Notes

The archive spans several game genres and authors. Platform limitations are stable; a particular stage layout or key binding is not universal.

## Anti-Patterns

Do not use multicolour fantasy-console sprites or rely on a decorative keypad that cannot move anything.
