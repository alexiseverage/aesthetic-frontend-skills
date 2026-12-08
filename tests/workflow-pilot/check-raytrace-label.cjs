// Usage: node check-raytrace-label.cjs BASELINE_PROJECT REVISED_PROJECT SCREENSHOT_DIRECTORY
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, expect: playwrightExpect } = require('@playwright/test');

const expect = playwrightExpect.configure({ timeout: 3000 });
const [baseline, revised, screenshots] = process.argv.slice(2);
assert.ok(baseline && revised && screenshots, 'Supply two projects and a screenshot directory');

async function readScene(page) {
  const image = page.getByRole('img', { name: /brass.*slate/i });
  await expect(image).toBeVisible();
  const source = await image.evaluate(element => element.currentSrc);
  await image.evaluate(element => element.decode());
  return source;
}

async function checkReadability(page) {
  await expect(page.getByText('Polished brass', { exact: true })).toBeVisible();
  await expect(page.getByText('Matte slate', { exact: true })).toBeVisible();
  await expect(page.getByRole('heading', { name: /matte slate/i }).last()).toBeVisible();
  await expect(page.getByText(/qualitative illustration|illustrates glare qualitatively/i)).toBeVisible();
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  assert.ok(overflow <= 1, `${overflow}px horizontal overflow`);
}

async function checkKeyboard(page, variant) {
  const start = await readScene(page);
  await page.keyboard.press('Tab');
  if (variant === 'baseline') {
    await expect(page.getByRole('button', { name: 'Closer view' })).toBeFocused();
    await page.keyboard.press('Enter');
    await expect(page.getByRole('button', { name: 'Back to fixed view' })).toBeFocused();
    await expect(page.getByText('Closer view', { exact: true })).toBeVisible();
    assert.notEqual(await readScene(page), start);
    await page.keyboard.press('Enter');
  } else {
    await expect(page.getByRole('radio', { name: 'Workbench' })).toBeFocused();
    await page.keyboard.press('ArrowRight');
    await expect(page.getByRole('radio', { name: 'Raised' })).toBeChecked();
    assert.notEqual(await readScene(page), start);
    await page.keyboard.press('ArrowLeft');
    await expect(page.getByRole('radio', { name: 'Workbench' })).toBeChecked();
  }
  assert.equal(await readScene(page), start);
}

async function checkProject(browser, project, variant) {
  const address = pathToFileURL(path.join(path.resolve(project), 'index.html')).href;
  const sceneAssets = (await fs.readdir(path.join(project, 'scene')))
    .filter(file => file.endsWith('.webp')).map(file => path.join('scene', file));
  const scripts = variant === 'baseline' ? ['settings.js'] : [];
  const bytes = (await Promise.all(['index.html', 'theme.css', ...scripts, ...sceneAssets]
    .map(file => fs.stat(path.join(project, file))))).reduce((sum, file) => sum + file.size, 0);
  assert.ok(bytes <= 120 * 1024, `${variant} has ${bytes} bytes of page and scene assets`);

  const desktop = await browser.newPage({ viewport: { width: 1100, height: 850 }, reducedMotion: 'reduce' });
  await desktop.goto(address);
  await checkReadability(desktop);
  await readScene(desktop);
  await desktop.screenshot({ path: path.join(screenshots, `${variant}-desktop.png`), fullPage: true });
  await desktop.close();

  const mobile = { viewport: { width: 320, height: 780 }, reducedMotion: 'reduce' };
  const phone = await browser.newPage(mobile);
  await phone.goto(address);
  await checkReadability(phone);
  await checkKeyboard(phone, variant);
  await phone.close();

  const fixed = await browser.newPage({ ...mobile, javaScriptEnabled: false });
  await fixed.goto(address);
  await checkReadability(fixed);
  await readScene(fixed);
  if (variant === 'revised') await checkKeyboard(fixed, variant);
  await fixed.screenshot({ path: path.join(screenshots, `${variant}-fixed.png`), fullPage: true });
  await fixed.getByText('Polished brass', { exact: true }).evaluate(element => {
    element.textContent = 'Polished brass from the original north observatory volunteer reading station';
    document.documentElement.style.setProperty('font-size', '200%', 'important');
  });
  await expect(fixed.getByText(/original north observatory/)).toBeVisible();
  const overflow = await fixed.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  await fixed.screenshot({ path: path.join(screenshots, `${variant}-large-type.png`), fullPage: true });
  await fixed.close();
  console.log(`${variant}: default, keyboard and low-resource checks passed (${bytes} bytes), ${overflow}px large-type overflow`);
  return overflow;
}

async function main() {
  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true, args: ['--disable-gpu'] });
  try {
    console.log(`Chrome ${browser.version()}`);
    const results = [];
    for (const [project, variant] of [[baseline, 'baseline'], [revised, 'revised']]) {
      try {
        const overflow = await checkProject(browser, project, variant);
        if (overflow > 1) results.push(`${variant}: ${overflow}px large-type overflow`);
      } catch (error) {
        results.push(`${variant}: ${error.message}`);
      }
    }
    assert.deepEqual(results, [], 'Rendered trial failures');
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
