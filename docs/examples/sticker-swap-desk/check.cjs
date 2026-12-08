const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const url = pathToFileURL(path.join(__dirname, 'index.html')).href;
const longLabel = '12:30 to 1:00 pm · Neighborhood printmakers and first-time swap participants';

async function checkDesk(page, width, enlarged) {
  await page.goto(url);
  if (enlarged) await page.addStyleTag({ content: 'html { font-size: 200%; }' });
  const board = page.getByRole('img', { name: 'Original exchange board' });
  const options = page.getByRole('group', { name: 'Choose a pickup window' });
  const label = options.getByRole('radio', { name: longLabel });
  const submit = page.getByRole('button', { name: 'Confirm window' });
  const comparison = page.getByText('Compare a flat-print treatment');
  assert.equal(await board.isVisible(), true);
  await page.keyboard.press('Tab');
  await page.keyboard.press('ArrowDown');
  assert.equal(await label.evaluate(el => el === document.activeElement && el.checked), true);
  await page.keyboard.press('Tab');
  assert.equal(await submit.evaluate(el => el === document.activeElement), true);
  await page.keyboard.press('Enter');
  assert.equal(await page.getByRole('status').textContent(), 'Pickup choice confirmed for 12:30 to 1:00 pm. Demo only.');
  await page.keyboard.press('Tab');
  assert.equal(await comparison.evaluate(el => el === document.activeElement), true);
  await page.keyboard.press('Enter');
  assert.equal(await page.getByRole('img', { name: 'Original flat-print comparison' }).isVisible(), true);
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
  assert.equal(await page.evaluate(() => document.getAnimations().length), 0);
  const artwork = await board.boundingBox();
  const choice = await options.boundingBox();
  assert(artwork.y + artwork.height <= choice.y || artwork.x + artwork.width <= choice.x);
  await page.addStyleTag({ content: '[role="img"] { display: none !important; }' });
  assert.equal(await page.getByRole('status').isVisible(), true);
  assert.equal(await label.isChecked(), true);
}

async function main() {
  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true });
  try {
    for (const [width, enlarged] of [[1120, false], [320, false], [320, true]]) {
      const page = await browser.newPage({ viewport: { width, height: 800 }, reducedMotion: 'reduce' });
      await checkDesk(page, width, enlarged);
      console.log(`Swap desk passes at ${width} px, ${enlarged ? '200%' : '100%'} type`);
      if (process.argv[2]) {
        await page.reload();
        if (enlarged) await page.addStyleTag({ content: 'html { font-size: 200%; }' });
        await page.getByText('Compare a flat-print treatment').click();
        await page.screenshot({ fullPage: true, path: path.join(process.argv[2], `swap-desk-${width}-${enlarged}.png`) });
      }
      await page.close();
    }
    const fallback = await browser.newPage({ viewport: { width: 320, height: 800 }, javaScriptEnabled: false });
    await fallback.goto(url);
    assert.equal(await fallback.getByRole('radio', { name: longLabel }).isVisible(), true);
    assert.equal(await fallback.getByRole('button', { name: 'Confirm window' }).isDisabled(), true);
    const noScriptNotice = fallback.locator('noscript p');
    assert.equal(await noScriptNotice.isVisible(), true);
    assert.match(await noScriptNotice.textContent(), /Confirmation is unavailable/);
    console.log('Pickup options remain readable without scripts');
  } finally {
    await browser.close();
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
