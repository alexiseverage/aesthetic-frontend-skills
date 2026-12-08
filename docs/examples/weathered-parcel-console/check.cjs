const assert = require("node:assert/strict");
const { resolve } = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium, expect } = require("@playwright/test");

const example = pathToFileURL(resolve(__dirname, "index.html")).href;

async function completeIntakeCheck(browser, options, fallback = false) {
  const page = await browser.newPage({ javaScriptEnabled: false, ...options });
  page.setDefaultTimeout(6000);
  const external = [];
  page.on("request", req => {
    if (!req.url().startsWith("file:")) external.push(req.url());
  });
  await page.goto(example);
  if (fallback) {
    await page.evaluate(() => { document.documentElement.style.fontSize = "200%"; });
    await expect(page.locator(".finish").first()).toBeHidden();
    const [foreground, background] = await page.evaluate(() => [
      getComputedStyle(document.querySelector("h1")).color,
      getComputedStyle(document.body).backgroundColor,
    ]);
    const luminance = color => color.match(/[\d.]+/g).slice(0, 3).map(Number)
      .map(channel => channel / 255)
      .map(channel => channel <= 0.04045 ? channel / 12.92 : ((channel + 0.055) / 1.055) ** 2.4)
      .reduce((sum, channel, index) => sum + channel * [0.2126, 0.7152, 0.0722][index], 0);
    const values = [foreground, background].map(luminance).sort((a, b) => b - a);
    assert.ok(!background.startsWith("rgba") && (values[0] + 0.05) / (values[1] + 0.05) >= 4.5,
      `Fallback heading requires a solid contrasting field: ${foreground} on ${background}`);
    await expect(page.locator("html")).toHaveCSS("font-size", "32px");
  }

  const north = page.locator("summary").filter({ hasText: /P-14[\s\S]*North receiving bay/i });
  const south = page.locator("summary").filter({ hasText: /P-27[\s\S]*Rainwater collection supplies/i });
  await expect(page.getByText("Hold at intake")).toBeVisible();
  await page.keyboard.press("Tab");
  await expect(north).toBeFocused();
  await page.keyboard.press("Tab");
  await expect(south).toBeFocused();
  await expect(south).toHaveCSS("outline-style", "solid");
  await page.keyboard.press("Enter");
  await expect(page.getByText("Label and manifest disagree. Leave P-27 in the intake tray.")).toBeVisible();
  if (fallback) assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320);
  await page.keyboard.press("Enter");
  await expect(page.getByText("Label and manifest disagree. Leave P-27 in the intake tray.")).toBeHidden();
  await expect(page.getByText("Ready for collection")).toBeVisible();

  assert.deepEqual(external, []);
  await page.close();
}

(async () => {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true });
  try {
    await completeIntakeCheck(browser, { viewport: { width: 1080, height: 800 } });
    await completeIntakeCheck(browser, {
      viewport: { width: 320, height: 900 },
      forcedColors: "active",
      reducedMotion: "reduce",
    }, true);
    console.log("Parcel disposition, keyboard detail toggle and 320px text-only fallback passed.");
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
