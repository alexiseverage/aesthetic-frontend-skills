const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const address = pathToFileURL(path.join(__dirname, 'index.html')).href;
const screenshotDirectory = process.argv[2];

async function checkReview(page, enlarged) {
  await page.goto(address);
  if (enlarged) {
    await page.addStyleTag({ content: 'html { font-size: 200% }' });
  }
  const scoreboard = page.getByRole('region', { name: 'Match score' });
  const home = scoreboard.getByRole('group', { name: 'Harbor Athletic' });
  const away = scoreboard.getByRole('group', { name: 'Northbank Sporting Club' });
  const status = page.getByRole('status');
  const states = [
    ['Harbor build-up', '06:42', '2', '1', 'Harbor Athletic'],
    ['Northbank interception', '06:37', '2', '1', 'Northbank Sporting Club'],
    ['Northbank equalizer', '06:31', '2', '2', 'Harbor Athletic'],
  ];

  async function teamPosition(team) {
    const scoreBounds = await scoreboard.boundingBox();
    const teamBounds = await team.boundingBox();
    return { x: teamBounds.x - scoreBounds.x, y: teamBounds.y - scoreBounds.y };
  }

  const initialPositions = await Promise.all([home, away].map(teamPosition));
  for (const [label, clock, homeScore, awayScore, possession] of states) {
    await page.keyboard.press('Tab');
    const control = page.getByRole('button', { name: label });
    assert.equal(await control.evaluate(button => button === document.activeElement), true);
    await page.keyboard.press('Enter');
    assert.equal(await control.getAttribute('aria-pressed'), 'true');
    assert.equal(await scoreboard.getByText(clock, { exact: true }).isVisible(), true);
    assert.equal(await scoreboard.getByText('Period 2', { exact: true }).isVisible(), true);
    assert.match(await status.textContent(), new RegExp(`Harbor Athletic ${homeScore}, Northbank Sporting Club ${awayScore}.*Possession: ${possession}`));

    for (const [i, team, score] of [[0, home, homeScore], [1, away, awayScore]]) {
      assert.deepEqual(await teamPosition(team), initialPositions[i]);
      assert.equal(await team.getByText(score, { exact: true }).isVisible(), true);
    }
    const bounds = await scoreboard.boundingBox();
    assert(bounds.x >= 0 && bounds.x + bounds.width <= page.viewportSize().width);
    assert(bounds.y >= 0 && bounds.y + bounds.height <= page.viewportSize().height);
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth), 0);
    assert.equal(await scoreboard.evaluate(region => region.getAnimations({ subtree: true }).length), 0);
  }

  await page.keyboard.press('Shift+Tab');
  await page.keyboard.press('Enter');
  assert.equal(await away.getByText('1', { exact: true }).isVisible(), true);
  assert.match(await status.textContent(), /Possession: Northbank Sporting Club/);
}

async function main() {
  // Playwright creates and removes a temporary Chrome profile.
  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true });
  try {
    console.log(`Chrome ${browser.version()}`);
    for (const [width, enlarged] of [[1024, false], [320, false], [320, true]]) {
      const page = await browser.newPage({ viewport: { width, height: width === 320 ? 640 : 800 }, reducedMotion: 'reduce' });
      await checkReview(page, enlarged);
      console.log(`State review passes at ${width}px, ${enlarged ? '200%' : '100%'} type`);
      if (screenshotDirectory && !enlarged) {
        await page.screenshot({ path: path.join(screenshotDirectory, `dockside-cup-${width}.png`), fullPage: true });
      }
      await page.close();
    }
    const fallback = await browser.newPage({ viewport: { width: 320, height: 640 }, javaScriptEnabled: false });
    await fallback.goto(address);
    assert.equal(await fallback.getByText('06:42', { exact: true }).isVisible(), true);
    const fallbackNote = fallback.locator('noscript p');
    assert.equal(await fallbackNote.isVisible(), true);
    assert.equal(await fallbackNote.textContent(), 'The score shows the opening replay moment.');
    assert.equal(await fallback.getByRole('button').count(), 0);
    console.log('Opening score remains readable with scripts disabled');
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
