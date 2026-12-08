const assert = require('node:assert/strict');
const {mkdtemp, readFile, rm} = require('node:fs/promises');
const {tmpdir} = require('node:os');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require('playwright');

const fixture = pathToFileURL(path.join(__dirname, 'homepage-builder/index.html')).href;
const title = 'International nighttime moth survey & listening station';
const note = 'Meet at dusk. Bring a field notebook. <strong>Text only.</strong>';

async function checkDraft(page, screenshot) {
  const externalRequests = [];
  page.on('request', request => {
    if (/^https?:/.test(request.url())) externalRequests.push(request.url());
  });
  await page.goto(fixture);
  const keyboard = page.keyboard;
  const focused = () => page.locator(':focus').evaluate(node => node.id);
  const step = () => page.getByRole('heading', {level: 2}).first().textContent();

  await keyboard.press('Tab');
  assert.equal(await focused(), 'template');
  await keyboard.press('ArrowDown');
  await keyboard.press('Tab');
  await keyboard.press('Enter');
  assert.equal(await step(), 'Edit draft');
  assert.equal(await focused(), 'draft-title');
  await keyboard.type(title);
  await keyboard.press('Tab');
  await keyboard.type(note);
  await keyboard.press('Tab');
  await keyboard.press('Enter');
  assert.equal(await step(), 'Local preview');
  assert.equal(await focused(), 'preview-heading');
  assert.equal(await page.getByRole('heading', {level: 3, name: title}).count(), 1);
  assert.equal(await page.getByText(note, {exact: true}).count(), 1);
  assert.equal(await page.getByText('Night watch layout', {exact: true}).count(), 1);
  assert.equal(await page.locator('html').evaluate(root => root.scrollWidth <= innerWidth), true);
  if (screenshot) await page.screenshot({path: screenshot, fullPage: true});

  await keyboard.press('Tab');
  await keyboard.press('Enter');
  assert.equal(await focused(), 'show-preview');
  assert.equal(await page.getByLabel('Page title').inputValue(), title);
  assert.equal(await page.getByLabel('Page note').inputValue(), note);
  await keyboard.press('Enter');
  await keyboard.press('Tab');
  await keyboard.press('Tab');
  await keyboard.press('Enter');
  assert.equal(await step(), 'Export a local copy');
  assert.equal(await focused(), 'export-heading');
  await keyboard.press('Tab');
  await keyboard.press('Enter');
  assert.equal(await focused(), 'review-export');

  await keyboard.press('Enter');
  await keyboard.press('Tab');
  await keyboard.press('Tab');
  const downloaded = page.waitForEvent('download');
  await keyboard.press('Enter');
  const download = await downloaded;
  assert.equal(download.suggestedFilename(), 'moth-watch.html');
  const content = await readFile(await download.path(), 'utf8');
  assert.match(content, /International nighttime moth survey &amp; listening station/);
  assert.match(content, /&lt;strong&gt;Text only.&lt;\/strong&gt;/);
  assert.match(content, /<meta charset="utf-8">/);
  assert.match(content, /background:#e6e9f6/);
  assert.doesNotMatch(content, /<script|<form|<button/i);
  assert.equal(await focused(), 'download');
  assert.equal(await page.getByRole('status').textContent(), 'Local download requested. Draft remains here.');
  assert.deepEqual(externalRequests, []);

  const temporary = await mkdtemp(path.join(tmpdir(), 'moth-watch-'));
  const file = path.join(temporary, download.suggestedFilename());
  const reader = await page.context().browser().newPage({javaScriptEnabled: false, offline: true});
  try {
    await download.saveAs(file);
    await reader.goto(pathToFileURL(file).href);
    assert.equal(await reader.getByRole('heading', {level: 1, name: title}).count(), 1);
    assert.equal(await reader.getByText(note, {exact: true}).count(), 1);
  } finally {
    await reader.close();
    await rm(temporary, {recursive: true, force: true});
  }
}

(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROME_BIN, chromiumSandbox: true});
  try {
    const captures = process.argv[2];
    const desktop = await browser.newPage({viewport: {width: 1120, height: 820}});
    desktop.setDefaultTimeout(4500);
    await checkDraft(desktop, captures && path.join(captures, 'preview-wide.png'));
    const narrow = await browser.newPage({viewport: {width: 320, height: 820}, reducedMotion: 'reduce'});
    narrow.setDefaultTimeout(4500);
    await narrow.addInitScript(() => {
      document.addEventListener('DOMContentLoaded', () => {
        document.documentElement.style.fontSize = '200%';
      }, {once: true});
    });
    await checkDraft(narrow, captures && path.join(captures, 'preview-narrow.png'));
    console.log('Homepage builder keyboard, preview, draft retention, and local export checks passed.');
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
