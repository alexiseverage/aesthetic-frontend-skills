---
slug: "small-animal-examination-charts"
label: "Small-Animal Examination Charts"
family: "technical-institutional"
era: "Veterinary paper records and contemporary digital companion-animal charts"
aliases: ["Companion animal body maps"]
status: "canonical"
evidence_level: "standard"
related: ["zebra-stripe-identification"]
subsets: []
---

# Small-Animal Examination Charts

## Scope

A small-animal chart assigns visible observations to a species-specific drawing, a named view and a written record. A blank flank, ear or limb is writable space. The form can support a telehealth conversation by helping an owner and clinician refer to the same place. [Research profile](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/small-animal-examination-charts.md)

## 7-Dimension Profile

**Palette**: Use paper and dark linework for the outline. One contrasting ink can link a numbered mark to its written entry. Keep both word and number visible.

**Type**: Species, view and side require explicit labels. Small regular field labels contrast with the larger entry or handwritten-style mark.

**Texture**: Line drawings leave the coat clear for annotations. Rules, boxed fields and an unfilled writing surface are part of the document.

**Shape**: Canine and feline contours differ at muzzle, ear, spine and tail. A small ring or numbered dot leaves the named region visible.

**Motion**: The physical charts are static. Add and remove marks immediately in an adaptation. Preserve existing annotations as the user changes views.

**Spatial**: Keep the labeled orientation near the drawing and its keyed observations adjacent. On a narrow form, move the record below the plate.

**Cultural markers**: These charts record observations for clinical communication. A location or note entered by an owner does not itself establish a diagnosis.

## Non-Negotiables

**Non-negotiables**:

- Show the correct species and named view.
- Link each mark to a written location on the same record.
- Preserve the original observation when switching between animals.

## Connotation

**Connotation**: A measured, practical instrument for remembering what to discuss. The drawing offers a shared vocabulary for a remote conversation.

## Related / Subsets

Zebra stripe records compare an individual’s coat across encounters. Here a largely blank outline anchors a new observation at an anatomical location.

## Frontend / UI Guidance

Mark a location on a cat or dog outline and prepare a readable note for a virtual visit. Use a fixed viewBox for each outline and locate marks in the same coordinate system.

## Information Structure / Interaction

**Source observation**: The PDSA lump charts provide separate cat and dog outlines. VRCCO’s maps repeat labeled views to distinguish locations which can overlap on a single drawing.

**Proposed adaptation**: Choose a species and a named region, write what was observed, then add the keyed observation to that animal’s visit sheet. Supply an accessible text route to every region.

## CSS Translation

Use a fixed viewBox for each outline and locate marks in the same coordinate system. Repeat the mark number in the HTML record. Allow notes to wrap.

## Typography / Fonts

A bookish heading can recall a paper case sheet. Field labels need a legible sans and identifiers benefit from tabular numbers.

## Cultural / Ethical Notes

Use fictional or local-only data for demonstrations. A telehealth preparation sheet should state who can see the note and avoid diagnostic scoring without clinical context.

## Anti-Patterns

- Reusing a single generic quadruped for both species.
- Marking the left side without labeling the view.
- Replacing the note with a symptom diagnosis.
