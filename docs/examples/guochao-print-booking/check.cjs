const assert = require('node:assert/strict');
const { existsSync } = require('node:fs');
const { resolve } = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, expect } = require('@playwright/test');

async function checkBooking() {
  const demo = resolve(__dirname, 'index.html');
  assert.ok(existsSync(demo), 'The print booking example must be present');
  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true });
  try {
    const page = await browser.newPage({
      viewport: { width: 320, height: 800 },
      reducedMotion: 'reduce',
    });
    await page.goto(pathToFileURL(demo).href);
    await page.addStyleTag({ content: 'html { font-size: 200% } .impression { display: none }' });

    const registration = page.getByRole('radio', { name: /套色木版印刷对位练习/ });
    const negativeSpace = page.getByRole('radio', { name: /单色木版印刷的留白练习/ });
    await page.keyboard.press('Tab');
    await expect(registration).toBeFocused();
    await page.keyboard.press('ArrowDown');
    await expect(negativeSpace).toBeFocused();
    await expect(negativeSpace).toBeChecked();

    const preview = page.getByRole('button', { name: /预览所选场次/ });
    await page.keyboard.press('Tab');
    await expect(preview).toBeFocused();
    await expect(preview).toHaveCSS('outline-style', 'solid');
    await page.keyboard.press('Enter');
    const summary = page.getByRole('status');
    await expect(summary).toContainText('单色木版印刷的留白练习');
    await expect(summary).toContainText('14:30');
    await expect(summary).toContainText('Negative space in one-block printing');
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320);
    assert.equal(await page.locator('html').getAttribute('lang'), 'zh-Hans');
    console.log('Guochao booking: keyboard selection, bilingual summary, and 320 px reflow pass with 200% text, artwork hidden and reduced motion.');
  } finally {
    await browser.close();
  }
}

checkBooking().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
