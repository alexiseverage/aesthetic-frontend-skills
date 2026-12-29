---
slug: glitch
label: Glitch / Datamosh
first_researched: "2026-07-15"
last_updated: "2026-12-29"
authoring_format: 1
source: direct creator media, artist statements and museum context; prior text synthesis retained
image_count: 30
evidence_level: standard
new_aesthetic: false
aliases: []
---

# Glitch / Datamosh

## Current Synthesis — 2026-12-29

Glitch makes a medium visible by interrupting the image it carries. In [Daniel Temkin’s pale pink print](#glitchometry-20), straight paths trail into fine colored streaks. He processed image channels as sound. In [Rosa Menkman’s format study](#a-vernacular-of-file-formats), the face resolves at a distance. Up close the eye meets rows of black and white marks. Neither work needs a failing display.

The Whitney describes [Nam June Paik’s altered television](#magnet-tv) in 1965, an electronic precedent that leaves the later name open. The [November sample](#direct-media-audit) covers only three artists. Temkin supplies 16 of 30 works and Phillip Stearns supplies all three GIFs. In his [Superfluidity](#superfluidity), water and patterned grey exchange places. A still hides that reversal. The GIF also leaves open whether any corruption depends on adjacent compressed video frames, the narrower question for datamoshing. Chrome, a generative animation, remains outside the count because movement alone cannot establish corruption.

## Work and Claim Record (v1)

Reopened two complete stills, one native GIF and the following sources on 2026-12-29. IDs follow the [November records](#individually-inspected-descriptions). The GIF was decoded frame by frame, without testing browser rendering. The museum record adds context only.

### Glitchometry 20

- **Work ID:** `gl-01`. Daniel Temkin, *Glitchometry #20*, digital C-print on Duratrans, 2012.
- **Inspected view:** `pink-paths` · Still. [Full composition](https://danieltemkin.com/Content/Glitchometry/glitchometry_20.jpg), 2000×1460.
- **Inspected view:** `channel-method` · Source text. [Temkin, project introduction and first caption](https://danieltemkin.com/Glitchometry/).
- **Handling:** Link to Temkin only. Separate photographic credit and reproduction terms unconfirmed.

### A Vernacular of File Formats

- **Work ID:** `gl-32`. Rosa Menkman, project begun in 2010.
- **Inspected view:** `bascii` · Still. [Full monochrome image](https://freight.cargo.site/t/original/i/bec3a3d0dbeea8e6f874ca6053eff2dedc31903ed645053bc6838ce1fe412f9f/Bascii.png), 2560×1440.
- **Inspected view:** `format-method` · Source text. [Menkman’s account of repeating an error](https://beyondresolution.info/A-Vernacular-of-File-Formats).
- **Handling:** Cite Menkman and link only. Reproduction terms for this particular image remain unknown.

### Superfluidity

- **Work ID:** `gl-30`. Phillip Stearns, *Year of the Glitch*, 359 of 366, 24 December 2012.
- **Inspected view:** `superfluidity-cycle` · Playable. [Native GIF](https://64.media.tumblr.com/1bc08f01d02f4c8d4d7fe64ba30fa1b4/tumblr_mfc97xB6Lm1r9uwqao1_500.gif), 500×280. FFmpeg decoded all six frames in sequence from 0 to 180 ms. ffprobe reported timestamps and frame durations.
- **Inspected view:** `day-359` · Source text. [Stearns’s project byline, caption and post date](https://yearoftheglitch.tumblr.com/post/38712577055).
- **Handling:** Link to Stearns only. No permission established to republish the animation or individual frames.

### Magnet TV

- **Work ID:** `whitney-6139`. Nam June Paik, *Magnet TV*.
- **Inspected view:** `magnet-account` · Source text. [Whitney Museum of American Art, object description](https://whitney.org/collection/works/6139).
- **Handling:** Cite the museum only. No image reuse assumed.

### Claims

| ID and basis | Claim, source and scope | Confidence and limit |
|---|---|---|
| `interference` · Documented | The Whitney describes a magnet distorting a television picture in `magnet-account`, dated 1965. | High for the object date. No claim of direct influence. |
| `processes` · Documented | In `channel-method` Temkin describes treating color channels in an audio editor. Menkman compares related errors across encodings in `format-method`. Stearns identifies a databent DV source in `day-359`. | High for artist accounts. These descriptions alone cannot reconstruct exact transformations. |
| `print` · Observed | In `pink-paths` the orange line bends at right angles above cyan and magenta streaks. The pale ground shows through them. | High for alignment. Ink and light output unmeasured. |
| `portrait` · Observed | The black eyes in `bascii` interrupt the regular pattern of short marks. The cheeks have a stepped outline. | High for the pattern. The PNG alone cannot identify the underlying character encoding. |
| `exchange` · Observed · Timed | In `superfluidity-cycle` the first frame fills with blue ripples. Pale strips on grey in frame two become grey strips over ripples in frame three. The sixth is grey throughout. | High for the decoded order of this one work. |
| `duration` · Measured · Timed | Six consecutive 30 ms frame durations in `superfluidity-cycle` sum to 180 ms. | High for file timing. Browser cadence and usable interaction timing remain separate questions. |
| `reading` · Inferred | The disruptions in `pink-paths`, `bascii` and `superfluidity-cycle` expose different ways of handling a signal while leaving enough order to recognize what changed. | Moderate for this comparison. A color offset alone cannot identify a codec or establish datamoshing. |

## Direct Media Audit

### 2026-11-12 — processes, not one cyber palette

Thirty-five full-media records yield **30 qualifying unique artifacts: 27 still works/documentations and three animated works**. The 10-item floor and 30-item target are met. Four versions are consolidated (two triangle-installation arrangements, the second Circles #9 view, and the Elegy title graphic). Chrome, by Kim Asendorf and Leander Herzog, is a deliberately excluded generative-art boundary: its actual sampled pixel animation does not prove corruption. No thumbnails, gallery grids, source-page icons or application assets count.

Qualifying source bodies are Daniel Temkin's independently titled Glitchometry works (16), Phillip Stearns's independently numbered daily studies (12, including three GIFs), and Rosa Menkman's format project plus Elegy installation (2). The corpus is concentrated in three established creator bodies, with a fourth creator collaboration used as a boundary. It is not a census of the international glitch community. Installation images and every format version of one source project count once. Related geometric motifs alone do not merge independently titled compositions with different arrangements. Original references remain analytical and are not shipped as interface decoration.

All 35 records were individually viewed at useful original resolution or actual live playback. The three short GIFs were played in a browser, sampled within their cycles and replayed in a loop for about four seconds each. Native metadata: 25×30ms, 6×30ms and 10×60ms frames respectively. These figures describe file playback, not universal web timing. One odd-height GIF was padded by a single analytical decode row for compatible MP4 playback; the original remains 500×375. No performance timing is inferred from the Menkman installation still. The photographed cassette sculpture is a material component of Elegy, not a claim to watching its unseen screen-recorded performance.

### Context and classification

- [Temkin's creator account](https://danieltemkin.com/Glitchometry/) describes simple shapes sonified through audio-editor processing of color channels, with partly unpredictable results. [Alfred's residency account](https://blog.alfred.edu/iea/2013/06/02/artist-in-residence-daniel-temkin/) independently describes his raw-data process. The [TRANSFER artist interview](https://transfergallery.com/exhibitions/2013/11/daniel-temkin/assets/GLITCHOMETRY.pdf) distinguishes unexpected input/output from a literally malfunctioning machine. These observations correct the claim that every glitch must be an actual runtime failure.
- [Stearns's project account](https://phillipstearns.wordpress.com/projects/year-of-the-glitch/) documents the year-long 2012 practice; the linked daily records identify camera rewiring, byte edits, RAM output and video databending. A still pulled from a video establishes its visible material, not the video's temporal behavior.
- [Menkman's format project](https://beyondresolution.info/A-Vernacular-of-File-Formats) makes encoding structures visible through related errors across formats. [The Collapse/Elegy account](https://beyondresolution.info/Collapse-of-PAL) connects signal obsolescence with physical and audiovisual material. The material/cultural lineage is broader than neon styling.
- [Whitney's Magnet TV record](https://whitney.org/collection/works/6139) documents Paik's 1965 altered electronic television. It is contextual precursor evidence, not an additional inspected artifact and not proof that the later glitch-art community used today's term in 1965. The old 2008 start date was too narrow for this lineage.

### Current synthesis / claim map

Read the motion row and gl-30 with the [full-cycle correction](#research-updates).

| Dimension | Observed support and exceptions | Confidence / limits |
|---|---|---|
| Palette | Pink/cream/olive/white (01,09,17,19,21–22), green/black (11,18,25), saturated multicolor (14,23,26–29), monochrome encoding (32). | High for process/source-dependent variation. Black/neon are common routes, not requirements. Exact calibrated historic hex values unmeasured. |
| Type | Encoding glyph texture (32), displaced modular title (34, duplicate project context), recognizable interface-icon remnants (20). Most abstract works have no typesetting. | Moderate for interruption/encoded surface; low for mandatory monospace or exact font attribution. Stable plain controls are an application choice. |
| Texture | Fine raster/grain/moire, stepped cells, horizontal/vertical streaking (01–31); melted cassette bodies as material translation (35). | High across creator bodies; ordinary grunge without mediated/process context remains insufficient. |
| Shape | Circles/triangles/paths survive (01–19); icons and images fragment (20–31); large calm fields remain (09,21–22). | High. Recognizable geometry need not be completely destroyed. |
| Motion | Three actually played native GIFs: abrupt substitutions (29), sparse blinking fragments (30), shifting broad fields and vertical smears (31). | High for these discrete loops, moderate for broader practice. No universal jitter/flicker/easing; video datamosh melt specifically is narrower than all glitch. |
| Spatial | Full-field pattern, isolated geometric voids, localized corruption and gallery framing (01–28,35). | High for range; proposed UI zoning and responsive behavior remain application decisions. |
| Cultural markers | Artist-described encoded media, circuit-bent cameras, format vernacular, obsolete PAL and physical cassettes. | High for the selected lineage; medium for historical/global breadth. Generic generative color movement (33) is retained as a boundary. |

### Individually inspected descriptions

- **gl-01 — Glitchometry #20 | 16" x 20" | digital c-print on Duratrans | 2012** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitchometry_20.jpg). 2000×1460, accessed 2026-11-12. Pale pink dominates rather than a black terminal ground; orange rectilinear paths step across the upper field while magenta/cyan rectangles trail downward into translucent vertical smears. Low-contrast passages coexist with concentrated banding.
- **gl-02 — Glitchometry Circles #4 | 36" x 36" | digital c-print on Duratrans | 2013** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitch_circles_4.jpg). 1280×1422, accessed 2026-11-12. Red and hot pink surround overlapping translucent circles. Yellow streaks cut horizontally through the circular silhouettes, with cyan/black shadows and softer curved echoes; corruption does not erase the underlying geometry.
- **gl-03 — Glitchometry Triangles #1 | 36" x 24" | digital c-print on Duratrans | 2013** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitch_tri_1.jpg). 1280×784, accessed 2026-11-12. Triangular silhouettes remain visible through broad horizontal magenta, teal and yellow bands. Extremely fine diagonal/horizontal interference produces moiré-like texture inside a legible large-scale geometric arrangement.
- **gl-04 — Glitchometry Triangles #3 | 36" x 36" | digital c-print on Duratrans | 2013** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitch_tri_3.jpg). 1280×1280, accessed 2026-11-12. A large pale triangle rises from a yellow/teal field interrupted by red serrated echoes and thin scan-like streaks. Strong geometric islands coexist with granular, irregular material; there is no essential code or terminal text.
- **gl-05 — Glitchometry Diptych (Triangles 1 and 3) | 36" x 24" and 36" x 36" | digital c-print on Duratrans | 2013** (excluded version/boundary); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/diptych.jpg). 1074×1920, accessed 2026-11-12. Two separately framed triangle prints repeat the exact compositions of gl-03 and gl-04 in a vertically stacked gallery installation. The lit print surfaces and calm wall document presentation, not two new independent visual works.
- **gl-06 — Glitchometry Triangles #5 | 24" x 39" | digital c-print on Duratrans | 2013** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitch_tri_5.jpg). 1280×764, accessed 2026-11-12. Deep red/black horizontal bands carry repetitive scalloped and triangular ghost shapes; cyan/green thin lines weave across darker fields. The compressed rhythm is dense and textural rather than an isolated RGB text offset.
- **gl-07 — Glitchometry Triangles #5 and Glitchometry Diptych | 2013** (excluded version/boundary); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/three.jpg). 1280×860, accessed 2026-11-12. Gallery arrangement repeats gl-06 at left and gl-03/gl-04 at right. Thin metallic frames separate bright dense images from a calm grey wall; this is presentation of already counted work.
- **gl-08 — Glitchometry Triangles #6 | 16" x 20" | digital c-print on Duratrans | 2013** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitch_tri_6.jpg). 1280×640, accessed 2026-11-12. Orange and ochre fields carry translucent triangular silhouettes and swept lavender ribbons. Yellow rule-like borders frame the image; softened geometric layering contradicts a mandatory black background or harsh primary palette.
- **gl-09 — Glitchometry #29 | digital c-print on Duratrans | 2013** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitchometry_29.jpg). 1277×656, accessed 2026-11-12. A cream field and near-black field meet on a diagonal, with a scalloped fan of cyan/purple repeated shapes sweeping across the boundary. Fine horizontal grain and reduced contrast make a comparatively quiet glitch abstraction.
- **gl-10 — Glitchometry Circles #6 | 60" x 36" | digital c-print on Duratrans | 2013** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitch_circles_6.jpg). 1280×768, accessed 2026-11-12. Orange, green, pink and blue circular echoes are pulled into thin horizontal lobes. Dense line texture creates interference and transparent overlays over a low-contrast olive ground.
- **gl-11 — Glitchometry Circles #7 | 60" x 36" | digital c-print on Duratrans | 2013** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitch_circles_7.jpg). 1280×768, accessed 2026-11-12. Green/black dominates an image of horizontally swept circles and sharp radiating streaks. Small orange/yellow bands activate the lower area; fine grain and layered curves matter more than terminal typography.
- **gl-12 — Glitchometry Circles # 9 | 72" x 36" | digital c-print on Duratrans | 2013** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/bigguy.jpg). 1280×791, accessed 2026-11-12. A complete framed lightbox contains two large circular fields, one pale yellow and one orange/purple, under dense vertical scalloped ripples. Green edging and a horizontal panoramic proportion remain visible.
- **gl-13 — Glitchometry Circles # 9 | 72" x 36" | digital c-print on Duratrans | 2013** (excluded version/boundary); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/jamie.jpg). 1280×848, accessed 2026-11-12. An oblique installation photograph repeats the exact two-circle/scalloped lightbox of gl-12. An observer supplies physical scale only; the artwork is not counted twice.
- **gl-14 — Glitchometry #4 | 16" x 16" | digital c-print on Duratrans | 2011** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitchometry_4.jpg). 1503×1503, accessed 2026-11-12. Bright green, yellow and blue circular islands remain crisp inside broad concentric bands. Horizontal rainbow strips and fine pixel noise displace sections of the shapes over a light grey field; saturated/neutral areas alternate.
- **gl-15 — Glitchometry #17 | digital c-print on Duratrans | 2011** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitchometry_17.jpg). 2000×1086, accessed 2026-11-12. A grey ground isolates a folded arch of repeated neon green/purple/cyan edges. One side resolves into tightly spaced horizontal lines while the other remains a broad smooth ribbon; material alternates dense and empty.
- **gl-16 — Glitchometry Triangles #10 | digital c-print on Duratrans | 2013** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitch_tri_10.jpg). 1280×768, accessed 2026-11-12. Yellow and near-black dominate a family of offset translucent triangles. Broad swept horizontal bands and faint repeated edges make movement-like traces in a still image; no real timing can be inferred.
- **gl-17 — Glitchometry Honeycomb #1 | 16" x 30" | digital c-print on Duratrans | 2013** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitch_honeycomb_1.jpg). 1280×768, accessed 2026-11-12. White and pale cyan honeycomb repeats carry very fine intersecting curved/diagonal lines. Small magenta strokes and a dark zigzag lower edge show that a glitch work can be delicate and mostly light.
- **gl-18 — Glitchometry #32 | digital c-print on Duratrans | 2012** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitchometry_32.jpg). 1461×648, accessed 2026-11-12. Near-black brown and green fields reveal repeated fine linear arcs and stepped edges. The restrained low-luminance pattern rejects compulsory neon/magenta and concentrates corruption in fine grain.
- **gl-19 — Glitchometry #21 | 2013** (qualifying); Daniel Temkin. [Source](https://danieltemkin.com/Glitchometry/); [media](https://danieltemkin.com/Content/Glitchometry/glitchometry_21.jpg). 1157×1153, accessed 2026-11-12. Pale olive ground carries blue rectilinear paths, repeated vertical streaks and a thin bright horizontal interruption. Related process to gl-01 but an independently titled work with different path placement and field proportions; not a recolor of an identical composition.
- **gl-20 — 357 of 366 Processing RAM Barf A bug/glitch causes Processing to dump the contents of RAM into the window. The appearance of my dock icons lead me to believe that this ha** (qualifying); Phillip Stearns. [Source](https://yearoftheglitch.tumblr.com/post/38546808164); [media](https://64.media.tumblr.com/989267960b9e2c70a131e7f3e686206c/tumblr_mfc51ryFfx1r9uwqao1_r1_1280.jpg). 768×422, accessed 2026-11-12. A dense collage of recognisable application/device icons is horizontally sliced into displaced navy strips, white gaps and repeated pixel fragments over black. Interface remnants act as source material; the work is not an actual recovery console.
- **gl-21 — 351 of 366 Scene Within a Screen HD Video taken during Gli.tc/H of Benjamin Gaulon’s YouGlitch site running as part of the “Everybody VJ” event. The video was databent an** (qualifying); Phillip Stearns. [Source](https://yearoftheglitch.tumblr.com/post/38061064292); [media](https://64.media.tumblr.com/b2d479f34aa93fb2efcd182817a316e1/tumblr_mf101qhMMI1r9uwqao2_1280.jpg). 1280×720, accessed 2026-11-12. Near-white central glare fades into pale cyan; sparse stepped blocks appear along the lower edges. The barely visible structure is a quiet extreme of databent video, without neon lettering or constant visual density.
- **gl-22 — 350 of 366 Blue Lake No. 2 HD video of reflections off the surface of Monroe Harbor in Chicago, IL processed in Audacity, scrubbed in Quicktime 7 Pro.** (qualifying); Phillip Stearns. [Source](https://yearoftheglitch.tumblr.com/post/37980304248); [media](https://64.media.tumblr.com/fc7d8b64d4a97e5c11cdc14096ff39d1/tumblr_mevxnmgZB81r9uwqao1_1280.jpg). 1280×720, accessed 2026-11-12. Pale blue and cyan blocks accumulate in short horizontal terraces. A low-contrast rectangular mosaic carries traces of water/light, showing compression texture without a compulsory black ground.
- **gl-23 — 335 of 366 DCP_0209 Digital photo taken with a prepared (intentionally and methodically short circuited) Kodak DC280 digital camera.** (qualifying); Phillip Stearns. [Source](https://yearoftheglitch.tumblr.com/post/36878694223); [media](https://64.media.tumblr.com/tumblr_mdzfn8klE81r9uwqao1_1280.jpg). 1280×720, accessed 2026-11-12. Pink, violet and teal patches are stretched into extremely fine horizontal lines. Short interruptions and uneven dark gaps create a raster-like fabric across the entire composition.
- **gl-24 — 193 of 366 Mirages Images taken with a prepared (manually reconfigured) 1.3 megapixel Olympus digital camera.** (qualifying); Phillip Stearns. [Source](https://yearoftheglitch.tumblr.com/post/26974727167); [media](https://64.media.tumblr.com/tumblr_m6gbvz7vJW1r9uwqao1_1280.jpg). 1280×960, accessed 2026-11-12. An orange upper field and dark green lower field meet at a narrow noisy seam. Long vertical streaks pull both fields into dense filament texture; a broad cool blue shape remains visible above.
- **gl-25 — 191 of 366 Depths Images taken with a prepared (manually reconfigured) 1.3 megapixel Olympus digital camera.** (qualifying); Phillip Stearns. [Source](https://yearoftheglitch.tumblr.com/post/26831416188); [media](https://64.media.tumblr.com/tumblr_m6gbmnhQqK1r9uwqao4_1280.jpg). 1280×960, accessed 2026-11-12. Tall grey/green/purple streaks cluster in three uneven peaks against black. A narrow white horizontal seam crosses the lower third; most of the field remains dark and open.
- **gl-26 — 072 of 366 Coming to Terms (with Mondrian, Kandinsky, Duchamp, Man Ray) Image taken with an intentionally broken Kodak DC280 2.1 megapixel camera.** (qualifying); Phillip Stearns. [Source](https://yearoftheglitch.tumblr.com/post/19177606515); [media](https://64.media.tumblr.com/tumblr_m09y7pVHFR1r9uwqao1_1280.jpg). 1197×798, accessed 2026-11-12. An all-over fine maze of yellow, cyan, magenta and black rectangular paths fills a pale field. The image is abstract and granular with no terminal, recognisable photograph or black canvas required.
- **gl-27 — 071 of 366 Dwellings Image taken with an intentionally broken Kodak DC280 2.1 megapixel camera.** (qualifying); Phillip Stearns. [Source](https://yearoftheglitch.tumblr.com/post/19117191231); [media](https://64.media.tumblr.com/tumblr_m09y2sbCg41r9uwqao1_1280.jpg). 1128×750, accessed 2026-11-12. Magenta is the dominant ground behind stacked cyan/green/black horizontal dashes. Clustered pixel knots interrupt repeated short line segments, leaving both broad strips and dense knots in one field.
- **gl-28 — 070 of 366 Zero Horizon Image taken with an intentionally broken Kodak DC280 2.1 megapixel camera.** (qualifying); Phillip Stearns. [Source](https://yearoftheglitch.tumblr.com/post/19055969941); [media](https://64.media.tumblr.com/tumblr_m09y0bg0781r9uwqao1_1280.jpg). 1280×853, accessed 2026-11-12. A blue/purple ground and white short bars form a dense top region, thinning into long horizontal line bands below. Tiny regular dots and irregular stepped block gaps create an uneven raster material.
- **gl-29 — 364 of 366 Processing + JPGs Randomly varying byte 0x37 and byte 0xCD. Animating the usable frames.** (qualifying); Phillip Stearns. [Source](https://yearoftheglitch.tumblr.com/post/39125672394); [media](https://64.media.tumblr.com/55c3e309cbcfddf890d8fbb6ae99566d/tumblr_mfempsV9Ai1r9uwqao1_500.gif). 500×375, accessed 2026-11-12. Actual browser playback and sampled frames show rapid substitutions between cyan/blue-dominant and yellow/green-dominant rectangular strips, with brown gaps and short pixel noise. Native GIF metadata has 25 frames at 30ms each (750ms loop); this is abrupt frame substitution, not a measured easing curve.
- **gl-30 — 359 of 366 Superfluidity Static and Dynamic. A GIF created at the breaking point of a databent DV.** (qualifying); Phillip Stearns. [Source](https://yearoftheglitch.tumblr.com/post/38712577055); [media](https://64.media.tumblr.com/1bc08f01d02f4c8d4d7fe64ba30fa1b4/tumblr_mfc97xB6Lm1r9uwqao1_500.gif). 500×280, accessed 2026-11-12. A short looping playback alternates sparse cyan rectangular fragments over a fine grey/dotted texture with a nearly uniform grey textured field. Native metadata contains six 30ms frames (180ms loop); the analytical MP4 duration is approximately 182ms. This is one work, not six independent images.
- **gl-31 — 194 of 366 Animation created from stills taken with a prepared (manually reconfigured) Olympus digital camera in burst mode.** (qualifying); Phillip Stearns. [Source](https://yearoftheglitch.tumblr.com/post/27047640554); [media](https://64.media.tumblr.com/tumblr_m6g5lcG0Y01r9uwqao1_500.gif). 500×500, accessed 2026-11-12. A looping prepared-camera study shifts broad black, green, pale cyan and yellow regions while fine vertical streaks redraw across the field. Native metadata gives ten 60ms frames (600ms loop); source-defined discrete changes coexist with large smooth-colored areas.
- **gl-32 — A Vernacular of File Formats, 2010 — ASCII encoding study** (qualifying); Rosa Menkman. [Source](https://beyondresolution.info/A-Vernacular-of-File-Formats); [media](https://freight.cargo.site/t/original/i/bec3a3d0dbeea8e6f874ca6053eff2dedc31903ed645053bc6838ce1fe412f9f/Bascii.png). 2560×1440, accessed 2026-11-12. A monochrome portrait is reconstructed from a dense regular ASCII-like glyph mesh. Facial light/dark structure survives at a distance while the close surface exposes the encoding grid. One format-project image counted, not each encoding or crop.
- **gl-33 — Chrome** (excluded version/boundary); Kim Asendorf and Leander Herzog. [Source](https://teh.kim/); [media](https://chrome.gl). 1280×960 live viewer, accessed 2026-11-12. Chrome channel 1 was actually observed at 1280×960 after 1, 4 and 8 seconds. Smooth red/blue spectral lobes moved across black as a thin white/black pixel strip accumulated along the bottom. It is creator-described generative realtime animation; the sampled state does not establish an actual error/corrupted source.
- **gl-34 — Elegy for the Collapse of PAL — blue/white/black title graphic** (excluded version/boundary); Rosa Menkman / graphic designer not separately identified. [Source](https://beyondresolution.info/Collapse-of-PAL); [media](https://freight.cargo.site/t/original/i/ffeca4b1409899f487fd7416085f763576442c77e3531aacbdefdcea6464d891/34798761484_03b5b69bec_o.jpg). 1000×1137, accessed 2026-11-12. A blue/black rectangular frame encloses condensed modular white/blue lettering, interrupted by horizontal black/white bars. This title graphic belongs to the Elegy project; its timing and video texture are not established by the still.
- **gl-35 — Elegy for the Collapse of PAL, Vivid Projects: Superseded, 2017 — installation view** (qualifying); Rosa Menkman; photograph Antonio Roberts, credited on creator page. [Source](https://beyondresolution.info/Collapse-of-PAL); [media](https://freight.cargo.site/t/original/i/587d8c66586d07cd54b111cb4c7d0e389bc70930f198825d1aadcb3eda89ce51/34808866624_e4f1edbc13_k-1.jpg). 1486×1042, accessed 2026-11-12. A complete installation detail shows blue fire-scorched cassette shells slumped and fused on a rough wooden plinth, under warm light. This physical component of Elegy makes obsolete media and material damage visible; still photography establishes no performance rhythm.

### Dated analysis / application handoff

Keep the relationship between an ordered source and its interruption. Allow light, quiet, monochrome and smooth geometric variants when the material process remains explicit. RGB text shadows alone do not establish a strong glitch identity. Analog/electronic signal alteration and encoded digital processes are related histories; neither is reducible to generic futuristic UI. Databending includes edits or reinterpretation of encoded data, while datamoshing specifically exploits temporal/compression relations in moving imagery.

A useful contemporary translation can let a visitor compare a clear original study with controlled procedural slices or cells, step through variations and preserve an exact edition. Such effects must be labeled as a visual process when they do not actually corrupt a file or manipulate codec motion vectors. Do not claim CSS/SVG displacement is genuine datamoshing. Proposed timing should be slower and optional for a usable workshop; observed sub-second GIF loops are historical evidence, not production timing targets. Keep semantic instructions, focus, selection and downloads stable outside the image effect.

- 2026-11-12: Added 35 direct-media records, audited 30 unique qualifying artifacts, retained four excluded versions and one generative boundary, corrected black/neon/terminal and digital-only absolutes, broadened electronic precursor context and separated actual file timings from proposed interaction values.

## Research History

The 2026-07-15 account follows. See the [dated correction](#research-updates) before using the frequency table.

> Origin: A digital-error aesthetic that treats signal corruption, compression artifacts, channel misalignment, and broken transmission as expressive material. Provenance is strongest for glitch art as a media-art practice; web/UI translation should therefore stay careful about when “error” is atmosphere and when it becomes real usability harm.

## Source / Evidence Links

- https://en.wikipedia.org/wiki/Glitch_art
- https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html
- https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion

The initial text-only table is retained as history. Its percentage headings were not measured corpus statistics; the dated direct-media correction supersedes universal black/neon/terminal/digital-only prescriptions.

## Dimension Synthesis

| Dimension | Canonical (≥70%) | Common (30–70%) | Variant / Avoid |
|---|---|---|---|
| Palette | RGB channel splits, black base fields, neon cyan/magenta/red interference, scanline whites | acid green, terminal amber, compression rainbow blocks | calm corporate neutrals with no error signal |
| Type | monospace, offset duplicate text, broken headline treatments, OCR-like techno labels | condensed cyber grotesks, status overlays, debug numerals | soft friendly humanist copy as the main voice |
| Texture | scanlines, pixel breakup, JPEG blockiness, static noise, tearing, corrupted stripes | VHS residue, CRT flicker, buffer fragments | clean vector polish with only nominal “glitch” naming |
| Shape | fractured bars, misregistered layers, sharp panels, broken masks | diagonal slices, scan overlays, warped boxes | plush rounded surfaces with no signal-distortion logic |
| Motion | jitter, flicker, frame skips, channel offsets, abrupt cut/reset cycles | loading interference, scan sweeps, sync-loss loops | continuous seizure-risk flashing or mission-critical instability |
| Spatial | overlays, interruption bands, fragmented hero zones, “transmission” framing | error cards, media-player corruption layers | dense core workflows where decorative corruption obscures action |
| Cultural markers | digital failure aesthetic, corrupted media, datamosh/video error culture, anti-clean techno anxiety | cyber-noir overlays, ARG/transmission motifs | any cyber UI that never visually breaks |

## Image Descriptions

No dedicated image corpus was collected during this pass. The profile is grounded in a direct movement summary and accessibility references instead:

1. [https://en.wikipedia.org/wiki/Glitch_art] — strongest source in this pass; explicitly defines glitch art as an aesthetic practice based on digital or analog errors and corrupted data/electronics.
2. [https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html] — accessibility baseline because glitch overlays and noisy contrast fields can obscure readability.
3. [https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion] — accessibility baseline because flicker, jitter, and interruption loops are native to the style.

## Analysis

The key grounded claim here is straightforward: glitch is not just “cyber.” Wikipedia frames glitch art around the aesthetic use of digital or analog errors, especially corruption and malfunction. That supports a frontend translation built from signal failure motifs — channel offset, breakup, tearing, scan interference, and abrupt sync loss — rather than from generic neon futurism.

Representative interface patterns are title-card distortion, media-player corruption overlays, transmission-themed hero sections, short interruption animations, and error-state styling for art/entertainment contexts. The style is strongest when deployed locally and intentionally, framing a mood of instability or mediated transmission rather than contaminating the entire product surface.

Accessibility constraints are severe. Readability drops quickly once text is duplicated, split, or masked by static. Motion constraints matter even more: flicker and jitter can become actively harmful if used at high frequency. Decorative glitch motion should be minimal, optional, and never used as the sole carrier of state.

Anti-patterns for implementation: placing essential copy under scan noise, using constant flicker, calling any RGB shadow a glitch aesthetic, and confusing “broken” mood with permission to break user tasks. The cited evidence supports an art practice of error aesthetics, not a license for unusable UI.

## Connections

- `8-bit-pixel` — both are digital-native, but 8-Bit Pixel values clarity within limitation while Glitch foregrounds corruption and failure.
- `techno-noir` — can overlap in mood and signal anxiety, though Techno-Noir is cinematic and world-building oriented where Glitch is medium-failure oriented.
- `myspace-chaos` — both may look unruly online, but MySpace Chaos is folk customization clutter while Glitch is deliberate error aesthetics.

## Research Updates

- 2026-07-15 — Initial limited research profile created from a direct movement summary and accessibility references.

- 2026-12-29: Withdraw the [July bands](#dimension-synthesis). [July](#image-descriptions) had no inspected sample and the [November audit](#direct-media-audit) counted 27 still works and three animations without trait tallies. Retain the electronic precursor and the distinction between [databending and datamoshing](#dated-analysis--application-handoff). Amend [gl-30](#individually-inspected-descriptions) and the [motion row](#current-synthesis--claim-map). Sparse fragments describe only part of [Superfluidity](#superfluidity). Blue ripples fill almost the whole frame twice.
