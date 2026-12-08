---
slug: classic-ray-traced-cgi
label: Classic Ray-Traced CGI
first_researched: "2026-11-08"
last_updated: "2026-12-08"
source: "Attributed museum, practitioner, publisher and primary maker sources"
image_count: 31
evidence_level: standard
new_aesthetic: false
---

# Classic Ray-Traced CGI

## Current Synthesis — 2026-12-08

In Marco Lucini’s [*1750 View*](#1750-view), a single view contains tinted vessels, grain and three framed mirrors. Repeated image edges and shapes make a mirror distinguishable from a tinted vessel. Tor Olav Kristensen’s [*Lonely Sphere*](#lonely-sphere), an exception to the saturated showroom variant, separates a matte sphere from finely ridged terrain through silhouette, surface and light in a mostly gray composition. The 31-work audit is concentrated in competition stills: 30 come from five top-listed IRTC rounds in 1996–1997. Neither the stills nor this selection establish a historical orbit, a camera path or a lighting recipe.

For an original finish comparison, hold form and camera constant, then share a lamp across both samples. Let reflected forms, highlight spread and grain distinguish the finishes. A modern photorealistic catalog render might use a different flattering light for each object. A useful comparison must let visitors attribute differences to the displayed materials. The [kiln finish bench](../../tests/workflow-pilot/raytrace-bench/index.html) makes glare visible with one joint view per lamp and supports both lamp positions in the low-resource view.

## Work and Claim Record (v1)

The optional record uses [the existing media ledger](../media-audits/classic-ray-traced-cgi.json) and the [copyable work and claim template](../../docs/templates/work-and-claim-record.md).

### 1750 View

- **Work ID:** `classic-ray-traced-cgi-028`. Marco Lucini, artist. Digital still submitted to the January–February 1997 Internet Ray Tracing Competition round, *Glass*. The results identify the artist, title and round. Production location is unrecorded. [Competition record](https://www.irtc.org/stills/1997-02-28.html)
- **Inspected view:** `classic-ray-traced-cgi-028`, full 800 × 600 entry image, inspected 2026-11-08. Trace the repeated reflected shapes in the mirrors, the tinted vessels in front of them and the broader surface grain nearby. [Inspected still](https://www.irtc.org/ftp/pub/stills/1997-02-28/1750view.jpg)
- **Handling:** Link and analyze. The contest is the host. No reproduction grant for the image was confirmed in this review.

### Lonely Sphere

- **Work ID:** `classic-ray-traced-cgi-033`. Tor Olav Kristensen, artist and author of the construction note. Digital still, 2003, hosted by the POV-Ray Hall of Fame. Production location is unrecorded. [Hall of Fame record and maker note](https://www.povray.org/community/hof/Isosurface-Sombrero.php)
- **Inspected view:** `classic-ray-traced-cgi-033`, full 800 × 450 still, inspected 2026-11-08. Compare the matte sphere’s plain silhouette with the repeating gray ridges and blue grooves below. [Inspected still](https://www.povray.org/i/hof/Isosurface-Sombrero.jpg)
- **Handling:** Link and analyze. The Hall of Fame credits copyright to Kristensen. No reproduction grant for the image was confirmed in this review.

### Claims

| ID and basis | Claim, source and scope | Confidence and limit |
| --- | --- | --- |
| `raytrace-lucini-reflected-edges` · Observed | Repeated image edges in [*1750 View*](#1750-view) and the tint of the foreground vessels distinguish surfaces within one composition. | High for the rendered view. The still cannot determine the light rig, off-camera geometry or reflected paths. |
| `raytrace-kristensen-ridges` · Documented | Kristensen describes two isosurfaces and a noise-displaced mathematical function for the terrain of [*Lonely Sphere*](#lonely-sphere). | High for the maker’s account of the terrain. The sphere’s physical finish is not specified. |
| `raytrace-fixed-stage` · Inferred | A shared view and consistent apparent lighting explain why the finishes in [*1750 View*](#1750-view) can be read in relation to one another. Repeated reflections suggest scene features outside the immediate view. | Moderate for the interpretation. A still cannot identify hidden faces, exact material settings, lens selection or light count. |
| `raytrace-kiln-bench` · Proposed | Put matching clay forms under a shared lamp. Compare an edge or panel reflection in glazed clay to the wider highlight on unglazed clay. | The original study tests qualitative legibility in two lamp positions. It supplies no physical measurements or period shader values. |

## Optional 3D Chapter: Kiln Finish Bench

The two proposed specimens are solid spheres, each 1.76 scene units across, with no seams or joints. They touch the same plane and their centers are 2.18 units apart. Equal curvature makes the reflection on the two surfaces comparable. The grid uses 0.67-unit tiles as a relative scale reference. These are invented study proportions. The render establishes neither material thickness for a production tile nor any hidden geometry in the reference stills.

The original [scene script](../../tests/workflow-pilot/raytrace-bench/render.py) uses a perspective projection with a fixed eye at `(0, 2.38, -5.7)` aimed at `(0, 0.83, 0)`. Both specimens are shaded in the same pass. One simulated lamp provides a bright reflection card and casts shadows on the checker plane. Switch the lamp from overhead to grazing to see both finishes under the changed position. The glazed model traces a reflected ray against the card and ground and adds a concentrated specular term with exponent 90. The unglazed model uses diffuse shading, a broader specular term with exponent 8 and procedural variation at 26 inverse scene units. These are proposed shader settings for this scene. The response illustrates the difference qualitatively. Its display colors and simplified shading provide no calibration for clay, glaze or glare.

The browser presents locally prerendered 720 px views. At narrow widths it uses equivalent 320 px WebP images for both lamp positions. The low-resource budget is 80 KiB across both views, HTML and CSS, with no scripts, external requests, runtime 3D, GPU requirement or autoplay. Native radio buttons change both lamp settings and preserve keyboard operation. The captions preserve the material decision if an image fails to load. The [browser check](../../tests/workflow-pilot/check-raytrace-bench.cjs) exercises the 320 px version with scripts and GPU off, reduced motion requested and increased text size. The [paired trial](../../tests/workflow-pilot/raytrace-label.md) tests transfer to a separate observatory brief.

**Application assets.** The sphere and plane geometry, card and lamp definitions, procedural surface treatments and generated WebP stills are original to the Aesthetic Frontend Skills contributors’ kiln bench example and ship under the [repository license](../../LICENSE). No downloaded meshes, image textures, HDR environments, fonts or historical images are packaged with the bench. The historical works retain their respective artist credits and appear as links above. The benchmark assets do not enter the sample count.

## Source / Evidence Links

- [Internet Ray Tracing Competition, summer 1996](https://www.irtc.org/stills/1996-08-31.html) — Original competition images and artist-authored renderer/tool notes. Other four rounds are linked per artifact below.
- [POV-Ray Hall of Fame, Lonely Sphere](https://www.povray.org/community/hof/Isosurface-Sombrero.php) — Creator, date and mathematical construction of the additional original image.
- [Computer Graphics World, 25 Year Retrospective](https://www.cgw.com/Publications/CGW/2002/Volume-25-Issue-1-January-2002-/25-Year-Retrospective.aspx) — Published historical captions distinguish ray-traced work from other digital-art methods; small reproductions are context only and excluded from the full-media count.
- [Eric Haines, Ray Tracing News, 1988](https://graphics.stanford.edu/pub/Graphics/RTNews/html/rtnews4b.html) — Contemporary discussion of public ray tracers, technical exchange and practitioners. Text context, not a viewed-image count.

## Dimension Synthesis

The following separates direct visual observations from proposed web translation. Color descriptions and relative geometry are estimated from visual inspection; no corpus-wide numerical sampling or measured animation is claimed.

| Dimension | Synthesis / scope | Confidence and limitation |
| --- | --- | --- |
| Palette | Saturated object colors, dark blue/purple surroundings, orange gradient skies and strong light/dark separation occur frequently. Pale fog, monochrome terrain and restrained interiors are meaningful variants. Color often identifies a material or object rather than a global brand accent. | High for the inspected visual sample |
| Type | Many works contain little typography beyond a title, signature or modeled inscription. Interface chrome is not part of every render. For a materials application, use compact technical labels, tabular figures and a large plain title; do not claim a particular font as historical canon. | Low for a historical type system; proposed UI typography only |
| Texture | Marbled, veined, wood-grained, bumpy or tiled surfaces contrast smooth metal and transparent glass. Repetition and differences in procedural scale remain conspicuous. Reflections, hard highlights and refraction distinguish materials rather than providing one blanket gloss effect. | High for the inspected visual sample |
| Shape | Spheres, cylinders, toruses, planes, repeated architectural elements and more elaborate modeled subjects sit within explicit perspective. Smooth primitive surfaces can coexist with visibly faceted objects. Every region need not be rounded or chromed. | High for the inspected visual sample |
| Motion | The audited corpus is still imagery. Progressive rendering, object rotation and material changes are proposed application behaviors, not measured period animation. Keep them user-controlled and provide direct, stable reduced-motion results. | Unknown historical behavior; still composition directly observed |
| Spatial | A camera viewpoint, coherent light and a receiving ground connect objects into a scene. Cast shadows, reflections, overlaps and atmospheric layers explain depth. Impossible arrangements often retain internally consistent perspective and material response. | High for the inspected visual sample |
| Cultural markers | Artist-authored scene construction, renderer experiments, competition themes, tool notes, render times and mathematical surfaces reflect the surrounding enthusiast and research culture. The look predates and overlaps later internet nostalgia; it is not synonymous with Y2K chrome. | Medium; supporting context and variable examples |

## Direct Media Audit

**31 qualifying unique still artifacts**, individually inspected at accessible original/full-size resolution. Zero qualifying videos or interactive websites; zero generated images count as historical evidence. The 10-artifact floor and 30-artifact working target are met. Exact source, attribution, observed resolution, content hash and dimension observations are in the [linked media ledger](../media-audits/classic-ray-traced-cgi.json). Only analytical links and observations are published, not the reference files.

The broader discovery pool contained 35 image leads, including repeated views, logos, thumbnails and unresolved candidates. These are not 35 analyzed works. 31 records received full-media inspection; 0 were explicitly marked duplicate views, and 33 files were retrieved for analysis. Retrieval itself contributes zero to the qualifying count.

Thirty of the 31 qualifying works are top-listed submissions from five IRTC rounds in 1996–1997. This is substantial artist diversity but concentrated collection, period and selection bias. The additional 2003 POV-Ray work checks mathematical and low-saturation variants. Attempts to broaden to historical publication imagery produced tiny reproductions and a relative-image-link failure; neither was counted as full artwork evidence. Motion and original application UI behavior remain unknown. Ray tracing is a technique; the profile only classifies the described conspicuous geometry/material grammar, not all rendered work.

## Image Descriptions

### 003 — bucket1.jpg

Steve Gowers. [Source](https://www.irtc.org/stills/1996-08-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-08-31/bucket1.jpg). Inspected full-size at 800×600 on 2026-11-08.

Red cylindrical bucket with yellow handle contains individually patterned spiral shells; water and sand use repeated procedural-looking noise, with a hard cast shadow and localized white specular glints.

### 004 — hotenuf.jpg

Kerwin D Kanago. [Source](https://www.irtc.org/stills/1996-08-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-08-31/hotenuf.jpg). Inspected full-size at 800×600 on 2026-11-08.

A shiny yellow egg, smoky bacon, translucent marbles and metallic jacks sit on a concrete sidewalk; primitives and grass blades cast hard directional shadows. Surfaces have distinct bump/noise scales.

### 005 — msnd.jpg

Bob Belas. [Source](https://www.irtc.org/stills/1996-08-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-08-31/msnd.jpg). Inspected full-size at 774×599 on 2026-11-08.

Translucent green fairy wings overlap a dark green modeled woodland, pond and purple sky. Layered planes, sharp silhouettes and sparse fog create theatrical artificial depth; reflective chrome is absent.

### 006 — gosum1.jpg

Gena Obukhov. [Source](https://www.irtc.org/stills/1996-08-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-08-31/gosum1.jpg). Inspected full-size at 800×600 on 2026-11-08.

A gold embossed vase supports modeled flowers against a pale embossed leaf panel and dark frame. Cutout-looking petals, surface relief and specular vase shading form a decorative still-life variant.

### 007 — fryanegg.jpg

Paul T. Dawson. [Source](https://www.irtc.org/stills/1996-08-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-08-31/fryanegg.jpg). Inspected full-size at 800×600 on 2026-11-08.

A suburban scene uses saturated blue roofs, green grass, patterned clothing and tube-like people. Simple modeling and severe texture repetition dominate; not every early render is a chrome still life.

### 008 — waysouth.jpg

Samuel J. Goldstein. [Source](https://www.irtc.org/stills/1996-08-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-08-31/waysouth.jpg). Inspected full-size at 750×545 on 2026-11-08.

Penguins and umbrellas on faceted ice are staged across dark purple water. Flat pale fog obscures the horizon; smooth rounded penguins contrast angular terrain and glossy water.

### 009 — iaclock.jpg

Ian Armstrong. [Source](https://www.irtc.org/stills/1996-06-30.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-06-30/iaclock.jpg). Inspected full-size at 800×600 on 2026-11-08.

An exposed geared clock, coils, battery and tools form a workbench still life. Golden toruses and drilled metal beams contrast wood grain and pink coil windings; point highlights articulate material differences.

### 010 — admiral.jpg

Adrian A. Baumann. [Source](https://www.irtc.org/stills/1996-06-30.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-06-30/admiral.jpg). Inspected full-size at 800×600 on 2026-11-08.

A large gold watch lies diagonally on graph paper with a pink pencil. A sharply polygonal bezel contrasts glossy curved glass, cracked leather texture and printed watch-face numerals.

### 011 — gotime3.jpg

Gena Obukhov. [Source](https://www.irtc.org/stills/1996-06-30.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-06-30/gotime3.jpg). Inspected full-size at 800×600 on 2026-11-08.

A night city with green domes, clock towers and red signs reflects in rippled water. Repeated windows and railings build depth; lit rectangles and water reflections produce artificial clarity.

### 012 — helio.jpg

Daniel L. Isdell. [Source](https://www.irtc.org/stills/1996-06-30.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-06-30/helio.jpg). Inspected full-size at 800×600 on 2026-11-08.

A brass sundial on a gray veined pedestal sits beside a white house. Crisp foliage shadows, narrow grass strips and purple flowers create scale contrasts; engraved text is geometric modeled detail.

### 013 — gotime1.jpg

Gena Obukhov. [Source](https://www.irtc.org/stills/1996-06-30.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-06-30/gotime1.jpg). Inspected full-size at 800×600 on 2026-11-08.

Floating gold hourglasses containing translucent skull forms are framed by chains, rings and faceted jewels against an orange gradient. Reflective metal, glass refraction and impossible staging are central.

### 014 — As time flies by..

Bjorn K. Nilssen. [Source](https://www.irtc.org/stills/1996-06-30.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-06-30/time2c.jpg). Inspected full-size at 800×600 on 2026-11-08.

Articulated metal wristwatches fly over a purple sea and rocky islands. Gold/silver linked bands twist into wings; hard white highlights contrast fog and noisy stone surfaces.

### 015 — amazon.jpg

George Papaioannou. [Source](https://www.irtc.org/stills/1996-10-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-10-31/amazon.jpg). Inspected full-size at 800×600 on 2026-11-08.

An underwater city of olive green cylindrical towers is inhabited by blue humanoid figures. Bubbles, spotlight cones and repeated structure produce a dense technical fantasy; low contrast is a variant limitation.

### 016 — new02k.jpg

George J Pateman. [Source](https://www.irtc.org/stills/1996-10-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-10-31/new02k.jpg). Inspected full-size at 800×600 on 2026-11-08.

A glass sphere enclosing an Earth-like marble sits on a stepped metallic plinth under monumental arches. Small hovering machines, smooth water and broad mottled stone surfaces create a symmetrical fantasy showroom.

### 017 — nebulosi.jpg

John Stevens & Jonathan Tanner. [Source](https://www.irtc.org/stills/1996-10-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-10-31/nebulosi.jpg). Inspected full-size at 800×600 on 2026-11-08.

Metallic rails and posts surround pools, a ring and an enormous goblet under purple nebulae. Marbled/checkered slabs, repeated primitive geometry and sharp specular highlights define the constructed scene.

### 018 — caravan.jpg

Thierry Arbault. [Source](https://www.irtc.org/stills/1996-10-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-10-31/caravan.jpg). Inspected full-size at 800×600 on 2026-11-08.

A traveler and pack animal cross rippled sand toward distant towers under a pale planet. Layered fog and near-monochrome tan material distinguish this atmospheric landscape from reflective object demonstrations.

### 019 — 03julyma.jpg

Michael Ashelby. [Source](https://www.irtc.org/stills/1996-10-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-10-31/03julyma.jpg). Inspected full-size at 800×470 on 2026-11-08.

A hovering spacecraft fires a bright blue beam into a modeled White House at night. Procedural hull texture, explicit light cones, warm window rectangles and white smoke create staged sci-fi drama.

### 020 — microsrg.jpg

Samuel J. Goldstein. [Source](https://www.irtc.org/stills/1996-10-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-10-31/microsrg.jpg). Inspected full-size at 800×600 on 2026-11-08.

In a red environment, articulated mechanical insects with metallic joints float past faceted amber-like rocks. Hard specular points and repeating shards contrast a flat saturated red ground.

### 021 — 'Jet-ostrich liftoff'

Xavier Manget. [Source](https://www.irtc.org/stills/1996-12-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-12-31/autr6.jpg). Inspected full-size at 800×600 on 2026-11-08.

A jet-equipped ostrich rises above other ostriches and a low-detail landscape. Chrome arms and cylinders, red upholstery, white exhaust cones and sharply cast shadows contrast noisy feathers and ground.

### 022 — The Flying Ship of Atlantis

Nathan O'Brien. [Source](https://www.irtc.org/stills/1996-12-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-12-31/13flyshp.jpg). Inspected full-size at 800×600 on 2026-11-08.

A patterned airship floats above classical buildings. Hexagonal balloon decoration, veined columns, wood grain, metallic poles and a bright star-like sun demonstrate conspicuous material variety.

### 023 — Taking Wing

Sonya Roberts. [Source](https://www.irtc.org/stills/1996-12-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-12-31/takewing.jpg). Inspected full-size at 800×600 on 2026-11-08.

Oversized insects fly between trees and woven nests. Veined transparent wings, repeated leaves, bark noise and discrete hard shadows make a densely procedural natural-world variant.

### 024 — daedalus

Samuel J. Goldstein. [Source](https://www.irtc.org/stills/1996-12-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-12-31/daedalus.jpg). Inspected full-size at 800×600 on 2026-11-08.

A winged human flies over modeled stone towers under blue haze. Repeated masonry and flag geometry, brown terrain and receding towers give fantasy architectural depth without chrome motifs.

### 025 — iaflight

Ian Armstrong. [Source](https://www.irtc.org/stills/1996-12-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-12-31/iaflight.jpg). Inspected full-size at 800×600 on 2026-11-08.

Silver biplanes populate a green airfield with simple hangars and houses. Repeated struts, colored roundels and a metallic body contrast noisy grass and hard shadows.

### 026 — FIRST LESSON

Juergen Schoner. [Source](https://www.irtc.org/stills/1996-12-31.html); [original media](https://www.irtc.org/ftp/pub/stills/1996-12-31/1st-less.jpg). Inspected full-size at 800×600 on 2026-11-08.

A shiny orange-beaked green bird figure stands on a folded paper airplane above a purple tiled surface and a book. Smooth primitives, embossed skin texture and hard shadows create an instructional cartoon still life.

### 027 — Glory

Nathan O'Brien. [Source](https://www.irtc.org/stills/1997-02-28.html); [original media](https://www.irtc.org/ftp/pub/stills/1997-02-28/13glass1.jpg). Inspected full-size at 800×600 on 2026-11-08.

A church interior uses repeated stained-glass panels, alternating stone columns and a polished floor. Crisp reflections, glowing central light and fine geometric repetitions turn light transport into the subject.

### 028 — 1750view

Marco Lucini. [Source](https://www.irtc.org/stills/1997-02-28.html); [original media](https://www.irtc.org/ftp/pub/stills/1997-02-28/1750view.jpg). Inspected full-size at 800×600 on 2026-11-08.

Glass bottles and a blue box stand before three gold-edged mirrors in a Baroque room. Repeated reflections, translucent tinted vessels and broad specular highlights contrast surface grain and mapped ceiling imagery.

### 029 — no title

N.B.. [Source](https://www.irtc.org/stills/1997-02-28.html); [original media](https://www.irtc.org/ftp/pub/stills/1997-02-28/lasi01nb.jpg). Inspected full-size at 800×600 on 2026-11-08.

A cyan glass goblet surrounded by green grasshoppers and orange flowers sits on a reflective patterned plane. Refraction distorts internal geometry; bright specular highlights and hard overlapping shadows anchor it.

### 030 — Reflections

Nathan Kopp. [Source](https://www.irtc.org/stills/1997-02-28.html); [original media](https://www.irtc.org/ftp/pub/stills/1997-02-28/nkreflct.jpg). Inspected full-size at 800×600 on 2026-11-08.

A snowy exterior window frames warm wood, a lamp and books inside. Transparent glass, overlapping snow particles, hard rectangular framing and contrasting color temperatures make a restrained narrative variant.

### 031 — Fairy Tale

Sonya Roberts. [Source](https://www.irtc.org/stills/1997-02-28.html); [original media](https://www.irtc.org/ftp/pub/stills/1997-02-28/fairytal.jpg). Inspected full-size at 800×600 on 2026-11-08.

Glass birds and tall glass lamps frame a reflective pond, trees and a dark arch. Repeated leafy branches, mottled transmissive objects and a yellow flame make a dense fairy-tale construction.

### 032 — Soda Worship

Timothy Eyring. [Source](https://www.irtc.org/stills/1997-02-28.html); [original media](https://www.irtc.org/ftp/pub/stills/1997-02-28/soda3.jpg). Inspected full-size at 640×480 on 2026-11-08.

A clear purple-tinted soda glass and straw are surrounded by small red circular figures on a shiny tiled counter. Repeated bevelled squares, transmitted shapes and bright reflections make an explicit primitive-object tableau.

### 033 — Lonely Sphere (2003)

Tor Olav Kristensen. [Source](https://www.povray.org/community/hof/Isosurface-Sombrero.php); [original media](https://www.povray.org/i/hof/Isosurface-Sombrero.jpg). Inspected full-size at 800×450 on 2026-11-08.

A small matte sphere floats above a continuous, closely ridged gray terrain, with blue crevices and pale highlights. The artist describes intersecting isosurfaces and a displaced sombrero function. This 2003 example extends the grammar into mathematical surface demonstrations without chrome or saturated color.

## Analysis

### Claim-to-artifact support

Numbers refer to the stable records above. These are support links, not claims that a trait occurs in every example.

| Claim | Supporting records / text | Assessment |
| --- | --- | --- |
| Material differentiation and conspicuous surface response | 003, 004, 009, 010, 013, 016, 022, 027, 028, 029, 032 | High across several independently authored works, renderer notes and subject types. |
| Chrome spheres are a common possibility, not a requirement | 005, 006, 008, 012, 018, 024, 025, 030, 033 | High: substantial variants contradict the narrow chrome-only stereotype. |
| Camera, ground and light organize constructed space | 003, 009, 011, 012, 016, 017, 022, 026, 027, 029 | High for visible geometry and light relationships; the precise light setup is not measured. |
| Procedural surfaces and manually built scenes have primary context | Artist .txt companions for 003–032; POV-Ray construction note for 033 | High for attributed tool statements; visual appearance alone does not prove an algorithm. |
| Typography and motion are not defining observed systems | Still corpus and accompanying text | Low confidence for any general historical font/motion claim; the interface specification is a proposed translation. |

### Translation and remaining uncertainty

The defining palette/material, shape and spatial relationships have strong direct support within this bounded sample. Type and motion must retain their stated limitations. Proposed colors, web spacing, breakpoints, animation duration and controls in the canonical entry are design decisions, not measurements recovered from static imagery. No font family is identified without metadata. Cultural narratives beyond the linked source descriptions remain outside the claim scope.

Review method: single-agent comparison of individual originals, repeated-client/product grouping, source-caption checks and mechanical ledger audit. This is not independent review or an exhaustive historical survey.

## Connections

`skeuomorphism` uses object familiarity to explain interaction; this grammar may celebrate artificial and impossible scenes. `surrealism` shares impossible staging without requiring this renderer/material vocabulary. `y2k` and `frutiger-aero` overlap chronologically or visually but contribute different typography, cultural stories and interface patterns.

## Research Updates

2026-12-08 — Added a current still-based synthesis, reviewed attribution for two works in the existing ledger and tested an original material comparison. The media audit and sample count are unchanged.

2026-11-08 — Initial profile and canonical entry drafted after the full-media audit reached its target. Retained contradictory variants and excluded weak, repeated or inaccessible examples. No copyrighted reference media, private environment paths or application implementation notes are published.
