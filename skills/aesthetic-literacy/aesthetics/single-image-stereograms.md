---
slug: "single-image-stereograms"
label: "Single-Image Stereograms"
family: "digital-internet-native"
era: "1990s stereogram books and continuing digital stereogram practice"
aliases: ["Autostereograms"]
status: canonical
evidence_level: standard
related: ["stereograph-mounts"]
subsets: []
---

# Single-Image Stereograms

## Scope

A single field contains horizontal repetitions whose local separation encodes depth. Alignment marks and a depth key distinguish the image from an ordinary optical repeat.

## 7-Dimension Profile

**Palette**: Use a restricted, high-detail carrier palette. Local changes in disparity, rather than a coloured outline, encode the subject.

**Type**: Keep reading instructions outside the carrier. Pair a short caption with two independent alignment marks.

**Texture**: Repeat a noisy tile or motif across each scanline. Vary the separation over the hidden relief while preserving local correlations.

**Shape**: A single rectangle contains the entire view. Paired guide dots indicate the separation; a companion key exposes the silhouette.

**Motion**: The underlying image stays still. A viewer can choose an explicit depth key without animation or time pressure.

**Spatial**: Provide horizontal extent for several repeats and an uncluttered margin for viewing guides.

**Cultural markers**: Name the artist or the relevant scientific source. Magic Eye is a particular publisher and brand within a wider stereogram practice.

## Non-Negotiables

**Non-negotiables**: Repeat a noisy tile or motif across each scanline. A single rectangle contains the entire view.

## Connotation

**Mode:** Contemporary translation of a documented source form. A viewer can search slowly for depth while another uses the depth map. The design accommodates both readings of one plate.

## Related / Subsets

Compare [Stereograph Mounts](stereograph-mounts.md). Two copies of an ordinary picture, a red/cyan offset or a generic moiré do not encode a single-image relief.

## Frontend / UI Guidance

Place a pair of alignment marks outside the image. Let the selectors carry a short strip with a local change in repeat spacing. Generate each new pixel from the pixel one separation to its left after a short seed strip. Reduce that separation inside a chosen region; keep the dots one background period apart.

## Information Structure / Interaction

**Source observation**: Magenta and blue texture repeats in narrow columns while correspondence shifts across the middle. [Reference](https://staff.science.uva.nl/u.endriss/gallery/)

**Proposed adaptation**: Inspect an original encoded relief, switch the shape and reveal a flat depth key.

## CSS Translation

Keep canvas aspect ratio fixed and use nearest-neighbour scaling. Two separate marks and a short patterned margin preserve the viewing protocol when the carrier is covered.

## Typography / Fonts

Keep reading instructions outside the carrier. Pair a short caption with two independent alignment marks.

## Cultural / Ethical Notes

Artists use photographic, tiled and random-dot carriers. The curated views establish horizontal correspondence; hidden subject identification need not be asserted.

## Anti-Patterns

Two copies of an ordinary picture, a red/cyan offset or a generic moiré do not encode a single-image relief.
