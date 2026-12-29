// Run with @playwright/test on NODE_PATH and a directory for captures.
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, expect } = require('@playwright/test');

async function exercise(page, version, width, size, fallback) {
  const url = pathToFileURL(path.join(__dirname, 'dispatch.html'));
  url.searchParams.set('version', version);
  await page.goto(url.href);
  await page.addStyleTag({ content: 'html { font-size:' + size + '% }' });
  if (fallback) await page.addStyleTag({ content: '* { background-image:none !important; box-shadow:none !important }' });
  const tap = key => page.keyboard.press(key);
  const status = page.getByRole('status');
  const submit = page.getByRole('button', { name: 'Assign Needle Rock' });
  await expect(page.getByText('Low Pass')).toBeVisible();
  await expect(page.getByText('40 km · No antenna')).toBeVisible();
  await expect(page.getByText('95 km · 1 antenna')).toBeVisible();
  await expect(status).toContainText('Pending');
  await inspect(page);
  await tap('Tab');
  await expect(submit).toBeFocused();
  await tap(size === 100 ? 'Enter' : 'Space');
  await expect(status).toContainText('Sent from Needle Rock · 95 km · 1 antenna to North Arc Observatory Maintenance Platform');
  const assigned = page.getByRole('button', { name: 'Needle Rock assigned' });
  await expect(assigned).toHaveAttribute('aria-disabled', 'true');
  await expect(assigned).toBeFocused();
  await tap('Enter');
  await expect(status).toContainText('Sent from Needle Rock · 95 km · 1 antenna to North Arc Observatory Maintenance Platform');
  await inspect(page);
  if ((width === 320) === fallback && (size === 200) === fallback) {
    await page.screenshot({ path: path.join(process.argv[2], version + '-' + width + '.png'), fullPage: true });
  }
  if (version === 'console') {
    await tap('Tab');
    await expect(page.getByRole('button', { name: 'Eject job 07' })).toBeFocused();
    await tap('Space');
    await expect(page.getByText('No media')).toHaveCount(4);
    await expect(assigned).toHaveCount(0);
    await expect(page.getByRole('button', { name: 'Insert job 07' })).toBeFocused();
    await expect(status).toContainText('Sent from Needle Rock');
    await inspect(page);
    await tap('Enter');
    await expect(page.getByText('95 km · 1 antenna', { exact: true })).toBeVisible();
    await expect(assigned).toHaveAttribute('aria-disabled', 'true');
    await expect(status).toContainText('Sent from Needle Rock');
    await inspect(page);
  }
  console.log('OK', version, width, size, fallback ? 'fallback' : 'full');
}

async function inspect(page) {
  const issues = await page.evaluate(() => {
    const errors = [];
    const boxes = [];
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let node = walker.nextNode(); node; node = walker.nextNode()) {
      const el = node.parentElement;
      if (!node.textContent.trim() || !el.offsetWidth) continue;
      if (el.scrollWidth > el.clientWidth + 1) errors.push(el.innerText);
      const range = new Range();
      range.selectNodeContents(node);
      for (const r of range.getClientRects()) {
        if (r.left < -1 || r.right > innerWidth + 1) errors.push(node.textContent);
        for (const [other, box] of boxes) {
          if (other !== node && r.left < box.right - 1 && r.top < box.bottom - 1 &&
              box.left < r.right - 1 && box.top < r.bottom - 1) errors.push([other.textContent, node.textContent]);
        }
        boxes.push([node, r]);
      }
    }
    if (document.documentElement.scrollWidth > innerWidth) errors.push('page overflow');
    if (document.getAnimations().length) errors.push('motion');
    for (const button of document.querySelectorAll('button')) {
      if (!button.hidden && button.clientHeight < 44) errors.push('small target');
      if (button === document.activeElement && getComputedStyle(button).outlineWidth !== '3px') errors.push('focus');
    }
    return errors;
  });
  assert.deepEqual(issues, []);
}

(async () => {
  const browser = await chromium.launch({ chromiumSandbox: true });
  try {
    for (const version of ['yard', 'console']) {
      for (const width of [1100, 320]) {
        for (const size of [100, 200]) {
          for (const fallback of [false, true]) {
            const page = await browser.newPage({
              viewport: { width, height: 800 }, reducedMotion: size === 200 ? 'reduce' : 'no-preference',
            });
            await exercise(page, version, width, size, fallback);
            await page.close();
          }
        }
      }
    }
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
