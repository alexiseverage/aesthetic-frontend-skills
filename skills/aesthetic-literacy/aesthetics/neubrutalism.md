---
slug: neubrutalism
label: Neubrutalism
family: emerging-hybrid
era: 2022–present
aliases: ["neo-brutalism", "neobrutalism", "new brutalism"]
status: canonical
evidence_level: standard
related: ["brutalism", "early-internet", "glassmorphism"]
subsets: []
---

# Neubrutalism

Neubrutalism is an early-2020s web and product design direction. It makes a component read as a distinct graphic object by pairing a deliberate outline with a solid face, an opaque offset silhouette, or both. Bold scale and selective color establish where to read and what to act on.

## Scope

Use it for an interface that benefits from direct hierarchy and a visibly authored surface, such as a public booking form, a creator tool, a storefront, or an agency site. An offset often looks like a second copy of the same shape peeking out from below and to one side. Different depths can distinguish actionable controls, outputs, containers, and adjacent information. Architectural Brutalism supplies part of the naming lineage. Gumroad's 2021 rebrand predates some of the widely circulated practitioner accounts of the web style.

## 7-Dimension Profile

**Palette**: Give ink, the reading surface, and the active or primary role visibly distinct values. Saturated fields can carry the brand, or one bright accent can do the work against a neutral page. Build the action hierarchy to survive grayscale.

**Type**: Let assertive display scale organize the page. Keep field labels and long copy plainly readable. Condensed sans, slab or serif display, plain sans and monospaced labels can all work when they establish distinct roles.

**Texture**: Start with hard-edged fills, exposed seams and, where useful, a crisp offset silhouette. A grid, grain or illustration may sit behind or beside the controls. Preserve a quiet reading plane.

**Shape**: Give jobs to shapes. Compare separate ticket rows, a shared section rule, an inset control, and a single raised commitment. Rounded buttons work when the contour and offset remain crisp and establish hierarchy. An outline can be thin when the contrast and silhouette carry it.

**Motion**: Give hover, pressed and focus distinct treatments. One option is a button that moves toward its offset on press. Keep the same action and confirmation in reduced motion, with an immediate color, outline or shadow change. A shift is optional.

**Spatial**: Keep axes, component seams, and the reading order legible. Use gaps or a change in surface treatment to keep distinct outlines from merging. Reflow the pieces in task order. A contained, symmetrical column can express the style.

**Cultural markers**: Early-2020s interface discussion, creator commerce, indie tools and reusable UI kits helped circulate the look. Tone can range from orderly and direct to playful and confrontational.

## Non-Negotiables

**Non-negotiables**:

- Deliberately bounded components and graphic hierarchy formed by ink, value, proportion, or shape.
- A clear distinction between the control that changes the task and the surrounding reading surfaces.
- When used, an offset that reads as a crisp, graphic silhouette. Focus and selection each remain separately legible.

## Connotation

**Mode:** contemporary revival.

The style can feel playful and hands-on. Prominent outlines make repeated steps understandable when they show where one thing ends and the next begins. Giving every card the same prominence can make a single next action hard to locate.

## Related / Subsets

- **Brutalism and Early Internet.** On a repair sign-up page, raw web Brutalism can lean on document headings, plain links and native controls. Early Internet can frame the task as a period homepage or desktop. Neubrutalism uses deliberately designed edges and surface roles to make the same form feel like a set of branded tickets.
- **Flat Design.** The same booking form can use filled rows and scale alone. In Neubrutalism, the outline defines the shape and a separate solid offset makes the commitment look like a piece that can be pressed.
- **Glassmorphism.** Its surface reads through translucency. The Neubrutalist offset reads clearly as a solid silhouette even without realistic lighting or background effects.

No canonical subsets are defined.

## Frontend / UI Guidance

Look at [Gumroad Discover](https://gumroad.com/discover), the two actions beside the search field. The resting **Start selling** link uses a solid face and a thin perimeter. Hover adds the pink face and a crisp dark offset. The [Byooooob](https://www.byooooob.com/) quote button keeps its rounded outline and dark offset at rest and on hover. Both make the action visible among differently treated surroundings. [Percentage Calculator](https://muhamaddigdaya.github.io/percentage-calculator/) adds a salmon offset only to the result in its short formula cards. The device can distinguish an output as well as an action.

## Information Structure / Interaction

**Source observation**: In the calculator's first formula, labels and fields stay within one enclosed panel and the adjacent result carries the crisp colored offset. At Gumroad Discover, the outlined and filled actions occupy the same header but retain different roles.

**Proposed adaptation**: For a repair-day drop-off, enclose each time and intake description on the same ticket. Keep the radio and a written selection cue in that ticket. Reserve the darkest offset for **Reserve drop-off** and confirm the chosen time in text beside or just below it. In a narrow column, the availability label wraps beneath its ticket copy. Keyboard focus receives its own visible ring. If the shadow competes with the options, the long label wraps away from its time, or the reader needs color or motion to recognize the selected ticket, revise the form.

## CSS Translation

- Proposed starting values for the repair desk are deep ink `#1f172b`, paper `#f7f4ee`, a lavender selected face, and a warm orange submit face. Use a 2px row outline and a 3px button outline.
- Give the primary action `box-shadow: 6px 6px 0 var(--ink)` at rest. On press, the face can move toward that silhouette and the shadow can disappear. Leave enough room for the separate keyboard focus ring and the full shadow. In reduced motion, keep the face stationary and change the shadow immediately.
- Keep borders distinct when stacking regions. Give each ticket automatic height, flexible measures, and wrapping labels. A narrow screen still needs room for a readable outline, selection text, and focus.

## Typography / Fonts

Try a strong system sans with a quiet, readable text face. Use tabular numerals if drop-off times are stacked for comparison. Test a long label such as “Electrical and small appliance assessment” with enlarged text. Its time and availability should stay inside the same boundary while wrapping.

## Cultural / Ethical Notes

The web style overlaps several communities and spellings. Current site controls can differ substantially from the screens circulated with early essays. Refer to the maker, edition or observed view when describing a named example. Check text and control contrast, visible focus, keyboard order, and whether state survives without saturated color.

## Anti-Patterns

- Equal offsets on every surface when only one control commits an action.
- Low-contrast blur substituting for a visible component edge.
- A mandatory square-corner, primary-color or 45-degree recipe.
- Forcing long labels into fixed-height cards or expressing selection through hue alone.
- Making a native control look more elaborate while obscuring how it works.
