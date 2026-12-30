# Lotto and its two retail neighbors

## Decision on 2026-12-29

The [new count](../knowledge/aesthetics/lotto.md#independent-review-2026-12-29) replaces the declared 20 with **35 independently checked designs**. It includes the two designs in the [earlier comparison](current-synthesis-319.md). The old denominator remains unknown. The [ledger](../knowledge/aesthetics/lotto/media-ledger.json) records each inspected issuer still, including excluded editions, and the [disposition](../knowledge/aesthetics/lotto/research-disposition.json) records what would justify further work. The standard rating rests on a recurring relationship across three issuers, including cases with no conventional prize grid. It applies to contemporary US ticket graphics.

A reader can check that relationship in [Hot Hand Blackjack](../knowledge/aesthetics/lotto.md#hot-hand-blackjack). Compare hand 1 across the two images. Four card backs become two addends and one dealer total. The printed amount belongs to that hand even though 10 plus 6 falls short of 17. Treating every visible amount as a win would give the wrong answer. This also explains why removing every casino motif was a poor test of fidelity.

## Application checks

These are editorial walkthroughs of three proposed, fictional specimens with no cash value. They test the reading order without borrowed artwork. They establish no results about user performance or historical motion.

| Brief | Action and result | Where the design can fail |
|---|---|---|
| Practice sums | Put a bold “Beat 17” above numbered hands. Reveal hand 1 to show 10 + 6 beside the target and a written “Below 17”. Each hand has its own point value, as each [blackjack hand](../knowledge/aesthetics/lotto.md#hot-hand-blackjack) has its own amount. | A grand total across all hands loses the rule. A seat and a chip balance put the reader at a table. |
| Check a spelling puzzle | Print the words and a separate score key for each grid. Reveal a letter with the keyboard. Mark the matching cells and update that puzzle’s word count. The [crossword](../knowledge/aesthetics/lotto.md#wild-cherry-crossword) keeps its words in view throughout. | A page-wide cover hides the reference words. On a narrow screen each key must travel with its puzzle. |
| Find a location on a trail map | Give a numbered challenge its own covered coordinate. Reveal “B4” and outline B4 on a map with a legible key. Follow the coordinate strip and indexed field of [Sunken Treasures](../knowledge/aesthetics/lotto.md#sunken-treasures). | A map pin alone loses the comparison. Keep the revealed coordinate, target legend and specimen line readable together after zoom. |

The transferable feature is a compact printed offer with a field to uncover and a specific way to read the result. In all three trials a plain button can show the result directly. The actual press, progress threshold, focus behavior and grading are proposals.

## Why the two related entries stay limited

Both neighbors in the Lotto entry put numbers into tight rows at a retail counter. The decision worth checking is which number can be hidden, and until when. On 2026-12-29 the review reopened the following evidence. No new interface work entered either count.

**[B2B Quick-Order Grid](../knowledge/aesthetics/b2b-quick-order-grid.md#adobe-commerce-quick-order) · 11 works.** In Adobe’s [1490 × 264 example](https://experienceleague.adobe.com/en/docs/commerce-admin/b2b/media_1bae8e17034bb95f9970d13c51f3976e9cb8829dd.png) WB01 and quantity 1 remain visible above an options warning. [Method 2](https://experienceleague.adobe.com/en/docs/commerce-admin/b2b/quick-order) allows the buyer to choose options in the cart. A warning alone cannot establish that a row blocks the next step. [Shopify’s volume pricing example](https://help.shopify.com/en/manual/b2b/catalogs/quantity-pricing) tests the other direction. Two colors can share a product while each must meet its own threshold. Keep the [current recommendation](../skills/aesthetic-literacy/aesthetics/b2b-quick-order-grid.md#information-structure--interaction) to identify which lines contribute to a subtotal and explain what must be resolved before commitment. The manuals do not show authenticated recovery through resubmission after mixed failures. That remains the [open limit](../knowledge/aesthetics/b2b-quick-order-grid/research-disposition.json).

**[Convenience-Store Back-Office Grid](../knowledge/aesthetics/convenience-store-backoffice.md#direct-media-audit) · 14 works.** Page 29 of the [CStoreOffice Inventory Manual](https://help.petrosoftinc.com/Content/Useful_Resources/Downloads/Inventory_Manual.pdf#page=29) distinguishes the blind cycle count from an audit ticket showing expected stock at generation. The [publisher’s online instructions](https://help.petrosoftinc.com/content/Inventory/Counts/Itemized_Inventory/cycle_counts.htm) repeat that distinction. They describe the same feature. Retain the [role-specific guidance](../skills/aesthetic-literacy/aesthetics/convenience-store-backoffice.md#cultural--ethical-notes). A clerk can record a count without seeing the expected figure. A reviewer needs the basis for a discrepancy. Neither publication shows the handoff on a live store floor or establishes fuel reconciliation practice. Keep the [documented limit](../knowledge/aesthetics/convenience-store-backoffice/research-disposition.json).

## Reproduce the decision

Run the ledger audit, then compare the [editorial inventory](research-inventory.md#current-research-queue) at the previous revision and the committed change. The earlier queue contains Lotto. The reviewed entry should report 35 declared and checked works, a matching count, no ledger errors and a documented limitation outside the queue. Neither neighboring entry changes rating or disposition.

```sh
python3 scripts/audit_media.py knowledge/aesthetics/lotto/media-ledger.json
python3 scripts/research_inventory.py --editorial --revision 6604bf56013feaf24443850cf801ddfae56e086c > before.json
python3 scripts/research_inventory.py --editorial --revision HEAD > after.json
python3 scripts/validate_profile.py --authoring-base 6604bf56013feaf24443850cf801ddfae56e086c
make check
```

If a provenance or duplication finding changes the count, preserve this study as a dated account, correct the ledger and reconsider the rating and disposition together. Retain the June correction even if a new count happens to equal 20.
