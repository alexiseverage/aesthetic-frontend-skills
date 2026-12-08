const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, expect } = require('@playwright/test');

const bench = path.join(__dirname, 'raytrace-bench');
const address = pathToFileURL(path.join(bench, 'index.html')).href;
const previewPrefix = process.argv[2];

async function checkScene(page, view) {
  const visible = page.getByRole('img', { name: /glazed.*unglazed/i });
  await expect(visible).toBeVisible();
  const image = await visible.evaluate(element => ({
    source: element.currentSrc,
    width: element.naturalWidth,
  }));
  assert.match(image.source, new RegExp(`${view}\\.webp$`));
  assert.equal(image.width, view.endsWith('-small') ? 320 : 720);
}

async function checkComparison(page) {
  await expect(page.getByRole('heading', { name: 'Polished glaze' })).toBeVisible();
  await expect(page.getByRole('heading', { name: 'Unglazed clay' })).toBeVisible();
  await expect(page.getByText(/choose unglazed clay/i)).toBeVisible();
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  assert.ok(overflow <= 1, `${overflow}px horizontal overflow`);
}

async function check() {
  const lightweightFiles = ['index.html', 'style.css', 'overhead-small.webp', 'grazing-small.webp'];
  const sizes = await Promise.all(lightweightFiles.map(name => fs.stat(path.join(bench, name))));
  const bytes = sizes.reduce((sum, file) => sum + file.size, 0);
  assert.ok(bytes <= 80 * 1024, `Lightweight bundle weighs ${bytes} bytes`);

  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true, args: ['--disable-gpu'] });
  try {
    const desktop = await browser.newPage({ viewport: { width: 1100, height: 850 } });
    await desktop.goto(address);
    await checkComparison(desktop);
    await checkScene(desktop, 'overhead');
    if (previewPrefix) await desktop.screenshot({ path: `${previewPrefix}-desktop.png`, fullPage: true });

    const phone = await browser.newPage({
      viewport: { width: 320, height: 760 }, javaScriptEnabled: false, reducedMotion: 'reduce',
    });
    await phone.goto(address);
    await checkComparison(phone);
    await checkScene(phone, 'overhead-small');
    await phone.keyboard.press('Tab');
    await expect(phone.getByRole('radio', { name: 'Overhead lamp' })).toBeFocused();
    await phone.keyboard.press('ArrowRight');
    const grazing = phone.getByRole('radio', { name: 'Grazing lamp' });
    await expect(grazing).toBeFocused();
    await expect(grazing).toBeChecked();
    await checkScene(phone, 'grazing-small');
    await phone.getByRole('heading', { name: 'Polished glaze' }).evaluate(element => {
      element.textContent = 'Polished terracotta glaze fired for the south-facing demonstration tiles';
      document.documentElement.style.fontSize = '200%';
    });
    await expect(phone.getByRole('heading', { name: /south-facing demonstration tiles/ })).toBeVisible();
    await expect(phone.getByText(/choose unglazed clay/i)).toBeVisible();
    const overflow = await phone.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    assert.ok(overflow <= 1, `${overflow}px horizontal overflow at 200% text`);
    if (previewPrefix) await phone.screenshot({ path: `${previewPrefix}-phone.png`, fullPage: true });
    console.log(`Bench comparison and no-script keyboard/reflow checks passed (${bytes} bytes).`);
  } finally {
    await browser.close();
  }
}

check().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
