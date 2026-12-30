// Usage: node check.cjs PREPARED_PROJECT (requires @playwright/test and Chromium)
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, expect } = require('@playwright/test');

async function checkImpressions(page) {
  const heading = page.getByRole('heading');
  async function sample(hide) {
    const mask = hide && await page.addStyleTag({ content: hide });
    const png = await heading.screenshot();
    if (mask) await mask.evaluate(el => el.remove());
    return page.evaluate(async source => {
      const image = new Image();
      image.src = source;
      await image.decode();
      const canvas = document.createElement('canvas');
      canvas.width = image.width;
      const ctx = canvas.getContext('2d');
      ctx.drawImage(image, 0, 0);
      // A horizontal cut through the two bars, well away from their edges.
      return [.25, .5, .75].map(x => Array.from(ctx.getImageData(
        Math.floor(x * image.width), 20, 1, 1,
      ).data).slice(0, 3));
    }, 'data:image/png;base64,' + png.toString('base64'));
  }

  const [blue, overlap, pink] = await sample();
  const paper = [255, 247, 229];
  assert.deepEqual(await sample('h1::after { display: none }'), [blue, blue, paper]);
  assert.deepEqual(await sample('h1::before { display: none }'), [paper, pink, pink]);
  assert.deepEqual(await sample('h1::before, h1::after { display: none }'), [paper, paper, paper]);
  assert.notDeepEqual(blue, pink);
  assert(overlap.every((channel, i) => channel < Math.min(blue[i], pink[i])));
  console.log('Heading RGB', { blue, overlap, pink });
}

async function saveByKeyboard(page) {
  const quality = page.getByRole('combobox', { name: 'Playback quality' });
  const autoplay = page.getByRole('checkbox', { name: 'Autoplay next track' });
  const save = page.getByRole('button', { name: 'Save preferences' });
  await expect(quality).toHaveValue('standard');
  await expect(autoplay).not.toBeChecked();
  for (const [control, key] of [[quality, 'h'], [autoplay, 'Space'], [save, 'Enter']]) {
    await page.keyboard.press('Tab');
    await expect(control).toBeFocused();
    await expect(control).toBeInViewport({ ratio: 1 });
    assert(await control.evaluate(el => el.matches(':focus-visible')));
    await page.keyboard.press(key);
  }
  await expect(page.getByRole('status')).toHaveText('Preferences saved.');
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth), 0);
}

async function check(project) {
  const browser = await chromium.launch({ chromiumSandbox: true });
  try {
    console.log('Chromium', browser.version());
    for (const version of ['first', 'second']) {
      for (const [width, enlarged] of [[320, false], [1024, false], [320, true]]) {
        if (version === 'first' && enlarged) continue;
        const page = await browser.newPage({ viewport: { width, height: 720 }, reducedMotion: 'reduce' });
        await page.goto(pathToFileURL(path.resolve(project, version, 'index.html')).href);
        if (enlarged) {
          await page.addStyleTag({ content: ':root { font-size: 150% } h1::after { display: none }' });
        } else if (version === 'second') {
          await checkImpressions(page);
        }
        await saveByKeyboard(page);
        const name = version + width + (enlarged ? '-large-blue' : '');
        await page.screenshot({ path: path.join(project, name + '.png'), fullPage: true });
        await page.reload();
        await expect(page.getByRole('combobox')).toHaveValue('high');
        await expect(page.getByRole('checkbox')).toBeChecked();
        console.log(name, 'saved and restored');
        await page.close();
      }
    }
  } finally {
    await browser.close();
  }
}

check(process.argv[2]).catch(error => {
  console.error(error);
  process.exitCode = 1;
});
