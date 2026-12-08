const assert = require("node:assert/strict");
const { resolve } = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium, expect } = require("@playwright/test");

const example = pathToFileURL(resolve(__dirname, "index.html")).href;
const replaceDeck = "Replace a deck and reuse your existing trucks";

async function checkGuide() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
    await page.goto(example);

    const chooser = page.getByRole("group", { name: "Choose your setup" });
    const first = chooser.getByRole("radio", { name: /First complete setup/ });
    const replacement = chooser.getByRole("radio", { name: new RegExp(replaceDeck) });
    const result = page.getByRole("status");
    await expect(first).toBeChecked();
    await replacement.click();
    await expect(replacement).toBeChecked();
    await expect(result).toContainText("Bench 2 · 16:30");
    await expect(result).toContainText("Bring your current deck and both trucks.");
    if (process.env.SKATE_PROOF_CAPTURE) {
      await page.screenshot({ path: resolve(process.env.SKATE_PROOF_CAPTURE, "skate-fitting-desktop.png"), fullPage: true });
    }

    await page.setViewportSize({ width: 320, height: 760 });
    await page.emulateMedia({ reducedMotion: "reduce" });
    await page.reload();
    await page.addStyleTag({ content: ":root { font-size: 200%; } [aria-hidden=true] { display: none; }" });

    await page.keyboard.press("Tab");
    await expect(first).toBeFocused();
    await expect(first.locator("..")).toHaveCSS("outline-style", "solid");
    await page.keyboard.press("ArrowDown");
    await expect(replacement).toBeFocused();
    await expect(replacement).toBeChecked();
    await expect(result).toContainText("Bench 2 · 16:30");
    await expect(result).toContainText("Bring your current deck and both trucks.");
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320);
    assert.deepEqual(await page.evaluate(() => {
      const heading = document.querySelector("h1").firstChild;
      const word = new Range();
      return Array.from(heading.textContent.matchAll(/\S+/g), match => {
        word.setStart(heading, match.index);
        word.setEnd(heading, match.index + match[0].length);
        return word.getClientRects().length;
      });
    }), [1, 1, 1]);
    if (process.env.SKATE_PROOF_CAPTURE) {
      await page.screenshot({ path: resolve(process.env.SKATE_PROOF_CAPTURE, "skate-fitting-320.png") });
    }

    await page.keyboard.press("ArrowDown");
    const rattle = chooser.getByRole("radio", { name: /Find a rattle/ });
    await expect(rattle).toBeFocused();
    await expect(result).toContainText("Bench 3 · 17:00");
    console.log("Deck fitting: pointer and keyboard select matching instructions, including 320 px at 200% text with reduced motion and hidden artwork.");
  } finally {
    await browser.close();
  }
}

checkGuide().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
