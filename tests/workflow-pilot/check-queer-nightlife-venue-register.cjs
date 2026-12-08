const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, expect } = require('@playwright/test');

const [baseline, revised, output] = process.argv.slice(2);

const records = [
  {
    title: /Mar Abierto\s*\/\s*Open Tide/,
    date: '21 September 2002',
    credit: 'Taller Niebla',
    surface: /lower margin/i,
    note: 'bring someone new',
    key: 'Enter',
  },
  {
    title: /Segunda Marea\s*\/\s*Second Tide/,
    date: '11 January 2003',
    credit: /unrecorded/i,
    surface: /reverse/i,
    note: 'benefit split',
    key: 'Space',
  },
];

async function openRecords(page) {
  for (const [index, record] of records.entries()) {
    const article = page.locator('article').nth(index);
    const control = article.locator('summary');
    await expect(article.getByRole('heading', { name: record.title })).toBeVisible();
    await expect(article.getByText(record.date)).toBeVisible();
    await page.keyboard.press('Tab');
    await expect(control).toBeFocused();
    const focus = await control.evaluate(element => getComputedStyle(element).outlineStyle);
    assert.notEqual(focus, 'none', 'summary should show a keyboard focus outline');
    await page.keyboard.press(record.key);
    for (const detail of [
      'Salón Espejo', 'Valparaíso', 'Colectiva Costera', record.credit, record.surface, record.note,
    ]) {
      await expect(article.locator('.catalog').getByText(detail).first()).toBeVisible();
    }
    if (index === 1) await expect(article.getByText('Date and author unknown.')).toBeVisible();
  }
}

async function measureReflow(page) {
  return page.evaluate(() => {
    const viewport = document.documentElement.clientWidth;
    const offscreen = [];
    for (const element of document.querySelectorAll('main h2, main h3, .catalog time, .catalog dd, .catalog summary, .record p')) {
      const rect = element.getBoundingClientRect();
      if (rect.left < 0 || rect.right > viewport || element.scrollWidth > element.clientWidth + 1) {
        offscreen.push(element.textContent.trim());
      }
    }
    return { viewport, scrollWidth: document.documentElement.scrollWidth, offscreen };
  });
}

async function checkProject(browser, label, project) {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1000 } });
  const pageUrl = pathToFileURL(path.join(project, 'index.html')).href;
  const screenshot = suffix => page.screenshot({ path: path.join(output, `${label}-${suffix}.png`), fullPage: true });
  const external = [];
  page.on('request', request => {
    if (/^https?:/.test(request.url())) external.push(request.url());
  });

  await page.goto(pageUrl);
  await openRecords(page);
  await screenshot('desktop');
  const batch = page.getByRole('button', { name: 'Close both records' });
  if (await batch.count()) {
    await page.keyboard.press('Tab');
    await expect(batch).toBeFocused();
    await page.keyboard.press('Enter');
    await expect(page.locator('details[open]')).toHaveCount(0);
    await page.keyboard.press('Space');
    await expect(page.locator('details[open]')).toHaveCount(2);
  }

  await page.setViewportSize({ width: 320, height: 900 });
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.goto(pageUrl);
  await openRecords(page);
  assert.equal(await page.evaluate(() => document.getAnimations().length), 0);
  const phone = await measureReflow(page);
  await screenshot('phone-reduced');

  await page.goto(pageUrl);
  const rootSize = await page.evaluate(() => parseFloat(getComputedStyle(document.documentElement).fontSize));
  await page.addStyleTag({
    content: ':root { font-size: 200% !important; } .object > [aria-hidden=true] { display: none; }',
  });
  const enlargedRoot = await page.evaluate(() => parseFloat(getComputedStyle(document.documentElement).fontSize));
  assert.equal(enlargedRoot, rootSize * 2);
  await openRecords(page);
  const titles = page.locator('article h3 span[lang=es]');
  await titles.nth(1).evaluate(element => {
    element.textContent += ' del Colectivo de la Costa del Puerto';
  });
  const largeText = await measureReflow(page);
  await screenshot('phone-large-text');
  assert.deepEqual(external, []);
  await page.close();
  return { label, phone, largeText };
}

(async () => {
  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true });
  try {
    console.log(JSON.stringify({
      chrome: browser.version(),
      results: [
        await checkProject(browser, 'baseline', baseline),
        await checkProject(browser, 'revised', revised),
      ],
    }, null, 2));
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
