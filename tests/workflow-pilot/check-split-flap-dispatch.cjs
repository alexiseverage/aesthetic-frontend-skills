// Usage: node check-split-flap-dispatch.cjs PROJECT SCREENSHOT_PREFIX
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, expect } = require('@playwright/test');

const departures = [
  ['09:10', 'Prints Study Room', '2'],
  ['09:30', 'Mineral Store'],
  ['10:05', 'Regional Collections and Conservation Annex', '1'],
];

function schedule(page) {
  const table = page.getByRole('table');
  const rows = departures.map(([, destination]) => table.getByRole('row').filter({ hasText: destination }));
  const door = rows[1].getByRole('cell').last();
  const button = page.getByRole('button', { name: 'Apply next bulletin', exact: true });
  return { table, rows, door, button, status: page.getByRole('status') };
}

async function unchangedFields({ table, rows }) {
  const positions = [];
  async function record(field) {
    await expect(field).toBeVisible();
    positions.push(await field.boundingBox());
  }
  for (const heading of ['Time', 'Destination', 'Door']) {
    await record(table.getByRole('columnheader', { name: heading, exact: true }));
  }
  for (const [index, [time, destination, door]] of departures.entries()) {
    const row = rows[index];
    await record(row.getByRole('cell', { name: time, exact: true }));
    await record(row.getByRole('rowheader', { name: destination, exact: true }));
    if (door) await record(row.getByRole('cell', { name: door, exact: true }));
  }
  return positions;
}

async function keyboardFocus(page, button) {
  await page.keyboard.press('Tab');
  await expect(button).toBeFocused();
  const outline = await button.evaluate(element => ({
    visible: element.matches(':focus-visible'),
    width: Number.parseFloat(getComputedStyle(element).outlineWidth),
  }));
  assert.ok(outline.visible && outline.width > 0, 'Show a visible keyboard focus outline');
}

async function freezeFirstFlip(page) {
  // Freeze the first browser animation halfway through its outgoing leaf
  // so a slow test machine still interrupts a transition in progress.
  await page.evaluate(() => {
    document.addEventListener('click', () => {
      const animations = document.getAnimations();
      const shortest = Math.min(...animations.map(animation => animation.effect.getTiming().duration));
      for (const animation of animations) {
        animation.pause();
        animation.currentTime = shortest / 2;
      }
    }, { once: true });
  });
}

async function animationState(door) {
  return door.evaluate(element => ({
    total: document.getAnimations().length,
    inDoor: element.getAnimations({ subtree: true }).length,
    duration: Math.max(0, ...document.getAnimations().map(animation => animation.effect.getComputedTiming().endTime)),
  }));
}

async function checkNarrowLayout(page, label) {
  return page.evaluate((description) => {
    const viewport = document.documentElement.clientWidth;
    const overflows = [];
    if (document.documentElement.scrollWidth > viewport + 1) overflows.push('document');
    for (const element of document.querySelectorAll('th, td, button')) {
      const range = document.createRange();
      range.selectNodeContents(element);
      const cell = element.getBoundingClientRect();
      const rects = [...range.getClientRects()].filter(rect => rect.width > 1 && rect.height > 1);
      if (rects.some(rect => rect.left < Math.max(0, cell.left) - 1 || rect.right > Math.min(viewport, cell.right) + 1)) {
        overflows.push(element.textContent.trim());
      }
    }
    return { label: description, overflows };
  }, label);
}

