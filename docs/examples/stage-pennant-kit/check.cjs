const assert = require("node:assert/strict");
const { resolve } = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium, expect } = require("@playwright/test");

async function verify() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
    await page.goto(pathToFileURL(resolve(__dirname, "index.html")).href);
    const view = page.getByRole("group", { name: "Pattern view" });
    const size = page.getByRole("group", { name: "Finished length" });
    const open = view.getByRole("radio", { name: "A · Open back" });
    const reversible = view.getByRole("radio", { name: "B · Reversible" });
    const short = size.getByRole("radio", { name: "Short · 32 cm" });
    const long = size.getByRole("radio", { name: "Long · 48 cm" });
    const result = page.getByRole("status");
    const step = page.getByRole("heading", { level: 3 });

    await expect(result).toHaveText(/A · Open back.*32 cm.*1 × flag panel/s);
    await reversible.click();
    await long.click();
    await expect(result).toHaveText(/B · Reversible.*48 cm.*2 × flag panels/s);
    await page.getByRole("button", { name: "Next step" }).click();
    await expect(step).toHaveText("2. Join the panels");
    await expect(page.getByText("Match the V notches before stitching.")).toBeVisible();

    await page.setViewportSize({ width: 320, height: 760 });
    await page.emulateMedia({ reducedMotion: "reduce" });
    await page.reload();
    await page.addStyleTag({ content: "html { font-size: 200%; } [aria-hidden=true] { display: none; }" });
    await page.keyboard.press("Tab");
    await expect(open).toBeFocused();
    await expect(open.locator("..")).toHaveCSS("outline-style", "solid");
    await page.keyboard.press("ArrowDown");
    await page.keyboard.press("Tab");
    await expect(reversible).toBeChecked();
    await expect(short).toBeFocused();
    await page.keyboard.press("ArrowDown");
    await page.keyboard.press("Tab");
    await expect(long).toBeChecked();
    await expect(page.getByRole("button", { name: "Next step" })).toBeFocused();
    await page.keyboard.press("Enter");
    await expect(step).toHaveText("2. Join the panels");
    await expect(page.getByText("Match the V notches before stitching.")).toBeVisible();
    await expect(result).toContainText("48 cm");
    await expect(result).toContainText("Panel cut length 50 cm");
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320);
    await page.keyboard.press("Enter");
    await expect(step).toHaveText("3. Fit the hanging tape");
    await expect(page.getByRole("button", { name: "Next step" })).toHaveAttribute("aria-disabled", "true");
    await expect(page.getByRole("button", { name: "Next step" })).toBeFocused();
    await page.keyboard.press("Shift+Tab");
    await page.keyboard.press("Enter");
    await expect(step).toHaveText("2. Join the panels");

    console.log("Stage pennant kit: pointer and keyboard verify view, size, piece count and sequence at desktop and 320 px, with 200% text, reduced motion and the diagram hidden.");
  } finally {
    await browser.close();
  }
}

verify().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
