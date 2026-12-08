const assert = require("node:assert/strict");
const { join } = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium, expect } = require("@playwright/test");

const fixture = pathToFileURL(join(__dirname, "index.html")).href;
const destination = "East Ramp leads directly to the boardwalk.";

async function openFixture(page, largeText) {
  await page.goto(fixture);
  if (largeText) {
    await page.evaluate(() => { document.documentElement.style.fontSize = "200%"; });
    await expect(page.locator("html")).toHaveCSS("font-size", "32px");
  }
}

async function checkImmediateRoute(page, largeText) {
  await openFixture(page, largeText);
  const direct = page.getByRole("link", { name: "Read the quiet exit route" });
  await page.keyboard.press("Tab");
  await expect(direct).toBeFocused();
  await expect(direct).toHaveCSS("outline-style", "solid");
  await page.keyboard.press("Enter");
  await expect(page.getByRole("heading", { name: "Quiet exit route" })).toBeFocused();
  await expect(page.getByText(destination, { exact: true })).toBeVisible();
  await expect(page.getByText("The blue disc marks East Ramp.", { exact: true })).toBeHidden();
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), page.viewportSize().width);
}

function documentBounds(locator) {
  return locator.evaluate(element => {
    const { x, y, width, height } = element.getBoundingClientRect();
    return { x: x + scrollX, y: y + scrollY, width, height };
  });
}

async function checkOptionalReveal(page, { duration, showsScenery = true, largeText = false }) {
  await openFixture(page, largeText);
  const direct = page.getByRole("link", { name: "Read the quiet exit route" });
  const reveal = page.getByText("Reveal the signal", { exact: true });
  await expect(page.getByText("The blue disc marks East Ramp.", { exact: true })).toBeHidden();
  const directBefore = await documentBounds(direct);
  const scene = page.getByTestId("scenic-bay");
  const shutter = page.getByTestId("shutter");
  const sceneBefore = await documentBounds(scene);
  if (showsScenery) {
    await expect(scene).toBeVisible();
    await expect(shutter).toHaveCSS("transform", "none");
  } else {
    await expect(scene).toBeHidden();
  }
  await page.keyboard.press("Tab");
  await page.keyboard.press("Tab");
  await expect(reveal).toBeFocused();
  await page.keyboard.press("Enter");
  await expect(page.getByText("The blue disc marks East Ramp.", { exact: true })).toBeVisible();
  await expect(reveal).toBeFocused();
  await expect(shutter).toHaveCSS("transition-duration", duration);
  if (showsScenery) {
    await expect(shutter).not.toHaveCSS("transform", "none");
    assert.deepEqual(await documentBounds(scene), sceneBefore);
  }
  assert.deepEqual(await documentBounds(direct), directBefore);
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), page.viewportSize().width);
  await page.keyboard.press("Enter");
  await expect(page.getByText("The blue disc marks East Ramp.", { exact: true })).toBeHidden();
  if (showsScenery) {
    await expect(shutter).toHaveCSS("transform", "none");
    assert.deepEqual(await documentBounds(scene), sceneBefore);
  }
  assert.deepEqual(await documentBounds(direct), directBefore);
}

async function main() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true });
  try {
    const wide = await browser.newPage({ viewport: { width: 1200, height: 900 }, offline: true });
    await checkImmediateRoute(wide, false);
    await checkOptionalReveal(wide, { duration: "0.18s" });

    const reduced = await browser.newPage({
      viewport: { width: 320, height: 800 },
      reducedMotion: "reduce",
      offline: true,
    });
    await checkOptionalReveal(reduced, { duration: "0s" });

    const narrow = await browser.newPage({
      viewport: { width: 320, height: 800 },
      javaScriptEnabled: false,
      forcedColors: "active",
      reducedMotion: "reduce",
      offline: true,
    });
    await checkImmediateRoute(narrow, true);
    await checkOptionalReveal(narrow, { duration: "0s", showsScenery: false, largeText: true });

    console.log("Quiet exit and optional staged reveal passed at 1200 px and at 320 px with 200% text, forced colors, reduced motion and scripts off.");
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
