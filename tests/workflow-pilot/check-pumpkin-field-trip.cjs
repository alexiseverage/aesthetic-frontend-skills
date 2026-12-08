const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const os = require('node:os');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require('playwright');

const fixture = path.join(__dirname, 'pumpkin-field-trip');

async function focusLink(page, name) {
  const link = page.getByRole('link', {name});
  for (let attempts = 0; attempts < 10; attempts += 1) {
    await page.keyboard.press('Tab');
    if (await link.evaluate(element => element.matches(':focus-visible'))) {
      return;
    }
  }
  assert.fail(`Keyboard focus did not reach "${name}".`);
}

(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROME_BIN, chromiumSandbox: true});
  const stressDirectory = await fs.mkdtemp(path.join(os.tmpdir(), 'pumpkin-field-trip-'));
  try {
    for (const file of ['index.html', 'covered.html', 'plan.css']) {
      await fs.copyFile(path.join(fixture, file), path.join(stressDirectory, file));
    }
    const stress = ':root { font-size: 200%; filter: grayscale(1); } .field-map { display: none; }';
    await fs.appendFile(path.join(stressDirectory, 'plan.css'), '\n' + stress);
    const proof = pathToFileURL(path.join(stressDirectory, 'index.html'));
    const page = await browser.newPage({
      viewport: {width: 320, height: 820},
      javaScriptEnabled: false,
      reducedMotion: 'reduce',
    });
    page.setDefaultTimeout(5000);
    await page.goto(proof.href);
    await focusLink(page, 'Open the covered route');
    await page.keyboard.press('Enter');
    await page.waitForURL('**/covered.html');

    const plan = page.getByRole('main');
    const heading = plan.getByRole('heading', {name: 'Covered route'});
    assert.equal(await heading.isVisible(), true);
    assert.match(await plan.innerText(), /Group B[\s\S]*Bus 2/);
    assert.match(await plan.innerText(), /10:10[\s\S]*B · Equipment Shed Meeting Point/);
    assert.match(await plan.innerText(), /C · Patch rows closed/);
    assert.match(await plan.innerText(), /11:35[\s\S]*D · Return to East Gate/);
    assert.equal(await page.locator('html').evaluate(element => getComputedStyle(element).fontSize), '32px');
    assert.equal(await page.locator('.field-map').isVisible(), false);
    assert.equal(await page.locator('body').evaluate(element => element.scrollWidth <= innerWidth), true);
    await focusLink(page, 'Back to the planned route');
    await page.keyboard.press('Enter');
    await page.waitForURL('**/index.html');
    assert.equal(await page.getByRole('heading', {name: 'Planned route'}).isVisible(), true);
    if (process.argv[2]) {
      const desktop = await browser.newPage({viewport: {width: 1080, height: 900}, javaScriptEnabled: false});
      await desktop.goto(pathToFileURL(path.join(fixture, 'index.html')).href);
      await desktop.screenshot({path: path.join(process.argv[2], 'planned-route.png')});
      await page.goto(new URL('covered.html', proof).href);
      await page.screenshot({path: path.join(process.argv[2], 'covered-route-stress.png'), fullPage: true});
    }
    console.log('Keyboard route change, assignment, cancellation, pickup and reflow passed without scripts, color or map.');
  } finally {
    await browser.close();
    await fs.rm(stressDirectory, {recursive: true, force: true});
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
