---
slug: lotto
label: Lotto Scratcher Commerce
family: vernacular-commercial
era: 1970s–present
aliases:
- scratch-off
- scratch ticket
- instant-win ticket
- state lottery scratcher
status: canonical
evidence_level: standard
related:
- casino
- convenience-store-backoffice
- b2b-quick-order-grid
subsets: []
---

# Lotto Scratcher Commerce

A scratch ticket sells a game at a glance, then tells the reader how to check a result. Start with the comparison the reader will make. Which part stays visible, which part opens and which prize or score belongs to it?

## Scope

Use this direction for fictional scratch cards, puzzle reveals and studies of retail ephemera. Keep any demo clearly non-redeemable. Avoid real-money gambling flows.

The [independent review](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/9f87ced0569fb17257ca99a0e2a31146b9b50a26/knowledge/aesthetics/lotto.md#independent-review-2026-12-29) supports **standard** for 35 designs across 50 stills from Wisconsin, South Carolina and Ohio. It includes the [earlier comparison](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/800565f4c85101e2fc3de12558a278ead9d4244e/knowledge/aesthetics/lotto.md#direct-media-audit) of four stills showing two Wisconsin games covered and revealed. June’s original count of 20 remains unverified.

## 7-Dimension Profile

**Palette**: Choose a bright accent for the offer and a separate high-contrast field for checking results. In Lion’s Share, gold marks on purple give way to black numbers on pale green.

**Type**: Set the short title in bold outlined lettering or script. Give game numbers, prize labels and instructions a compact, consistent reading order. The title can stay large even when the prize line disappears.

**Texture**: A solid illustration can cover the field. Veggie Cash uses green peas on black. Gold Vault Extra Play suggests metal with highlights and shadows. Paper grain, grey/silver latex, residue and debris are optional simulations. The images cannot identify the coating.

**Shape**: Frame each game or number its play spots. Reindeer Countdown numbers scattered figures. Bonus Cash Wheel points from a central grid to labeled wedges.

**Motion**: The stills show no gesture or timing. In the proposed interaction, dragging uncovers only the brush path. A single brush click leaves a small mark. Require substantial coverage for the brush to finish. Offer a separate Reveal button that works by keyboard or pointer without dragging.

**Spatial**: Pair the retail headline with a compact form. On Hot Hand Blackjack the headline sits left of four hands. Alternating bands give way to rules that keep each hand, dealer total and amount together.

**Cultural markers**: A price badge, issuer name, multiplier instruction and validation area recall a printed counter sale. Invent a clearly fictional issuer and use an unmistakable specimen mark in place of a genuine validation code.

## Non-Negotiables

**Non-negotiables**:

- A compact ticket with a prominent offer and smaller play instructions.
- An identifiable covered field and a rule for checking its contents against a target, key or other revealed values.
- A result that stays attached to its own hand, row or puzzle.
- Visible fictional, non-redeemable, no-cash-value framing for demos.

## Connotation

**Mode:** nostalgic quotation or a study of retail ephemera. The bright promise attracts attention. The small print earns its space by explaining what to check.

## Related / Subsets

[Casino Neon Tableplay](casino.md) might organize a blackjack exercise around seats and stakes. Hot Hand Blackjack instead asks readers to compare four printed hands with their respective dealer totals. A chip can even be a scratch ticket’s multiplier symbol, as in Fish & Chips.

For the same shop, a [back-office grid](convenience-store-backoffice.md) reconciles stock against a count and a [quick-order grid](b2b-quick-order-grid.md) pairs a supplier variant with an editable quantity. Neither job needs a prize reveal. Crossword and bingo tickets are variations within Lotto.

## Frontend / UI Guidance

Read the instructions before moving small labels into a validation strip. On South Carolina’s Junior Jumbo Bucks, **Serial Number** is the target. The revealed 9 matches a 9 in the lower right. Keep that target with the comparison even on a narrow screen.

## Information Structure / Interaction

**Source observation**: Wild Cherry Crossword shows two readable grids beneath covered letters. Its first key sits to the left of its puzzle and the second to the right. Both keys stay visible after the letters appear.

**Proposed adaptation**: For a spelling challenge, keep both grids legible while the reader uncovers a letter. Mark each match and show a word count beside the appropriate key. Let “Reveal letter” produce the same result with the keyboard or a tap. Announce the letter and updated counts. At narrow widths put each key directly below its puzzle. If a reader must scroll past the next puzzle to find the first score, the grouping has failed.

## CSS Translation

- Give the ticket and the revealed field separate fills. Keep the key on a solid surface with a distinct focus outline for its controls.
- Start with a square frame and a 2px rule around each puzzle and its key. Use a smaller dotted divider between the score bands.
- Reserve foil gradients, paper grain and scratch residue for nonessential artwork. Keep a clear margin around the specimen notice.
- Use a grid for the headline and play area. Stack them when space runs short. Keep each key in the same group as its puzzle.
- Apply the mask to the covered field alone. Skip animated clearing and particles under reduced motion.

## Typography / Fonts

Try a heavy sans or script for a short title. Use a readable system sans for instructions and `font-variant-numeric: tabular-nums` for aligned scores. Let “Letters revealed” wrap before its count gets pushed into the next group.

## Cultural / Ethical Notes

Do not create deceptive gambling flows. Keep the specimen notice visible after reveal. Avoid real-money conversion pressure and never require dragging.

## Anti-Patterns

- A table scene that displaces the numbered ticket fields or their instructions.
- A brush that clears every field on first contact, or a gesture with no equivalent button.
- Real-money urgency or manipulative gambling copy.
- Metallic effects behind critical instructions.
- Coupon/flyer design without conceal/reveal ticket logic.
