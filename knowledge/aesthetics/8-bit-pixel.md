---
slug: 8-bit-pixel
label: 8-Bit / Pixel Aesthetic
first_researched: "2026-07-15"
last_updated: "2026-12-08"
source: mixed
image_count: 43
evidence_level: limited
evidence_limitations: "Twelve historical games are represented by still reproductions, concentrated in Nintendo publications and North American PC games. Original-display behavior, historical timing and some legacy PICO-8 credits remain unverified."
new_aesthetic: false
aliases: ["pixel art", "8-bit", "CGA aesthetic", "pixel aesthetic"]
---

# 8-Bit / Pixel Aesthetic

## 2026-12-08 — Current synthesis

Low-resolution pixel construction makes a small set of marks do several jobs: repeated units build the field, a silhouette or texture sets apart what can change, and a clear readout carries the state. The relationship holds across the views below even when the screen has no border or no color. The evidence is strongest for static composition and graphics constraints. This revision studied reproductions of period games and contemporary cart labels. Physical display behavior, historical motion timing and the breadth of pixel-art practice remain open.

**NES.** The NES PPU uses 8×8 background tiles in a 256×240 picture region and separate background and sprite palette groups. In *Super Mario Bros.* (NES-01), brown brick units share an edge rhythm and stand against an open sky. In *Metroid* (NES-03), repeated blue-purple platforms and walls form a much darker field with a small warm figure and corner counters. Both establish foreground against a structured background, with very different color values and screen occupancy. The picture region is a raster specification. The manual reproductions cannot supply exact TV colors or crop. [NESdev PPU programmer reference](https://www.nesdev.org/wiki/PPU_programmer_reference) · [Palette reference](https://www.nesdev.org/wiki/PPU_palettes)

**Original Game Boy.** Nintendo specifies a 160×144 LCD with four shades. In *Tetris* (GB-01), the differently patterned pieces sit inside a quiet well next to boxed text. In *Kirby's Dream Land* (GB-02), dark outlines and a textured ground separate the sprites and foreground from the pale hills. Ordered values and boundary patterns do the work. The tint in a handheld photo or digital reproduction depends on the display and capture. [Nintendo hardware specifications](https://www.nintendo.com/en-gb/Hardware/Nintendo-History/Game-Boy/Game-Boy-627031.html)

**IBM CGA.** IBM documents 320×200 graphics with four choices per pixel: one selectable background and three colors chosen together, with a separate 640×200 monochrome graphics mode. The 320×200 color set in *Alley Cat* and *Sopwith* (CGA-01/02) uses cyan and magenta. *Crates* and *Overkill* (CGA-03/04) use a different set with green and red. *SimCity* (CGA-05) uses the 640×200 two-color mode. IBM lists composite and direct-drive outputs. The captured colors and image proportions are those of the linked reproductions. This is a graphics adapter for the IBM PC, separate from the consoles and broader than the familiar cyan-magenta combination. [IBM Technical Reference, August 1981, pp. 2-45–2-48](https://studylib.net/doc/28105724/ibm-5150-technical-reference-6025005-aug81)

**PICO-8.** Lexaloffle documents a 128×128 display and a default 16-color palette, along with cartridge data encoded in PNG files. The 160×205 PNGs of *Peak of Empires* and *Pico Backrooms* (PX03/PX04) are complete labels with a distinct outer shell and artwork window. The first is a framed scene with counters and dense small silhouettes. The second is a dithered title image that uses raster texture to suggest depth. These are contemporary authored constraints. The cart art can establish art direction even when the playable screen is unavailable for observation. [Lexaloffle user manual](https://www.lexaloffle.com/dl/docs/pico-8_manual.html)

## Dimension Synthesis

| Dimension | Basis and scope | Transfer to an interface |
| --- | --- | --- |
| Palette | **Observed, high within the sample.** NES-01 and NES-03 switch from bright to dark fields within one platform. GB-02 and GB-03 distinguish subjects within a value range. CGA-01/02 and CGA-03/04 use different four-color sets, and CGA-05 works in two colors. Hardware budgets are **documented** above. | Choose one source and assign the available colors or values to jobs. Put an outline, silhouette, pattern or label on a state that might otherwise depend on hue. |
| Type | **Observed, moderate.** NES-01 places short light labels against sky. GB-01 pairs counters and a preview with a framed well. CGA-05 uses bitmap text for a menu and a narrow status strip. PX04 is a display title, with no evidence for body type. The precise fonts are unknown. | Try short bitmap labels beside their values. Give instructions and long labels legible, resizable text on a solid field. |
| Texture | **Observed, moderate.** NES-02 has a repeated tiled floor. GB-02 uses a stippled ground beneath smooth-value hills. CGA-02 stages sprites over plain black sky, while CGA-05 divides two-value surfaces with alternating dots and strokes. PX04 places bands of dither across perspective planes. | Use recurrence or dither where it distinguishes a surface. Keep counters and control labels outside busy patterns. CRT scanlines require separate display evidence. |
| Shape | **Observed, moderate.** NES-04 stages a small bike against stepped track geometry. GB-01 repeats the square unit across pieces, while GB-02 gets a round character from an irregular stepped outline. CGA-03 distinguishes boxes and target spaces with different grid marks. | Give assets a shared raster unit. Use distinguishable silhouettes on that grid for the action, destination and obstacle. |
| Motion | **Observed states, unknown timing.** The two CGA-02 captures show differing aircraft positions and a changed score. GB-01's manual documents falling, rotation and line clearing. Neither establishes timing from inspected playback. | Update the value or selection in place. Use stillness by default. Any optional stepped animation needs a task reason, a settled state and a reduced-motion alternative. |
| Spatial | **Observed, high within the sample.** NES-02 separates HUD and dungeon with a dark strip, while NES-01 overlays the HUD on sky. GB-01 uses a narrow vertical playfield beside its status column and GB-02 uses a bottom strip. CGA-04 reserves a side panel in a wide field, and CGA-05 has both a top readout and a tool column. | Reserve a quiet, stable status area and let active marks carry the field. On small screens, put each readout next to its corresponding label and preserve the reading order. |
| Cultural markers | **Documented, high for the named systems.** NES-01–04 and GB-01–03 are Japanese console works. CGA-01–05 are IBM PC releases across several genres, including a city simulator. PX03 is explicitly a modern strategy demake and PX04 a contemporary horror cart. Broader cultural coverage is limited. | Name the chosen system or acknowledge a contemporary interpretation. A game-derived state display and a deliberately self-imposed pixel budget can each ground a new design. |

No prevalence estimates accompany this sample. Repetition and coarse geometry are directly visible. Their potential for making a web control easier to find is an application inference.

## Image Descriptions

These records describe the underlying game once across reproductions, captures and states. All linked media were inspected on 2026-12-08 at the reported render or file size for analysis. Rights to reproduce the work or capture in a public interface were not established. The links are for inspection, with no source artwork embedded or copied into the repository.

| ID | Work and release | Inspected view and observation |
| --- | --- | --- |
| NES-01 | *Super Mario Bros.*, Nintendo, Japan, 1985, NES edition | Nintendo NES Classic electronic manual, PDF p. 5, 1579×2234 render. White score, world, coin and time labels sit directly on the sky above recurring brown platform units. [Game Screen](https://www.nintendo.co.jp/clv/manuals/en/pdf/CLV-P-NAAAE_en.pdf#page=5) |
| NES-02 | *The Legend of Zelda*, Nintendo, Japan, NES edition, 1987 North America | Nintendo NES Classic electronic manual, PDF p. 5 at the same scale. The black HUD contains a purple radar, resource counts and hearts above an enclosed grid of teal dungeon tiles. [Game Screen](https://www.nintendo.co.jp/clv/manuals/en/pdf/CLV-P-NAANE_en.pdf#page=5) |
| NES-03 | *Metroid*, Nintendo, Japan, NES edition, 1987 North America | Nintendo NES Classic electronic manual, PDF p. 5 at the same scale. A small warm silhouette stands between repeated blue-purple platform pieces. Energy and missiles sit in an upper-left cluster over black. [Game Screen](https://www.nintendo.co.jp/clv/manuals/en/pdf/CLV-P-NAAQE_en.pdf#page=5) |
| NES-04 | *Excitebike*, Nintendo, Japan, NES edition, 1985 North America | Nintendo NES Classic electronic manual, PDF pp. 5–6 at the same scale. The rider is small against repeated lane markers and shaped ramps. Best time sits near the top and the heat meter and two timings share a lower strip. [Game Screen](https://www.nintendo.co.jp/clv/manuals/en/pdf/CLV-P-NAAHE_en.pdf#page=5) · [Techniques](https://www.nintendo.co.jp/clv/manuals/en/pdf/CLV-P-NAAHE_en.pdf#page=6) |
| GB-01 | *Tetris*, designed by Alexey Pajitnov, Nintendo Game Boy edition, Japan, 1989 | Nintendo UKV instruction booklet, 1990, PDF pp. 5, 8–9, inspected at up to 1350×525. The annotated A- and B-Type screens split an open well from a score or height, level, lines and next-piece rail. The alternate two-player and pause documentation belongs to the same work. [A- and B-Type views, printed pp. 7–8](https://superluigibros.com/downloads/manuals/gameboy/Tetris_-_Manual_-_GB.pdf#page=5) |
| GB-02 | *Kirby's Dream Land*, HAL Laboratory, published by Nintendo, Japan, 1992, Game Boy edition | Nintendo's 20th-anniversary page, 654×374 promotional image. In the inset gameplay view, hills sit behind dark-edged figures and stippled ground. Score and health use the quiet bottom edge. The pink surround belongs to the anniversary publication. [Publisher record](https://www.nintendo.co.jp/wii/s72j/kirby.html) · [Image](https://www.nintendo.co.jp/wii/s72j/img/game_kirby.jpg) |
| GB-03 | *Super Mario Land*, Nintendo, Japan, 1989, Game Boy edition | Nintendo 3DS Virtual Console manual, PDF p. 6 (1282×1813 render). At the top of the 1-2 screen, dark counters sit above outlined scenery and a dark platform on a light ground. The orange annotation belongs to the later manual. [Game introduction](https://www.nintendo.co.jp/data/software/manual/man_raaj.pdf#page=6) |
| CGA-01 | *Alley Cat*, Bill Williams, IBM PC release published by IBM, United States, 1984 | Title capture, 644×408; exterior view, 640×400, same work. The title screen credits Williams over magenta, cyan fence and repeated trash cans. The play view uses those colors for a facade and fence, with dark cat silhouettes and a gray dog. [Archive record](https://classicreload.com/alley-cat.html) · [Title](https://classicreload.com/sites/default/files/alley-cat.png) · [Exterior capture](https://i.imgur.com/99JuVTI.png) |
| CGA-02 | *Sopwith*, David L. Clark, BMB Compuscience, Canada, 1984 DOS release | Two 640×400 captures of the 320×200 game from DOS Games Archive. Cyan and magenta aircraft and buildings stand out against black sky and a white ground profile. The status display has a score and thin map strip at the base. [Archive record](https://www.dosgamesarchive.com/download/sopwith/) · [First flight view](https://image.dosgamesarchive.com/screenshots/sopwith1-2.png) · [Alternate flight view](https://image.dosgamesarchive.com/screenshots/sopwith1-5.png) |
| CGA-03 | *Crates*, Summit Software, 1991 DOS release | RGB Classic Games, native 320×200 capture labeled Mode 04h. Orange-red block courses, outlined yellow crates and green target details distinguish route, object and destination. Floor, room, step and par counters sit outside the maze. [Archive record](https://www.classicdosgames.com/game/Crates.html) · [Capture](https://www.classicdosgames.com/images/screenshots/cga04/Crates.png) |
| CGA-04 | *Overkill*, Ste Cork / Tech-Noir Productions, published by Epic MegaGames, 1992 DOS release | RGB Classic Games, native 320×200 capture labeled Mode 04h. Green-red patterned sprites share their palette with a persistent side rail. Boxes, icons and slots place weapons and upgrades in a different region from the field. Exact capture build is unspecified. [Archive record](https://www.classicdosgames.com/game/Overkill.html) · [Capture](https://www.classicdosgames.com/images/screenshots/cga04/Overkill.png) |
| CGA-05 | *SimCity*, Maxis, DOS release published by Brøderbund, United States, 1989 | RGB Classic Games, 640×400 capture labeled 640×200 Mode 06h. Two values encode road edges, dotted terrain, zone symbols and labels. The top menu and tool rail keep the large town map free of prose. Exact capture build is unspecified. [Archive record](https://www.classicdosgames.com/game/SimCity.html) · [Capture](https://www.classicdosgames.com/images/screenshots/cga06/SimCity.png) |
| PX03 | *Peak of Empires*, taxicomics and oNek, PICO-8 BBS, 2025, v1.2 cart | Complete 160×205 PNG. The scene has repeated conifers and buildings in a compact field, bounded by counters above and controls and a minimap below. The bottom credit panel sits outside the artwork. [Creator post](https://www.lexaloffle.com/bbs/?pid=197699) · [Cart](https://www.lexaloffle.com/bbs/cposts/pe/peakofempires-6.p8.png) |
| PX04 | *Pico Backrooms*, electricgryphon, PICO-8 BBS, 2026, cart rev. 1 | Complete 160×205 PNG. The orange title artwork uses dither in perspective bands, with pale titles and a black edge around the view. It serves a cover rather than a data HUD. [Creator post](https://www.lexaloffle.com/bbs/?pid=197353) · [Cart](https://www.lexaloffle.com/bbs/cposts/pi/pico_backrooms-1.p8.png) |

## Direct Media Audit

The revision inspected **12 new historical games** (four NES, three Game Boy and five IBM PC CGA) and reopened **two** of the earlier PICO-8 cart PNGs. The historical sample adds 12 unique works to the 31 previously recorded. PX03 and PX04 retain their original IDs and contribute zero to the increment. NES-04, GB-01, CGA-01 and CGA-02 include multiple views grouped under the same work. The cart PNGs each have one creator record and one exact image locator. The ledger audited 19 full still views from 16 source files, with five additional views grouped under four of the 14 directly reviewed works. Discovery thumbnails, the unavailable MobyGames *Test Drive* original, PCjr and EGA variants found in the CGA archives, and reposts with no usable provenance supplied no additional works. Temporary files were used to read the cited full views. No reference assets were committed.

The first cross-platform batch established a dark or light working field with separately legible marks. Adding CGA-03–05 falsified a uniform magenta-cyan description, and CGA-02 plus NES-01 showed that texture can be sparse around the live state. GB-02 and PX04 helped distinguish display value from surrounding artwork. The 14 directly reviewed unique works exceed the floor of ten. The cumulative 43 combines concentrated passes and does not give 30 period examples. The technical documentation and the view variety resolve the platform confusion. Limited evidence remains appropriate for historical breadth, capture fidelity and the outstanding attribution in older cart records.

## Analysis

For a handheld wayfinding panel, put a route marker and the next turn in the same working area. In the Game Boy interpretation, use four ordered values and a quiet, compact readout like GB-01. In the CGA monochrome interpretation, use CGA-05's wider map with two values, making walkable areas distinguishable through repeated segments and edge marks. In both, a readable text instruction carries the route beyond the raster view. The historical examples support the relationship between field, mark and readout. The wayfinding grid, palette values, responsive rules and controls are original application proposals.

In Chrome at 320px and 1120px, both editions exposed the same current stop, long destination and directions. Tab and Enter opened the directions in each edition. At 200% text size the directions stayed visible and the page stayed within the viewport. The initial 320px test exposed a heading overflow at 200%, corrected by allowing the heading to wrap. A raster pixel count found four colors in the handheld view and two in the wider view. In grayscale, the start block, destination flag and dashed path still provide distinct cues. Reduced-motion testing found no animations. This is a single same-task comparison using the installed guidance, with no participant testing or comparison of model outputs.

[Original wayfinding comparison](../../docs/catalog-pilot/8-bit-pixel-comparison.html)

## Connections

- `early-internet` applies small graphics to linked pages, site ownership and publishing. Here the raster field gives the user the state of a map, game or tool.
- `glitch` foregrounds broken or displaced signals. Here a deliberate coarse mark gives the state a stable position.
- `desktop-publishing` uses a grid to compose pages and layout tools. A game-derived status display can share its bitmap lettering while organizing the grid around actions and changing state.

## Research Updates

- **2026-12-08 — Reviewed disposition: revised, limited evidence retained.** Adopt the distinct NES, Game Boy, CGA and PICO-8 guidance and the state/readout relationship in the installed entry. The dated synthesis supersedes the July prevalence bands and the November generic dimension summaries. The older passes remain below. Remaining research is original-display CRT/LCD/composite comparison, timed gameplay where a future motion claim depends on it, and creator verification across the rest of the 2026 cart sample. The current guidance makes no exact physical-display color or historical time claim.

## Earlier research

<details>
<summary>July 2026 initial profile and November 2026 cart-label study</summary>

> Origin: A low-resolution digital art language built from visible pixels, restricted palettes, and tile/sprite-era screen logic. Provenance is strongest for pixel art as a medium associated with 8-bit and 16-bit hardware; current frontend translation should be read as conservative synthesis from that technical and historical evidence.

## Source / Evidence Links

- https://en.wikipedia.org/wiki/Pixel_art
- https://en.wikipedia.org/wiki/8-bit
- https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html
- https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion

## Dimension Synthesis

| Dimension | Canonical (≥70%) | Common (30–70%) | Variant / Avoid |
|---|---|---|---|
| Palette | restricted console-like palettes, high-contrast primaries, black outlines, deliberate color-count limits | Game Boy green, NES-like brights, muted RPG earth tones | smooth luxury gradients that erase the pixel-grid premise |
| Type | bitmap fonts, monospace UI labels, all-caps score/arcade text | chunky retro sans, small HUD-like numerals | anti-aliased editorial type as the main voice |
| Texture | visible square pixels, hard edges, sprite seams, dither patterns | scanline homage, tile repetition, CRT references | blurry scaling, smoothed icons, photoreal surface effects |
| Shape | tile blocks, grid-aligned icons, square avatars, chunky hearts/stars/coins | stepped diagonals, isometric blocks, rigid HUD frames | soft-card SaaS geometry with no pixel logic |
| Motion | frame-stepped animation, blink cycles, sprite-sheet swaps | short loops, coin-spin or cursor-blink motifs | fluid cinematic easing on nostalgic micro-elements |
| Spatial | HUD overlays, tile-map rhythm, compartmentalized panels, visible grid cadence | inventory grids, status bars, boxed dialog windows | airy premium whitespace with no screen-density signal |
| Cultural markers | cartridge-era game UI, sprites, scoreboards, chiptune-era visual economy, constrained-screen literacy | indie-game nostalgia, arcade references, emulator framing | generic “retro” styling with no pixel discipline |

## Image Descriptions

No dedicated image corpus was collected during this pass. The profile is grounded in historical and technical reference pages instead:

1. [https://en.wikipedia.org/wiki/Pixel_art] — defines pixel art as digital art built from pixels as the only building block and ties it directly to low-resolution computer, arcade, and console graphics.
2. [https://en.wikipedia.org/wiki/8-bit] — supports the hardware-era framing that made visible pixel structure, limited palettes, and low-resolution display logic culturally legible.
3. [https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html] — accessibility baseline when translating small bitmap labels or noisy pixel backgrounds into readable UI.
4. [https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion] — accessibility baseline for restraining blink loops, sprite flicker, and decorative HUD animation.

## Analysis

The strongest evidence here is technical and historical rather than trend-reporting based. Wikipedia’s pixel-art overview ties the medium to low-resolution systems where pixels and color limits are visible enough to become the aesthetic itself, while the 8-bit article anchors the broader hardware constraint that made that visual economy familiar. Together they support a frontend translation centered on visible square modules, deliberate color restriction, hard-edged iconography, and screen-era compartmentalization.

Representative interface patterns are inventory grids, status bars, framed dialog cards, bitmap icon buttons, and score/HUD treatments. The aesthetic is strongest when the pixel logic is structural rather than merely decorative: icons should resolve crisply, spacing should respect grid increments, and animation should read as stepped frames instead of smooth interpolation.

Accessibility constraints are significant. Tiny bitmap type collapses quickly on high-density displays, so body copy should rarely remain fully pixel-font based. WCAG contrast guidance also matters because dither fields, patterned backdrops, and dark arcade palettes can make text difficult to read. Motion such as blinking cursors, flashing “insert coin” effects, or sprite loops should remain ornamental and should defer to `prefers-reduced-motion`.

Anti-patterns for implementation: scaling pixel art with blur, mixing authentic sprite logic with soft anti-aliased chrome, using tiny bitmap text for long-form reading, and calling any retro game reference “8-bit” without visible pixel structure. The cited evidence supports a narrower definition: low-resolution screen logic, palette restraint, and pixel-as-unit construction are load-bearing.

## Connections

- `early-internet` — overlaps through low-fidelity digital history, but Early Internet is homepage/publishing-centric while 8-Bit Pixel is sprite/grid-centric.
- `glitch` — both can quote digital mediation, but Glitch foregrounds error and corruption where 8-Bit foregrounds clarity within limitation.
- `desktop-publishing` — both preserve older digital-tooling signatures, but Desktop Publishing is page-layout and bitmap-GUI oriented rather than game-screen oriented.

## Research Updates

- 2026-07-15 — Initial limited research profile created from historical/technical overview sources and accessibility references. No dedicated image corpus was collected in this pass.


## 2026-11-13 — Direct artifact review and corrections

This dated review supersedes incompatible universal rules in the earlier synthesis; historical research notes above remain as a record. 31 unique fully inspected artifacts passed source, legibility and observation review against a minimum of 10 and a working target of 30. Counts do not establish uniformly high confidence or complete historical coverage. Contemporary fantasy-console evidence; original NES, Game Boy and CGA hardware remain separate historical systems, not interchangeable palettes.

The 31 fully inspected PICO-8 cart labels support stepped raster contours, economical color and compact information hierarchy. They do not verify original hardware display behavior, exact historical fonts, game interactions or animation cadence.

### Inspected corpus

Counts refer to underlying works, not thumbnails or download totals. Repeated crops, colorways and identity applications were grouped. Separate captioned works in a shared PDF were reviewed individually; the document URL is a container, not a single artwork.

- [PX01] molemole-1 — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/bbs/cposts/mo/molemole-1.p8.png). Two rusty red block MOLE words on black, with bomb circles replacing O; highlights are square steps.
- [PX02] death_of_kairos-0 — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/bbs/cposts/de/death_of_kairos-0.p8.png). A large purple/magenta low-resolution face, orange highlights and white gothic pixel title create a dense centered cover.
- [PX03] peakofempires-6 — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/bbs/cposts/pe/peakofempires-6.p8.png). Green tiled landscape, repeated conifer sprites, isometric gray castles and a compact icon/resource HUD above and below.
- [PX04] pico_backrooms-1 — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/bbs/cposts/pi/pico_backrooms-1.p8.png). Orange/cream dithered perspective corridor with layered white pixel title and black letter gaps; explicit stair-stepped shading.
- [PX05] petal_to_the_metal-0 — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/bbs/cposts/pe/petal_to_the_metal-0.p8.png). Red flower, green stem and leaves on a sparse black/star field, beveled pixel lettering and few palette ramps.
- [PX06] petal_quest-12 — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/bbs/cposts/pe/petal_quest-12.p8.png). Small white stepped serif title centered between thin rules, flowers and two pixel butterflies over a mostly black screen.
- [PX07] yajasahese-0 — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/bbs/cposts/ya/yajasahese-0.p8.png). Dark dungeon scene uses sparse green edge highlights, ladders and rough purple rock tiles; yellow short title preserves contrast.
- [PX08] pico_kombat_2-0 — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/bbs/cposts/pi/pico_kombat_2-0.p8.png). Cyan sky, cream mountains, magenta temple band, tiled ground and small opposing sprites; title borrows fighting-game layout.
- [PX09] circleexplorer-0 — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/bbs/cposts/ci/circleexplorer-0.p8.png). A blue field crossed by green thin stair-stepped lines and a magenta coordinate readout; a minimal computational variant.
- [PX10] heavykaratefromhell-0 — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/bbs/cposts/he/heavykaratefromhell-0.p8.png). Alternating purple checkerboard, irregular stacked yellow/black/red title and tiny sprite; a clear start prompt uses pixel glyphs.
- [PX11] dauntlessdog-1 — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/bbs/cposts/da/dauntlessdog-1.p8.png). Tiny colored spacecraft and reflections, white monospaced title and start prompt surrounded by one-pixel stars on black.
- [PX12] redash-7 — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/bbs/cposts/re/redash-7.p8.png). Bright cyan landscape, square green trees, cartoon sprites and white irregular title; solid color planes exceed photoreal shading.
- [PX13] dsidespook-0 — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/bbs/cposts/ds/dsidespook-0.p8.png). Flat gray arrow HUD over purple/blue scene, small sprites and a red/green state bar across bottom.
- [PX14] flanet-2 — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/bbs/cposts/fl/flanet-2.p8.png). A dithered green/cream globe against black with a cyan stacked menu and tiny footer lettering.
- [PX15] jelpi — Creator attribution to verify on individual BBS record. [Source](https://www.lexaloffle.com/gfx/jelpi.p8.png). Cyan sky, lavender mountains, repeated square ground tiles and tiny characters; sparse yellow/white highlights carry depth.
- [PX16] Metalvania — Sykest. [Source](https://www.lexaloffle.com/bbs/?pid=199218). Small repeated gray/blue bricks, black night and white dot snow; short magenta game title with a few white instructions.
- [PX17] iPICO — notehead. [Source](https://www.lexaloffle.com/bbs/?pid=195141). Minimal cream/gray digital clock above a tiny blue/green globe and a large horizontal slider; pixel grammar also supports utilities.
- [PX18] Jumping Frog — HenryYue. [Source](https://www.lexaloffle.com/bbs/?pid=199301). Orange outlined square tiles and small green sprite on black; the platform geometry and checkered floor stay on a coarse grid.
- [PX19] Highway — Dji. [Source](https://www.lexaloffle.com/bbs/?pid=198163). A converging gray road, green palms, peach sky wedge and strong magenta header/footer; low-resolution driving HUD.
- [PX20] Derailed! - A co-op game about building tracks (Unrailed! demake) — Yolwoocle. [Source](https://www.lexaloffle.com/bbs/?pid=95338). Lime/olive tile map, square lakes and wood track, large cream/orange layered title and tiny numeric top HUD.
- [PX22] lost_blades — Munchkin. [Source](https://www.lexaloffle.com/bbs/?pid=199078). Dark navy platform scene, mottled magenta ground, small clouds and multicolor stepped title; yellow start prompt.
- [PX23] Pendulum — gg1bbs. [Source](https://www.lexaloffle.com/bbs/?pid=151852). Large cream PENDULUM letterforms, a tiny cream menu panel with yellow outline and a magenta pendulum tip over black.
- [PX24] Bloxpace v0.2 — Solen. [Source](https://www.lexaloffle.com/bbs/?pid=107342). A light peach peg board, saturated polyomino tiles and three square selection trays over diagonal navy lattice.
- [PX25] 8omp — rarelikeaunicorn. [Source](https://www.lexaloffle.com/bbs/?pid=199313). Heavy black geometric BONP wordmark on a cream field within a thin dark frame; sparse composition remains pixel-based.
- [PX26] Random Gnome Generator — Passivist. [Source](https://www.lexaloffle.com/bbs/?pid=199202). A compact monospaced parameter table beside a framed sprite preview; colored numerical values act as syntax and selection signals.
- [PX27] Don't Summon a Demon Demo 0.1 — ghandolhagen. [Source](https://www.lexaloffle.com/bbs/?pid=199040). A dark tiled room centered on an irregular bright green pool, small opposing sprites and magenta top counters.
- [PX28] Umbrella Garden — mooseland. [Source](https://www.lexaloffle.com/bbs/?pid=199192). Dark rainy island with a yellow flame, sparse vertical rain marks, tiled green structure and navy ground.
- [PX29] fidepayaru — Sigfastur. [Source](https://www.lexaloffle.com/bbs/?pid=198888). Nearly empty cream field, small magenta label, black ruler and a diagonal magenta line; technical low-resolution art.
- [PX30] NANO NANO — nanotron. [Source](https://www.lexaloffle.com/bbs/?pid=199219). Cream stepped double NANO title, hot pink square border, tiny ring/sprite and dithered green platform over black.
- [PX31] pico_orbit_rush — Spike_The_Dragon. [Source](https://www.lexaloffle.com/bbs/?pid=199244). Orbit Rush: discrete blue/pink raster letterforms above an isometric dark tile arena, four saturated edge colors and a centered small pixel caption; a contemporary fantasy-console cart label, not evidence of original 1980s hardware or timing.
- [PX32] Slime Soccer — Damobmafia. [Source](https://www.lexaloffle.com/bbs/?pid=198577). Slime Soccer: multicolored stepped letterforms, a black centered selection menu, short white bitmap labels, tiny colored field figures and sparse bright pixels against a dark arena; readable state hierarchy without a uniform green monochrome palette.

### Claim support and confidence

| Dimension | Support and limit | Confidence |
| --- | --- | --- |
| Palette | The listed full-artifact observations support the retained canonical guidance within the stated corpus scope. Exact fonts, measurements and population frequencies are not inferred. | Moderate within corpus; breadth caveat above |
| Type | The listed full-artifact observations support the retained canonical guidance within the stated corpus scope. Exact fonts, measurements and population frequencies are not inferred. | Moderate within corpus; breadth caveat above |
| Texture | The listed full-artifact observations support the retained canonical guidance within the stated corpus scope. Exact fonts, measurements and population frequencies are not inferred. | Moderate within corpus; breadth caveat above |
| Shape | The listed full-artifact observations support the retained canonical guidance within the stated corpus scope. Exact fonts, measurements and population frequencies are not inferred. | Moderate within corpus; breadth caveat above |
| Motion | All counted evidence is static; no source playback or live interaction timing was established. Stillness and any UI timing are application choices. | Unknown for historical timing |
| Spatial | The listed full-artifact observations support the retained canonical guidance within the stated corpus scope. Exact fonts, measurements and population frequencies are not inferred. | Moderate within corpus; breadth caveat above |
| Cultural markers | Hardware-constrained game construction and contemporary pixel communities, including fantasy consoles. Distinguish NES, Game Boy, CGA and PICO-8 constraints; PICO-8 is a modern platform with its own 128×128, 16-color specification, not original 1980s hardware. | Moderate within corpus; breadth caveat above |

### Rights and remaining work

Source media was viewed for analysis only. Copyright and trademark remain with credited creators and institutions; this review grants no redistribution or production-use clearance. No source artwork is bundled here. Exact pixel colors, typefaces, easing and durations are not established unless the cited creator explicitly documents them. Contemporary fantasy-console evidence; original NES, Game Boy and CGA hardware remain separate historical systems, not interchangeable palettes.

</details>
