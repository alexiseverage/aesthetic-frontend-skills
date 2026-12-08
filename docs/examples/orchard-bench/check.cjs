const assert = require("node:assert/strict");
const { join } = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium, expect } = require("@playwright/test");

const fixture = pathToFileURL(join(__dirname, "index.html")).href;
const pendingVariety = "Longkeeper Striped Winter Apple";

async function checkBench(page, enlarged) {
  page.setDefaultTimeout(5_000);
  await page.goto(fixture);
  if (enlarged) {
    await page.evaluate(() => { document.documentElement.style.fontSize = "200%"; });
    await expect(page.locator("html")).toHaveCSS("font-size", "32px");
  }

  const index = page.getByRole("navigation", { name: "Find an exhibit by tag" });
  const first = index.getByRole("link", { name: "Entry 041 Ginger Gold" });
  const second = index.getByRole("link", { name: `Entry 042 ${pendingVariety}` });
  await page.keyboard.press("Tab");
  await expect(first).toBeFocused();
  await expect(first).toHaveCSS("outline-style", "solid");
  await page.keyboard.press("Enter");
  await expect(page).toHaveURL(/#entry-041$/);

  const judged = page.getByRole("article", { name: "Ginger Gold" });
  await expect(judged.getByRole("heading", { name: "Ginger Gold" })).toBeFocused();
  await expect(judged.getByText("Entry 041", { exact: true })).toBeVisible();
  await expect(judged.getByText("Class 12", { exact: true })).toBeVisible();
  await expect(judged.getByText("First place", { exact: true })).toBeVisible();
  await page.keyboard.press("Tab");
  await expect(judged.getByRole("link", { name: "Back to tag index" })).toBeFocused();
  await page.keyboard.press("Enter");
  await expect(page.getByRole("heading", { name: "Find an exhibit by tag" })).toBeFocused();

  await page.keyboard.press("Tab");
  await page.keyboard.press("Tab");
  await expect(second).toBeFocused();
  await page.keyboard.press("Enter");
  await expect(page).toHaveURL(/#entry-042$/);
  const pending = page.getByRole("article", { name: pendingVariety });
  await expect(pending.getByRole("heading", { name: pendingVariety })).toBeFocused();
  await expect(pending.getByText("Entry 042", { exact: true })).toBeVisible();
  await expect(pending.getByText("Class 12", { exact: true })).toBeVisible();
  await expect(pending.getByText("Awaiting judging", { exact: true })).toBeVisible();
  await expect(pending.getByText("First place", { exact: true })).toHaveCount(0);
  const spans = await pending.getByRole("heading").evaluate(heading => {
    const range = document.createRange();
    range.selectNodeContents(heading);
    return [...range.getClientRects()].map(rect => ({ left: rect.left, right: rect.right }));
  });
  const width = page.viewportSize().width;
  assert.ok(spans.length >= 1);
  assert.ok(spans.every(rect => rect.left >= 0 && rect.right <= width));
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
}

async function main() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true });
  try {
    const wide = await browser.newPage({ viewport: { width: 1200, height: 900 }, offline: true });
    await checkBench(wide, false);
    const narrow = await browser.newPage({
      viewport: { width: 320, height: 800 },
      javaScriptEnabled: false,
      forcedColors: "active",
      reducedMotion: "reduce",
      offline: true,
    });
    await checkBench(narrow, true);
    console.log("Exhibit lookup retained class, tag and textual result at 1200 px and at 320 px with 200% text, forced colors and scripts off.");
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
