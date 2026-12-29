---
slug: cpu-flame-graphs
label: CPU Flame Graphs
family: technical-institutional
era: 2010s–present
aliases: ["Sampled CPU flame graphs"]
status: canonical
evidence_level: standard
related: ["logic-waveform-viewers", "high-performance-hmi"]
subsets: []
---

# CPU Flame Graphs

## Scope

CPU stack samples are aggregated by calling context. Frame width encodes inclusive sample count and height above the root encodes stack depth. [Research profile](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/cpu-flame-graphs.md)

## 7-Dimension Profile

**Palette**: Use a limited warm family or meaningful language colors. The most saturated frame need not be the widest.

**Type**: Place function labels inside frames and supply full names in a separate readout for narrow rectangles.

**Texture**: Flat abutting colored rectangles reveal a skyline of shelves, plateaus and slender towers.

**Shape**: A child fits within its parent's horizontal extent. Self samples can leave part of a parent uncovered.

**Motion**: User-directed zoom expands a subtree. Search can mark multiple depths while counting matching samples once.

**Spatial**: Group the same call path horizontally and grow deeper frames upward. Horizontal placement does not encode elapsed time.

**Cultural markers**: Report the sampling unit, total count and denominator used for a percentage.

## Non-Negotiables

**Non-negotiables**:

- A child fits within its parent's horizontal extent. Self samples can leave part of a parent uncovered.
- Group the same call path horizontally and grow deeper frames upward. Horizontal placement does not encode elapsed time.

## Connotation

**Mode:** contemporary revival.

Inspect sampled image export, zoom into a hot subtree and search for shared calls.

## Related / Subsets

[Logic Waveform Viewers](logic-waveform-viewers.md) [High Performance Hmi](high-performance-hmi.md) share aspects of the working surface. Adding inclusive ancestor and child counts inflates search results; a time axis would imply a different chart.

## Frontend / UI Guidance

Inspect sampled image export, zoom into a hot subtree and search for shared calls. User-directed zoom expands a subtree. Search can mark multiple depths while counting matching samples once. On narrow screens preserve the relationship between labels and active values. Provide a keyboard path to the same operation.

## CSS Translation

Use a limited warm family or meaningful language colors. The most saturated frame need not be the widest. Flat abutting colored rectangles reveal a skyline of shelves, plateaus and slender towers. Use tabular figures for changing values and a visible focus outline independent of selection.

## Typography / Fonts

Place function labels inside frames and supply full names in a separate readout for narrow rectangles.

## Cultural / Ethical Notes

Report the sampling unit, total count and denominator used for a percentage. Identify invented data and use original names for the application.

## Anti-Patterns

Adding inclusive ancestor and child counts inflates search results; a time axis would imply a different chart.
