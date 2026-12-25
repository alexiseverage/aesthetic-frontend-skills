---
slug: persona
label: Persona
family: digital-internet-native
era: "Modern ATLUS role-playing interfaces, 2000s onward"
aliases: ["Persona JRPG", "Persona series UI", "Persona menus"]
status: canonical
evidence_level: standard
related: ["jrpg-command-menus", "pop-art", "slice-of-life-anime"]
subsets: []
variants:
  - name: Persona 3 Reload
    emphasis: A cool submerged field, sweeping blue silhouettes and a sharp contrasting slice through the current word.
  - name: Persona 4 Golden
    emphasis: Yellow broadcast rings, offset color bands and a black selection strip that breaks a round frame.
  - name: Persona 5 Royal
    emphasis: Red and black cutouts, uneven white lettering, comic panel interruptions and emphatic impact marks.
---

# Persona

## Scope

A decision gets its own poster. In these ATLUS interfaces, the scale, angle and silhouette of a command tell the player what has their attention. Use the relationship for a route picker, festival guide or expressive navigation where a short list controls a larger scene.

## 7-Dimension Profile

**Palette**: Commit to a dominant field per scene. Reload pairs luminous cyan with deep blue. Golden builds around yellow and black. Royal makes red, black and paper white carry most of the contrast. Secondary hues can identify resources.

**Type**: Set blunt, compressed verbs against a quieter layer of level information. Vary scale and baseline inside a short display word. Give numbers, costs and instructions room to align.

**Texture**: Choose smooth underwater depth, television lines or screen-print dots according to the variant. Keep halftone away from small text.

**Shape**: A sharp active strip cuts through a fan, disc or stack of irregular scraps. Repeat the direction in a large silhouette, with a contour that reads at a glance.

**Motion**: Stage the entrance, hold the result, then clear the accent. The Golden rank sequence lets the rail arrive before the announcement. Keep repeated navigation immediate and remove travel under reduced motion.

**Spatial**: Push an oversized graphic past the frame, leave a strong edge for the commands and reserve an independent corner for current time or status.

**Cultural markers**: School calendars, city destinations and the sudden switch from ordinary errands to extravagant choices ground the series. Golden’s television imagery and Royal’s cut-paper defiance serve different stories.

## Non-Negotiables

**Non-negotiables**: A selection that reshapes the composition, typography that participates in the action, and persistent readable context through the change.

## Connotation

**Mode:** Contemporary homage. Give a small everyday decision comic urgency. Save the strongest interruption for commitment so repeated browsing stays comfortable.

## Related / Subsets

JRPG Command Menus can organize a party with fixed windows and a moving cursor. Persona makes the active word change the graphic balance. Pop Art supplies dots and outlines without this navigation model. Slice of Life Anime can linger on the street after school. Here the street becomes a choice. The level rows in Golden’s graphics settings show where precision takes precedence.

## Frontend / UI Guidance

Compare the red blade through the highlighted command in Reload with the strip that exceeds Golden’s yellow battle disc. In a destination list let an active label project past its backing into a matching landmark. Leave the time and fare still. If a translated label needs two lines, grow the hit area and move the decorative tip clear of the next choice.

## Information Structure / Interaction

**Source observation**: The Reload map pairs a white list selection with large blue pins. Royal’s combat result separates oversized impact lettering from the smaller party values.

**Proposed adaptation**: Arrow through stops to preview a location. Use a separate action to add it to a schedule. Echo the chosen stop in a fixed itinerary and keep keyboard focus visually distinct from both preview and confirmation.

## CSS Translation

Try a ground of `#ec1838`, `#ffdc16` or `#0948d8` with black and white text plates. Clip the backing pseudo-element and leave the button rectangular. Use a 3px offset shadow, a radial dot repeat and one 180ms diagonal reveal. Remove transforms in the transition under reduced motion while preserving the selected silhouette.

## Typography / Fonts

Use a condensed heavy face such as Anton for short commands, a contrasting bold serif for isolated letters and system sans for details. Keep accessible names intact when splitting letters. Test wider scripts with a heavy local Gothic sans and allow space for full glyph height.

## Cultural / Ethical Notes

Credit the individual ATLUS releases. Build original destinations, silhouettes, wordmarks and transitions. Keep borrowed dialogue, characters, game icons and arbitrary Japanese filler out of the design.

## Anti-Patterns

- A red dashboard with skewed cards but a tiny active dot.
- Identical geometry for all three releases with only a hue change.
- Flashing wipes, mandatory animation waits or a clipped focus ring.
