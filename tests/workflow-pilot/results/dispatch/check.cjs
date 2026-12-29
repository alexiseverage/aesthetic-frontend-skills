// Run with @playwright/test on NODE_PATH and a directory for captures.
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, expect } = require('@playwright/test');

const checkLayout = require('../check-layout.cjs');

async function exercise(page, version, width, size, fallback) {
  const url = pathToFileURL(path.join(__dirname, 'dispatch.html'));
  url.searchParams.set('version', version);
  await page.goto(url.href);
  await page.addStyleTag({ content: 'html { font-size:' + size + '% }' });
  if (fallback) await page.addStyleTag({ content: '* { background-image:none !important; box-shadow:none !important }' });
  const tap = key => page.keyboard.press(key);
  const status = page.getByRole('status');
  const submit = page.getByRole('button', { name: 'Assign Needle Rock' });
  await expect(page.getByText('Low Pass')).toBeVisible();
  await expect(page.getByText('40 km · No antenna')).toBeVisible();
  await expect(page.getByText('95 km · 1 antenna')).toBeVisible();
  await expect(status).toContainText('Pending');
  await inspect(page);
  await tap('Tab');
  await expect(submit).toBeFocused();
  if (version === 'console') {
    await cycleMedia(page, false);
    await tap('Shift+Tab');
    await expect(submit).toBeFocused();
  }
  await tap(size === 100 ? 'Enter' : 'Space');
  await expect(status).toContainText('Sent from Needle Rock · 95 km · 1 antenna to North Arc Observatory Maintenance Platform');
  const assigned = page.getByRole('button', { name: 'Needle Rock assigned' });
  await expect(assigned).toHaveAttribute('aria-disabled', 'true');
  await expect(assigned).toBeFocused();
  await tap('Enter');
  await expect(status).toContainText('Sent from Needle Rock · 95 km · 1 antenna to North Arc Observatory Maintenance Platform');
  await inspect(page);
  if ((width === 320) === fallback && (size === 200) === fallback) {
    await page.screenshot({ path: path.join(process.argv[2], version + '-' + width + '.png'), fullPage: true });
  }
  if (version === 'console') await cycleMedia(page, true);
  console.log('OK', version, width, size, fallback ? 'fallback' : 'full');
}

async function cycleMedia(page, sent) {
  const destination = 'North Arc Observatory Maintenance Platform';
  const receipt = 'Sent from Needle Rock · 95 km · 1 antenna to ' + destination;
  const status = page.getByRole('status');
  const eject = page.getByRole('button', { name: 'Eject job 07' });
  const heading = page.getByRole('heading', { level: 1 });
  await expect(heading).toHaveText(destination);
  await page.keyboard.press('Tab');
  await expect(eject).toBeFocused();
  await page.keyboard.press('Space');
  await expect(heading).toHaveText('No media');
  await expect(page.getByText('No media', { exact: true })).toHaveCount(5);
  await expect(page.getByRole('button', { name: /Needle Rock/ })).toHaveCount(0);
  await expect(page.getByRole('button', { name: 'Insert job 07' })).toBeFocused();
  await expect(status).toHaveText(sent ? receipt : 'No job loaded');
  await inspect(page);
  await page.keyboard.press('Enter');
  await expect(eject).toBeFocused();
  await expect(heading).toHaveText(destination);
  await expect(page.getByText('Job 07 · Stranded survey crew · Needs 1 replacement antenna')).toBeVisible();
  await expect(page.getByText('40 km · No antenna')).toBeVisible();
  await expect(page.getByText('Unavailable')).toBeVisible();
  await expect(page.getByText('95 km · 1 antenna', { exact: true })).toBeVisible();
  const action = page.getByRole('button', { name: sent ? 'Needle Rock assigned' : 'Assign Needle Rock' });
  await expect(action).toBeVisible();
  if (sent) await expect(action).toHaveAttribute('aria-disabled', 'true');
  else await expect(action).toBeEnabled();
  await expect(status).toHaveText(sent ? receipt : 'Pending');
  await inspect(page);
}

async function inspect(page) {
  await checkLayout(page);
  const issues = await page.evaluate(() => {
    const errors = [];
    for (const button of document.querySelectorAll('button')) {
      if (!button.hidden && button.clientHeight < 44) errors.push('small target');
      if (button === document.activeElement && getComputedStyle(button).outlineWidth !== '3px') errors.push('focus');
    }
    return errors;
  });
  assert.deepEqual(issues, []);
}

(async () => {
  const browser = await chromium.launch({ chromiumSandbox: true });
  try {
    for (const version of ['yard', 'console']) {
      for (const width of [1100, 320]) {
        for (const size of [100, 200]) {
          for (const fallback of [false, true]) {
            const page = await browser.newPage({
              viewport: { width, height: 800 }, reducedMotion: size === 200 ? 'reduce' : 'no-preference',
            });
            await exercise(page, version, width, size, fallback);
            await page.close();
          }
        }
      }
    }
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
