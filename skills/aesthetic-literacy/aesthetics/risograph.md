---
slug: risograph
label: Risograph
family: material-print-craft
era: 1980s–present; contemporary revival 2010s–present
aliases: [risography, "riso print", riso-print, "riso aesthetic", "spot-color print"]
status: canonical
source_forms: ["Print process"]
evidence_level: standard
related: ["punk-zine", "desktop-publishing", "grunge-typography"]
subsets: []
---

# Risograph

## Scope

Risograph takes its name from RISO’s digital stencil duplicators. An artist can prepare a drawing, photograph or digital file for printing through separate color masters. On screen, the useful question is how each ink sits on the sheet. This can organize a publication, an event program or a working form.

## 7-Dimension Profile

**Palette**: Let the stock contribute a color. A black line on green paper can carry a composition by itself. Where two translucent spot inks cross, the intersection can yield another tone. Two inks are a practical screen constraint. The process also supports monochrome and additional passes.

**Type**: The inspected publications range from hand lettering to precisely aligned geometric type. Choose a distinct voice for the title and set captions and operational text in one clear impression.

**Texture**: Screens can turn changes in photographic tone into areas of dots or lines. A solid shape can retain a crisp edge even when the ink inside it varies in density.

**Shape**: Give each ink its own drawable shapes. An opening in a silhouette can expose the sheet beneath it. Keep some of the sheet visible around the image so that opening reads as the same material.

**Motion**: The source prints are still. A manual switch between separations is useful for a proofing task. A registration form can stay still throughout.

**Spatial**: Use the shared paper field to connect an image, its caption and the surrounding text. A margin can carry a folio or item number while the main column carries the work.

**Cultural markers**: Small-run editions, artist books and printer collaborations supply the publishing context. Credit a contributing artist or printer when the project has one.

## Non-Negotiables

**Non-negotiables**: Build the composition on one printed support. Give each pass a job that makes sense on its own, such as dark ink for text and a second ink for a diagram. Where the two shapes meet, let their shared area take on an overprint tone. Where both stop, the same paper shows through.

## Connotation

**Mode:** contemporary revival.

An independent publisher's care can come through in how the type, ink budget and margins serve the reader. Keep the lettering and attribution particular to the organization commissioning the work.

## Related / Subsets

Ask **should the reader see colors built up in separate passes, or the seams and edits of a self-published paste-up?** Choose Risograph for the first brief and [Punk Zine / DIY](punk-zine.md) for the second. A punk zine can be printed on a Riso. The answer determines which decisions to foreground.

[Desktop Publishing](desktop-publishing.md) centers page-making tools. [Grunge Typography](grunge-typography.md) can make abrasion a property of the letters themselves.

## Frontend / UI Guidance

On a festival registration form, group contact details, workshop selections and payment on one sheet. Put the section names in a colored margin. When two columns collapse, move each section name above its fields and carry its accent along as a short rule. Stack persistent labels, values and corrections in dark ink on clear stock. Keep the actual overprint in the heading artwork, where changes in tone can be read at a glance.

For a two-ink event program, count the type and rules in the ink budget. One possible separation puts each time range, title and venue in dark blue with a blue bar showing its duration. A second pass lays a pink band across the shared time axis for the interval when two sessions coincide. The overprint singles out the affected portion of each bar. Lift the pink pass and the blue sheet still gives the complete program. Lift both and even the rules disappear. A grain overlay on three colored cards would tell readers nothing about which sessions overlap.

## Image-Making / Art Direction

**Source observation**: In Hato Press’s *Rabbit Duck Turtle*, black and blue parts of large geometric letters overlap on pale pages. The edges stay precise, with faint show-through visible on the spread. In Michael Marriott’s *You Say Volvo I Say Potato*, rubbed areas occur inside impressions of mechanical parts. Those marks belong to the pictured objects. Neither work calls for distressed lettering across the page.

**Proposed adaptation**: Commission an original cutaway drawing as two aligned silhouettes. Ask for each separation and a composite so the editor can check what the intersection adds. Frame the drawing within the top margin and put its caption just below, in one ink on exposed stock. To fit a narrow screen, crop the drawing around the joint and preserve the caption. Scuffs, yellowing and simulated registration errors can all be omitted.

## CSS Translation

Group the artwork in an isolated container with the sheet color as its background. Use two aligned SVG layers with `mix-blend-mode: multiply` on the upper layer. Keep text outside the blend group. A multiply result approximates the overlap on screen. The physical ink, stock and press determine a printed result.

## Typography / Fonts

Use a display grotesk or a sturdy serif for the title. Set field labels, numbers and units in a system sans with tabular numerals for repeated quantities. Give wrapped labels room above their values so readers can follow one record at a time.

## Cultural / Ethical Notes

Distinguish the Japanese duplicator technology from the work of the artists and printers who use it. The research profile records 37 distinct works, concentrated in two UK printers. The sample supports several treatments of imagery and type. It cannot establish their global prevalence.

## Anti-Patterns

- An accent swatch for every field obscures which marks belong to the same pass.
- A noise layer over the whole form makes quantities look damaged and detaches the grain from the image that produced it.
- Registration drift on small type splits strokes and makes errors harder to correct.
