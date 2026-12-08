const assert = require("node:assert/strict");
const { resolve } = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium, expect } = require("@playwright/test");

const example = pathToFileURL(resolve(__dirname, "index.html")).href;

async function checkReflow(browser) {
  const page = await browser.newPage({
    viewport: { width: 320, height: 720 },
    reducedMotion: "reduce",
    forcedColors: "active",
  });
  await page.goto(example);
  await page.addStyleTag({ content: ":root { font-size: 200%; } .meter { display: none; }" });
  await expect(page.locator("html")).toHaveCSS("font-size", "32px");

  await page.keyboard.press("Tab");
  const change = page.getByRole("button", { name: "Show rehearsal exception" });
  await expect(change).toBeFocused();
  await expect(change).toHaveCSS("outline-style", "solid");
  await page.keyboard.press("Enter");
  await expect(page.getByRole("status")).toContainText("Assembly above range");

  await page.keyboard.press("Tab");
  await expect(page.getByRole("link", { name: "Review Assembly table" })).toBeFocused();
  await page.keyboard.press("Enter");
  const detail = page.getByRole("region", { name: "Assembly table" });
  await expect(detail.getByRole("heading", { name: "Assembly table" })).toBeFocused();
  await expect(detail.getByText("Expected 12–20 sheets", { exact: true })).toBeVisible();
  await expect(detail.getByText("Rising", { exact: true })).toBeVisible();
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320);
  await page.close();
}

async function checkDisplay() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1200, height: 820 } });
    await page.goto(example);

    const summary = page.getByRole("status");
    await expect(summary).toHaveText("All three tables in range.");
    const change = page.getByRole("button", { name: "Show rehearsal exception" });
    await page.keyboard.press("Tab");
    await expect(change).toBeFocused();
    await page.keyboard.press("Enter");

    await expect(summary).toContainText("1 exception");
    const review = page.getByRole("link", { name: "Review Assembly table" });
    await page.keyboard.press("Tab");
    await expect(review).toBeFocused();
    await page.keyboard.press("Enter");

    const detail = page.getByRole("region", { name: "Assembly table" });
    await expect(detail.getByRole("heading", { name: "Assembly table" })).toBeFocused();
    await expect(detail.getByText("26 sheets", { exact: true })).toBeVisible();
    await expect(detail.getByText("Expected 12–20 sheets", { exact: true })).toBeVisible();
    await expect(detail.getByText("Rising", { exact: true })).toBeVisible();
    await expect(page.getByRole("region", { name: "Table overview" })).toBeVisible();

    await page.getByRole("button", { name: "Restore routine view" }).click();
    await expect(summary).toHaveText("All three tables in range.");
    await expect(detail.getByText("In range", { exact: true })).toBeVisible();
    await expect(review).toHaveCount(0);
    console.log("Routine view, scripted exception, keyboard drill-down and reset passed.");

    await checkReflow(browser);
    console.log("The exception task passed at 320 px with 200% text, forced colors, reduced motion and hidden meters.");

    const staticPage = await browser.newPage({ javaScriptEnabled: false });
    await staticPage.goto(example);
    await expect(staticPage.getByRole("status")).toHaveText("All three tables in range.");
    await expect(staticPage.getByRole("region", { name: "Table overview" }).getByText("16 sheets", { exact: true })).toBeVisible();
    await expect(staticPage.getByRole("button", { name: "Show rehearsal exception" })).toHaveCount(0);
    console.log("Routine values stayed readable with scripts disabled.");
  } finally {
    await browser.close();
  }
}

checkDisplay().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