async function run() {
  const [project, prefix] = process.argv.slice(2);
  assert.ok(project && prefix, 'Supply project and screenshot prefix');
  const address = pathToFileURL(path.resolve(project, 'index.html')).href;
  // The standalone run uses a fresh temporary profile with Chrome's sandbox enabled.
  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1100, height: 800 }, reducedMotion: 'no-preference' });
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.goto(address);
    const board = schedule(page);
    const { button, door, status } = board;
    const initialPositions = await unchangedFields(board);
    await expect(door).toHaveAccessibleName('3');
    await page.screenshot({ path: `${prefix}-desktop.png`, fullPage: true });

    await keyboardFocus(page, button);
    await page.keyboard.press('Enter');
    await expect(door).toHaveAccessibleName('4');
    await expect(status).toContainText(/door 4/i);
    await expect(door.locator('.flip')).toHaveCount(0, { timeout: 2000 });
    await expect(door).toHaveAccessibleName('4');
    await unchangedFields(board);

    await page.goto(address);
    await keyboardFocus(page, button);
    await freezeFirstFlip(page);
    await page.keyboard.press('Enter');
    const first = await animationState(door);
    assert.ok(first.total > 0, 'A normal-motion update shows an active leaf');
    assert.equal(first.total, first.inDoor, 'Only the Mineral Store door animates');
    assert.equal(await board.rows[1].getByRole('cell', { name: '4', exact: true }).count(), 1);
    await expect(door).toHaveAccessibleName('4');
    await expect(status).toContainText(/door 4/i);
    assert.deepEqual(await unchangedFields(board), initialPositions, 'Unchanged fields hold their positions');
    await expect(button).toBeEnabled();
    await page.screenshot({ path: `${prefix}-mid-flip.png`, fullPage: true });

    // Sample the interruption before an incoming replacement animation can finish.
    await page.keyboard.press('Space');
    const interrupted = await animationState(door);
    assert.equal(await board.rows[1].getByRole('cell', { name: '7', exact: true }).count(), 1);
    await expect(door).toHaveAccessibleName('7');
    await expect(status).toContainText(/door 7.*(?:no bulletins|all bulletins applied)/i);
    await expect(button).toBeFocused();
    await expect(button).toBeDisabled();
    await expect(door.locator('.flip')).toHaveCount(0, { timeout: 2000 });
    await page.keyboard.press('Enter');
    await expect(door).toHaveAccessibleName('7');
    await expect(status).toContainText(/door 7/i);
    await unchangedFields(board);

    await page.goto(address);
    await keyboardFocus(page, button);
    await freezeFirstFlip(page);
    await page.keyboard.press('Enter');
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await expect(door.locator('.flip')).toHaveCount(0);
    assert.equal((await animationState(door)).total, 0);
    await expect(door).toHaveAccessibleName('4');

    await page.setViewportSize({ width: 320, height: 800 });
    await page.goto(address);
    await keyboardFocus(page, button);
    for (const [key, value] of [['Enter', '4'], ['Space', '7']]) {
      await page.keyboard.press(key);
      assert.equal((await animationState(door)).total, 0, 'Reduced motion skips the visual flip');
      await expect(door).toHaveAccessibleName(value);
      await expect(status).toContainText(new RegExp(`door ${value}`, 'i'));
      await unchangedFields(board);
    }
    await page.screenshot({ path: `${prefix}-phone-reduced.png`, fullPage: true });
    const narrow = await checkNarrowLayout(page, '320px');

    await page.addStyleTag({ content: 'html { font-size: 200% !important; }' });
    await page.screenshot({ path: `${prefix}-phone-large-type.png`, fullPage: true });
    const large = await checkNarrowLayout(page, '320px and 200% root text');
    assert.deepEqual(errors, []);
    console.log(JSON.stringify({
      chrome: browser.version(),
      firstFlipMs: first.duration,
      interruptionAnimatesAgain: interrupted.total > 0,
      result: 'Keyboard, single update, immediate accessible values, hidden leaves, latest value and reduced motion passed.',
      reflow: [narrow, large],
    }, null, 2));
    const failures = [];
    if (interrupted.total > 0) failures.push('A newer bulletin starts another animation instead of settling directly');
    for (const { label, overflows } of [narrow, large]) {
      if (overflows.length) failures.push(`${label} overflow: ${overflows.join(', ')}`);
    }
    assert.deepEqual(failures, []);
  } finally {
    await browser.close();
  }
}

run().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
