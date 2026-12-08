// Usage: node check-browser-chrome-netscape.cjs [screen-output-directory]
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const longRecord = 'Estación de observación de la desembocadura del río';
const fixture = pathToFileURL(path.join(__dirname, 'browser-chrome-record-desk/index.html')).href;

async function check(page, narrow, output) {
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  await page.clock.install();
  await page.goto(fixture);
  if (narrow) {
    await page.addStyleTag({ content: 'html { font-size: 200%; }' });
  }

  const firstDestination = page.getByRole('radio', { name: 'Pier 12' });
  const open = page.getByRole('button', { name: 'Open record' });
  const stop = page.getByRole('button', { name: 'Stop' });
  const status = page.getByRole('status');
  const documentHeading = page.getByRole('heading', { level: 2 });

  await page.keyboard.press('Tab');
  assert.equal(await firstDestination.evaluate(node => node.matches(':focus-visible')), true);
  await page.keyboard.press('ArrowDown');
  await page.keyboard.press('Tab');
  assert.equal(await open.evaluate(node => node.matches(':focus-visible')), true);
  await page.keyboard.press('Enter');
  assert.equal(await status.innerText(), `Opening ${longRecord}…`);
  assert.equal(await documentHeading.innerText(), 'Pier 12');
  assert.equal(await page.locator('.activity').evaluate(node => getComputedStyle(node).animationName),
    narrow ? 'none' : 'scanning');
  if (output) {
    await page.screenshot({ path: path.join(output, narrow ? 'reading-desk-narrow.png' : 'reading-desk-loading.png') });
  }

  await page.keyboard.press('Tab');
  assert.equal(await stop.evaluate(node => node.matches(':focus-visible')), true);
  await page.keyboard.press('Space');
  assert.equal(await status.innerText(), 'Opening stopped. Still showing Pier 12.');
  await page.clock.fastForward(5000);
  assert.equal(await documentHeading.innerText(), 'Pier 12');

  await page.getByRole('radio', { name: longRecord }).check();
  await open.press('Enter');
  await page.clock.fastForward(400);
  await page.getByRole('radio', { name: 'Outer Harbor' }).check();
  await open.press('Enter');
  await page.clock.fastForward(1300);
  assert.equal(await documentHeading.innerText(), 'Pier 12');
  assert.equal(await status.innerText(), 'Opening Outer Harbor…');
  await page.clock.fastForward(1500);
  assert.equal(await status.innerText(), 'Opened Outer Harbor.');
  assert.equal(await documentHeading.innerText(), 'Outer Harbor');
  assert.equal(await stop.getAttribute('aria-disabled'), 'true');
  assert.equal(await page.locator('.activity').evaluate(node => getComputedStyle(node).animationName), 'none');
  assert.equal(await page.locator('body').evaluate(node => node.scrollWidth <= innerWidth), true);
  assert.deepEqual(errors, []);
}

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN, chromiumSandbox: true });
  try {
    const output = process.argv[2];
    const desktop = await browser.newPage({ viewport: { width: 1024, height: 740 } });
    await check(desktop, false, output);
    const narrow = await browser.newPage({ viewport: { width: 320, height: 900 }, reducedMotion: 'reduce' });
    await check(narrow, true, output);
    console.log('Keyboard, status, cancellation, replacement, reduced motion and narrow layout passed.');
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
