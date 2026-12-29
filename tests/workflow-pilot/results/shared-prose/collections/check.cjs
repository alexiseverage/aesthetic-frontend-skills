// Manual composition proof. Run with @playwright/test available on NODE_PATH.
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('@playwright/test');

async function checkReorderedCups(page) {
  // Change the markup before the proof registers any click handlers.
  const source = readFileSync(path.join(__dirname, 'proof.html'), 'utf8');
  const reordered = await page.evaluate(html => {
    const doc = new DOMParser().parseFromString(html, 'text/html');
    const drawers = doc.querySelector('.drawers');
    drawers.append(drawers.firstElementChild);
    return doc.documentElement.outerHTML;
  }, source);
  await page.setContent('<!doctype html>' + reordered);
  const slip = page.getByRole('region', { name: 'Provenance' });
  for (const [id, history] of [
    ['C-37', '1904 · Coast collection. Ownership unknown until 1998 · Harbour museum.'],
    ['C-48', '2014 · City collection'],
    ['C-31', '1992 · Pier collection'],
  ]) {
    const cup = page.getByRole('button', { name: new RegExp(id) });
    await cup.click();
    assert.equal(await slip.locator('strong').textContent(), await cup.textContent());
    assert.equal(await slip.locator('p').textContent(), history);
  }
  console.log('OK reordered cups');
}

async function inspect(page, width, enlarged, fallback) {
  await page.goto(pathToFileURL(path.join(__dirname, 'proof.html')).href);
  if (enlarged) await page.addStyleTag({ content: 'html { font-size: 200% }' });
  if (fallback) await page.addStyleTag({ content: '.art { display:none } .sky { background-image:none }' });

  async function activate(role, name) {
    await page.keyboard.press('Tab');
    const item = page.getByRole(role, { name });
    assert(await item.evaluate(el => el === document.activeElement && getComputedStyle(el).outlineWidth === '3px'));
    await page.keyboard.press('Enter');
  }
  await activate('button', 'Request B3');
  assert.match(await page.getByRole('status').innerText(), /NF-28 · B3 · Under the Northern Observatory at First Snow/);
  await activate('button', 'Orca and the Impossible Midnight Rainbow');
  assert(await page.getByText('11 am · Ages 6+ · North dome').isVisible());
  assert(await page.getByRole('img', { name: 'Orca crossing the moon' }).isVisible());
  await activate('button', /C-31/);
  await activate('button', /C-37/);
  assert.equal(await page.getByRole('button', { name: /C-31/ }).getAttribute('aria-pressed'), 'false');
  assert.equal(await page.getByRole('button', { name: /C-37/ }).getAttribute('aria-pressed'), 'true');
  const slip = await page.getByRole('region', { name: 'Provenance' }).innerText();
  assert.match(slip, /C-37 · North coast engraved nautilus drinking cup/);
  assert.match(slip, /Ownership unknown/);

  const collisions = await page.evaluate(() => {
    const problems = [];
    const rects = [];
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let node = walker.nextNode(); node; node = walker.nextNode()) {
      const el = node.parentElement;
      if (!node.textContent.trim() || !el.offsetWidth || el.closest('svg')) continue;
      if (el.scrollWidth > el.clientWidth + 1) problems.push(el.innerText);
      const range = new Range();
      range.selectNodeContents(node);
      for (const r of range.getClientRects()) {
        if (r.left < -1 || r.right > innerWidth + 1) problems.push(node.textContent);
        for (const [other, box] of rects) {
          if (other !== node && r.left < box.right - 1 && r.top < box.bottom - 1 &&
              box.left < r.right - 1 && box.top < r.bottom - 1) problems.push([other.textContent, node.textContent]);
        }
        rects.push([node, r]);
      }
    }
    if (document.documentElement.scrollWidth > innerWidth) problems.push('page overflow');
    if (document.getAnimations().length) problems.push('motion');
    return problems;
  });
  assert.deepEqual(collisions, []);
  if (fallback === enlarged && (width === 320) === enlarged) await page.screenshot({ path: path.join(__dirname, width + '.png'), fullPage: true });
  console.log('OK', width, fallback ? 'fallback' : 'full', enlarged ? '200%' : '100%');
}

(async () => {
  const browser = await chromium.launch({ chromiumSandbox: true });
  try {
    const reordered = await browser.newPage();
    await checkReorderedCups(reordered);
    await reordered.close();
    for (const width of [1080, 320]) {
      for (const enlarged of [false, true]) {
        for (const fallback of [false, true]) {
          const page = await browser.newPage({
            viewport: { width, height: 800 }, reducedMotion: enlarged ? 'reduce' : 'no-preference',
          });
          await inspect(page, width, enlarged, fallback);
          await page.close();
        }
      }
    }
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
