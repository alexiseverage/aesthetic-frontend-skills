# Stage pennant kit

[Open the working kit](index.html). Choose a reversible pennant with a finished length of 48 cm. Find the two required panels, check the 50 cm cut length, and advance to the instruction to align both V notches. The workshop, dimensions, copy and diagram were made for this example.

## Installed guidance review

The [installed Vintage Costume Pattern entry](../../../skills/aesthetic-literacy/aesthetics/vintage-costume-pattern.md) ties the labeled result to dimensions, part counts and an operation. [McCall 7912](../../../knowledge/aesthetics/vintage-costume-pattern.md#mccall-7912) cross-references the front and back with view letters. [Simplicity S3063](../../../knowledge/aesthetics/vintage-costume-pattern.md#simplicity-s3063) demonstrates a current way to key a mark and name a piece inside a numbered step.

The earlier guidance already called for views, sizing and a step navigator. The revised guide specifies which identifiers and measurements have to recur and how a sign stays useful without the image. On the same brief, a storefront card would help the visitor identify and purchase a finished pennant. The kit needs to say which pieces to cut and which marks to match. The sign key, state and step remain usable when the original diagram is hidden. One author reviewed and built the proof from the revised entry. The comparison used one working version.

## Browser verification

A heading-only fixture failed because it exposed no view, dimension or materials state. The completed proof passed pointer selection at 1280 px. At 320 px with 200% text, reduced motion and the diagram hidden, keyboard navigation selected B and 48 cm, announced the two panels and cut dimension, and reached the matching instruction. The test also checks Back, keyboard focus at the final step and zero horizontal overflow. During development, the initial macOS select treatment failed the keyboard check and was replaced with native radio groups.

Run with Chrome installed and `@playwright/test` available to Node.

```sh
node docs/examples/stage-pennant-kit/check.cjs
```

The original example uses the [repository license](../../../LICENSE) and contributes zero historical works.
