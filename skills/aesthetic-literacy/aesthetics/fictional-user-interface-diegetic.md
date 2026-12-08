---
slug: fictional-user-interface-diegetic
label: Fictional User Interface / Diegetic Screens
family: speculative-robotics
era: late-20th-century-present screen graphics
aliases: ["FUI", "fantasy user interface", "diegetic UI", "screen graphics", "fictional interface"]
status: canonical
evidence_level: limited
related: ["high-performance-hmi", "tactical-sci-fi-utility-ui", "j-gov-futurism"]
subsets: []
---

# Fictional User Interface / Diegetic Screens

## Scope

A diegetic interface belongs to someone or something inside the fiction. A character inspects a bench display, pilots through cockpit glass, or reads the world through a fictional sensor system. Fictional user interface (FUI) is a broader production term. A film or game can use both in-world graphics and viewer-facing graphics. The sample documents several production approaches, with limited coverage outside English-language films and games from 2013–2020.

## 7-Dimension Profile

**Palette**: Choose contrast and accents for the instrument, environment and information. The Martian arm computer uses white and orange on black. In Other Waters puts yellow graphics on a luminous green map.

**Type**: Match the reading distance and job. Short identifiers can align across a comparator. Dense diagnostics make sense only where someone needs them. Give the primary result space and legible typography.

**Texture**: Use an optical or material effect when it explains the medium, such as softness inside a projected lens. A clean panel, matte paperlike display or dark glass all suit different fictional equipment.

**Shape**: Give diagrams a referent. A frame delimits a reader, a circle delimits its optical field, and a map marker identifies a place or sample.

**Motion**: Make a change follow an action or new reading. Keep just enough fixed context to identify what changed. Exact timing in an edited reel describes that edit. Set web timing according to the task.

**Spatial**: Tie information to a device, viewpoint or fictional sensing system. A flat screen can still be diegetic when it is the character’s means of seeing the world.

**Cultural markers**: Film art departments, screen-graphics studios and game developers design fictional tools around the story. Territory Studio’s optical reader and Misfits Attic’s remote drone console apply that principle in different media.

## Non-Negotiables

**Non-negotiables**: Give the display a world, a user and a job. A frame and near-by controls establish where a result belongs. The state change should make sense as something that device would report. In Territory Studio’s Blade Runner 2049 morgue clip, the monitor housing stays in view while shapes resolve within its circular optical field. Dense type, reticles, glow and holograms are optional.

## Connotation

**Connotation**: The relationship between equipment and its operator can suggest a familiar working routine, a resource constraint or a technology available only to one institution.

## Frontend / UI Guidance

For a fictional archive reader, keep the bench label and enclosure fixed. Selecting a collection tray changes its record in the inset readout. In the sample task, find which tray needs review before filing. The reader should expose its ID, disposition and reason together. The design fails if someone can see a scan effect but cannot determine which tray or record needs review.

Use native controls, visible focus and labels that wrap. Stack the selector and readout as a unit at narrow widths. Let the current result settle immediately and remain available until another choice replaces it. An optional change in secondary artwork should add no delay or motion dependency. The worked proof uses stillness throughout.

## Related / Subsets

On the archive brief, a tactical HUD version can place the selected item and an objective on a persistent viewport layer. The diegetic version puts the same information into the reader or gives a credible account of its projection from a fictional sensor. A cockpit HUD can itself be diegetic. Compare the Bubbleship glass in Oblivion with the promotional headlines over In Other Waters.

A high-performance HMI treatment would prioritize reliable interpretation and real operator validation. It can look similar to a fictional device. Use the device framing for the story and keep the web task independently readable. J-Gov Futurism supplies a specific bureaucratic setting when the institutional voice matters.

## CSS Translation

Use a parent enclosure for the fictional instrument and a nested panel for its result. Prefer ordinary layout and real text. The archive example uses a semantic fieldset, named regions and native radio state. The selected control updates the visible readout through CSS. The illustration can be hidden.

## Typography / Fonts

Test a short equipment ID beside the longest plausible collection label. Keep compact register type for equipment captions and choose a readable face with script coverage for the actual task. Keep each status with its ID when text wraps.

## Cultural / Ethical Notes

Credit screen-graphics contributors alongside the production. Build a device with original controls, graphics and setting. If a product uses a fictional instrument to present a real choice, use literal wording for that choice and its consequence.

## Anti-Patterns

- Add a scan effect to a screen with no defined operator or task.
- Obscure the current sample or status while an effect finishes.
- Treat clip timestamps as the original instrument’s response time.
