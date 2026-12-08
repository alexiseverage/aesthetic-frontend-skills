---
slug: convenience-store-backoffice
label: Convenience-Store Back-Office Grid
family: vernacular-commercial
era: 1990s–present
aliases:
- c-store backoffice
- convenience store operations dashboard
- fuel retail backoffice
status: canonical
evidence_level: limited
related:
- high-performance-hmi
- b2b-quick-order-grid
subsets: []
---

# Convenience-Store Back-Office Grid

Convenience-Store Back-Office Grid is a working interface for people who maintain a store’s records. Be precise about what the adjacent quantities mean. At a receiving desk, three cases of six add 18 units. At a count station, entering 29 units can replace a recorded 30. Put each quantity beside the same item identity and the document or reason that explains the change. [Inspected product evidence, 2018–2026](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/c5216bea34aa84bb7ae864aebdcff985cd7b3e26/knowledge/aesthetics/convenience-store-backoffice.md)

## Scope

Apply it to price books, inventory, receiving, reconciliation and store reports. Fuel, shift closeout and promotion modules are other store-side briefs. The evidence behind this entry addresses merchandise workflows.

## 7-Dimension Profile

**Palette**: Keep record surfaces and rules quiet. Use an action accent for posting or selection and a written status for missing stock or a discrepancy. Negative quantities can be ordinary numerals with a clear sign.

**Type**: Set item codes and quantities in legible type, with stable numeric alignment. Leave enough space for a long description, pack basis or document number. Label every quantity with its role and unit.

**Texture**: Use row rules, light striping or input outlines to make each amount track back to its item. For print, retain the row anchors and blank count cells. Section lines can distinguish subtotals and posting batches.

**Shape**: Rectangular cells and compact controls help align repeated figures. A focused single-item form is valid when it keeps the item, unit, changed amount and result available together.

**Motion**: The sources document settled states and confirmations. For a new implementation, update the text directly and keep an accessible posting result. Timestamps, audit rows and focus transfer can explain the state with no motion.

**Spatial**: Give store, shift or delivery context a fixed place above the records. Keep identifiers at the start of a row. Place comparable figures in adjacent columns or named fields. Put posting history after the working set so the batch action has a verifiable outcome.

**Cultural markers**: UPC and vendor item numbers, case/each conversion, invoice and delivery references, on-hand inventory, counted amounts, reasons and separate posting states. Use fuel, lottery or price-book terms when the task includes those objects.

## Non-Negotiables

**Non-negotiables**:

- Anchor each stock line with its item and the scope of the store record.
- Identify an incoming quantity, a replacement count and a signed adjustment as different operations.
- Keep item and unit labels legible at narrow widths. Preserve explicit posting state and a retrievable reason or document reference where applicable.

## Connotation

Practical and accountable. A store worker can locate an item, reconcile it and explain the result at handover.

## Related / Subsets

- [B2B Quick Order Grid](b2b-quick-order-grid.md) has the same SKU and case-size vocabulary. On a brief about an oat-drink delivery, its purchaser prepares four cases of six and checks the order cost. Back-office receiving preserves three cases received, the shortage of six units and the changed on-hand balance once posted.
- Cashier checkout totals a shopper’s selection and captures tender. Back-office receiving and correction account for inventory movement outside that transaction.
- [High-Performance HMI](high-performance-hmi.md) communicates a process reading and its reference range. A store discrepancy arises from a delivery, count or other auditable record.

## Frontend / UI Guidance

Keep the document scope and posted state within reach when the editor changes.

## Information Structure / Interaction

**Source observation**: Read the [source invoice](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/c5216bea34aa84bb7ae864aebdcff985cd7b3e26/knowledge/aesthetics/convenience-store-backoffice.md#cstoreoffice-manual-invoice-receiving) at page 15. The item and pack basis lead to the unit and case amounts and the invoice totals below. Compare [IT Retail’s single-item form](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/c5216bea34aa84bb7ae864aebdcff985cd7b3e26/knowledge/aesthetics/convenience-store-backoffice.md#it-retail-quick-inventory), where receiving and correction use the same item fields but different quantity inputs. Preserve this distinction if a ledger row becomes a compact form.

**Proposed adaptation**: Open the [worked delivery reconciliation](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/c5216bea34aa84bb7ae864aebdcff985cd7b3e26/docs/examples/delivery-reconciliation/README.md). Find the short line by item and confirm that three cases of six add 18 units to the recorded 12. Post the receipt and retain the shortage of one case. Then enter a physical count of 29 with its reason. The history should show separate receipt and correction entries, with the correction changing 30 to 29. Those controls, keyboard focus behavior and exact quantities are proposed design choices.

On a narrow display, let complete labels and product names wrap. Stack the same item, transaction quantity, unit and result in ordinary reading order. A proof fails if a user could read 29 as an amount to add, if the case count loses its unit basis or if recording the count rewrites the receipt event. Keep the submitted result readable with reduced motion or forced colors.

## CSS Translation

- Use quiet ledger surfaces, tabular numerals, subtle separators and clear text for exceptions.
- Give labels room to wrap above their values and allow item identity to take a full row on small screens.
- Give field focus its own visible outline. Use written results and visible button states for successful or incomplete actions.

## Typography / Fonts

A sturdy UI sans with tabular numerals is a proposed default. Keep complete fields such as “Counted units” where space permits. If an abbreviated stock term is necessary, support recognition with a visible expanded label or accessible name.

## Cultural / Ethical Notes

A blind count can omit the expected value until verification. Choose the information visible to each role so a manager can compare quantities after counting without instructing the worker to copy the expected stock. Preserve attribution and movement history for consequential updates.

## Anti-Patterns

- A purchase cart or checkout total in place of a store stock record.
- An unlabelled quantity field that sometimes adds delivery units and sometimes replaces stock.
- A row that loses the item, unit or reason during reflow.
- Status conveyed only by color or a disappearing animation.
