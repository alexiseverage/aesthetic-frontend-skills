# Delivery reconciliation

[Open the offline proof](index.html). Harbour Street Market, delivery D-208 and the stock data are synthetic. The example is a single session that resets on reload.

A delivery expected four six-unit cases of oat drink. The shipment contains three. Find the short line by product and SKU, enter the cases received and review the calculation. Post the receipt to move the on-hand figure from 12 to 30 units. Enter 29 in the separate physical count, choose Physical recount and post the correction. Check that the balance is 29 and the history retains the two distinct transactions. The completed receipt still shows a six-unit shortage.

## Installed guidance check

The [installed entry](../../../skills/aesthetic-literacy/aesthetics/convenience-store-backoffice.md) connects the CStoreOffice case/unit line and invoice context, the CATAPULT count/variance relationship and IT Retail’s exception for compact single-item forms. The prototype borrows these relationships. Its color, typography, brand, fixture, controls, focus and reflow are original design decisions. [Evidence profile](../../../knowledge/aesthetics/convenience-store-backoffice.md)

On the same brief, a B2B quantity grid helps a buyer order four cases by SKU and review a total. A point-of-sale surface turns a shopper’s basket into a payment. A store receiver needs the three delivered cases in the same line as the expected four, the unit conversion, the explicit shortage and the resulting stock. The subsequent inventory correction uses the physical count as the replacement total, with its reason and a separate posting record. This task comparison produced one implementation and compares the actions and fields a reader can see.

The check fails if the recipient could read three as three individual units, if the 29 is added to 30, or if the count posting overwrites the receiving history. The item, unit and effect of each posting remain accessible to the keyboard user. The document embeds no third-party media.

## Browser check

With Chrome and Playwright available, run this from the repository root.

```sh
node docs/examples/delivery-reconciliation/check.cjs
```

The test drives the real controls by keyboard, including an empty receipt quantity and a correction that has to wait for a receipt. It uses 1240 px desktop and 320 px at 200% text with forced colors and reduced motion. It checks the resulting posted stock, shortage and history. With scripts disabled and network unavailable, the original stock snapshot stays readable.
