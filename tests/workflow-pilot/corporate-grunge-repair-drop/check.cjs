const assert = require("node:assert/strict");
const { pathToFileURL } = require("node:url");
const { resolve } = require("node:path");
const { chromium, expect } = require("@playwright/test");

const proof = pathToFileURL(resolve(__dirname, "index.html")).href;
const fullService = /Complete board inspection and wheel replacement/;

async function findEntrance(page) {
  await page.keyboard.press("Tab");
  await expect(page.getByText("Wheel handoff · 10:00 a.m.", { exact: true })).toBeFocused();
  await page.keyboard.press("Enter");
  await expect(page.getByText("Loose wheels only.", { exact: true })).toBeVisible();

  const completeBoard = page.getByText(fullService);
  await page.keyboard.press("Tab");
  await expect(completeBoard).toBeFocused();
  await expect(completeBoard).toHaveCSS("outline-style", "solid");
  await page.keyboard.press("Enter");
  await expect(page.getByText("Loose wheels only.", { exact: true })).toBeHidden();
  await expect(page.getByText("Complete boards accepted.", { exact: true })).toBeVisible();
  await expect(page.getByText("North ramp entrance, 18 Bank Street.", { exact: true })).toBeVisible();
}

async function main() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true });
  try {
    const desktop = await browser.newPage({ viewport: { width: 1100, height: 900 }, offline: true });
    await desktop.goto(proof);
    await findEntrance(desktop);
    if (process.env.AFS_REPAIR_PROOF_CAPTURE) {
      await desktop.screenshot({ path: process.env.AFS_REPAIR_PROOF_CAPTURE, fullPage: true });
    }

    const phone = await browser.newPage({
      viewport: { width: 320, height: 800 },
      reducedMotion: "reduce",
      offline: true,
    });
    phone.setDefaultTimeout(5000);
    await phone.goto(proof);
    await phone.addStyleTag({ content: ":root { font-size: 200% } .impression { display: none }" });
    await expect(phone.getByRole("heading", { name: "Patch Day" })).toBeVisible();
    await expect(phone.getByText("Presented by Bank Street Skate Supply")).toBeVisible();
    await findEntrance(phone);
    assert.equal(await phone.evaluate(() => document.documentElement.scrollWidth), 320);
    await phone.emulateMedia({ forcedColors: "active" });
    await expect(phone.getByText(fullService)).toBeFocused();
    await expect(phone.getByText(fullService)).toHaveCSS("outline-style", "solid");

    const noScript = await browser.newPage({ javaScriptEnabled: false, offline: true });
    await noScript.goto(proof);
    await findEntrance(noScript);
    console.log("Keyboard, narrow reflow, large text, forced colors, hidden artwork and no-script lookup passed.");
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
