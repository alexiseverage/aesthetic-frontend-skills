---
slug: "new-objectivity"
label: "New Objectivity / Neue Sachlichkeit"
family: "historical-design-movements"
era: "c. 1919–1933 (Weimar Germany)"
aliases: ["Neue Sachlichkeit", "New Objectivity", "Verism"]
status: "canonical"
evidence_level: "standard"
related: ["die-neue-typographie", "wartime-propaganda", "constructivism"]
subsets: []
---

# New Objectivity / Neue Sachlichkeit

Weimar-era realism that makes ordinary objects, people and institutions available for scrutiny through selection, exact description and deliberate placement. In George Grosz’s *Grey Day*, the line of the brickwork and the foreground official’s ribbon and briefcase organize a critical comparison. In Alexander Kanoldt’s *Still Life I*, equally precise edges separate pots, a brush and a red book in a quiet domestic arrangement. [Research and attributed views](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/c5216bea34aa84bb7ae864aebdcff985cd7b3e26/knowledge/aesthetics/new-objectivity.md)

## Scope

Gustav Friedrich Hartlaub used *Neue Sachlichkeit* for a 1925 Mannheim exhibition of German painting since Expressionism. His grouping included Georg Schrimpf’s quieter, classicizing tendency as well as the socially caustic Verism of Grosz and Otto Dix. Keep **Verism** as a discovery term for the satirical branch. Later museum accounts compare painting with closely related photography, including the precise studies of objects and industry by Albert Renger-Patzsch and Aenne Biermann. [Kunsthalle Mannheim](https://www.kuma.art/sites/default/files/2024-04/Broschuere_Neue_Sachlichkeit_EN_20240403_blaettern_1.pdf#page=3)

## 7-Dimension Profile

**Palette**: Use contrast to separate observed features from their ground. Green and brick in Kanoldt and Grosz coexist with Schrimpf’s turquoise clothing and Zernack’s vivid red interior. Restrained neutrals are one useful option.

**Type**: Keep objects, labels and provenance in a clear hierarchy. Contemporary captions and measurements are interface choices. Karl Bertsch’s 1925 exhibition poster shows one piece of period lettering, with condensed capitals in green panels alongside curved venue text.

**Texture**: Preserve meaningful differences between surfaces, such as reflections on glass or exposed graphite hatching. Reproduction tint, paint aging and simulated paper have different causes.

**Shape**: Distinguish forms by their actual joins, profiles and overlaps. Straight architectural frames and rounded vessels can work together. A Verist composition can exaggerate proportions while keeping the selected details sharp.

**Motion**: A still comparison keeps each candidate easy to inspect. When someone reveals evidence, change its visibility in place and retain the position of the caption and the focused control.

**Spatial**: Stage a subject against enough of its surroundings to read the relation. *Grey Day* uses distance and a boundary to build a social contrast. Schrimpf’s *Railway Crossing* uses the span, signal and converging tracks to locate a small detail in a clearly receding scene.

**Cultural markers**: Weimar Germany, Hartlaub’s 1925 Kunsthalle Mannheim exhibition, postwar urban life, domestic objects, transport, industrialization, portraiture and social critique. The specific subject and its setting carry the historical reference.

## Non-Negotiables

**Non-negotiables**:

- Keep the material, setting or evidence that gives the subject meaning close enough to inspect with it.
- Give precision a purpose. A small detail should identify a subject, distinguish similar candidates or qualify a claim.
- Name the Weimar sources and the chosen emphasis when presenting the result as a revival. Use satire only if the task calls for a critical juxtaposition and the target of criticism is clear.

## Connotation

**Mode:** contemporary revival, with a choice between quiet observation and critical juxtaposition.

An object intake, documentary essay or exhibition record can invite a second look at an unremarkable detail. A socially critical treatment uses the frame and its absences to ask who benefits or is overlooked. Severe incident files and nostalgic noir introduce associations that can overwhelm those decisions.

## Related / Subsets

- [The New Typography](die-neue-typographie.md) organizes attention through asymmetrical reading order, type scale and typographic blocks. On an intake screen it can lead with the names and decisive measurement, with the object views subordinate. In the New Objectivity treatment, equivalent object views and corresponding captions make the comparison first.
- [Constructivism](constructivism.md) can organize machinery and evidence around a program of change through montage and directional composition. Compare the same recognizable industrial subject in Carl Grossberg’s *Berlin Power Plant under Construction*, where the foreground and fixed viewpoint keep the difference between scaffolding and finished masonry available for independent scrutiny.
- [Wartime Propaganda](wartime-propaganda.md) mobilizes symbols toward a directive. The repeated awards and emblems in Georg Scholz’s *War Veterans’ Association* become clues in a satire about the represented group.

## Frontend / UI Guidance

Pair original, equally scaled specimen views with the relevant detail, an explicit measurement and its origin. Keep a field like “not recorded” visible where the evidence is missing. Use a standard control for selection, and give the result a specific textual reason. Use crops only when readers can still locate the detail in the whole object.

## Information Structure / Interaction

**Source observation**: In *Still Life I*, the red book and pale brush pot retain distinct outlines where their forms converge. The shared surface leaves the difference visible without an isolated detail view.

**Proposed adaptation**: A fictional archive slip describes a 24 cm tray with a repair on its front rim. Draw both trays at the same visual scale and viewpoint. One repair meets the near rim and the other lies inside. Keep each repair’s position, condition note and source together. On narrow screens, stack complete specimen records in the same reading order. The same keyboard choice and textual answer must work without diagrams. The screen fails when an enlarged repair mark loses the rim that locates it or the captions lose their connection to each tray. [Original intake comparison](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/c5216bea34aa84bb7ae864aebdcff985cd7b3e26/docs/examples/new-objectivity-intake/index.html)

## CSS Translation

- A proposed starting set is dark ink `#242522`, warm ground `#efede3`, and specimen backdrop `#d9ddd2`. Use dark green `#275a50` for focus and oxide `#832e23` for the illustrated repair, with a text description of its position.
- Give both specimen frames the same proportions and repeat the label order. An `auto-fit` grid can collapse whole records to one column. Let long item names and values wrap within the record and keep the width with its unit.
- Use small borders or room around the image where a boundary helps readers locate the decisive detail. Leave visible evidence and settled states readable without any animation.

## Typography / Fonts

Proposed roles are Georgia or a readable text serif for the brief and caption, with a system sans for specimen names, metadata keys and controls. Set labels in sentence case and keep units with measurements. Reserve narrow display capitals for an application that specifically quotes a documented lettering source.

## Cultural / Ethical Notes

- Weimar artists represented the consequences of war, unequal power and some of the people most exposed to both. Describe a work’s historical point of view and give the depicted people and their circumstances care.
- For present-day scrutiny, use verifiable conditions and attribution. Aim critique at practices and institutions and provide a way to report a wrong caption or source.
- An original object study can carry the relationship. Museum reproductions linked in the research remain source references for this application.

## Anti-Patterns

- Decorating unrelated content with dossiers, distress, official emblems or a compulsory gray palette.
- Treating an exaggerated detail as a neutral measurement or reading every photograph as a political judgment.
- Making specimen views dramatic at the cost of comparable scale, useful context or readable condition notes.
