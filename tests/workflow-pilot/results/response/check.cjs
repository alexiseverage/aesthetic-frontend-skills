const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('@playwright/test');
const checkLayout = require('../check-layout.cjs');

async function inspect(page, width, enlarged, fallback, reducedMotion) {
  if (fallback) await page.route('**/*.svg', route => route.abort());
  await page.goto(pathToFileURL(path.join(__dirname, 'proof.html')).href);
  if (enlarged) await page.addStyleTag({ content: 'html { font-size: 200% }' });
  const read = page.getByRole('button', { name: 'Read together by the window' });
  const keep = page.getByRole('button', { name: 'Keep my place until tomorrow' });
  const reply = page.getByRole('status');
  async function selected(button, text) {
    assert.equal(await page.getByRole('button', { pressed: true }).count(), 1);
    assert.equal(await button.getAttribute('aria-pressed'), 'true');
    assert.equal(await reply.innerText(), text);
    assert(await reply.evaluate(el => el.getBoundingClientRect().bottom <= innerHeight));
    assert(await button.evaluate(el => el === document.activeElement &&
      getComputedStyle(el).outlineWidth === '3px' && el.offsetHeight >= 44));
  }
  const reading = 'Pip · Let’s read page 42.';
  const saved = 'Pip · Page 42 saved. See you tomorrow.';
  const moving = !fallback && reducedMotion === 'no-preference';
  const head = page.locator('img');
  if (fallback) {
    await page.getByText('Pip’s picture is unavailable.').waitFor();
    assert.equal(await head.count(), 0);
  } else {
    await head.evaluate(el => el.decode());
  }
  const positions = () => page.evaluate(() =>
    [...document.querySelectorAll('.dock, button, [role=status]')].map(el => {
      const { x, y, width } = el.getBoundingClientRect();
      return [x + scrollX, y + scrollY, width];
    }));
  const rest = await positions();
  async function checkRest() {
    assert.deepEqual(await positions(), rest);
    if (!fallback) assert.equal(await head.evaluate(el => getComputedStyle(el).transform), 'none');
    await checkLayout(page, { checkWords: true });
  }
  const capture = name => page.screenshot({ path: path.join(__dirname, name + '.png'), fullPage: true });
  await checkRest();
  const pauseHalfway = () => page.evaluateHandle(() => {
    const [gesture] = document.getAnimations();
    if (gesture) {
      gesture.pause();
      gesture.currentTime = gesture.effect.getTiming().duration / 2;
    }
    return gesture;
  });
  await page.keyboard.press('Tab');
  await page.keyboard.press('Enter');
  const original = await pauseHalfway();
  await selected(read, reading);
  assert.equal(await original.evaluate(gesture => !!gesture), moving);
  if (moving) {
    assert(await original.evaluate(gesture => gesture.effect.target === document.querySelector('img') &&
      new DOMMatrix(getComputedStyle(gesture.effect.target).transform).b < 0));
    assert.deepEqual(await positions(), rest);
    if (width === 320 && !enlarged) await capture('turn');
  } else {
    await checkRest();
  }
  await page.keyboard.press('Tab');
  await page.keyboard.press('Space');
  const next = await pauseHalfway();
  assert.equal(await next.evaluate(gesture => !!gesture), moving);
  await selected(keep, saved);
  if (moving) {
    assert.equal(await original.evaluate(gesture => gesture.playState), 'idle');
    assert(await next.evaluate(gesture => gesture.effect.target === document.querySelector('img') &&
      new DOMMatrix(getComputedStyle(gesture.effect.target).transform).b > 0));
    assert.deepEqual(await positions(), rest);
    await next.evaluate(async gesture => {
      gesture.play();
      await gesture.finished;
    });
  }
  await checkRest();
  await selected(keep, saved);
  if (width === 1080 && !enlarged && moving) await capture('saved');
  if (width === 320 && enlarged && fallback && reducedMotion === 'reduce') await capture('fallback');
  await page.keyboard.press('Shift+Tab');
  await page.keyboard.press('Enter');
  await page.evaluate(() => Promise.all(document.getAnimations().map(a => a.finished)));
  await selected(read, reading);
  await checkRest();

  if (width === 1080 && !enlarged && moving) {
    // Also reverse a running response without pausing or seeking.
    await keep.click();
    const running = await page.evaluateHandle(() => document.getAnimations()[0]);
    await page.waitForFunction(a => a.currentTime > 0, running);
    await read.click();
    assert.equal(await running.evaluate(a => a.playState), 'idle');
    assert.equal(await reply.innerText(), reading);
    await keep.click();
    const interrupted = await pauseHalfway();
    assert(await interrupted.evaluate(animation => !!animation));
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.waitForFunction(() => !document.getAnimations().length);
    assert.equal(await interrupted.evaluate(gesture => gesture.playState), 'idle');
    assert.equal(await reply.innerText(), saved);
    await checkRest();
    await page.reload();
    assert.equal(await reply.innerText(), 'Pip · Welcome back to page 42.');
    assert.equal(await keep.getAttribute('aria-pressed'), 'true');
    await read.click();
    await page.reload();
    assert.equal(await reply.innerText(), 'Pip · Shall we read?');
    await page.evaluate(() => {
      Object.defineProperty(window, 'localStorage', { get() { throw Error('Storage denied'); } });
    });
    await keep.click();
    assert.equal(await reply.innerText(), 'Pip · Couldn’t save page 42. Try again.');
    assert.equal(await page.getByRole('button', { pressed: true }).count(), 0);
    await checkRest();
  }
}

(async () => {
  const browser = await chromium.launch({ chromiumSandbox: true });
  try {
    for (const width of [1080, 320]) {
      for (const enlarged of [false, true]) {
        for (const fallback of [false, true]) {
          for (const reducedMotion of ['no-preference', 'reduce']) {
            const page = await browser.newPage({ viewport: { width, height: 800 }, reducedMotion });
            page.setDefaultTimeout(3000);
            await inspect(page, width, enlarged, fallback, reducedMotion);
            await page.close();
            console.log('OK', width, enlarged, fallback, reducedMotion);
          }
        }
      }
    }
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
