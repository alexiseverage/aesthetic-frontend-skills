---
slug: split-flap-departure-boards
label: Split-Flap Departure Boards
family: technical-institutional
era: "Mid-20th-century railway and airport information systems through surviving mechanical displays"
aliases: ["Solari Departure Boards", "Mechanical Flip Boards", "Split-Flap Transport Displays", "Fallblattanzeige"]
status: canonical
evidence_level: standard
related: ["airline-timetable-modernism", "minicomputer-switch-consoles"]
subsets: []
---

# Split-Flap Departure Boards

## Scope

Split-flap transport displays use hinged leaves to present changing schedules, destinations, and service information. The source board may have a separate leaf unit for each character, time component, symbol, word, or destination. Rows remain aligned with their fixed labels while individual units cycle and settle. The scope includes station and airport departure or arrival information and compact platform indicators.

## 7-Dimension Profile

**Palette**: Set pale or amber lettering against a dark mechanical field for high-distance readability. Some platform indicators use pale backlit leaves with dark text. Use an accent for a real category or service condition, reinforced by words.

**Type**: Keep digits optically aligned and keep columns predictable. Condensed sans or legible fixed-width characters can fit a modular board. Use ordinary text semantics even when the visible labels are made of repeated character cells.

**Texture**: Distinguish matte faces, a fine center hinge, slots between modules and separate housing. A dry lower half with a slight difference in value shows the two sides of the hinge without interfering with the glyph.

**Shape**: Build from rectilinear modules with stable axes. Some physical units carry full destinations or symbols. A dedicated housing can have its own curved shape or frame.

**Motion**: Update changed modules around the horizontal hinge. Observed boards flip in overlapping groups or successive rows and settle to a readable result. Use a brief user-driven sequence, and deliver the same final values instantly when reduced motion is enabled.

**Spatial**: Establish a stable header, rows aligned to labels, and a readable separation between different values or routes. Smaller displays may isolate one platform and use larger words instead of a long table.

**Cultural markers**: Railway and airport public information, Solari di Udine and other board makers, physically printed symbols and legends, and the visible distinction between a fixed label and a changing mechanical unit.

## Non-Negotiables

**Non-negotiables**: Keep stable, meaningful information fields. Give the changing units plausible hinged geometry and a definite settled state. Preserve quick reading of time, service and location throughout the update. Keep the update usable with motion reduced.

## Connotation

**Mode**: Public information equipment. A logical constant frame holds a conspicuous physical change that soon returns to visual quiet.

## Related / Subsets

Airline Timetable Modernism shares tabular hierarchy and route information but uses fixed printed pages. Minicomputer Switch Consoles share modular hardware and purposeful status. The split-flap board is primarily an information surface for readers at a distance.

## Frontend / UI Guidance

Use this for a compact schedule or a visible service-status update. Limit the number of moving units and leave unchanged information readable. Trigger a brief update through an actual change. Offer the same content and success feedback when motion is reduced. Keep the whole schedule readable at phone width.

## Information Structure / Interaction

**Source observation**: A German railway board updates successive rows within stable columns. An NJ Transit installation retains the route header while selected text and number modules cycle. Munich platform hardware uses much wider modules for complete labels and symbols.

**Proposed adaptation**: Let the visitor step through sequential bulletins for a fictional service. Preserve the time and destination columns and flip only characters whose output changes. Provide a short accessible status update and make the settled schedule immediately available to assistive technology.

## CSS Translation

Use fixed table geometry, tabular type, and consistent module widths. Divide each visible cell into upper and lower faces. Rotate the outgoing upper face about its bottom edge and settle the incoming lower face about its top edge. Keep semantic text separate from decorative repeated fragments. A reduced-motion branch can hide the active leaves while preserving the entire final field.

## Typography / Fonts

Use a robust tabular mono or narrow sans with comfortable widths and high contrast. A wider word module may use a regular sans serif. Reserve all capitals for labels and content where they remain legible, and use shorter route names rather than shrinking important characters.

## Cultural / Ethical Notes

Identify the operator, manufacturer, exact installation and medium where known. A modern LED board can echo the fixed row structure, while its update and physical material differ. Keep fictional demo schedules clearly independent of real operators and provide real information where the display has a practical use.

## Anti-Patterns

Avoid continuous random character changes, erased field labels, status conveyed only by color, or an entire route board moving for one character update. Avoid treating forced animation as more important than the reader's ability to find a departure.

[Research profile and inspected works](../../../knowledge/aesthetics/split-flap-departure-boards.md)
