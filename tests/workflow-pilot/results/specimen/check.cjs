const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('@playwright/test');

const records = [
  ['R-17', 'River flint in a single brass collar', 'North workshop'],
  ['R-71', 'River flint in a double brass collar', 'South workshop, earlier owner unknown'],
];

async function checkLayout(page) {
  const problems = await page.evaluate(() => {
    const issues = [];
    const boxes = [];
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let node = walker.nextNode(); node; node = walker.nextNode()) {
      const el = node.parentElement;
      if (!node.textContent.trim() || !el.offsetWidth) continue;
      const bounds = el.getBoundingClientRect();
      for (const word of node.textContent.matchAll(/\S+/g)) {
        const fragment = new Range();
        fragment.setStart(node, word.index);
        fragment.setEnd(node, word.index + word[0].length);
        if (fragment.getClientRects().length > 1) issues.push('broken word: ' + word[0]);
      }
      const range = new Range();
      range.selectNodeContents(node);
      for (const box of range.getClientRects()) {
        if (box.left < bounds.left - 1 || box.right > bounds.right + 1 ||
            box.top < bounds.top - 1 || box.bottom > bounds.bottom + 1 ||
            box.left < -1 || box.right > innerWidth + 1) issues.push(node.textContent);
        boxes.push([node.textContent, box]);
      }
    }
    for (const image of document.images) {
      if (image.offsetWidth) boxes.push([image.src, image.getBoundingClientRect()]);
    }
    for (const [i, [label, a]] of boxes.entries()) {
      for (const [other, b] of boxes.slice(i + 1)) {
        if (a.left < b.right - 1 && a.right > b.left + 1 &&
            a.top < b.bottom - 1 && a.bottom > b.top + 1) issues.push([label, other]);
      }
    }
    if (document.documentElement.scrollWidth > innerWidth) issues.push('overflow');
    if (document.getAnimations().length) issues.push('motion');
    return issues;
  });
  assert.deepEqual(problems, []);
}

async function inspect(page, fallback, width, enlarged) {
  if (fallback) await page.route('**/*.svg', route => route.abort());
  await page.goto(pathToFileURL(path.join(__dirname, 'proof.html')).href);
  if (enlarged) await page.addStyleTag({ content: 'html { font-size: 200% }' });
  const slip = page.getByRole('status');
  for (const [id, title, history] of records) {
    const drawer = page.getByRole('button', { name: new RegExp(id) });
    await page.keyboard.press('Tab');
    assert(await drawer.evaluate(el => el === document.activeElement &&
      getComputedStyle(el).outlineWidth === '3px' && el.offsetHeight >= 44));
    await page.keyboard.press('Enter');
    assert.equal(await drawer.getAttribute('aria-pressed'), 'true');
    assert.equal(await page.getByRole('button', { pressed: true }).count(), 1);
    assert.equal(await page.getByRole('heading', { level: 2 }).innerText(), id + ' · ' + title);
    const plate = page.getByRole('img', { name: title });
    if (fallback) {
      await page.getByText('Drawing unavailable').waitFor();
      assert.equal(await page.getByRole('img').count(), 0);
    } else {
      await plate.evaluate(el => el.decode());
      assert((await plate.getAttribute('src')).endsWith(id + '.svg'));
      assert.equal(await page.evaluate(() => [...document.images].filter(el => el.naturalWidth > 0).length), 3);
    }
    assert.equal(await slip.innerText(), [id, title, history].join(' · '));
    assert.match(await drawer.innerText(), /Selected/);
    await checkLayout(page);
    if (width === 320 && !enlarged && !fallback && id === 'R-17') {
      await page.screenshot({ path: path.join(__dirname, 'phone.png'), fullPage: true });
    }
  }
  if ((!enlarged && width === 1080 && !fallback) || (enlarged && width === 320 && fallback)) {
    await page.screenshot({ path: path.join(__dirname, width + '.png'), fullPage: true });
  }
  await page.keyboard.press('Shift+Tab');
  await page.keyboard.press('Space');
  assert.equal(await slip.innerText(), records[0].join(' · '));
  console.log('OK', width, enlarged ? '200%, reduced' : '100%', fallback ? 'blocked' : 'art');
  if (!fallback && width === 1080 && !enlarged) {
    await page.addStyleTag({ content: 'button :is(span, strong, small) { visibility: hidden } .drawers { filter: grayscale(1) }' });
    await page.locator('.drawers').screenshot({ path: path.join(__dirname, 'blind.png') });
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
          await inspect(page, fallback, width, enlarged);
          await page.close();
        }
      }
    }
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
