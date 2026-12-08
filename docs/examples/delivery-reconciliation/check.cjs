const assert = require("node:assert/strict");
const { pathToFileURL } = require("node:url");
const { resolve } = require("node:path");
const { chromium, expect } = require("@playwright/test");

const proof = pathToFileURL(resolve(__dirname, "index.html")).href;
const itemName = "Unsweetened oat drink, shelf-stable multipack";

async function tabTo(page, control) {
  for (let i = 0; i < 18; i += 1) {
    await page.keyboard.press("Tab");
    if (await control.evaluate(element => element === document.activeElement)) {
      await expect(control).toHaveCSS("outline-style", "solid");
      return;
    }
  }
  assert.fail("The expected control was unreachable in the keyboard sequence.");
}

async function checkReconciliation(page) {
  const item = page.getByRole("listitem").filter({ hasText: itemName });
  const stock = item.getByText("12 units", { exact: true });
  await expect(stock).toBeVisible();
  await expect(item.getByText("Short 1 case (6 units)", { exact: true })).toBeVisible();
  await expect(page.getByRole("button", { name: "Post count" })).toBeDisabled();

  const cases = page.getByRole("spinbutton", { name: "Cases received" });
  await tabTo(page, cases);
  await page.keyboard.press("ControlOrMeta+A");

  await page.keyboard.press("Backspace");
  await expect(page.getByRole("button", { name: "Post receipt" })).toBeDisabled();
  await expect(stock).toBeVisible();
  await page.keyboard.type("3");

  const preview = page.getByRole("status", { name: "Receipt preview" });
  await expect(preview).toHaveText("12 + 18 = 30 units on hand after posting.");
  const postReceipt = page.getByRole("button", { name: "Post receipt" });
  await tabTo(page, postReceipt);
  await page.keyboard.press("Enter");
  await expect(postReceipt).toBeDisabled();
  await expect(item.getByText("30 units", { exact: true })).toBeVisible();
  await expect(item.getByText("Short 1 case (6 units)", { exact: true })).toBeVisible();
  await expect(page.getByRole("status", { name: "Posting result" })).toContainText(
    "Receipt posted. 18 units added. 6 units short.",
  );

  const counted = page.getByRole("spinbutton", { name: "Counted units" });
  await tabTo(page, counted);
  await page.keyboard.type("29");
  const reason = page.getByRole("radio", { name: "Physical recount" });
  await tabTo(page, reason);
  await page.keyboard.press("Space");
  await expect(reason).toBeChecked();

  await expect(page.getByRole("status", { name: "Count preview" })).toHaveText(
    "30 → 29 units on hand (−1 unit).",
  );
  const postCount = page.getByRole("button", { name: "Post count" });
  await tabTo(page, postCount);
  await page.keyboard.press("Enter");
  await expect(postCount).toBeDisabled();
  await expect(item.getByText("29 units", { exact: true })).toBeVisible();
  await expect(page.getByRole("status", { name: "Posting result" })).toHaveText(
    "Count posted. On hand corrected from 30 to 29 units.",
  );
  const history = page.getByRole("list", { name: "Posting history" });
  await expect(history.getByText("Receiving D-208 · 12 + 18 = 30 units · 6 units short")).toBeVisible();
  await expect(history.getByText("Physical recount · 30 → 29 units · −1 unit")).toBeVisible();
}

async function main() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true });
  try {
    const wide = await browser.newPage({ viewport: { width: 1240, height: 960 }, offline: true });
    await wide.goto(proof);
    await checkReconciliation(wide);
    console.log("Desktop keyboard flow, invalid quantity, separate postings and audit history passed.");

    const narrow = await browser.newPage({
      viewport: { width: 320, height: 720 },
      reducedMotion: "reduce",
      forcedColors: "active",
    });
    await narrow.goto(proof);
    await narrow.addStyleTag({ content: ":root { font-size: 200% }" });
    await expect(narrow.locator("html")).toHaveCSS("font-size", "32px");
    await checkReconciliation(narrow);
    assert.equal(await narrow.evaluate(() => document.documentElement.scrollWidth), 320);
    console.log("The same task passed at 320 px with 200% text, forced colors and reduced motion.");

    const staticPage = await browser.newPage({ javaScriptEnabled: false, offline: true });
    await staticPage.goto(proof);
    await expect(staticPage.getByText(itemName, { exact: true }).first()).toBeVisible();
    await expect(staticPage.getByText("Short 1 case (6 units)", { exact: true })).toBeVisible();
    await expect(staticPage.getByRole("button", { name: "Post receipt" })).toHaveCount(0);
    console.log("The synthetic stock snapshot remained readable offline with scripts disabled.");
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
