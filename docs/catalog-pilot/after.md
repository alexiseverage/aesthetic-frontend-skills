## 1. Glossy community launch

**Should the shine make the community feel like a sunlit place to enter, or draw attention to something visitors can join or contribute to?**

- **A sunlit place to enter → Frutiger Aero.** Use a luminous sky-and-water hero with a rounded translucent rim that catches the light. Put the welcome copy and community directory on an opaque pane inside the frame. On phones, crop the scenery to a strip and let the reflection on the rim carry the effect.
- **An invitation to participate → Web 2.0 Gloss.** Put a saturated, raised **Share your first post** button above a preview of member contributions on white. Give it a 10px radius and a reflection band above the label. The preview shows what members contribute, and the gloss points to the action.

## 2. Airline Timetable Modernism — bus schedule handoff

Use **nostalgic quotation**. Keep the operator, effective dates, and “All times local” above the results at every width. The route and destination index jumps to the matching service group. A day filter narrows the results while each displayed run retains its full operating days and exceptions.

At 320px, turn each matrix row into one ruled record. Keep route and destination together on the first line, followed by labeled departure stop and time, operating days, and the exception in words. Let long names wrap. Use square edges, 1px rules, and 16px tabular departure times. Carry every column value into its record. If the wide table uses a symbol, repeat it beside its meaning on mobile.

**Fictional example**\
North Valley Transit · Effective 1–30 Nov 2026 · All times local\
**Route 14 → Millbrook Community Centre**\
Departs Pine Junction at **07:40**\
Runs Monday–Friday · † No service 26 Nov

## 3. Risograph — seed-bank intake handoff

**Observation.** In Hato Press’s *Rabbit Duck Turtle*, black and blue shapes overlap on pale stock with crisp edges. The shared paper and visible intersection make the separate ink passes legible.

**Proposed adaptation.** Use a contemporary revival. Set the form on one cream field (`#F7F0DF`), with dark ink (`#24203A`) for labels, values, and corrections, and spot pink (`#C94B72`) for short section rules and artwork. Use a bold grotesk heading, 16px system sans fields, tabular quantities, and square inputs. In each editable row, let the full seed name wrap above its edit field, then keep quantity and unit together. Separate rows with 1px rules.

**Interaction.** If a volunteer enters `0` grams, keep the row open and preserve the entry. Show “Enter a quantity greater than 0 g” directly beneath the quantity field. Associate the message with the input using `aria-describedby` and set `aria-invalid="true"`. Keep the layout still during correction.

**Image-making.** Commission an original seed cutaway as two aligned ink separations and request a composite proof. Multiply the upper layer inside an isolated header artwork container so the overlap creates a third tone and the cream shows through the openings. Keep text and controls outside the blend group.