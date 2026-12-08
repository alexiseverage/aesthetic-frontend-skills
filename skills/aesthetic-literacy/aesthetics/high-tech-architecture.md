---
slug: "high-tech-architecture"
label: "High-Tech Architecture / Structural Expressionism"
family: "historical-design-movements"
era: "1970s–1990s late modern architecture"
aliases: ["Structural Expressionism", "High-tech architecture", "Hi-tech architecture"]
status: "canonical"
evidence_level: "standard"
related: ["cyberpunk", "brutalism"]
subsets: []
---

# High-Tech Architecture / Structural Expressionism

## Scope

High-Tech architecture makes the relationship between the building's structure, occupied spaces and services visible in its form. At Centre Pompidou in Paris, a glazed escalator climbs across the plaza-side frame while ductwork is grouped on the opposite face. At Lloyd's in London, the external lift and service towers stand apart from the galleries around the underwriting room. The arrangement tells visitors what carries, serves or connects the main space.

Foster Associates' Sainsbury Centre in Norwich is a quieter example. The main volume stays open because servicing is in the depth of its shell and basement. Set-back glazing reveals the frame at the ends. Treat the visible distinction between assembly, service and use as the transferable idea.

## 7-Dimension Profile

**Palette**: White and grey members make a quiet frame. Pompidou uses distinct hues for services, Fleetguard's red identifies its structural masts, and Lloyd's distinguishes parts largely through material and profile. Choose accent roles for the individual interface and repeat each role as text.

**Type**: Use a readable sans serif and clear hierarchy for spaces, services and state. Compact keys may distinguish repeated bays. The period examples establish no shared display typeface.

**Texture**: Use joints, panel seams, ribs or a change of surface to mark an actual boundary. Glazing, concrete, sheet cladding and fabric all appear in the source work. On screen a single rule can do the work of a seam.

**Shape**: Use repeated bays and one recognizable connection where a working part joins the frame. A route can cross a band or branch at a joint. Rounded ducts or truss sections are useful where their geometry communicates a role.

**Motion**: Architectural circulation can be visible at rest. Settle route selections immediately and preserve the same outcome under reduced motion. Any animation is a contemporary choice.

**Spatial**: Distinguish a stable frame, shared services and the stations they serve. Leave the working area quiet enough to read. Use an edge rail, a middle spine or a compact labeled section according to the dependency.

**Cultural markers**: Late-modern collaboration across architecture, engineering and fabrication. Credit project teams and the museum, workplace, transit or domestic context that shaped their decisions. Keep public access and institutional claims specific to the work.

## Non-Negotiables

**Non-negotiables**: Use a stable arrangement to identify which parts change. Tie every expressed service path, seam or joint to a real relationship. Keep that relationship readable in words and document order without relying on imagery, color recognition or motion.

## Connotation

**Mode**: Contemporary revival. Use when a page should convey how a shared system is put together and where a local change takes effect. The civic invitation of the Pompidou piazza and the trading continuity of Lloyd's came from different briefs. A project credit or case note can explain which logic guided the interface.

## Related / Subsets

On a media-room status brief, a Brutalist treatment can give each station a heavy, deeply inset panel and use the massing of the panels to establish hierarchy. High-Tech draws attention to which stations share a service, with a legible join between service and served spaces. Westminster Underground Station combines heavy concrete with visibly separate struts, bridges and escalators, so concrete by itself will not settle the comparison. High-Performance HMI foregrounds abnormal state and operator decisions on the same brief. Cyberpunk uses exposed infrastructure to establish a particular social world. None of these visual approaches inherently requires a dark palette.

## Frontend / UI Guidance

A library staff member needs to tell visitors what still works when scan sharing is paused. Keep audio playback independent and mark local editing and local scanning as available under the affected stations. Show one service heading connected to the stations that use it, following the way the plant, circulation and working bays can be distinguished in the Inmos sectional perspective.

## Information Structure / Interaction

**Source observation**: At Inmos, an extendable spine concentrates service and circulation alongside long working wings. In the sectional perspective, color and placement distinguish the plant and distribution runs from the slender roof structure and usable spaces.

**Proposed adaptation**: For the library register, pair each named service rail with its station rows. Selecting a service emphasizes the rail and writes “On selected service” by every station it serves. Keep row order and availability stable while switching selection. Use native radio controls and a distinct keyboard focus indicator. At narrow widths stack service heading, state and stations together. The design fails if switching to audio makes the unrelated scanning pause disappear, or if a reader takes a paused shared service to mean the whole station is closed.

## CSS Translation

- Starter values for this brief: an opaque `#fdfdfb` working surface, `#152528` ink and `#5c6b6f` seams. Try `#174d80` for scan sharing and `#20604d` for audio playback with distinct text labels and single versus double rules. These colors are design proposals.
- Use `grid-template-columns: minmax(10rem, 1fr) minmax(0, 2fr)` for service and destination where width allows. Switch to a single column without changing document order when the station name needs the space. Keep rule ends inside the section they identify.
- Position no explanatory or emergency text in a background image or CSS-generated content. Preserve a native selected state and immediate text result. Set no motion by default.

## Typography / Fonts

System sans is sufficient. Let the service heading establish the context with a stronger weight than status or notes. Allow “Large-print and oversize image scan station” to wrap next to its status in larger type. Use the platform's script-appropriate sans fallback when localizing names.

## Cultural / Ethical Notes

The architecture draws on work by named engineers, fabricators, designers and clients. Preserve those roles when documenting a reference. Use fictional noncritical services for demonstrations and label the scenario as such. Copying a building's exact elevation or inventing safety guidance adds no information to this task.

## Anti-Patterns

- Unlabeled pipes or diagonal braces as a backdrop.
- Assigning Pompidou's service colors to every project or using status color as the sole key.
- Moving an entire panel for a local state change, or dropping unchanged stations from view.
- Treating aircraft or ship imagery as evidence of how a building was constructed.
