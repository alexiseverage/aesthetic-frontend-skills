const assert = require('node:assert/strict');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require('playwright');

const fixture = pathToFileURL(path.join(__dirname, 'neubrutalism-repair-desk/index.html'));
const longSlot = 'Saturday, 11:45 a.m. · Electrical and small appliance assessment';
const confirmation = 'Drop-off reserved for Saturday at 11:45 a.m.';

async function reserveLongSlot(page, url) {
  await page.goto(url.href);
  const first = page.getByRole('radio', {name: /9:30 a.m./});
  const longChoice = page.getByRole('radio', {name: longSlot});
  const reserve = page.getByRole('button', {name: 'Reserve drop-off'});
  await page.keyboard.press('Tab');
  assert.equal(await first.evaluate(control => control === document.activeElement), true);
  await page.keyboard.press('ArrowDown');
  assert.equal(await longChoice.isChecked(), true);
  assert.equal(await longChoice.evaluate(control => control.matches(':focus-visible')), true);
  assert.equal(await page.getByText('Available', {exact: true}).count(), 2);
  await page.keyboard.press('Tab');
  assert.equal(await reserve.evaluate(control => control === document.activeElement), true);
  await page.keyboard.press('Enter');
  assert.equal(await page.getByRole('status').innerText(), confirmation);
  assert.equal(await longChoice.locator('..').getByText('Reserved', {exact: true}).isVisible(), true);
  assert.equal(await first.locator('..').getByText('Available', {exact: true}).isVisible(), true);
  assert.equal(await reserve.evaluate(control => control === document.activeElement), true);
  assert.equal(await page.locator('html').evaluate(root => root.scrollWidth <= innerWidth), true);
}

(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROME_BIN, chromiumSandbox: true});
  try {
    const page = await browser.newPage({viewport: {width: 1120, height: 852}});
    page.setDefaultTimeout(4500);
    await reserveLongSlot(page, fixture);
    await reserveLongSlot(page, new URL('?reading=baseline', fixture));

    await page.goto(fixture.href);
    const choices = page.getByRole('radio');
    const primary = page.getByRole('button', {name: 'Reserve drop-off'});
    const shadow = await primary.evaluate(button => getComputedStyle(button).boxShadow);
    assert.equal(shadow, 'rgb(31, 23, 43) 6px 6px 0px 0px');
    assert.equal(await choices.first().evaluate(radio => getComputedStyle(radio.parentElement).boxShadow), 'none');
    await primary.hover();
    await page.mouse.down();
    assert.equal(await primary.evaluate(button => getComputedStyle(button).boxShadow), 'none');
    await page.mouse.move(1, 1);
    await page.mouse.up();

    const narrow = await browser.newPage({viewport: {width: 320, height: 850}, reducedMotion: 'reduce'});
    narrow.setDefaultTimeout(4500);
    await narrow.addInitScript(() => {
      document.addEventListener('DOMContentLoaded', () => {
        document.documentElement.style.fontSize = '200%';
        document.body.style.filter = 'grayscale(1)';
      }, {once: true});
    });
    await reserveLongSlot(narrow, fixture);
    const selected = narrow.getByRole('radio', {name: longSlot});
    const selectedRow = selected.locator('..');
    assert.equal(await selectedRow.evaluate(row => row.scrollWidth <= row.clientWidth), true);
    assert.equal(await selected.evaluate(control => control.closest('label').innerText.includes('Selected')), true);

    if (process.argv[2]) {
      await page.goto(fixture.href);
      await page.screenshot({path: path.join(process.argv[2], 'revised-wide.png'), fullPage: true});
      await page.goto(new URL('?reading=baseline', fixture).href);
      await page.screenshot({path: path.join(process.argv[2], 'baseline-wide.png'), fullPage: true});
      await narrow.screenshot({path: path.join(process.argv[2], 'revised-narrow.png'), fullPage: true});
    }
    console.log('Repair desk verified in both readings. The revised action, long labels and 320px keyboard flow passed.');
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
