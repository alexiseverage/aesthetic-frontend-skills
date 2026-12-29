---
slug: minitel-videotex
label: Minitel Videotex
family: digital-internet-native
era: "Early 1980s–2012 Télétel service era, with modern preservation"
aliases: ["Minitel", "Télétel Videotex", "French Videotex"]
status: canonical
evidence_level: standard
related: ["teletext", "8-bit-pixel", "bloomberg-terminal-monochrome"]
subsets: []
---

# Minitel Videotex

## Scope

French Minitel services used the Télétel videotex mode to put directories, municipal bulletins, games, shopping, and messaging into a fixed cell display. Graphics and letters come from the same arrangement of columns and rows. A page might serve as the address field, a menu, a reading screen, or a single visible step in a transaction.

## 7-Dimension Profile

**Palette**: Use a small fixed palette of hard fields, with options for a high-contrast monochrome mode or distinct saturated blocks. Let inverted video show a command, entry cell, or current selection. Set modern reading text and prompts to accessible contrast.

**Type**: Use monospaced characters of one or two effective cell widths or heights. Give important phrases more span without moving their alignment off the grid. Preserve accented French in labels, body text, and search input.

**Texture**: Keep edges whole and hard. Build diagrams and marks from separated or contiguous mosaic cells. A typeface can echo the reduced display resolution while practical information stays sharp and selectable.

**Shape**: Use straight bars, numbered cells, cropped rectangles, and stepped silhouettes. Menus and diagrams can sit alongside each other because both occupy the same character grid. Make short commands visually distinct from surrounding instructions.

**Motion**: Preserved byte streams reveal the order in which elements were painted. A current interface can replace only the changing page region, or reveal a whole group once on navigation. Skip page-drawing delays under reduced motion. Keep the entry field stable and usable while a status updates.

**Spatial**: Reference the common 40-column profile and its reserved status row. Align identifiers, inputs, and commands to common edges. A working web adaptation can wrap text into more rows as width decreases and retain the relationships rather than shrinking the whole screen.

**Cultural markers**: Télétel kiosks and micro-servers, short service names, live directories, French action labels such as Envoi and Suite, and restrained fields that invite an entry or numeric choice. Historical account prompts belong to the research evidence. Design original local demo records.

## Non-Negotiables

**Non-negotiables**: Share a visible character-grid logic across graphic and working text, reserve clear functional command cells, and support a readable entry-to-result interaction. Keep the selected page or record legible without relying on color.

## Connotation

**Mode**: Early networked public service and community publishing. Its economy can feel plain and useful or exuberant depending on which original service supplies the reference.

## Related / Subsets

Teletext shares cell geometry and an indexed page design through broadcast. Minitel uses fields and service commands to send choices, searches, and other entries back to a server. The 8-Bit / Pixel Aesthetic supplies related low-resolution shapes, with a wider history of games and computer graphics. Bloomberg Terminal Monochrome shares compact text and key-driven interaction, with a different domain, workbench structure, and keyboard grammar.

## Frontend / UI Guidance

Use a native form for a compact directory, tariff calculator, or bulletin lookup. Preserve the order from field to command to matching result. Number options consistently when presenting pages and make their labels usable on touch. Keep service commands and status in fixed roles within the information hierarchy.

## Information Structure / Interaction

**Source observation**: The preserved directory screen separates dotted name and locality fields from the command area. The Chronopost tariff page aligns two numbered options and explicitly tells the reader to submit the selected number. The Transpac calculator uses colored input bands and aligned result text.

**Proposed adaptation**: Show a fictional municipal bulletin with a small numbered index. Use a real form to accept a station code, make the same choices clickable, and keep the resulting bulletin, page index, and return command readable. Keep error recovery inside the same display.

## CSS Translation

Use monospaced type, shared size and spacing tokens, rectangular borders, and a compact input with an unambiguous focus style. Build an original stepped mark with CSS or authored geometries. Use the grid to express the visual relationship of labels, prompts, choices, and results. Make result text and controls reflow and keep status available to assistive technology.

## Typography / Fonts

Use a readable monospace such as IBM Plex Mono or a system monospace. A low-resolution display alphabet or a mosaic wordmark can take one large role. Keep smaller explanatory copy and input text in a font with reliable French coverage.

## Cultural / Ethical Notes

The infrastructure combined public service and paid private kiosks. Study who made each service and what it enabled. Use fictional results in a demonstration, credit original designers and archives when known, and omit historical personal records from public examples.

## Anti-Patterns

Glowing green text alone reads as a generic terminal. Fake scanlines across labels weaken the cell boundaries. A decorative form or a button that ignores the typed choice misses the two-way interaction. Avoid false wait states and needless flashing.

[Research profile and inspected works](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/minitel-videotex.md)
