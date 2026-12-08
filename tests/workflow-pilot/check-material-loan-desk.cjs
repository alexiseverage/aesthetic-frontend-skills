const assert = require('node:assert/strict');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require('playwright');

const fixture = pathToFileURL(path.join(__dirname, 'material-loan-desk/index.html'));
const baseline = new URL('?version=baseline', fixture);

async function openBench(page, name) {
  const trigger = page.getByRole('button', {name, exact: true});
  await trigger.focus();
  assert.equal(await trigger.evaluate(button => button.matches(':focus-visible')), true);
  await page.keyboard.press('Enter');
  const dialog = page.getByRole('dialog', {name, exact: true});
  await dialog.waitFor();
  return {trigger, dialog};
}

async function checkTask(page, url) {
  await page.goto(url.href);
  const first = await openBench(page, 'Hand drill');
  assert.equal(await first.dialog.getByText('Bay C · 15 minutes').isVisible(), true);
  await page.keyboard.press('Escape');
  await first.dialog.waitFor({state: 'hidden'});
  assert.equal(await first.trigger.evaluate(button => button === document.activeElement), true);

  const second = await openBench(page, 'Adjustable torque wrench for bicycle maintenance');
  assert.equal(await second.dialog.getByText('Bay B · 30 minutes').isVisible(), true);
  const reserve = second.dialog.getByRole('button', {name: 'Reserve this tool'});
  await reserve.focus();
  await page.keyboard.press('Enter');
  assert.equal(await page.getByRole('status').innerText(), 'Reserved · Adjustable torque wrench for bicycle maintenance · Bay B');
  assert.equal(await second.trigger.evaluate(button => button === document.activeElement), true);

  const reopen = await openBench(page, 'Adjustable torque wrench for bicycle maintenance');
  assert.equal(await reopen.dialog.getByText('Reserved on this desk').isVisible(), true);
  assert.equal(await reopen.dialog.getByRole('button', {name: 'Reserve this tool'}).isDisabled(), true);
  await page.keyboard.press('Escape');
  assert.equal(await page.locator('body').evaluate(body => body.scrollWidth <= innerWidth), true);
}

(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROME_BIN, chromiumSandbox: true});
  try {
    const page = await browser.newPage({viewport: {width: 1080, height: 870}});
    page.setDefaultTimeout(5000);
    await checkTask(page, baseline);
    await checkTask(page, fixture);
    await page.goto(fixture.href);
    await page.evaluate(() => {
      const detail = document.querySelector('dialog');
      detail.addEventListener('animationstart', () => {
        for (const animation of detail.getAnimations()) animation.pause();
      }, {once: true});
    });
    const {trigger, dialog} = await openBench(page, 'Hand drill');
    assert.equal(await trigger.getAttribute('aria-expanded'), 'true');
    assert.equal(await dialog.getByRole('button', {name: 'Close details'}).evaluate(button => button === document.activeElement), true);
    assert.equal(await dialog.evaluate(sheet => getComputedStyle(sheet).animationDuration), '0.18s');
    await page.waitForFunction(() => document.querySelector('dialog').getAnimations().some(animation => animation.playState === 'paused'));
    await page.keyboard.press('Escape');
    await dialog.waitFor({state: 'hidden'});
    assert.equal(await trigger.getAttribute('aria-expanded'), 'false');
    const latest = await openBench(page, 'Corner clamp');
    assert.equal(await latest.dialog.getByText('Bay A · 20 minutes').isVisible(), true);
    await page.keyboard.press('Escape');

    const quiet = await browser.newPage({viewport: {width: 320, height: 780}, reducedMotion: 'reduce'});
    quiet.setDefaultTimeout(5000);
    await quiet.goto(fixture.href);
    await quiet.addStyleTag({content: ':root { font-size: 200%; } .desk, dialog { filter: grayscale(1); } dialog::backdrop { background: rgb(0 0 0 / 29%); }'});
    assert.equal(await quiet.locator('html').evaluate(root => getComputedStyle(root).fontSize), '32px');
    const quietResult = await openBench(quiet, 'Adjustable torque wrench for bicycle maintenance');
    assert.equal(await quietResult.dialog.evaluate(sheet => getComputedStyle(sheet).animationName), 'none');
    assert.equal(await quietResult.dialog.evaluate(sheet => sheet.scrollWidth <= sheet.clientWidth), true);
    await quietResult.dialog.getByRole('button', {name: 'Reserve this tool'}).press('Enter');
    assert.match(await quiet.getByRole('status').innerText(), /^Reserved · Adjustable torque wrench/);

    if (process.argv[2]) {
      for (const [file, url] of [['baseline', baseline], ['revised', fixture]]) {
        await page.goto(url.href);
        await page.screenshot({path: path.join(process.argv[2], file + '-wide.png'), fullPage: true});
        const result = await openBench(page, 'Hand drill');
        await result.dialog.evaluate(sheet => Promise.all(sheet.getAnimations().map(animation => animation.finished)));
        await page.screenshot({path: path.join(process.argv[2], file + '-detail.png'), fullPage: true});
      }
      await quiet.goto(fixture.href);
      await quiet.addStyleTag({content: ':root { font-size: 200%; } .desk, dialog { filter: grayscale(1); } dialog::backdrop { background: rgb(0 0 0 / 29%); }'});
      await openBench(quiet, 'Adjustable torque wrench for bicycle maintenance');
      await quiet.screenshot({path: path.join(process.argv[2], 'revised-narrow.png')});
    }
    console.log('Both guides support inspection, cancellation and reservation. Revised selection, focus, interruption, 320px reflow and reduced motion passed.');
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
