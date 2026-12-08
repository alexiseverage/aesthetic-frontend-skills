const assert = require('node:assert/strict');
const { join } = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const fixture = pathToFileURL(join(__dirname, 'index.html')).href;

async function checkBooking(browser, viewport, enlarged) {
  const context = await browser.newContext({
    viewport,
    reducedMotion: enlarged ? 'reduce' : 'no-preference',
    forcedColors: enlarged ? 'active' : 'none',
    offline: true,
  });
  const page = await context.newPage();
  try {
    await page.goto(fixture);
    if (enlarged) {
      await page.addStyleTag({ content: 'html { font-size: 200%; }' });
      await page.getByText('Small household appliances').evaluate((label) => {
        label.lastChild.textContent = ' · Small household appliances with detachable or interchangeable accessories';
      });
    }

    assert.equal(await page.getByRole('heading', { name: 'Second Shift' }).count(), 1);
    await page.keyboard.press('Tab');
    assert.match(await page.locator(':focus').getAttribute('value'), /5:40 pm/);
    await page.keyboard.press('ArrowDown');
    assert.equal(await page.getByRole('radio', { name: /6:10 pm.*household/ }).isChecked(), true);
    await page.keyboard.press('Tab');
    assert.equal(await page.locator(':focus').textContent(), 'Hold this bench');
    assert.notEqual(await page.locator(':focus').evaluate((button) => getComputedStyle(button).outlineStyle), 'none');
    await page.keyboard.press('Enter');
    assert.equal(await page.getByRole('status').textContent(), 'Bench held for 6:10 pm. Check in at Door C.');
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), viewport.width);

    const title = await page.locator('.bill').boundingBox();
    const schedule = await page.getByRole('heading', { name: 'Hold a repair bench' }).boundingBox();
    assert.ok(title.y + title.height < schedule.y);

    // A flat color proves the title's irregular rhythm lives in the letters.
    await page.addStyleTag({ content: '.bill .second-line { background: transparent; }' });
    assert.notEqual(await page.locator('.bill .raised').evaluate((letter) => getComputedStyle(letter).transform), 'none');
    assert.equal(await page.getByRole('status').textContent(), 'Bench held for 6:10 pm. Check in at Door C.');
    console.log(`Chrome ${viewport.width}px${enlarged ? ', 200% root text, longer label, forced colors and reduced motion' : ''}: confirmed by keyboard, no horizontal overflow`);
  } finally {
    await context.close();
  }
}

async function run() {
  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true });
  try {
    await checkBooking(browser, { width: 1200, height: 900 }, false);
    await checkBooking(browser, { width: 320, height: 900 }, true);
    const staticContext = await browser.newContext({ javaScriptEnabled: false, offline: true });
    const page = await staticContext.newPage();
    await page.goto(fixture);
    assert.equal(await page.getByRole('radio').count(), 3);
    assert.equal(await page.getByRole('heading', { name: 'Check in at Door C' }).count(), 1);
    assert.equal(await page.getByRole('button', { name: 'Hold this bench' }).count(), 0);
    assert.equal(await page.getByText(/Visit the check-in desk/).count(), 1);
    console.log('Chrome offline without scripts: all times and the check-in fallback remain readable');
  } finally {
    await browser.close();
  }
}

run().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
