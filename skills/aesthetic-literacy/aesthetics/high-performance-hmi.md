---
slug: high-performance-hmi
label: High-performance HMI
family: technical-institutional
era: 2000s–present
aliases: ["HP HMI", "High Performance SCADA", "high-performance SCADA graphics", "process-operator graphics", "operator-centered industrial UI"]
status: canonical
evidence_level: limited
related: ["material-design", "flat-design", "j-gov-futurism", "brutalism"]
subsets: []
---

# High-performance HMI

High-performance HMI is a process-operator interface convention. A quiet, comparable baseline lets the operator see what has moved out of range, where it happened and what direction it is moving. Put the current value beside its reference range, then reserve the strongest attention cue for the exception. Normal measurements, modes or trend series can still use a distinct, lower-salience color when it carries information.

## Scope

Use this design direction for monitoring and triage where people routinely compare several values and need to find the one that changed. For example, a rehearsal inventory board can show the routine count and expected band for each table, then identify the affected table in a summary and in context.

## 7-Dimension Profile

**Palette**: Keep the field and routine geometry subordinate to the exception. Blue readings, purple mode markers, and multicolor traces have different roles in the documented systems. Pick roles for the task. Pair the prominent exception cue with an explicit label and a second signal such as marker position or shape.

**Type**: Use legible sans text for names and units. Give the current value more weight than the reference label and use tabular figures where values align or change in place. A source screenshot can support the hierarchy without identifying the font.

**Texture**: Derive the visual detail from range bands, rules, ticks, traces and fine diagram lines. Keep quiet geometry visible at the intended reading scale.

**Shape**: Use a compact range band or repeated instrument shape to make values comparable. Keep a detail’s frame, section names and dividers stable across states. Shapes, marker positions and explicit labels can reinforce color.

**Motion**: The static sources establish settled states. For a new web implementation, a direct state replacement is a good default. Keep the latest readable value and status available without animation, sound or haptics.

**Spatial**: Hold reading order and item placement steady when one value changes. Put the exception summary before the overview and preserve the item and reference range when revealing detail. Reflow the same reading order on narrow screens.

**Cultural markers**: Console overview, range markers, trend panes, unit labels, detail faceplates and priority markers. Take the relationship between the overview and its detail into the new task. Use industry-specific symbols only where the subject calls for them.

## Non-Negotiables

**Non-negotiables**:

- Routine values and their reference context are readable at a glance.
- An exception has a location and a label that remain usable without hue.
- The overview and detail identify the same item, value and state.
- Color in routine data yields visual priority to the exception.

## Connotation

**Mode:** contemporary operational doctrine. The hierarchy helps a person maintain a picture of the whole while inspecting a change.

## Related / Subsets

- A `flat-design` inventory board can use the same squares and restrained palette. In the rehearsal task, the High-performance HMI treatment makes the current-to-range comparison visible on each row and repeats the exception in a summary and its corresponding detail.
- `material-design` shares clear grouping. Choose hierarchy by monitoring task and state.
- `j-gov-futurism` shares dense institutional information. The operating state drives this hierarchy.
- `brutalism` shares visible structure. Use contrast to preserve comparison and direct attention.

No canonical subsets are defined.

## Frontend / UI Guidance

Use comparable rows or panels for routine readings. Keep the exception label visible beside the affected value. A separate trend pane can use labeled series colors without promoting every series to exception prominence. Hues and severity meanings vary by implementation. Treat them as design choices in a web example.

## Information Structure / Interaction

**Source observation**: At Ashley Valley, triangles show position next to vertical bands and subdued linework. The small comparison traces and brighter red fields remain identifiable in the same overview. [Evidence and its limits](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/c5216bea34aa84bb7ae864aebdcff985cd7b3e26/knowledge/aesthetics/high-performance-hmi.md)

**Proposed adaptation**: In Paper rehearsal, three rows share a 0–40 scale. The tick gives the current count and the band shows the expected count. The scripted change moves Assembly’s tick outside the band, adds an “Above range” label and makes the summary link to the detail with the expected range and recent counts. Keyboard activation focuses the detail heading and leaves the overview available. [Worked example](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/c5216bea34aa84bb7ae864aebdcff985cd7b3e26/docs/examples/paper-rehearsal/README.md)

Test the same task at 320 px, with enlarged text and the meters hidden. The treatment fails if the user cannot identify Assembly, read its 26 sheets against the expected 12–20, learn the direction or return to the routine view.

## CSS Translation

Use a matte neutral field with rules and a separate semantic exception role. Let the range chart and label wrap within the same group. Apply a visible keyboard focus style independently of the exception accent. The rehearsal uses system sans, tabular figures, neutral gray and a warm brown exception. These are proposed web values.

## Typography / Fonts

Keep the value and unit together. Help the eye compare repeated rows by using the same label order, alignment and numeric formatting.

## Cultural / Ethical Notes

The catalog studies visual communication in publicly documented operator displays. The rehearsal is a fictional, read-only paper inventory. Source imagery is credited through links.

## Anti-Patterns

- A gray interface whose isolated numbers give the reader no reference.
- A display where brand colors, routine status and urgent state have equal visual weight.
- A color-only exception or a detail opened without the affected item’s name and context.
