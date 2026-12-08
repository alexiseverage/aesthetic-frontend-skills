const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const os = require('node:os');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require('playwright');

const sessionName = 'Reading the Letterforms / Cómo se construyen las letras';
const fixture = pathToFileURL(path.join(__dirname, 'blue-note-study-room', 'index.html'));

async function findEntrance(page, checkFocus) {
  const disclosure = page.getByText(sessionName, {exact: true});
  await disclosure.waitFor();
  const session = disclosure.locator('xpath=ancestor::details');
  assert.match(await session.locator('summary').innerText(), /Saturday, 11:00–12:00\s+Step-free/);
  const entrance = session.getByText('Enter through the courtyard doors and take the lift to Studio 2.');
  assert.equal(await entrance.isVisible(), false);
  if (checkFocus) {
    await page.keyboard.press('Tab');
    await page.keyboard.press('Tab');
    assert.equal(await session.locator('summary').evaluate(
      summary => summary === document.activeElement && summary.matches(':focus-visible'),
    ), true);
    await page.keyboard.press('Enter');
  } else {
    await session.locator('summary').click();
  }
  assert.equal(await entrance.isVisible(), true);
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
}

(async () => {
  const browser = await chromium.launch({
    executablePath: process.env.CHROME_BIN,
    chromiumSandbox: true,
  });
  const fallback = await fs.mkdtemp(path.join(os.tmpdir(), 'study-room-text-'));
  try {
    const desktop = await browser.newPage({viewport: {width: 1100, height: 840}});
    await desktop.goto(fixture.href);
    const art = desktop.locator('.specimen');
    assert.equal(await art.isVisible(), true);
    const [artBounds, titleBounds] = await Promise.all([
      art.locator('.book-block').boundingBox(),
      desktop.locator('.feature h2').boundingBox(),
    ]);
    assert.ok(Math.abs(artBounds.y + artBounds.height - titleBounds.y) <= 2);
    assert.ok(Math.abs(artBounds.x - titleBounds.x) <= 2);
    await findEntrance(desktop, false);

    const small = await browser.newPage({
      viewport: {width: 320, height: 800},
      reducedMotion: 'reduce',
      javaScriptEnabled: false,
    });
    const source = await fs.readFile(fixture, 'utf8');
    const fallbackFile = path.join(fallback, 'index.html');
    await fs.writeFile(fallbackFile, source.replace(
      '</head>',
      '<style>html { font-size: 200%; } .specimen { display: none; }</style></head>',
    ));
    await small.goto(pathToFileURL(fallbackFile).href);
    assert.equal(await small.locator('.specimen').isVisible(), false);
    assert.equal(await small.evaluate(() => getComputedStyle(document.documentElement).fontSize), '32px');
    await findEntrance(small, true);
    if (process.argv[2]) {
      await desktop.screenshot({path: path.join(process.argv[2], 'study-room-desktop.png'), fullPage: true});
      await small.screenshot({path: path.join(process.argv[2], 'study-room-320-large-print.png'), fullPage: true});
    }
    console.log('Desktop alignment and step-free entrance passed. At 320px and 200% type, keyboard selection passed with artwork and JavaScript disabled.');
  } finally {
    await browser.close();
    await fs.rm(fallback, {recursive: true, force: true});
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
