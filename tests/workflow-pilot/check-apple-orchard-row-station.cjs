const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const os = require('node:os');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require('playwright');

const fixture = path.join(__dirname, 'apple-orchard-row-station');
const station = (dir, variant) => pathToFileURL(path.join(dir, variant + '.html')).href;

(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROME_BIN, chromiumSandbox: true});
  const stress = await fs.mkdtemp(path.join(os.tmpdir(), 'orchard-text-only-'));
  try {
    const variant = process.env.ORCHARD_PROBE || 'revised';
    await fs.copyFile(path.join(fixture, variant + '.html'), path.join(stress, variant + '.html'));
    const theme = await fs.readFile(path.join(fixture, 'theme.css'), 'utf8');
    await fs.writeFile(path.join(stress, 'theme.css'), theme + '\n:root { font-size: 200%; filter: grayscale(1); } .plan { display: none; }');
    const page = await browser.newPage({viewport: {width: 320, height: 800}, reducedMotion: 'reduce', javaScriptEnabled: false});
    page.setDefaultTimeout(5000);
    await page.goto(station(stress, variant));
    assert.equal(await page.locator('html').evaluate(root => getComputedStyle(root).fontSize), '32px');
    assert.equal(await page.locator('.plan').isVisible(), false);
    const closed = page.getByRole('article').filter({has: page.getByRole('heading', {name: 'Row 8B · Reine des reinettes'})});
    assert.match(await closed.innerText(), /Closed today/);
    assert.match(await closed.innerText(), /Typical harvest estimate/);
    const alternative = closed.getByRole('link', {name: 'Go to Row 8C · Cortland'});
    await page.keyboard.press('Tab');
    assert.equal(await alternative.evaluate(link => link === document.activeElement && link.matches(':focus-visible')), true);
    await page.keyboard.press('Enter');
    assert.equal(new URL(page.url()).hash, '#row-8c');
    const open = page.getByRole('article').filter({has: page.getByRole('heading', {name: 'Row 8C · Cortland'})});
    for (const cue of [/Open today/, /wash station/, /West Footpath/, /East Tractor Lane.*Staff only/i]) {
      assert.match(await open.innerText(), cue);
    }
    const observation = open.getByRole('textbox', {name: /Cortland observation/});
    await page.keyboard.press('Tab');
    assert.equal(await observation.evaluate(field => field === document.activeElement && field.matches(':focus-visible')), true);
    await page.keyboard.type('Pale near the centre.');
    assert.equal(await observation.inputValue(), 'Pale near the centre.');
    assert.equal(await page.locator('body').evaluate(body => body.scrollWidth <= innerWidth), true);
    if (process.argv[2]) {
      const output = process.argv[2];
      await page.screenshot({path: path.join(output, 'revised-text-only.png'), fullPage: true});
      const desktop = await browser.newPage({viewport: {width: 1000, height: 780}, javaScriptEnabled: false});
      for (const sample of ['baseline', 'revised']) {
        await desktop.goto(station(fixture, sample));
        await desktop.screenshot({path: path.join(output, sample + '-desktop.png'), fullPage: true});
      }
    }
    console.log('Closed-row alternative, identity, focus, route, note entry and reflow passed with scripts and plan absent.');
  } finally {
    await browser.close();
    await fs.rm(stress, {recursive: true, force: true});
  }
})().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
