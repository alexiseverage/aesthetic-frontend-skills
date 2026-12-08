---
slug: skate-video-vhs-fisheye
label: Skate Video VHS / Fisheye Title Cards
family: digital-internet-native
era: 1990s-2000s skate video culture
aliases: ["skate video aesthetic", "VX1000 fisheye", "VHS skate video", "skate title cards"]
status: canonical
evidence_level: limited
related: ["slasher-vhs-rental", "grunge-typography", "skate-deck-screen-print"]
subsets: []
---

# Skate Video VHS / Fisheye Title Cards

## Scope

Skate Video VHS / Fisheye Title Cards is the relationship between a locally framed skate scene and the graphics that introduce, credit or index its parts. In World Industries’ *20 Shot Sequence*, the opening title crosses a framed wide-angle street shot: enlarged foreground paving and curved architecture place the viewer inside the spot, while the overlaid condensed type names the release.

“VHS” in this catalog label also evokes circulation through tapes. VHS capture, VHS distribution, MiniDV capture, lens distortion and a later digital transfer are separate production facts. The record of publisher-hosted editions supports the relationship while leaving many shot-by-shot camera and transfer histories unknown.

## 7-Dimension Profile

**Palette**: Give the footage well-defined highlights, dark edges and colors appropriate to the location. A title can introduce one assertive color or switch to a compact light-on-dark card. *Love Child* opens with soft magenta type on black, then uses prominent yellow text.

**Type**: Separate the release title, section name and credits. A block sans, a condensed face or a plain label can do the job. Set the title on its own field or against a quiet zone of the shot. Match the level of graphic treatment to what the label identifies.

**Texture**: Curvature and dark corners belong to a bounded optical view. Texture may also come from an edited insert, a source recording or a transfer. A clean frame around a soft source and crisp controls preserve that distinction.

**Shape**: Keep a rectangular picture field. Within it, push the near pavement, ramp or ledge forward and bend an edge toward the frame corner. Use a square, unwarped title field when a title introduces the next part.

**Motion**: Sections can separate by a cut or a graphic over an image. In an archive, reveal the selected section’s title and image together on deliberate selection. An immediate, still change is a proposed interface behavior. It exposes the same chapter and offset with reduced motion.

**Spatial**: Keep the foreground substantial and a location cue visible beyond it. The picture can switch from close footage to a wider location view or a separate title. Maintain the identity of the parent release through the change.

**Cultural markers**: Filmers, crews, skate spots, part and montage credits, and video hand-to-hand circulation. The Sony VX1000 and Century Optics MK1 fisheye are one influential MiniDV-era pairing. Palace’s *Palasonic* is a later documented VHS production.

## Non-Negotiables

**Non-negotiables**: A skate release or part supplies the context. The framed view gives the location a point of view. A title, credit or chapter cue locates the view in an edited sequence. The white index card in *Rubbish Heap* uses ordinary printed-looking type and numbers to establish that sequence.

## Connotation

**Mode**: Nostalgic quotation or contemporary continuation of crew-made skate video. Crediting the filmer and naming the spot or part conveys local authorship.

## Related / Subsets

For an archive chapter browser, `skate-deck-screen-print` would organize the selection around each board’s maker, edition and graphic. Skate-video chapters use an offset and parent release to place each image in a sequence. `slasher-vhs-rental` serves a box-front and rental-shelf encounter. `grunge-typography` uses letter and layout disruption as a print and editorial grammar.

## Frontend / UI Guidance

Build the chapter picker for a fictional release such as *Underpass Sessions*. Changing from “Opening ramp” to “West yard after the last train” changes the title, offset and original spot illustration together. The release name stays beside the offset. Use native controls in a straight, readable column outside the picture. The picker fails when hiding the picture removes the part name or time, or when the selection and caption refer to different parts.

Check the picker at 320 px and larger text. Let the long part title wrap while preserving the recording name, timestamp and keyboard focus. Use an original image of an empty location or a CSS illustration to model the low viewpoint and bent foreground. Place any experimental lettering inside the visual treatment and give each chapter an ordinary text label.

## CSS Translation

Use a proposed `aspect-ratio: 4 / 3` for the stand-alone poster field, low-contrast edge falloff inside the image, and a square title field. For the chapter test, `#f7f4e9` on `#111414` keeps labels clear and `#efff9b` marks keyboard focus. Use a still switch with no repeated noise or flashing. Let the control column size to its content.

## Typography / Fonts

Use a clear system sans for chapter labels, offsets and credits. An optional condensed display face can identify the release, with a regular-width fallback if a script or long title needs it. Keep a flat, readable part title even when the illustrated frame uses drawn lettering.

## Cultural / Ethical Notes

Credit filmers, editors, crews and releases when citing their work. Use original or cleared imagery for the interface and get separate permission for reproduction and cropping of source footage.

## Anti-Patterns

- Warping the title, timestamp or focus indicator with the picture.
- Giving every scene the same colored wash or treating softness as a capture credit.
- Requiring playback or rapid animation to identify the selected chapter.
- Substituting a static product badge for the relationship between a release and its parts.
