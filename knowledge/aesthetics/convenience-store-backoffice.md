---
slug: convenience-store-backoffice
label: Convenience-Store Back-Office Grid
first_researched: "2026-06-16"
last_updated: "2026-12-08"
source: mixed
image_count: 14
authoring_format: 1
evidence_level: limited
evidence_limitations: "Vendor manuals and demo data from 2018–2026 dominate. One operator procedure documents practice without showing production software. Earlier releases, live stores and broader fuel workflows remain unverified."
new_aesthetic: false
aliases: ["c-store backoffice", "convenience store operations dashboard", "fuel retail backoffice"]
---

# Convenience-Store Back-Office Grid

## Current Synthesis — 2026-12-08

Convenience-Store Back-Office Grid is a catalog name for store-side inventory, receiving and reconciliation forms and ledgers. In the [2020 CStoreOffice invoice](#cstoreoffice-manual-invoice-receiving), the vendor, invoice and shift scope the selected item line, where case quantity, units per case and the unit and case prices are distinct. The [2018 CATAPULT count worksheet](#catapult-physical-inventory-worksheet) instead places a recorded value, an editable count and the calculated variance on the same identified row. [IT Retail’s 2026 Quick Inventory](#it-retail-quick-inventory) preserves the difference in a single-item form. Receiving asks for an amount to add and displays on hand beside it. Adjustment in that form lets the operator enter the corrected total directly.

The current sample describes five vendors’ documented grocery or convenience workflows between 2018 and 2026. Most product views are training examples. The [Save A Lot procedure](#save-a-lot-distribution-center-receiving-procedure) establishes why operators need to keep the store, invoice and item identifiers together, with no screen reproduction. The term is descriptive. An origin date, historic practitioner name, 1990s interface lineage, and conventions for fuel or shift-closing screens remain unverified.

## Dimension Synthesis

| Dimension | Observed relationship and variation | Confidence and limits |
|---|---|---|
| Palette | CStoreOffice uses pale cells and blue chrome. RetailzPOS uses dark table headings and red action buttons. IT Retail uses quiet stripes and orange-red action controls, while its negative on-hand figures use ordinary dark text. Some arrows and color outlines in the figures are tutorial marks. | Moderate for low-noise tabular surfaces and variable action accents. Exception hue is product-specific. |
| Type | Compact sans labels, short stock terms, identifiers and repeated numeric columns in CStoreOffice, CATAPULT and IT Retail. CATAPULT reports fixed decimal precision. CStoreOffice can indicate a negative number with parentheses. | High for function and hierarchy in the inspected tables. Typeface names, contrast ratios and precise sizes are unknown. |
| Texture | CStoreOffice and ZKPOS use fine ledger rules and printed-report frames. CATAPULT and IT Retail use striping to hold a row across columns. IT Retail's single-item form uses input outlines instead. | High for visually separating comparison rows and entry fields. Striping is a variant. |
| Shape | CStoreOffice invoice cells carry inline edits. RetailzPOS and IT Retail place a distinct rectangular editor near a readout or posting list. ZKPOS shows a separate product-search dialog inside a receiving task. | Moderate. An operator can see the item and its transaction context in several shapes. |
| Motion | The manuals show settled editor, pending or confirmation states. RetailzPOS documents saving for later and committing as distinct actions. IT Retail describes calculation and confirmation. | Settlement is documented. Timing, easing, keyboard shortcuts and focus behavior of the source products remain unknown. |
| Spatial | Store, job or document context scopes rows. Item identifiers anchor columns for pack/units, existing stock and changes. In a stock report, the quantity can instead sit by a threshold or movement columns. | High for the scoped item/value relationship. A persistent sidebar and compact desktop grid are forms observed in this sample. |
| Cultural markers | A store receives against an invoice or delivery, handles cases and selling units, records reasons for differences and reports resulting stock. Save A Lot ties discrepancies to a credit memo. Department totals in IT Retail show a valid item-free aggregate. | High for stocked merchandise in this sample. Fuel, lottery, tobacco compliance and shift accounting need their own evidence. |

## Image Descriptions

- The populated CStoreOffice invoice uses two stacked lines to keep pack math with item identity, entry controls and totals. [Manual, p. 15](https://help.petrosoftinc.com/Content/Useful_Resources/Downloads/Inventory_Manual.pdf#page=15)
- The CATAPULT worksheet keeps the editable count on the same line as the recorded quantity and variance. [Reference guide, p. 97](https://www.ecrs.com/wp-content/uploads/assets/catapult_5_4_x-master-reference-guide.pdf#page=97)
- The RetailzPOS adjustment preview shows an adjustment of five beside an on-hand value of zero while the batch remains open. [Manual, p. 133](https://www.retailzpos.com/wp-content/uploads/2023/05/RetailzPOS-Back-Office-Manual_compressed.pdf#page=133)
- IT Retail’s Quick Inventory receiving view has two quantity fields below the item identity. Adjustment retains only the editable on-hand field. [Receiving image](https://knowledge.itretail.com/hubfs/_Markt%20POS/Markt%20KB%20Assets/qib05.png) · [Adjustment image](https://knowledge.itretail.com/hubfs/_Markt%20POS/Markt%20KB%20Assets/qib02.png)
- The ZKPOS physical stock report places receiving, returns, spoilage and sales alongside the ending balance for the same item. [Manual, p. 39, third figure](https://forum.zktecopos.com/wp-content/uploads/2022/09/ZKPos-Supermarket-Back-Office-User-Manual4.5.5.pdf#page=39)

## Direct Media Audit

The [ledger](convenience-store-backoffice/media-ledger.json) records 23 source-view records, of which 21 were inspected at useful scale. The 14 qualifying works are four complete native screenshots and ten distinct product interfaces or reports embedded in PDFs. The sample spans five publishers. Petrosoft contributes three, RetailzPOS two, ECRS two, IT Retail four and ZKTeco three. The floor of ten was reached. The working target of thirty was unmet.

Five secondary views are grouped with their underlying work. CStoreOffice’s empty and populated invoice are one work. Its pending ticket list, printed specimen and populated count editor were treated as one counting workflow. The RetailzPOS pages show the adjustment list, entry and pending save states. IT Retail’s two single-item modes form one work. Tutorial callouts, cropped repeats and separate example items within each view add no work. A separately named inventory valuation report and physical movement report each have an independently identifiable purpose and locator even when both are printed in the same manual.

The full-size inventory audit also includes the IT Retail purchase-order comparison and Save A Lot’s source text, both outside the qualifying count. The two June links are retained as unresolved historical leads. Petrosoft’s product overview furnished no identifiable audited work, and the old iRely URL could not be retrieved during review. Exploratory inspections of the Petrosoft write-off instruction page 53, RetailzPOS distributor administration page 142 and ZKPOS page 31 added no stock-screen evidence. ZKPOS page 31 pairs a Stock Transfer heading with a Stock Return image, so this page does not establish transfer behavior. No thumbnails or YouTube snippets are counted. Five source PDFs and six original IT Retail PNGs were retrieved to temporary storage for analysis. No third-party files are retained or reproduced in the deliverables. One original HTML demonstration adds zero historical works.

Searches for earlier and independently operated stores expanded from stock, inventory counts and corrections to shift tickets, stock receiving, POS, DSD and grocery receiving SOPs. They yielded the Save A Lot procedure, the [USDA-sponsored survey of small retailers’ scanner use](https://fns-prod.azureedge.us/sites/default/files/resource-files/SNAPScanner-Capability.pdf#page=47), and additional vendor documentation. The survey records retailer descriptions of both wholesaler-fed catalogs and manual receiving updates. Product tutorials and demo pages dominate the visual material. ECRS describes its virtual workstation as part of training, and the older PDI C-Store Essentials help URL redirects to the legacy help portal. Publicly inspectable operators’ production screens and pre-2018 convenience examples remain the main gap. [ECRS training](https://ecrs.com/resources/training/cat-u-online/) · [PDI legacy help](https://help.pditechnologies.com/LegacyCStoreEssentials/)

## Analysis

For implementation, inspect the lower right of the CATAPULT count worksheet and the upper and populated portions of the CStoreOffice invoice. The same item-identity anchor works across tabular entry, compact detail and paper count tickets. What changes is the meaning of the adjacent numeric field. Choose the companion fields for the transaction. A receiving line needs a supplier or document reference plus quantity and pack basis. A correction needs a recorded value, an explicit count or delta, a reason when applicable, and a result. Show both original entered units and the converted stocking units where they differ.

The late sample adds an important exception. A single-item editor can omit the grid while keeping each amount and its role together. An aggregate valuation report can omit the item code at department scope without losing its distinct cost and retail totals. A blind count ticket can omit the expected count on purpose. The CStoreOffice manual documents that it offers both a blind cycle-count ticket and an audit ticket showing expected quantity. A comparison default at review time need not become a requirement during physical counting. [CStoreOffice Inventory Manual, p. 29](https://help.petrosoftinc.com/Content/Useful_Resources/Downloads/Inventory_Manual.pdf#page=29)

Use steady text feedback in the [original delivery reconciliation](../../docs/examples/delivery-reconciliation/README.md). The sample shows a status for each posting and leaves the separate receipt and count calculations in history. The synthetic workflow, exact spacing, green palette, keyboard focus and narrow reflow are design proposals. The field study did not test product accessibility or show any historical transition timing.

## Connections

- [B2B Quick Order Grid](../../skills/aesthetic-literacy/aesthetics/b2b-quick-order-grid.md) shares repeated identifiers and pack math. On the same SKU, the [IT Retail purchase-order screen](#it-retail-purchase-order-comparison) builds a buyer’s requested quantity and spend. The back-office receiving or correction screen accounts for a quantity delivered or counted and posts an effect on store stock.
- Point-of-sale checkout resolves a shopper’s basket and tender. A system may house both tasks, with items and sales shared between modules. The operator-facing adaptation belongs where stock, invoices or exceptions are reviewed after or outside the sale. [IT Retail checkstand guidance](https://knowledge.itretail.com/article/pos-manager-checkstand-screen)
- [High-Performance HMI](../../skills/aesthetic-literacy/aesthetics/high-performance-hmi.md) also makes exceptions scan quickly. Its immediate operational readings and trend references present a different task from reviewing a vendor document and reconciling a merchandise count.

## Work and Claim Record (v1)

### CStoreOffice manual invoice receiving

- **Work ID:** `cso-manual-invoice`. Petrosoft (product maker), Petrosoft LLC (manual reproduction and named copyright holder). The 2020 PDF is marked public use and all rights reserved. 2020-11-30 PDF metadata, Inventory Manual v2.2. United States, Cochran example. Back-office invoice form.

- **Inspected view:** `cso-invoice-p15` · Still. PDF page 15 at 1309 × 1850 px, center, populated merchandise invoice. Accessed 2026-12-08. [Original source](https://help.petrosoftinc.com/Content/Useful_Resources/Downloads/Inventory_Manual.pdf) · [Inspected view](https://help.petrosoftinc.com/Content/Useful_Resources/Downloads/Inventory_Manual.pdf#page=15)

- **Inspected view:** `cso-invoice-p13` · Still. PDF page 13 at 1309 × 1850 px, top and lower screenshots of the same invoice entry form. Accessed 2026-12-08. [Original source](https://help.petrosoftinc.com/Content/Useful_Resources/Downloads/Inventory_Manual.pdf) · [Inspected view](https://help.petrosoftinc.com/Content/Useful_Resources/Downloads/Inventory_Manual.pdf#page=13)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### CStoreOffice itemized count ticket

- **Work ID:** `cso-count-ticket`. Petrosoft (product maker), Petrosoft LLC (manual reproduction and named copyright holder). The 2020 PDF is marked public use and all rights reserved. 2020-11-30 PDF metadata, Inventory Manual v2.2. United States, Cochran example. Printable and editable cycle count ticket.

- **Inspected view:** `cso-count-p45` · Still. PDF page 45 at 1309 × 1850 px, upper print ticket and lower pending ticket editor. Accessed 2026-12-08. [Original source](https://help.petrosoftinc.com/Content/Useful_Resources/Downloads/Inventory_Manual.pdf) · [Inspected view](https://help.petrosoftinc.com/Content/Useful_Resources/Downloads/Inventory_Manual.pdf#page=45)

- **Inspected view:** `cso-count-p31` · Still. PDF page 31 at 1309 × 1850 px, lower pending-ticket selection view and instructions below it. Accessed 2026-12-08. [Original source](https://help.petrosoftinc.com/Content/Useful_Resources/Downloads/Inventory_Manual.pdf) · [Inspected view](https://help.petrosoftinc.com/Content/Useful_Resources/Downloads/Inventory_Manual.pdf#page=31)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### CStoreOffice itemized stock by tags

- **Work ID:** `cso-stock-report`. Petrosoft (product maker), Petrosoft LLC (manual reproduction and named copyright holder). The 2020 PDF is marked public use and all rights reserved. 2020-11-30 PDF metadata, Inventory Manual v2.2. United States, Cochran example. Filtered stock report.

- **Inspected view:** `cso-stock-p47` · Still. PDF page 47 at 1309 × 1850 px, lower Itemized Inventory By Tags screenshot. Accessed 2026-12-08. [Original source](https://help.petrosoftinc.com/Content/Useful_Resources/Downloads/Inventory_Manual.pdf) · [Inspected view](https://help.petrosoftinc.com/Content/Useful_Resources/Downloads/Inventory_Manual.pdf#page=47)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### RetailzPOS purchase bill

- **Work ID:** `retailz-purchase-bill`. RetailzPOS (product and manual). The 2023 interface footer names RetailzPOS as copyright holder. 2023-05 PDF metadata and April 2023 sample bill. Publisher distribution location unresolved. Store purchase bill form.

- **Inspected view:** `retailz-bill-p120` · Still. PDF page 120 at 1308 × 1850 px, purchase-bill screenshot and Ordered Item grid. Accessed 2026-12-08. [Original source](https://www.retailzpos.com/wp-content/uploads/2023/05/RetailzPOS-Back-Office-Manual_compressed.pdf) · [Inspected view](https://www.retailzpos.com/wp-content/uploads/2023/05/RetailzPOS-Back-Office-Manual_compressed.pdf#page=120)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### RetailzPOS inventory adjustment

- **Work ID:** `retailz-adjust`. RetailzPOS (product and manual). The 2023 interface footer names RetailzPOS as copyright holder. 2023-05 PDF metadata and April 2023 sample adjustment. Publisher distribution location unresolved. Inventory adjustment form and batch list.

- **Inspected view:** `retailz-adjust-p133` · Still. PDF page 133 at 1308 × 1850 px, upper filled row and lower save confirmation. Accessed 2026-12-08. [Original source](https://www.retailzpos.com/wp-content/uploads/2023/05/RetailzPOS-Back-Office-Manual_compressed.pdf) · [Inspected view](https://www.retailzpos.com/wp-content/uploads/2023/05/RetailzPOS-Back-Office-Manual_compressed.pdf#page=133)

- **Inspected view:** `retailz-adjust-p132` · Still. PDF page 132 at 1308 × 1850 px, upper adjustment entry and lower Add item state. Accessed 2026-12-08. [Original source](https://www.retailzpos.com/wp-content/uploads/2023/05/RetailzPOS-Back-Office-Manual_compressed.pdf) · [Inspected view](https://www.retailzpos.com/wp-content/uploads/2023/05/RetailzPOS-Back-Office-Manual_compressed.pdf#page=132)

- **Inspected view:** `retailz-adjust-p129` · Still. PDF page 129 at 1308 × 1850 px, adjustment batch list and Add entry point. Accessed 2026-12-08. [Original source](https://www.retailzpos.com/wp-content/uploads/2023/05/RetailzPOS-Back-Office-Manual_compressed.pdf) · [Inspected view](https://www.retailzpos.com/wp-content/uploads/2023/05/RetailzPOS-Back-Office-Manual_compressed.pdf#page=129)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### CATAPULT physical inventory worksheet

- **Work ID:** `catapult-physical-count`. ECRS (product and reference guide reproduction). Reproduction terms unconfirmed. 2018-06-12 PDF metadata, CATAPULT 5.4.X. United States, Hometown Grocer demonstration. WebOffice count worksheet.

- **Inspected view:** `catapult-count-p97` · Still. PDF page 97 at 1430 × 1850 px, lower stock grid, rows below enlarged tutorial ovals. Accessed 2026-12-08. [Original source](https://www.ecrs.com/wp-content/uploads/assets/catapult_5_4_x-master-reference-guide.pdf) · [Inspected view](https://www.ecrs.com/wp-content/uploads/assets/catapult_5_4_x-master-reference-guide.pdf#page=97)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### CATAPULT inventory adjustment detail

- **Work ID:** `catapult-adjust-detail`. ECRS (product and reference guide reproduction). Reproduction terms unconfirmed. 2018-06-12 PDF metadata, 2016 example worksheet. United States, store identity unresolved. Back-office adjustment detail report.

- **Inspected view:** `catapult-adjust-p95` · Still. PDF page 95 at 1430 × 1850 px, lower Inventory Adjustment Detail and metadata box above the grid. Accessed 2026-12-08. [Original source](https://www.ecrs.com/wp-content/uploads/assets/catapult_5_4_x-master-reference-guide.pdf) · [Inspected view](https://www.ecrs.com/wp-content/uploads/assets/catapult_5_4_x-master-reference-guide.pdf#page=95)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### IT Retail low inventory report

- **Work ID:** `it-low-stock`. IT Retail (product and annotated help image). Reproduction terms unconfirmed. 2025-12-18 help article date. United States, demonstration store identity unresolved. Back End stock report.

- **Inspected view:** `it-low-stock-report` · Still. Original 1439 × 866 px, native screenshot, vendor filters and striped report grid. Accessed 2026-12-08. [Original source](https://knowledge.itretail.com/article/low-inventory-report) · [Inspected view](https://knowledge.itretail.com/hubfs/_Markt%20POS/Markt%20KB%20Assets/lir3.png)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### IT Retail department inventory value report

- **Work ID:** `it-stock-value`. IT Retail (product and annotated help image). Reproduction terms unconfirmed. 2025-12-12 help article date. United States, demonstration store identity unresolved. Back End valuation report.

- **Inspected view:** `it-value-departments` · Still. Original 1035 × 324 px, native screenshot, department tab and table. Accessed 2026-12-08. [Original source](https://knowledge.itretail.com/article/inventory-value-report) · [Inspected view](https://knowledge.itretail.com/hubfs/_Markt%20POS/Markt%20KB%20Assets/ivr04.png)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### IT Retail receive product

- **Work ID:** `it-receive`. IT Retail (product and annotated help image). Reproduction terms unconfirmed. 2025-12-11 help article date. United States, demonstration store identity unresolved. Back End receive-product form and basket.

- **Inspected view:** `it-receive-product` · Still. Original 987 × 771 px, native screenshot, left editor and right products-to-receive pane. Accessed 2026-12-08. [Original source](https://knowledge.itretail.com/article/receive-inventory) · [Inspected view](https://knowledge.itretail.com/hubfs/_Markt%20POS/Markt%20KB%20Assets/recinv07-1.png)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### IT Retail quick inventory

- **Work ID:** `it-quick-inventory`. IT Retail (product and annotated help image). Reproduction terms unconfirmed. 2026-01-06 help article date. United States, demonstration store identity unresolved. Back End single-item stock form.

- **Inspected view:** `it-quick-receive` · Still. Original 502 × 718 px, native Receiving tab tutorial figure, lower two fields. Accessed 2026-12-08. [Original source](https://knowledge.itretail.com/article/quick-inventory) · [Inspected view](https://knowledge.itretail.com/hubfs/_Markt%20POS/Markt%20KB%20Assets/qib05.png)

- **Inspected view:** `it-quick-adjust` · Still. Original 502 × 714 px, native Adjustment tab tutorial figure, lower field. Accessed 2026-12-08. [Original source](https://knowledge.itretail.com/article/quick-inventory) · [Inspected view](https://knowledge.itretail.com/hubfs/_Markt%20POS/Markt%20KB%20Assets/qib02.png)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### ZKPOS supermarket stock receiving

- **Work ID:** `zkpos-stock-receiving`. ZKTeco (product and technical support forum reproduction). Reproduction terms unconfirmed. 2021-07-15 on v4.5.5 manual title page. Demonstration store identity unresolved. Supermarket Back Office receiving form.

- **Inspected view:** `zkpos-receive-p29` · Still. PDF page 29 at 1309 × 1850 px, top and third frames, same receiving form before and after product selection. Accessed 2026-12-08. [Original source](https://forum.zktecopos.com/wp-content/uploads/2022/09/ZKPos-Supermarket-Back-Office-User-Manual4.5.5.pdf) · [Inspected view](https://forum.zktecopos.com/wp-content/uploads/2022/09/ZKPos-Supermarket-Back-Office-User-Manual4.5.5.pdf#page=29)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### ZKPOS supermarket physical stock report

- **Work ID:** `zkpos-physical-stock`. ZKTeco (product and technical support forum reproduction). Reproduction terms unconfirmed. 2021-07-15 on v4.5.5 manual title page. Demonstration store identity unresolved. Supermarket Back Office movement report.

- **Inspected view:** `zkpos-physical-p39` · Still. PDF page 39 at 1309 × 1850 px, third screenshot labeled Physical Stock Report. Accessed 2026-12-08. [Original source](https://forum.zktecopos.com/wp-content/uploads/2022/09/ZKPos-Supermarket-Back-Office-User-Manual4.5.5.pdf) · [Inspected view](https://forum.zktecopos.com/wp-content/uploads/2022/09/ZKPos-Supermarket-Back-Office-User-Manual4.5.5.pdf#page=39)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### ZKPOS supermarket inventory report

- **Work ID:** `zkpos-stock-value`. ZKTeco (product and technical support forum reproduction). Reproduction terms unconfirmed. 2021-07-15 on v4.5.5 manual title page. Demonstration store identity unresolved. Supermarket Back Office item cost and stock report.

- **Inspected view:** `zkpos-inventory-p42` · Still. PDF page 42 at 1309 × 1850 px, top screenshot labeled Inventory Report. Accessed 2026-12-08. [Original source](https://forum.zktecopos.com/wp-content/uploads/2022/09/ZKPos-Supermarket-Back-Office-User-Manual4.5.5.pdf) · [Inspected view](https://forum.zktecopos.com/wp-content/uploads/2022/09/ZKPos-Supermarket-Back-Office-User-Manual4.5.5.pdf#page=42)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### IT Retail purchase order comparison

- **Work ID:** `it-purchase-order`. IT Retail (product and annotated help image). Reproduction terms unconfirmed. 2026-01-05 help article date. United States, demonstration store identity unresolved. Back End purchase-order builder, neighbor comparison.

- **Inspected view:** `it-order-items` · Still. Original 704 × 489 px, native screenshot, Add Product, line-item grid and totals. Accessed 2026-12-08. [Original source](https://knowledge.itretail.com/article/purchase-orders) · [Inspected view](https://knowledge.itretail.com/hubfs/_Markt%20POS/Markt%20KB%20Assets/pob26.png)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### Save A Lot distribution-center receiving procedure

- **Work ID:** `save-a-lot-receiving-sop`. Save A Lot (operator and SOP publisher). Individual reproduction credit and rights unconfirmed. 2020-02-09 printed footer; 2021-02-10 PDF metadata. United States. Operator's receiving procedure, contextual source text.

- **Inspected view:** `save-a-lot-sop-p4` · Source text. PDF page 4 at 1430 × 1850 px, Credit and Return Process, sections 3 and Credit Posting. Accessed 2026-12-08. [Original source](https://home.savealot.com/Docs/DC%20Receiving%20-%20SOP.pdf) · [Inspected view](https://home.savealot.com/Docs/DC%20Receiving%20-%20SOP.pdf#page=4)

- **Handling:** Checked 2026-12-08. Link and analyze only. Display, crop, download offers and production reuse unconfirmed.


### Claims

| ID and basis | Claim, source and scope | Confidence and limit |
|---|---|---|
| `receipt-line` · Observed | CStoreOffice `cso-invoice-p13` and `cso-invoice-p15` place vendor/invoice/shift above an item grid with case quantity and units per case. RetailzPOS `retailz-bill-p120` puts on-hand stock, units received, cases and units per case in a side editor. ZKPOS `zkpos-receive-p29` associates an invoice and receiving person with cost, quantity and tax for each line. | High within the sampled merchandise screens. IT Retail `it-receive-product` uses a split editor and posting list with inconsistent values between its tutorial panes. No arithmetic is inferred from that image. |
| `count-variance` · Observed | CATAPULT `catapult-count-p97` holds the item, current on hand, editable count and variance on one line. `catapult-adjust-p95` groups old, adjustment and new amounts and records a reason. RetailzPOS `retailz-adjust-p133` shows a saved or pending adjustment separately from Commit. | High on the visible field relationship and action labels. The RetailzPOS pending example does not prove how a posted total behaves. |
| `stock-reference` · Observed | CStoreOffice `cso-stock-p47` and ZKPOS `zkpos-physical-p39` put movement quantities beside balance. IT Retail `it-low-stock-report` puts on hand beside its alert threshold. IT Retail `it-value-departments` uses department aggregates instead of a product row. | High for the relevant examples. A threshold is a different comparison from either a quantity movement or a physical variance. |
| `quiet-exception` · Observed | The minus signs in `it-low-stock-report` use ordinary text. Negative balances in `cso-stock-p47` use parentheses. Red emphasis in `catapult-adjust-p95` appears on selected negative adjustments and impacts. | Moderate. Rendered colors are visual observations, with no evidence for a universal exception color or contrast ratio. |
| `single-item-exception` · Documented | IT Retail's guide for `it-quick-receive` and `it-quick-adjust` describes an addition with a calculated result in one mode and direct replacement of the on-hand number in the other. | High for the documented mode meanings. These two tutorial states do not establish keyboard behavior, animation or responsive breakpoints. |
| `store-credit` · Documented | Save A Lot `save-a-lot-sop-p4` requires a store, invoice, item, quantity and reason to support a request that is checked against the credit memo log. | High for the dated operator document. It establishes a practice, with no screenshot of its store software. |
| `back-office-boundary` · Inferred | The `it-order-items` view uses the same product and case vocabulary to build a purchase. `cso-invoice-p15`, `catapult-adjust-p95` and `save-a-lot-sop-p4` connect the delivered or corrected stock to a resulting store record. | Moderate. The boundary describes these tasks, which may coexist in one vendor suite. |
| `reconciliation-proof` · Proposed | In [Delivery reconciliation](../../docs/examples/delivery-reconciliation/README.md), show the existing quantity and order next to the item. Preview three cases of six as 18 additional units and record a subsequent recount of 29 as a separate correction. | Verify that both amounts keep their unit labels, that the second operation replaces the current value and that both posting records remain distinct at narrow width. |

## Research Updates


Initial profile created on 2026-06-16 from the synthesis parent brief and linked source evidence. Evidence level is marked limited because this implementation pass preserved source links and dimension synthesis but did not download a 10+ image corpus.

- 2026-12-08: Replaced the two generic, unverified artifact descriptions with a dated audit of fourteen inspected works, an operator procedure and an ordering comparator. Withdrew the earlier prevalence bands as current claims. Retained the first synthesis below for provenance. Revised installed guidance and built an original reconciliation to exercise the supported relationship. [Disposition and residual work](convenience-store-backoffice/research-disposition.json)

## Archived Synthesis — 2026-06-16

This section records the historical account and its original claims. The current audit supersedes the prevalence bands and the evidence labels.

### Dimension Synthesis


| Dimension | Canonical (≥70%) | Common (30–70%) | Variant (<30%) |
|---|---|---|---|
| Palette | dense ledgers/forms; price/inventory/reconciliation modules; exception colors | toolbar rows, report modals, spreadsheet numerals | more modern SaaS skins, fuel-specific dark monitor screens |
| Type | Utilitarian sans, spreadsheet numerals, category abbreviations, toolbar labels, compact form copy, and all-caps status chips | support labels and metadata tuned to the domain | decorative display treatments where culturally appropriate |
| Texture | Gridlines, report tables, input-heavy forms, accounting density, toolbar chrome, row striping, and printable-report surfaces | source-specific material traces and interface chrome | flatter accessibility-first simplifications |
| Shape | Square widgets, toolbar rows, modal reports, multi-column data blocks, exception badges, and spreadsheet-like cells | repeated UI modules that reinforce the source object model | softened modern component variants |
| Motion | Posting confirmations, batch actions, exception alerts, dropdown edits, row validation, and minimal animation | state transitions linked to the core workflow | static print-first or reduced-motion fallbacks |
| Spatial | Dashboard-ledger hybrid, low decorative whitespace, dense lists/forms, persistent side navigation, and module groupings by shift, fuel, inventory, vendors, and accounting | secondary panes/lists that preserve scan order | more spacious marketing adaptations |
| Cultural markers | Price book, tank reconciliation, shift closeout, vendor invoices, promo windows, lottery/tobacco categories, shrink reporting, cash drawer totals, fuel inventory. | domain vocabulary and object-specific affordances | broader adjacent-pop-culture references |

### Image Descriptions

1. [https://pro.cstoreoffice.com] — Source evidence for Convenience-Store Back-Office Grid: observed palette, layout, texture, iconography, and interaction conventions were used to ground the synthesis.
2. [https://irely.com/solutions/petroleum-distribution-software/convenience-store-software] — Source evidence for Convenience-Store Back-Office Grid: observed palette, layout, texture, iconography, and interaction conventions were used to ground the synthesis.

### Analysis

Convenience-Store Back-Office Grid is application-ready because its signal is distributed across all seven dimensions rather than resting on palette alone. The load-bearing pattern is: operator-facing retail density + price/inventory/reconciliation object model + form-and-ledger texture + minimal decorative motion. Frontend translation should begin with the spatial/object model, then apply the palette and texture as evidence of that model.

Recommended token direction: preserve the canonical palette roles, use the type system described above, set shape and spacing to match the source object's density, and reserve motion for workflow/state feedback. Accessibility risk is mainly contrast management in textured or dark variants; keep critical text on solid fields.

### Connections

Related aesthetics from the dictionary and candidate set:
- Distinct from generic ERP because c-store objects such as fuel tanks, promo windows, and shift balancing are load-bearing. Distinct from high-performance-hmi: retail/accounting operations rather than process telemetry.
