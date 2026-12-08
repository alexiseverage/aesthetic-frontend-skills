const assert = require('node:assert/strict');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require('playwright');

const desk = pathToFileURL(path.join(__dirname, 'j-gov-returns-desk/index.html'));
const specimen = 'North embankment accessibility survey and revised approach drawings';

async function checkTask(page, version) {
  await page.goto(new URL('?version=' + version, desk).href);
  const item = page.getByRole('button', {name: specimen, exact: true});
  await item.focus();
  assert.equal(await item.evaluate(button => button.matches(':focus-visible')), true);
  await page.keyboard.press('Enter');

  const detail = page.getByRole('region', {name: 'Record details'});
  assert.equal(await detail.getByRole('heading', {name: specimen}).isVisible(), true);
  assert.equal(await detail.getByText('Desk B · North Annex').isVisible(), true);
  assert.equal(await detail.getByText('CC-4182', {exact: true}).isVisible(), true);
  const heading = detail.getByRole('heading', {name: specimen});
  assert.equal(await heading.evaluate(node => node === document.activeElement), true);
  await page.keyboard.press('Tab');
  const action = detail.getByRole('button', {name: 'Confirm handoff'});
  assert.equal(await action.evaluate(node => node === document.activeElement), true);
  await page.keyboard.press('Enter');
  assert.equal(await page.getByRole('status').textContent(),
    'Handoff recorded for CC-4182 at Desk B · North Annex.');
  assert.equal(await item.evaluate(button => button === document.activeElement), true);
  assert.equal(await page.locator('html').evaluate(root => root.scrollWidth <= innerWidth), true);
  assert.equal(await detail.getByText('Handoff recorded', {exact: true}).isVisible(), true);
  assert.equal(await action.isDisabled(), true);
  await page.getByRole('button', {name: 'Footpath lighting register'}).press('Enter');
  assert.equal(await detail.getByText('Desk C · North Annex').isVisible(), true);
  assert.equal(await detail.getByText('Awaiting handoff', {exact: true}).isVisible(), true);
  assert.equal(await detail.getByText('CC-4182', {exact: true}).count(), 0);
}

(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROME_BIN, chromiumSandbox: true});
  try {
    const wide = await browser.newPage({viewport: {width: 1190, height: 840}, offline: true});
    wide.setDefaultTimeout(2500);
    await checkTask(wide, 'baseline');
    await checkTask(wide, 'revised');
    const narrow = await browser.newPage({
      viewport: {width: 320, height: 780},
      reducedMotion: 'reduce',
      offline: true,
    });
    narrow.setDefaultTimeout(2500);
    await narrow.addInitScript(() => {
      document.addEventListener('DOMContentLoaded', () => {
        document.documentElement.style.fontSize = '200%';
        document.body.style.filter = 'grayscale(1)';
      });
    });
    for (const version of ['baseline', 'revised']) {
      await checkTask(narrow, version);
      assert.equal(await narrow.locator('html').evaluate(root => getComputedStyle(root).fontSize), '32px');
      assert.equal(await narrow.evaluate(() => document.getAnimations().length), 0);
    }

    await narrow.getByRole('button', {name: specimen, exact: true}).press('Enter');
    assert.equal(await narrow.getByText('Open record', {exact: true}).isVisible(), true);
    const title = narrow.getByRole('heading', {name: specimen});
    assert.equal(await title.evaluate(heading => {
      const text = heading.firstChild;
      const start = text.textContent.indexOf('embankment');
      const word = document.createRange();
      word.setStart(text, start);
      word.setEnd(text, start + 'embankment'.length);
      return word.getClientRects().length;
    }), 1, 'The long record title should wrap between words at 320px and 200% text.');
    if (process.argv[2]) {
      await narrow.screenshot({path: path.join(process.argv[2], 'revised-narrow.png'), fullPage: true});
      for (const version of ['baseline', 'revised']) {
        await wide.goto(new URL('?version=' + version, desk).href);
        await wide.getByRole('button', {name: specimen, exact: true}).click();
        await wide.screenshot({path: path.join(process.argv[2], version + '-detail.png'), fullPage: true});
      }
    }
    console.log('Both desk readings completed keyboard handoff and passed 320px, enlarged-text, grayscale and reduced-motion checks.');
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
