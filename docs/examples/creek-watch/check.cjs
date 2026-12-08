const assert = require('node:assert/strict');
const { resolve } = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, expect } = require('@playwright/test');

const proof = pathToFileURL(resolve(__dirname, 'index.html')).href;
const gaugeName = 'Footbridge at the downstream entrance';

async function recordReading(page) {
  await page.goto(proof);
  await expect(page.getByRole('heading', { name: 'Creek Watch' })).toBeVisible();
  const readings = page.getByRole('region', { name: 'Neighbors’ readings' });
  const gauge = page.getByRole('combobox', { name: 'Gauge' });
  const level = page.getByRole('spinbutton', { name: 'Water level in centimeters' });
  const submit = page.getByRole('button', { name: 'Add a reading' });
  const status = page.getByRole('status');

  await page.keyboard.press('Tab');
  await expect(gauge).toBeFocused();
  await page.keyboard.press('f');
  await expect(gauge).toHaveValue('footbridge');
  await page.keyboard.press('Tab');
  await expect(level).toBeFocused();
  await page.keyboard.press('Tab');
  await expect(submit).toBeFocused();
  await expect(submit).toHaveCSS('outline-style', 'solid');

  await page.keyboard.press('Enter');
  await expect(level).toBeFocused();
  await expect(level).toHaveAttribute('aria-invalid', 'true');
  await expect(gauge).toHaveValue('footbridge');
  await expect(readings.getByRole('listitem')).toHaveCount(2);

  await page.keyboard.type('43');
  await page.keyboard.press('Tab');
  await expect(submit).toBeFocused();
  await page.keyboard.press('Enter');
  await expect(submit).toBeFocused();
  await expect(status).toHaveText('Reading added to this preview.');
  await expect(readings.getByRole('listitem').first()).toContainText(gaugeName);
  await expect(readings.getByRole('listitem').first()).toContainText('43 cm');
  await expect(readings.getByRole('listitem')).toHaveCount(3);

  await page.keyboard.press('Enter');
  await expect(readings.getByRole('listitem')).toHaveCount(3);
}

async function main() {
  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true });
  try {
    const wide = await browser.newPage({ viewport: { width: 1120, height: 850 }, offline: true });
    await recordReading(wide);
    const submit = wide.getByRole('button', { name: 'Add a reading' });
    await expect(submit).toHaveCSS('background-image', /linear-gradient/);
    await expect(wide.getByRole('status')).toHaveCSS('background-image', 'none');

    const narrow = await browser.newPage({
      viewport: { width: 320, height: 800 },
      forcedColors: 'active',
      reducedMotion: 'reduce',
      offline: true,
    });
    await narrow.addInitScript(() => {
      document.addEventListener('DOMContentLoaded', () => {
        document.documentElement.style.fontSize = '200%';
      }, { once: true });
    });
    await recordReading(narrow);
    await expect(narrow.locator('html')).toHaveCSS('font-size', '32px');
    assert.equal(await narrow.evaluate(() => document.documentElement.scrollWidth), 320);

    const staticPage = await browser.newPage({ javaScriptEnabled: false, offline: true });
    await staticPage.goto(proof);
    await expect(staticPage.getByRole('region', { name: 'Neighbors’ readings' })).toBeVisible();
    await expect(staticPage.getByRole('button', { name: 'Add a reading' })).toHaveCount(0);
    console.log('The keyboard submission, correction, duplicate prevention and 320 px forced-colors flow passed.');
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
