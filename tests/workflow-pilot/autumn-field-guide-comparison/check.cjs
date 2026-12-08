const assert = require("node:assert/strict");
const { readFile } = require("node:fs/promises");
const { join } = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium, expect } = require("@playwright/test");

const fixture = process.argv[2] || join(__dirname, "index.html");
const demo = "https://autumn-field-plate.test/";
const observation = "The damaged outer edge is missing";
const candidates = "Round-tip and pointed-tip are both possible";

async function checkPlate() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true });
  try {
    const page = await browser.newPage({
      viewport: { width: 320, height: 900 },
      javaScriptEnabled: false,
      reducedMotion: "reduce",
    });
    const markup = await readFile(fixture, "utf8");
    const stress = "<style>:root { font-size: 200%; filter: grayscale(1) } .specimen { display: none }</style>";
    await page.route(demo, route => route.fulfill({ contentType: "text/html", body: markup + stress }));
    await page.goto(demo, { timeout: 5000 });
    await expect(page.locator("html")).toHaveCSS("font-size", "32px");

    const record = page.getByRole("region", { name: "Unresolved specimen FG-03" });
    await page.keyboard.press("Tab");
    await expect(page.getByRole("link", { name: "Compare possible matches" })).toBeFocused();
    await page.keyboard.press("Enter");
    const comparison = page.getByRole("heading", { name: "Possible matches" });
    await expect(comparison).toBeFocused();

    await expect(record.getByText(observation, { exact: false })).toBeVisible();
    await expect(record.getByText(candidates, { exact: false })).toBeVisible();
    await page.keyboard.press("Tab");
    const nextCheck = record.getByText("What evidence would help?", { exact: true });
    await expect(nextCheck).toBeFocused();
    await page.keyboard.press("Enter");
    await expect(record.getByText("An intact outer edge from the same specimen", { exact: false })).toBeVisible();
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320);

    await page.unroute(demo);
    await page.setViewportSize({ width: 1120, height: 800 });
    await page.goto(pathToFileURL(fixture).href, { timeout: 5000 });
    for (const name of ["Round-tip reference", "Pointed-tip reference"]) {
      const reference = page.getByRole("article", { name });
      await expect(reference.locator(".specimen")).toBeVisible();
      await expect(reference.getByText("Outer edge", { exact: true })).toBeVisible();
    }
    const round = await page.getByRole("article", { name: "Round-tip reference" }).boundingBox();
    const pointed = await page.getByRole("article", { name: "Pointed-tip reference" }).boundingBox();
    assert.equal(round.y, pointed.y);
    assert.ok(pointed.x > round.x);
    await expect(record.getByText(candidates, { exact: false })).toBeVisible();
    console.log("Field guide: both references and the unresolved outcome survived keyboard, text-only reflow, and desktop comparison.");
  } finally {
    await browser.close();
  }
}

checkPlate().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
