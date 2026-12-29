const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('@playwright/test');
const checkLayout = require('../check-layout.cjs');

const trials = [
  ['Marigold', 'kitchen window box', 'I folded the towel around the whole bloom.'],
  ['Hollyhock', 'shared courtyard', 'I laid the petals out one by one.'],
];

async function inspect(page, cover, width, enlarged, fallback) {
  const url = pathToFileURL(path.join(__dirname, 'proof.html'));
  url.searchParams.set('cover', cover);
  await page.goto(url.href);
  if (enlarged) await page.addStyleTag({ content: 'html { font-size: 200% }' });
  const garden = cover === 'garden';
  for (const [key, i] of [['Tab', 0], ['ArrowRight', 1], ['ArrowLeft', 0], ['Space', 0]]) {
    await page.keyboard.press(key);
    const [name, source, tip] = trials[i];
    const radio = page.getByRole('radio', { name: name + ' from the ' + source, checked: true });
    assert.equal(await radio.count(), 1);
    assert(await radio.evaluate(el => el === document.activeElement &&
      getComputedStyle(el.closest('label')).outlineWidth === '3px' &&
      el.closest('label').offsetHeight >= 44));
    const description = garden ? name + ' · ' + source : name + ' · Jo’s tip\n“' + tip + '”';
    assert.equal(await page.getByRole('status').innerText(), description);
    const illustration = page.getByRole('img');
    if (fallback) {
      await page.getByText('Illustration unavailable', { exact: false }).waitFor();
      assert.match(await page.locator('#cover').innerText(), garden ? /flower bed/ : /marigold prints.*hollyhock petals/);
      assert.equal(await illustration.count(), 0);
    } else {
      await illustration.evaluate(el => el.decode());
      assert.equal(await illustration.getAttribute('src'), 'flowers.svg#' + cover);
      assert.match(await illustration.getAttribute('alt'), garden ? /flower bed/ : /towel/);
    }
    await checkLayout(page, { checkWords: true });
    if (key === 'Tab' && width === 1080 && !enlarged && !fallback) {
      await page.screenshot({ path: path.join(__dirname, cover + '.png'), fullPage: true });
    }
    if (key === 'ArrowRight' && width === 320 && cover === 'bright' && enlarged === fallback) {
      await page.screenshot({
        path: path.join(__dirname, fallback ? 'fallback.png' : 'phone.png'), fullPage: true,
      });
    }
  }
}

(async () => {
  const browser = await chromium.launch({ chromiumSandbox: true });
  try {
    for (const width of [1080, 320]) {
      for (const enlarged of [false, true]) {
        for (const fallback of [false, true]) {
          const page = await browser.newPage({
            viewport: { width, height: 800 }, reducedMotion: enlarged ? 'reduce' : 'no-preference',
          });
          page.setDefaultTimeout(3000);
          if (fallback) await page.route('**/flowers.svg*', route => route.abort());
          for (const cover of ['bright', 'muted', 'garden']) {
            await inspect(page, cover, width, enlarged, fallback);
          }
          console.log('OK', width, enlarged ? '200%, reduced' : '100%', fallback ? 'blocked' : 'art');
          await page.close();
        }
      }
    }
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
