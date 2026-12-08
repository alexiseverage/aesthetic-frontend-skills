---
slug: material-design
label: Material Design
family: digital-internet-native
era: 2014–present living Google design system
aliases: ["Material", "Material UI", "MDL"]
status: canonical
evidence_level: standard
related: ["flat-design", "skeuomorphism", "neumorphism", "glassmorphism"]
subsets: []
---

# Material Design

Material Design is Google's interface design system, introduced in 2014. It connects color, type, shape and depth to component roles. Give each surface a job, let selection identify the record in use, and keep its context recognizable when a detail opens or the layout changes.

## Scope

Use it for Android apps, utility interfaces and cross-device products whose recurring actions benefit from a shared component vocabulary. Choose a generation deliberately. Material 1 models paper-like surfaces and shadow-based depth. Material 2 (2018) expands product theming. Material You / Material 3 (2021) defines tonal surfaces and offers dynamic color with a static fallback. Material 3 Expressive (2025) builds on M3 with more range in shape, size, type and motion. Device, product and version affect what a user actually sees.

## 7-Dimension Profile

**Palette**: Pair foreground and background roles. Use the accent for an active state or primary action, a quieter container tone for grouping, and text or a boundary for state that must survive in grayscale. Dynamic color is one way to generate those pairs.

**Type**: Assign roles to title, label, reading content and secondary value. Let content change scale and wrap without moving its most important value out of sight. System sans is a reliable starting point. Expressive display can mark a key moment within a quieter hierarchy.

**Texture**: Choose a visual plane by job. A tint or edge can separate a resting container. A shadow or scrim can make overlap and temporary focus apparent. Pixel's 2025 shade uses blur to preserve a hint of the underlying scene.

**Shape**: Link shape to control and container function. Outer group corners and inner row corners can differ, with the selection state recognizable by its border and label. Concentrate unusual silhouettes where they support a focal action or fit a widget.

**Motion**: When movement helps, link a selected object or trigger to its destination and keep surrounding context steady. A static selected state, clear focus and settled content carry the same relationship with reduced motion.

**Spatial**: Preserve alignment and spacing rhythms across widths. A detail can share space with its list on a wide screen and open over it on a narrow screen. Keep title and key record data together in either arrangement.

**Cultural markers**: Google I/O 2014, Android and Google apps, Material Theming, Material You, Material 3 Expressive, and attributed product interpretations across phones, tablets, web and watches.

## Non-Negotiables

**Non-negotiables**: Keep three relationships legible together. The components belong to a consistent role system. The current surface and state have recognizable visual cues. A user can follow the same record and action through reflow, dismissal and reduced motion.

## Connotation

A living design system with a recognizable Android lineage. A disciplined utility can remain quiet and brand-specific. Expressive components work best when users can tell what their emphasis means.

## Related / Subsets

- [Flat Design](flat-design.md) can solve a loan desk with aligned rows, an outline on selection and details nested inline. In Material, use a related temporary sheet that presents the selected item and its primary action over the existing context.
- [Skeuomorphism](skeuomorphism.md) can reproduce a recognizable object or surface. First-generation Material uses selected properties of paper to guide digital layering.
- [Neumorphism](neumorphism.md) emphasizes relief against a uniform surface. Material often separates planes through tone, edge, label and shadow roles.
- [Glassmorphism](glassmorphism.md) distributes translucency through the interface. A Material backdrop may blur selectively, as on Pixel, while preserving a distinct action surface.
- Material You and Material 3 Expressive are generations within this entry.

## Frontend / UI Guidance

In Lyft's 2018 ride picker, inspect the white sheet in the middle screen. The map above it supplies the context, the purple outline identifies the chosen service tier, and the filled button commits to that tier. Google Docs offers a quieter exception. Its refreshed web UI uses a plain white page with lightly tinted tool and comment surfaces. Look for the cue that assigns a component to a job. [Lyft ride picker](https://design.google/library/material-design-awards-2018) · [Google Docs web refresh](https://workspaceupdates.googleblog.com/2023/03/refreshed-ui-google-drive-docs-sheets-slides.html)

For an equipment loan desk, put tool, bay and available time in one row. On open, outline the invoking row, repeat the exact tool title and bay in the details, and place the filled Reserve action inside that sheet. Keep the list recognizable behind it on wide screens. Show a written reservation status for that row and return keyboard focus to it on dismissal. The design has failed if the sheet appears to belong to a different tool, a long title pushes the bay or action beyond reach, or the user must infer reservation from color or animation.

## Motion for the loan desk

- Opening a row selects it immediately. The detail starts just inside the row-facing edge on wide screens and settles alongside the list. Keep the list stationary. On a phone, keep travel local to the dialog and use its title as the anchor.
- An optional proposal is 180 ms with `cubic-bezier(0.4, 0, 0.2, 1)`. The curve is the archived M1 standard definition, and 180 ms is a web design choice within its documented desktop range. For M3 Expressive, use a spatial scheme only if shape or bounds change and keep color feedback on the effects scheme. [M1 duration and easing](https://m1.material.io/motion/duration-easing.html) · [M3 MotionScheme](https://developer.android.com/reference/kotlin/androidx/compose/material3/MotionScheme)
- Settle once and rest. Escape or Close ends the transition and restores focus immediately. A subsequent opening uses the newest selection. In reduced motion, display the settled surface immediately with the same title, actions, focus and written confirmation.

## CSS Translation

- Define `surface`, `on-surface`, `container`, `outline`, `primary` and `on-primary` roles. Test contrast and focus for the default and selected pairings. Keep written labels for success and error.
- Use flex or grid for the list and detail relationships. Let rows grow with content. Preserve the name and bay at 320 CSS px and 200% text. Keep the modal within the viewport and its contents scrollable.
- Use the native dialog or an equivalent with a programmatic title, ordinary buttons, keyboard dismissal and focus restoration. Apply the tonal selection on the invoking row and keep interruption and `prefers-reduced-motion` behavior in the same UI path.

## Typography / Fonts

Roboto or a legible system sans supports the proposed utility. Verify script coverage and fallback for the content in use. Wrap “Adjustable torque wrench for bicycle maintenance” before changing control type size. Keep “Bay B · 30 minutes” available in the same row or dialog at enlarged text.

## Cultural / Ethical Notes

Attribute Google's system and credit a product team's interpretation when discussing an example. Use the component relationships with the new product's own branding and content. Check the controls after recoloring or reworking a layout.

## Anti-Patterns

- Raising every card until opening a new surface has no distinct effect.
- Treating a brightly colored fill as the only indication of state.
- Moving the list and detail together during a reveal, which makes the selected item harder to track.
- Applying one era's shadow, font, floating action button and timing defaults to every interface.
