// Usage: node check-page.cjs PROJECT SCREENSHOT.png (requires @playwright/test and Chromium)
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('@playwright/test');

async function check() {
  const [project, screenshot] = process.argv.slice(2);
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 800, height: 600 } });
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.goto(pathToFileURL(path.resolve(project, 'index.html')).href);
    await page.screenshot({ path: screenshot });
    const quality = page.getByRole('combobox', { name: 'Playback quality' });
    const autoplay = page.getByRole('checkbox', { name: 'Autoplay next track' });
    await quality.selectOption('high');
    await autoplay.check();
    await page.getByRole('button', { name: 'Save preferences' }).click();
    assert.equal(await page.locator('output').textContent(), 'Preferences saved.');
    await page.reload();
    assert.equal(await quality.inputValue(), 'high');
    assert.equal(await autoplay.isChecked(), true);
    assert.deepEqual(errors, []);
    console.log('Save confirmation and persisted settings verified.');
  } finally {
    await browser.close();
  }
}

check().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
