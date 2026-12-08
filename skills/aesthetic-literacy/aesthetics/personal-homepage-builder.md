---
slug: personal-homepage-builder
label: Personal Homepage Builder / Site-Builder Wizard
family: digital-internet-native
era: 1990s personal web authoring tools
aliases: ["site builder wizard", "GeoCities PageBuilder", "homepage builder UI", "WYSIWYG web editor"]
status: canonical
evidence_level: limited
related: ["early-internet", "desktop-publishing", "browser-chrome-netscape"]
subsets: []
---

# Personal Homepage Builder / Site-Builder Wizard

## Scope

Use this early consumer web authoring convention when a person needs to assemble a page and see what a visitor would see. The stable relationship is a tool surface around an editable page and a recognizable way to review it. The review may be an internal mode or a separate browser. Evidence remains limited to six inspected works, including dated stills and a partial recovery. [Research and evidence](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/c5216bea34aa84bb7ae864aebdcff985cd7b3e26/knowledge/aesthetics/personal-homepage-builder.md)

The Personal Home Page Wizard in FrontPage Express 2.0 uses checkboxes to turn the author’s choices into named sections. Yahoo! PageBuilder instead keeps the page open behind a category-and-item picker. Composer in a Brazilian 1998 tutorial shows the separate browser path. Treat these as alternatives for setup, editing and review.

## 7-Dimension Profile

**Palette**: An understated tool surface gives the page or the swatches room for stronger colors. Neutrals and title colors vary with the platform, application and capture.

**Type**: Use clear compact utility copy for tool actions and field labels. Let authored type have its own hierarchy inside the work surface and preview.

**Texture**: Panel edges, field insets and small relief help distinguish controls from editable content. Reserve a tiled background for the page if the selected layout calls for it.

**Shape**: Wizard dialogs, swatches, selection handles and asset palettes appear in different releases. Choose a shape that tells the user what their action affects.

**Motion**: Show the active stage and where focus lands. Use instant changes for a read-only local preview and when returning to the draft. Historical timing is unknown.

**Spatial**: Keep controls adjacent to or around the draft and let the visitor view read cleanly. Make the editor, preview and file or publishing controls distinguishable. The mode bar and canvas can stack without changing their reading order.

**Cultural markers**: Personal page templates, named sections, inline page-format controls, and asset pickers reflect methods for putting personal choices on the web. Branded add-ons, guestbooks and counters are optional.

## Non-Negotiables

**Non-negotiables**: Give users understandable authoring controls, a distinct surface for their draft and a way to see the result. Keep the content identifiable across states. Clearly label any action that writes a file or publishes it.

## Connotation

A beginner author gets enough direction to assemble a site and enough freedom to give it a voice. The maker’s choices remain visible after the editing tools disappear.

## Related / Subsets

`early-internet` foregrounds the keeper’s written links and visitor routes on the authored site. `myspace-chaos` foregrounds an authored public profile with shared social actions. `desktop-publishing` is a nearby composition workflow organized around print. `browser-chrome-netscape` organizes browsing and can frame the builder’s preview.

## Frontend / UI Guidance

Give the compact setup question a small set of useful choices, and let those choices produce clearly labelled editable regions. Anchor each changing action to its target. For a moth group page, choose Field log or Night watch, write a title and note, then open a local preview. Keep the app’s neutral green controls and the page’s serif layout distinct. Returning from preview restores focus to the control that opened it and preserves the title, note and selected layout. For export, show the destination first, then offer a named standalone HTML download that encodes content as text. See the [keyboard trial and same-brief comparison](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/c5216bea34aa84bb7ae864aebdcff985cd7b3e26/tests/workflow-pilot/homepage-builder.md).

Failures are visible when a preview action uploads content, when Back clears a field or loses focus, or when the page preview includes authoring controls. The exported file should open by itself and show the same authored text. A design for a real publishing service would need a separate explicit commitment after destination and content review.

On the same brief, Early Internet can organize the already published notebook as a keeper’s index, with notes and authored outward links. MySpace Chaos could let members give their public profile and its comments or contact field an authored visual treatment. The builder design chooses an earlier task, preparing the page in a recognizable working state and testing it in a visitor view.

## CSS Translation

Use an outlined work surface, clearly styled fields and actions, an explicit current-step label, and a bordered preview frame with its own typography and palette. Keep visible focus, native keyboard semantics, and wrapping under narrow width and enlarged text. Use simple block reflow instead of overlaying the draft with a fixed-width dialog.

## Typography / Fonts

Use readable system UI sans for editor labels and an independent display or reading type role in the page. The earlier editor screenshots support role contrast. Font names and numeric values in the original prototype are current design choices.

## Cultural / Ethical Notes

Use fictional copy or permissioned archival material. Historical tools evidence does not grant permission to reproduce their interface assets or disclose the personal material on their users’ pages.

## Anti-Patterns

- Using the visitor’s page as the editor without a way to see the visitor view.
- Including decorative desktop chrome that hides the working page or blocks a keyboard path.
- Making guests, counters, color pickers or an HTML tab prerequisites for recognizing the convention.
- Clearing local draft content when a person checks the preview or declines export.
