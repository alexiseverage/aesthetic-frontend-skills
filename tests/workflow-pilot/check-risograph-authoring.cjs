// Usage: node check-risograph-authoring.cjs PROJECT PREVIEW_HTML SCREENSHOT_DIR
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, expect } = require('@playwright/test');

async function checkReflow(page) {
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
}

async function checkToolRecords(page) {
  const [wrench, screwdriver] = await page.getByRole('listitem').all();
  for (const [row, english, spanish, slot] of [
    [wrench, 'Adjustable wrench', 'Llave ajustable', 'A3'],
    [screwdriver, 'Long-handle precision screwdriver', 'Destornillador de precisión con mango largo', 'B12'],
  ]) {
    await expect(row.getByRole('heading')).toContainText(english);
    await expect(row.locator('h2 [lang=es]')).toHaveText(spanish);
    await expect(row.locator('p strong')).toHaveText([slot, slot]);
    for (const element of [row, row.locator('h2'), row.locator('.tool p'), row.locator('.locator')]) {
      assert.ok(await element.evaluate(node => node.scrollWidth <= node.clientWidth + 1),
        `Overflow in ${await element.innerText()}`);
    }
  }
}

async function pixel(page, x, y) {
  const png = await page.screenshot({ clip: { x, y, width: 1, height: 1 } });
  return page.evaluate(async (src) => {
    const image = new Image();
    image.src = src;
    await image.decode();
    const context = document.createElement('canvas').getContext('2d');
    context.drawImage(image, 0, 0);
    return Array.from(context.getImageData(0, 0, 1, 1).data).slice(0, 3);
  }, `data:image/png;base64,${png.toString('base64')}`);
}

async function checkRack(page, project, directory) {
  await page.goto(pathToFileURL(path.resolve(project, 'index.html')).href);
  await page.screenshot({ path: path.join(directory, 'rack-desktop.png'), fullPage: true });
  const plate = await page.locator('.plate').first().boundingBox();
  // An interior pixel of the hook stem crossed by the coral stripe.
  const x = Math.round(plate.x + plate.width * 169 / 240);
  const y = Math.round(plate.y + plate.height * 54 / 140);
  const composite = await pixel(page, x, y);
  const ink = page.getByRole('checkbox', { name: /Show second ink/ });

  await page.keyboard.press('Tab');
  await expect(ink).toBeFocused();
  await expect(page.locator('.ink-control')).toHaveCSS('outline-style', 'solid');
  await page.keyboard.press('Space');
  await expect(ink).not.toBeChecked();
  const base = await pixel(page, x, y);
  await page.keyboard.press('Space');
  await expect(ink).toBeChecked();

  const removeBase = await page.addStyleTag({ content: '.plate .base { visibility: hidden }' });
  const accent = await pixel(page, x, y);
  await removeBase.evaluate(node => node.remove());
  assert.notDeepEqual(composite, base);
  assert.notDeepEqual(composite, accent);
  assert.ok(composite.every((value, channel) => value <= Math.min(base[channel], accent[channel])));

  await page.setViewportSize({ width: 320, height: 800 });
  await page.addStyleTag({ content: 'html { font-size: 200% }' });
  await page.keyboard.press('Space');
  await expect(ink).not.toBeChecked();
  await checkReflow(page);
  await checkToolRecords(page);
  await page.screenshot({ path: path.join(directory, 'rack-phone.png'), fullPage: true });
  await page.addStyleTag({ content: '.plate { display: none }' });
  await checkToolRecords(page);
  await checkReflow(page);
  assert.equal(await page.evaluate(() => document.getAnimations().length), 0);
  console.log('Rack: keyboard, focus, pixel separation, bilingual reflow and hidden-art task pass.',
    { composite, base, accent });
}

async function checkPreview(page, preview, directory) {
  const external = [];
  page.on('request', request => {
    if (request.url().startsWith('http')) external.push(request.url());
  });
  await page.goto(pathToFileURL(path.resolve(preview)).href);
  await expect(page.getByRole('heading', { name: 'Risograph: marks that meet' })).toBeVisible();
  await page.getByRole('link', { name: /Trace the glyph junction/ }).press('Enter');
  assert.match(page.url(), /#claim-riso-glyph-junction$/);
  await page.locator('#claim-riso-glyph-junction').getByRole('link', { name: 'Rabbit Duck Turtle' }).press('Enter');
  assert.match(page.url(), /#rabbit-duck-turtle$/);
  const work = page.locator('#rabbit-duck-turtle');
  await expect(work).toContainText('hato-7660136136774-2');
  await expect(work.locator('img, [download]')).toHaveCount(0);
  await expect(work.getByRole('link', { name: /Publisher/ })).toHaveAttribute('href', /hatopress.net/);
  await expect(page.getByRole('link', { name: 'Open a sourced correction' })).toHaveAttribute('href', /issues\/new/);
  const images = await page.locator('img').evaluateAll(async nodes => {
    await Promise.all(nodes.map(node => node.decode()));
    return nodes.map(node => node.alt);
  });
  assert.equal(images.length, 2);
  assert.ok(images.every(Boolean));
  assert.deepEqual(external, []);
  await page.setViewportSize({ width: 320, height: 800 });
  await page.addStyleTag({ content: 'html { font-size: 200% }' });
  await checkReflow(page);
  await page.evaluate(() => scrollTo(0, 0));
  await page.screenshot({ path: path.join(directory, 'wiki-phone.png') });
  console.log('Preview: offline images, exact view, permissions, correction and narrow reflow pass.');
}

async function check() {
  const [project, preview, directory] = process.argv.slice(2);
  assert.ok(project && preview && directory, 'Supply project, preview HTML and screenshot directory');
  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1100, height: 800 }, reducedMotion: 'reduce', offline: true });
    await checkRack(page, project, directory);
    await page.setViewportSize({ width: 1100, height: 800 });
    await checkPreview(page, preview, directory);
    console.log(`Chrome ${browser.version()}`);
  } finally {
    await browser.close();
  }
}

check().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
