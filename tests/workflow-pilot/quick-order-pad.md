# Workshop replenishment order pad

The brief is to prepare a workshop replenishment draft for case-packed extractor filters and individual gaskets. Select one exact variant, paste a mixed supplier list, correct a quantity and an unknown SKU, then check the total. An original local file proves the same recovery when a CSV supplies an empty quantity. The account, items, prices and rules are fictional. The [order pad](quick-order-pad/index.html) opens as a local HTML file and contains no checkout or external requests.

## Application review

The earlier entry already prioritizes known-item entry, responsive groups and prominent keyboard-accessible validation. Applying the revised entry to the same prompt makes three decisions explicit: the requested quantity remains editable, a pasted or imported line can be traced to its source, and an invalid line cannot change the ready subtotal. Adobe’s retained options warning and the BSS file-and-row error key inform the relationship. IVE and the Fancy Studio demo show how the identity can be repeated when the message sits outside the row. [Research profile](../../knowledge/aesthetics/b2b-quick-order-grid.md)

On this brief the nearest neighbor, a Convenience-Store Back-Office Grid, would ask for the counted and expected filters, report a variance and offer to post a stock adjustment. That is a different task with similarly dense rows. In the order pad the actionable values stay the supplier variant, units and buying terms.

## Browser check

Use [check.cjs](quick-order-pad/check.cjs) with Playwright available to Node and Chrome installed. The check opens a temporary browser profile with Chrome’s sandbox enabled. It exercises both paste and local-file input at 1000 and 320 CSS pixels, plus 320 pixels with 200% root type and reduced motion. It selects a native option through Playwright and verifies keyboard focus from the select to the new quantity and submission with Enter. It also verifies focusing the first invalid field from the draft check. The test checks field associations and focus in the browser. Screen-reader announcements and participant speed were outside the review.

| Check | Observed output |
|---|---|
| Mixed pasted lines | The quantity 3 and unknown identifier remain editable on their original lines, each with its own error. The ready subtotal is $37.00. |
| Correct the pasted lines | Resolving 3 to 6 and selecting the 30 mm gasket by SKU yields 4 lines, 26 units and $71.20. |
| Local CSV | A missing quantity retains its source filename and line number. The valid line contributes $8.00. Entering 12 yields 2 ready lines, 20 units and $64.40. |
| Small viewport and text enlargement | The long variant wraps above its own label and field. Both flows complete with reduced motion. The paste review checks for page-level horizontal overflow, and the request interceptor observed no HTTP or HTTPS requests. |

This is a direct application and review of the installed entry’s guidance. The comparison with the earlier guidance is an editorial reading of the same brief. No paired model run or production-order trial was undertaken.
