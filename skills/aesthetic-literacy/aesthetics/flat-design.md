---
slug: flat-design
label: Flat Design
family: digital-internet-native
era: 2010–2019 peak GUI simplification; absorbed into design-system defaults afterward
aliases: ["flat UI", "metro-inspired", "Flat 2.0"]
status: canonical
evidence_level: standard
related: ["skeuomorphism", "material-design", "corporate-memphis", "swiss-international"]
subsets: []
---

# Flat Design

Flat Design uses planar fields, legible type and repeated control shapes to establish hierarchy. On Windows Phone 7 Start, the Phone tile's label and count share the bounded launch target. On the 2013 GOV.UK homepage, underlined service names sit directly above plain descriptions. Both make visible what a person can act on with very different palettes and densities.

## Scope

Use this language for controls, directories and content tools where people need to distinguish navigation, selection and commitment quickly. Keep media as detailed as the content warrants. A map can preserve satellite imagery while its search field, result and route action use bounded solid fields.

## 7-Dimension Profile

**Palette**: Use solid fields and strong foreground separation. One emphasis color can distinguish a commit action from secondary controls. A grayscale hierarchy can work with text, boundaries and spacing.

**Type**: Use readable screen type in a clear order. Give headings, supporting text and controls their own weight and placement. A labeled control can retain a simple supplementary glyph.

**Texture**: Keep most working surfaces plain. In Flat 2.0, use slight depth where a temporary tool sits above the work beneath it. iOS 7 Control Center demonstrates a translucent layer within a flattened system.

**Shape**: Use simple, recognizable boundaries. Early Metro used tiles, while Bootstrap 3 uses modestly rounded control edges and a distinct text treatment for its link option.

**Motion**: Use direct state changes with a settled, readable result. Optional transitions can explain a temporary layer. Avoid delays, and preserve the same task in reduced motion.

**Spatial**: Use consistent alignment and spacing to show which label and feedback belong to which control. Fill an action's actual hit region when you use a color block as its main signal.

**Cultural markers**: Early 2010s platform and web releases popularized reduced chrome for varied reasons, including Metro's transit-signage references and the web's reusable component kits. Choose a specific reference when quoting a period style.

## Non-Negotiables

**Non-negotiables**: Make a heading, an available choice, a selected choice and an action distinguishable at rest. Preserve visible keyboard focus alongside selection. Use a clear fill, underline, maintained boundary or conventional repeated placement where recognition depends on it. Test this with the accent removed. A pale outline or a hover-only change can disappear against adjacent content.

## Connotation

Use contemporary Flat Design for quiet working surfaces or quote a specific past release for period flavor. Saturated tiles imply the Microsoft lineage and can carry changing status. Court directions, data or strong labels can instead lead on a quiet shared plane.

## Related / Subsets

- **Flat 2.0** retains the planar foundation with selective separation between layers. Use it for an open panel that covers part of a stable working view. Check that its role still reads when the shadow is removed.
- **Metro** is Microsoft's documented typographic lineage. Its large type, live tiles and shared alignment form a particular interpretation within the wider field.
- **Material Design** uses a named family of components and coherent surface, elevation and movement roles. For a pickup task in that system, a sheet can be part of the consistent relationship between the page and its temporary controls. A single flat-style local dialog needs only the scope of that one disclosure.
- **Skeuomorphism** communicates through recognizable physical conventions. Compare a simulated paper or dial control with the same operation expressed by a directly labeled field.
- **Corporate Memphis** uses flat planes for a distinctive illustration style. **Swiss International** offers typographic and grid precedents.

## Frontend / UI Guidance

Keep different controls visually related within their role. Row options may share a single quiet outline treatment, while a filled verb button marks commitment. Underline an inline destination link when it sits beside prose. Give checked, focused, unavailable and completed states distinct visible evidence. Use native semantics and familiar key handling.

## Information Structure / Interaction

**Source observation**: In WordPress 3.8's release views, the active Appearance row keeps its icon, label and position through markedly different color schemes. One view also gives it a notch toward the Themes pane.

**Proposed adaptation**: Pair each time and location beside the native radio. Place “Fully booked” beside an unavailable time as plain status. Keep “Reserve this pickup” filled and visually distinct from both. The radio's checked state should remain visible when the accent disappears.

For a local exception, put “Courtyard entrance directions” beside the times. Expand it inline for a strict flat treatment. If the directions need an overlay, give the temporary panel an edge and a shallow shadow or backdrop. Return focus to the trigger on dismissal. Keep the selected time. Test whether someone can identify the courtyard option, read the exception, close it, and then commit the same time using only the keyboard. Failure is observable if a wrap pairs directions with the wrong time, a full slot still reads as an option, or focus and selection become visually indistinguishable.

## CSS Translation

- Start with `background`, `ink`, `secondary ink`, `boundary`, `action` and `focus` roles. Keep the focus outline visually distinct from the selected edge. Use system colors in forced-colors mode.
- Keep inputs and their labels together with a two-column grid, a flexible text track and auto row height. Support long labels, larger text and logical insets for right-to-left layouts.
- Match the plain surface to the role. A primary button can be square or use a modest radius. A boundary and checked mark can make a selection readable independently of the fill.
- Keep an overlay's edge legible in a quiet palette. Add an optional shallow shadow to the overlay alone and retain the same content and focus behavior when motion and effects are absent.

## Typography / Fonts

Use a legible system sans-serif or a face with matching weight and line-height roles such as Inter or Lato. Use locale-appropriate fallback without fixed-height labels or clipped names. Thin words and glyphs can quote an iOS-era treatment where readability permits.

## Cultural / Ethical Notes

Credit named platform design accounts when referencing their visual language. Use original components and imagery for a new product. Check required text and non-text contrast, keyboard focus, target size and reflow on the actual interface. A historical screenshot only shows the state captured.

## Anti-Patterns

- Giving all labels and actions the same treatment at rest.
- Making a selected row, its keyboard focus and its availability all depend on the same accent.
- Flattening form fields until their editable region disappears.
- Applying a shadow to every element without a discernible layer or role.
- Borrowing the exact platform grid and trademarks when the task calls for an original interface.
