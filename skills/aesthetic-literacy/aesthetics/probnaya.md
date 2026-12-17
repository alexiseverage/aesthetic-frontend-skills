---
slug: probnaya
label: PROBNAYA
family: digital-internet-native
era: unknown
aliases: []
status: canonical
evidence_level: limited
related: [swiss-international, xlyk, high-performance-hmi, analog-test-instruments]
subsets: []
---

# PROBNAYA

origin: [probnaya.work](https://probnaya.work/)

An independent computational laboratory. A pen crosses a sheet. By the time it comes round again, the first line has almost gone.

## Scope

Give a question a working figure. Beside it, keep a record of what happened. The figure can be a drawing, a line of type, a column of times or a single changing interval. Put the person using it in a position to test something.

This works especially well for an archive, an editor, a product under development or a small application with one consequential operation. Before choosing the look, finish the sentence “When I change ___ I can see ___ happen to ___.” If the last blank is always “the background”, look again at the task.

## 7-Dimension Profile

**Palette**: Cold paper `#EFF0F2`, carbon `#16181C`, reading ink `#3B3E45`, fine division `#D2D5DA` and a particularly definite blue `#2233CC`. A blue square in the header, the tip of a line and the one action that takes you outside the page can be the entire allocation of colour. On a cover, give the same blue a whole plane. Reverse the lettering and hairlines together. Leave the adjacent register on paper. The boundary does the work of a frame.

**Type**: A tight grotesque names the thing. A lighter, conversational cut asks a question. Small, widely tracked mono caps locate the speaker, figure, unit, state and date. Set a compact number or ordinary word as large as a masthead. Place a revision the size of a footnote on its baseline, across a considerable gap. Keep the lowercase x in a hexadecimal identifier. The shape of the identifier matters.

**Texture**: The paper is flat. Texture appears wherever a process has spent time. Several faint passes darken a crossing. Parallel sweeps grow into a corrugated band. A row of short rules begins to resemble writing. Preserve clear intervals between strokes at intended scale. Thin the marks before shrinking them into a grey patch. Reserve gloss, ribs and moving highlights for an object whose reading depends on its angle.

**Shape**: Use open rectangles and straight rules with square ends. A tiny solid square locates the current entry. An equally small hollow one travels at the pen. Repeat a dash as an actual interval in a word, a duration in a record or the distance between two readings. Give curvature to the phenomenon. Let a loop travel through a right angle made by a ruler and a figure caption.

**Motion**: One process keeps time. The pen can coast past the pointer, a raster can arrive one row at a time, or a line can break when the input stops. A change of mode immediately changes the legend. Let its effect on the figure take longer. A document can remain perfectly still after the last mark. On reduced motion, retain a readable result and make every significant position directly selectable.

**Spatial**: Alternate an expansive drawing surface with the close reading of a register. Let the trace reach a page edge while the heading and details hold an inset. The title can sit low on the left, opposite a small caption on the right, leaving most of the upper half unclaimed. On an inner page, put the identifier high and let the figure spread underneath. Use the same inset for the facts below. Crossing one strong rule should feel like moving from watching to reading.

**Cultural markers**: A question, a figure number, a working name, a condition, the date of a reading. An object may be proposed. An observation may arrive from outside. A single line in the margin can tell us either.

## Non-Negotiables

**Non-negotiables**:

- Let one variable connect a visible mark to a specific reading or action. Keep the connection legible with motion stopped.
- Set an unusually large, close-set name against precise, widely spaced marginal type. Keep an ordinary sentence available between those extremes.
- Leave enough clear paper to see the first mark arrive. Use the rules of the register to pick up its axes or edges.
- Give the active ink a consistent job across figure, position and control. Reserve broad reversals for a change in how the page is read.

## Connotation

**Mode:** authentic.

There is time to watch an instrument settle. Some questions occupy a single sheet. Others leave a machine running.

## Related / Subsets

- `swiss-international` can give a concert programme its order through alignment and scale. Here a bar beside each title could run for the length of the piece and leave a gap for the interval.
- `xlyk` surrounds a return with several channels of evidence. Here the return might be a single bend in a very long line.
- `high-performance-hmi` prioritises operational status and exception handling. Keep its safety conventions wherever an operator depends on them. Use this treatment for a separate exploratory reading.
- `analog-test-instruments` gives controls physical travel and a housing. Here the scale can be the very edge of the document.

## Frontend / UI Guidance

### Compose the first and second readings

1. Choose a base unit of 6px. At a wide width use a 48–54px masthead, 24–30px outer insets and an extra 12px beside a scale. Put a short name at the left. Align a joined current-location and index button to the right. Use a 7px square and a shared 1px divider. Leave the interval between them empty.
2. Give the field at least half the first view. A 12px strip of ticks along one or two edges is enough. If the axes have units, derive pitch from the domain. Keep full graph paper for an empty input bed or a real matrix. A crosshair should intersect the computed point even when it lags behind the mouse.
3. Anchor a two-line identifier to one corner. Split at a meaningful joint. Draw a short horizontal bar about 0.34em long and 0.06em thick at optical mid-height. Avoid breaking a version number or forcing every word into two lines.
4. Set the figure number and subject against a condition such as “Pass 03 / 12”. Put the values on opposite edges of the same line. Under a dark hairline, give a question two fifths of the measure, a definition list another two fifths and the exit the remainder. A longer article can use a narrow side index and 55–68 characters of body measure.
5. At tablet width, drop the descriptive masthead first. At phone width, keep a short location and the action, 16–20px insets and one ruler. Move coordinates to the caption if they would cover the trace. Stack the figure, its controls, then the register. Keep paired choices together with at least 44px touch height. Let captions wrap and let the field acquire height at enlarged text sizes.

### Make an instrument

- **Pick a mapping.** For an activity list, give each job a lane. Elapsed time determines horizontal length, a handoff changes lane, and a wait leaves a gap. Keep the old path at lower contrast. A sample without timestamps needs a different mapping, such as one equal step per event.
- **Pace it.** As a starting point, take 5–9 seconds to cross the sheet. Advance by elapsed seconds, cap a resumed frame at 50ms and interpolate intermediate points on tight turns. Fade history by elapsed age. For a decaying drawing, sum two sines per axis with slightly different periods, attenuate each separately, then hold the terminal point before clearing. For a document, stop at the last record.
- **Let the hand interrupt.** Map pointer coordinates through the figure’s current bounding box. Ease towards a target using `1 - exp(-dt / 0.12)` with seconds as the unit. Preserve the distance between the pointer and the pen. Use a click or tap to hold, arrow keys to step and a named control to resume. Never require a hover to retain a reading. Avoid capturing vertical page scroll.
- **Choose the medium.** Use SVG for short paths, axis marks and a print. For a dense raster, cache the static strokes and draw the active section separately. Size a canvas for its CSS box and cap the backing scale at two. Redraw on resize, suspend work offscreen and discard old animation frames on unmount. A position readout can update visually each frame. Announce only deliberate changes and held values.
- **Start honestly.** A first point, an empty ruled lane or a labelled last reading can precede the result. Give an unavailable source a plain sentence in the same slot and keep recovery beside it. A simulated feed needs a visible designation. Never substitute random movement for an absent reading.

## Information Structure / Interaction

**Source observation**: In [Instruments](https://probnaya.work/instruments) opening 057 leaves its row in the list. A blue edge runs down the inset. The small drawing starts there. In [Intake](https://probnaya.work/intake) writing a question disturbs a horizontal trace above the fields. The question remains ordinary editable text.

**Proposed adaptation**: In a library index, expand a title into the space directly below it. Draw a mark per chapter, spaced by page count. A focused chapter reveals its page range and a reading link. Keep the title, expanded state and return position through sorting. For a submission form, show actual remaining space as a vanishing length. Keep a numeric count and field error next to the text. The form still works without the line.

- **Index**. Open a numbered list within the existing frame. Invert the trigger and replace its verb with Close. Make the rest of the surface inert if covered. Return focus on Escape. Use a light wash and underline on hover, a distinct outline on focus, and an explicit current label plus mark for selection.
- **Comparison**. Join two square-ended choices with one border. Switch the noun in the caption, keep the selected sample and change only the representation. Show a disabled action in reading ink with the condition for enabling it.
- **Reader**. For a collection of letters, align a date and a tiny diagram of paragraph lengths in the left margin of each sheet. Open the date onto that letter alone. At narrow widths move the diagram over the text. Preserve a literal transcript.
- **Product**. Show one consequence of an adjustment at actual size, repeat it at thumbnail scale in the index and let the saved file retain the selected setting. Print its unit and revision with it. A quiet confirmation on the same line as the action is enough.

## Image-Making / Art Direction

**Source observation**: The [lenticular study](https://probnaya.work/objects/001) couples a moving highlight, a reversal of lettering and a signed angle. [057](https://probnaya.work/instrument-057) occupies a similarly open field with a succession of fine horizontal marks. A photograph is optional in either layout.

**Proposed adaptation**: For a material archive, photograph one specimen square to the lens under a low side light. Keep a margin all around it. Pair the image with a transverse cut drawn from its brightness. Give both the same moving index. Label the cut as light intensity. An uncalibrated image cannot establish physical depth. Avoid a full-bleed landscape behind the controls.

## CSS Translation

```css
.sheet {
  --paper: #eff0f2;
  --ink: #16181c;
  --active: #2233cc;
  --rule: #d2d5da;
  background: var(--paper);
  color: var(--ink);
  container-type: inline-size;
  font: 400 1rem/1.48 Archivo, Helvetica, sans-serif;
}
.sheet .name {
  font: 600 clamp(3rem, 10cqi, 8.625rem)/.92 Archivo, Helvetica, sans-serif;
  letter-spacing: -.035em;
}
.sheet .locator {
  font: 450 .6875rem/1.5 "Geist Mono", ui-monospace, monospace;
  letter-spacing: .12em;
  font-variant-numeric: tabular-nums;
  text-transform: uppercase;
}
.sheet .scale {
  block-size: 12px;
  background: repeating-linear-gradient(90deg, var(--rule) 0 1px, transparent 1px 12px);
  border-block-end: 1px solid var(--rule);
}
.sheet :focus-visible { outline: 2px solid currentColor; outline-offset: 3px; }
@media (prefers-reduced-motion: reduce) {
  .sheet .pen, .sheet .plate { animation: none; transition: none; }
}
```

Keep radii and shadows at zero. Use a solid ink rule for interactive boundaries. Keep faint rules decorative. In dark surroundings preserve the sheet as a lit area, or reverse complete regions, with paper for labels and an outlined position mark. Check contrast again on the reversed plane. Stop the drawing loop in script when motion is reduced.

## Typography / Fonts

Archivo and Geist Mono are the laboratory’s declared pair. Use a medium or semibold cut at display size, a regular face at 16–19px for reading and 10–12px mono for short locators. Reserve the smallest size for secondary detail. A question can run at 24–44px with a line height near 1.08. Try “When did the second reading begin?” before fitting the shorter labels. For longer translations, move the action to the next line before reducing the text. Choose local script equivalents with open counters and distinct digits, omit tracking on connected scripts and preserve case in names and input.

## Cultural / Ethical Notes

Keep a contributor’s words with their credit. Give a proposal, a simulation and a measured result their own names. Use an original register and issue numbers for new work.

## Anti-Patterns

- A permanently busy grid obscures the moment a trace begins. Remove every line that measures nothing.
- A giant heading followed by interchangeable cards loses the scale change. Continue the figure’s baseline into a working row.
- A terminal font everywhere flattens the difference between a question and its designation.
- Motion behind unrelated text, a cursor that chases without reading anything, or a loading performance after the data is ready makes time meaningless.
- A blue wash on every selection exhausts the active ink. Try a single square and a changed verb first.
