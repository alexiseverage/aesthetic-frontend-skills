---
slug: logic-waveform-viewers
label: Logic Waveform Viewers
family: technical-institutional
era: Digital logic analysis and simulation to the present
aliases: ["Digital timing waveform viewers"]
status: canonical
source_forms: ["Software interface"]
interface_tasks: ["Compare values"]
evidence_level: standard
related: ["analog-test-instruments", "cpu-flame-graphs"]
subsets: []
---

# Logic Waveform Viewers

## Scope

Sampled digital signals share a time axis. A cursor intersects every lane at one instant so the reader can compare data, enable and clock transitions. [Research profile](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/logic-waveform-viewers.md)

## 7-Dimension Profile

**Palette**: Use distinguishable signal strokes and independently identified cursors. Preserve high and low levels in position.

**Type**: Set stable lane labels beside each signal. Use aligned numerical timestamps, units and textual values.

**Texture**: A fine ruled timing field sits underneath crisp square edges and horizontal held levels.

**Shape**: Each change of level is a vertical edge. Multibit words can occupy a labeled horizontal band.

**Motion**: Scrub or step between edges on a stored capture; the traces stay fixed while the cursor moves.

**Spatial**: Keep the ruler aligned across every lane, and read a time difference directly between two markers.

**Cultural markers**: Name the captured signals, label elapsed time with its unit, and write out decoded bus values where available. Preserve a reported unknown state as distinct from low.

## Non-Negotiables

**Non-negotiables**: Give every signal the same horizontal time scale. An edge shows when that signal changes, a horizontal run shows how long the state holds, and a cursor across the stack lets the reader recover all values at one instant.

## Connotation

**Mode:** contemporary revival.

The viewer invites someone to test a timing hypothesis against a recording. Use the operator's signal names, state the time unit, and let an idle interval occupy its full span. A quiet lane can be the evidence that answers the question.

## Related / Subsets

Ask “Do you need to read the magnitude of a measurement, or see which discrete states coincided?” A scale, reading and unit suggest [Analog Test Instruments](analog-test-instruments.md). Aligned edges and a common inspection instant suggest Logic Waveform Viewers. [CPU Flame Graphs](cpu-flame-graphs.md) also use horizontal spans, but their stacked frames describe calls and their widths can represent aggregate cost.

## Frontend / UI Guidance

For a narrow caption-quality review screen, put “Speech present” and “Captions visible” on two lanes. Give the trace area a single horizontal viewport. Zooming into the end of a phrase changes the window for both lanes together. Keep the names and selected values readable outside that viewport so an editor can see whether captions outlast the speech.

## Information Structure / Interaction

**Source observation**: The Surfer AXI testbench image shows two labeled markers spanning the signal rows beside name/value columns. The GTKWave simulation also places values next to signal names while vertical markers cross the traces. Their alignment lets the reader inspect simultaneous states on the recorded timeline.

**Proposed adaptation**: Offer a cursor that can move by pointer or by a “Next transition” button. Stepping chooses the next timestamp at which any displayed signal changes. At that timestamp update the shared marker, its time label and every lane's readout together. A lane with no edge there keeps its value. Leave the recorded edges in place.

## CSS Translation

Put the ruler, trace edges and cursor in one plot coordinate system. Give the trace strokes and cursor distinct line treatments. Keep keyboard focus on the stepping control visible independently of the marker in the plot.

## Typography / Fonts

Reserve enough width for the longest state label so changing “Off” to “Unknown” cannot shift the plot origin. Use tabular digits for timestamps and a monospace face for bus words when operators compare them bit by bit. Keep the unit next to the ruler or readout through zoom changes.

## Cultural / Ethical Notes

Label fictional captures and show the sample interval when timing precision matters. Use operators' terms to distinguish a reported state, a decoded value and a missing sample.

## Anti-Patterns

Smoothing edges invents intermediate levels. Stretching a quiet lane to fill its panel puts simultaneous events at different horizontal positions.
