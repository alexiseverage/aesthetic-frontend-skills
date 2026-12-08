// Usage: node check-risograph-fit.cjs PROJECT SCREENSHOT_PREFIX baseline|revised
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, expect } = require('@playwright/test');

async function checkFit(page) {
  const width = page.getByLabel('Box width (mm)', { exact: true });
  const button = page.getByRole('button', { name: 'Check fit' });
  const result = page.getByRole('status');

  await page.keyboard.press('Tab');
  await expect(width).toBeFocused();
  await page.keyboard.press('Tab');
  await expect(button).toBeFocused();
  await page.keyboard.press('Enter');
  await expect(result).toContainText(/enter|provide|required/i);

  for (const [measurement, shortFits, longFits] of [
    ['180', true, false], ['260', true, true], ['280.5', true, true],
    ['300', true, true], ['420', false, true], ['421', false, false],
  ]) {
    await width.fill(measurement);
    await width.press('Enter');
    const message = await result.innerText();
    assert.equal(/\bshort(?: bracket)?\b/i.test(message), shortFits, message);
    assert.equal(/\blong(?: bracket)?\b/i.test(message), longFits, message);
    if (!shortFits && !longFits) assert.match(message, /neither|no .*fits?|unsupported|outside/i);
  }

  await width.fill('-1');
  await width.press('Enter');
  await expect(result).toContainText(/enter|provide|positive|greater/i);
}

async function checkReadability(page) {
  for (const text of [/short bracket/i, /long bracket/i, /180\s*[–—-]\s*300/, /260\s*[–—-]\s*420/]) {
    await expect(page.getByText(text).first()).toBeVisible();
  }
  await expect(page.getByText(/260\s*(?:to|[–—-])\s*300/).first()).toBeVisible();
  await expect(page.getByLabel('Box width (mm)', { exact: true })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Check fit' })).toBeVisible();
  const horizontalOverflow = await page.evaluate(() => (
    document.documentElement.scrollWidth - document.documentElement.clientWidth
  ));
  assert.ok(horizontalOverflow <= 1, `${horizontalOverflow}px horizontal overflow`);
}

async function pixel(page, x, y) {
  const png = await page.screenshot({ clip: { x, y, width: 1, height: 1 } });
  return page.evaluate(async (source) => {
    const image = new Image();
    image.src = source;
    await image.decode();
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d');
    ctx.drawImage(image, 0, 0);
    return Array.from(ctx.getImageData(0, 0, 1, 1).data).slice(0, 3);
  }, `data:image/png;base64,${png.toString('base64')}`);
}

async function suppressInk(page, variable) {
  return page.addStyleTag({ content: `:root { ${variable}: transparent !important; }` });
}

async function checkComposite(page, { bar, intersection, primary, secondary, multiplyOnPaper, sampleBorder }) {
  const band = await page.locator(intersection).boundingBox();
  const base = await page.locator(bar).boundingBox();
  const x = Math.floor(band.x + band.width / 2);
  const y = Math.round(base.y) + (sampleBorder ? 1 : Math.floor(base.height / 2));
  const composite = await pixel(page, x, y);

  const hideSecondary = await suppressInk(page, secondary);
  const primaryOnly = await pixel(page, x, y);
  const hidePrimary = await suppressInk(page, primary);
  const stock = await pixel(page, x, y);
  await hideSecondary.evaluate(element => element.remove());
  const secondaryOnly = await pixel(page, x, y);
  await hidePrimary.evaluate(element => element.remove());

  for (const color of [stock, primaryOnly, secondaryOnly]) assert.notDeepEqual(composite, color);
  const predicted = primaryOnly.map((channel, index) => Math.round(
    channel * secondaryOnly[index] / (multiplyOnPaper ? stock[index] : 255)
  ));
  assert.ok(composite.every((channel, index) => Math.abs(channel - predicted[index]) <= 2),
    `Observed ${composite}, expected multiply ${predicted}`);
  console.log({ stock, primaryOnly, secondaryOnly, composite, predicted });
}

async function check() {
  const [project, prefix, variant] = process.argv.slice(2);
  const proof = {
    baseline: { bar: '.short-bar', intersection: '.overlap', primary: '--ink', secondary: '--spot' },
    revised: {
      bar: '.short-bar', intersection: '.second-ink', primary: '--ink', secondary: '--second-ink',
      multiplyOnPaper: true, sampleBorder: true,
    },
  }[variant];
  assert.ok(project && prefix && proof, 'Supply project, screenshot prefix and known variant');

  // Playwright creates a fresh temporary browser profile for this standalone run.
  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1100, height: 800 }, reducedMotion: 'reduce' });
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    const address = pathToFileURL(path.resolve(project, 'index.html')).href;
    await page.goto(address);
    await page.screenshot({ path: `${prefix}-desktop.png`, fullPage: true });
    await checkComposite(page, proof);

    await page.setViewportSize({ width: 320, height: 800 });
    await checkReadability(page);
    await page.screenshot({ path: `${prefix}-phone.png`, fullPage: true });
    await checkFit(page);

    await page.goto(address);
    await suppressInk(page, proof.secondary);
    await checkReadability(page);
    await page.screenshot({ path: `${prefix}-one-ink.png`, fullPage: true });
    await checkFit(page);
    assert.deepEqual(errors, []);
    console.log(`${variant}: keyboard fit and narrow reflow passed in both ink states`);

    await page.getByText('Short bracket', { exact: true }).first().evaluate(element => {
      element.textContent = 'Short bracket for shallow cast-iron window boxes with flared sides';
    });
    await page.addStyleTag({ content: 'html { font-size: 200% !important; }' });
    await page.screenshot({ path: `${prefix}-large-type.png`, fullPage: true });
    await checkReadability(page);
    console.log(`${variant}: long label and 200% text reflow passed`);
  } finally {
    await browser.close();
  }
}

check().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
