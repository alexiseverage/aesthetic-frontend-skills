const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const address = pathToFileURL(path.join(__dirname, 'index.html')).href;

async function review(browser, { width, largeType = false, reducedMotion = 'no-preference', javaScriptEnabled = true }) {
  const page = await browser.newPage({
    viewport: { width, height: 900 },
    reducedMotion,
    javaScriptEnabled,
  });

  try {
    await page.goto(address);
    if (largeType) await page.addStyleTag({ content: 'html { font-size: 200%; }' });

    const outer = page.getByText('Outer Salt Bench', { exact: true });
    const inland = page.getByText('Inland Channel and the Western Reedbeds', { exact: true });
    assert.equal(await page.getByRole('heading', { name: 'Marsh windows' }).isVisible(), true);
    assert.equal(await page.getByText('16:40', { exact: true }).isVisible(), true);
    assert.equal(await page.getByText('15:50', { exact: true }).isVisible(), true);
    if (largeType) {
      for (const label of [page.getByRole('heading', { name: 'Marsh windows' }), outer, inland]) {
        const brokenWords = await label.evaluate((element) => {
          const node = element.firstChild;
          const range = document.createRange();
          return [...node.textContent.matchAll(/\S+/g)].filter(({ 0: word, index }) => {
            range.setStart(node, index);
            range.setEnd(node, index + word.length);
            return range.getClientRects().length > 1;
          }).length;
        });
        assert.equal(brokenWords, 0, 'Words remain readable at enlarged type');
      }
    }
    assert.equal(await page.getByText('Firm path with a step-free approach.').isVisible(), false);

    await page.keyboard.press('Tab');
    assert.equal(await outer.evaluate((element) => element.closest('summary') === document.activeElement), true);
    await page.keyboard.press('Tab');
    assert.equal(await inland.evaluate((element) => element.closest('summary') === document.activeElement), true);
    await page.keyboard.press('Enter');
    assert.equal(await page.getByText('Firm path with a step-free approach.').isVisible(), true);
    assert.equal(await page.getByText('Meet at the upper bird hide.').isVisible(), true);
    assert.equal(await page.getByText('Meet at the lower gate.').isVisible(), false);

    await page.keyboard.press('Shift+Tab');
    await page.keyboard.press('Space');
    assert.equal(await page.getByText('Meet at the lower gate.').isVisible(), true);
    assert.equal(await page.getByText('Meet at the upper bird hide.').isVisible(), false);
    assert.equal(await page.getByText('16:40', { exact: true }).isVisible(), true);
    assert.equal(await page.getByText('15:50', { exact: true }).isVisible(), true);

    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth), 0);
    if (reducedMotion === 'reduce') {
      assert.equal(await page.evaluate(() => document.getAnimations().length), 0);
    }
    if (process.argv[2]) {
      await page.screenshot({ path: path.join(process.argv[2], `marsh-windows-${width}-${largeType ? '200' : '100'}-${javaScriptEnabled ? 'normal' : 'no-script'}.png`), fullPage: true });
    }
    console.log(`Windows stay comparable at ${width}px, ${largeType ? '200%' : '100%'} type, scripts ${javaScriptEnabled ? 'allowed' : 'disabled'}`);
  } finally {
    await page.close();
  }
}

async function main() {
  // Playwright creates and removes a temporary Chrome profile.
  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true });
  try {
    console.log(`Chrome ${browser.version()}`);
    await review(browser, { width: 1280 });
    await review(browser, { width: 320 });
    await review(browser, { width: 320, largeType: true, reducedMotion: 'reduce' });
    await review(browser, { width: 320, reducedMotion: 'reduce', javaScriptEnabled: false });
  } finally {
    await browser.close();
  }
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
