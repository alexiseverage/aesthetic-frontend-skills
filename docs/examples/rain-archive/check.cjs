const assert = require("node:assert/strict");
const { resolve } = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium, expect } = require("@playwright/test");

const example = pathToFileURL(resolve(__dirname, "index.html")).href;

async function checkReader(browser, options, compact) {
  const page = await browser.newPage(options);
  page.setDefaultTimeout(6000);
  await page.goto(example);

  if (compact) {
    await page.addStyleTag({ content: ":root { font-size: 200%; } .sample-diagram { display: none; }" });
    await expect(page.locator("html")).toHaveCSS("font-size", "32px");
  }

  const reader = page.getByRole("region", { name: "Reading desk" });
  const covered = reader.getByRole("radio", { name: "Covered collection tray" });
  const windward = reader.getByRole("radio", { name: "Windward roof collection after the first autumn rain" });
  const display = reader.getByRole("region", { name: "Sample readout" });

  await page.keyboard.press("Tab");
  await expect(covered).toBeFocused();
  await expect(covered).toBeChecked();
  await expect(reader.locator("label:focus-within")).toHaveCSS("outline-style", "solid");
  await expect(display.getByText("R-016", { exact: true })).toBeVisible();

  await page.keyboard.press("ArrowDown");
  await expect(windward).toBeFocused();
  await expect(windward).toBeChecked();
  await expect(display.getByText("R-027", { exact: true })).toBeVisible();
  await expect(display.getByText("Review required", { exact: true })).toBeVisible();
  await expect(display.getByText("Recorded seal code differs from the intake log.")).toBeVisible();
  await expect(display.getByText("R-016", { exact: true })).toBeHidden();

  await page.keyboard.press("ArrowUp");
  await expect(covered).toBeChecked();
  await expect(display.getByText("Ready to file", { exact: true })).toBeVisible();
  await expect(display.getByText("R-027", { exact: true })).toBeHidden();

  if (compact) {
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320);
  }
  await page.close();
}

async function main() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true });
  try {
    await checkReader(browser, { viewport: { width: 1150, height: 780 } }, false);
    await checkReader(browser, {
      viewport: { width: 320, height: 820 },
      reducedMotion: "reduce",
      forcedColors: "active",
    }, true);
    await checkReader(browser, {
      viewport: { width: 320, height: 780 },
      javaScriptEnabled: false,
    }, false);
    console.log("Keyboard selection, settled status, reversal and no-script reflow all passed.");
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
