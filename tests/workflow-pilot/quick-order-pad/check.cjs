const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const address = pathToFileURL(path.join(__dirname, 'index.html')).href;

async function checkOrder(page, enlarged, screenshotDirectory) {
  await page.goto(address);
  if (enlarged) await page.addStyleTag({ content: 'html { font-size: 200% }' });
  const variant = page.getByLabel('Product variant');
  await page.keyboard.press('Tab');
  assert.equal(await variant.evaluate(control => control === document.activeElement), true);
  await variant.selectOption('FLT-100-C');
  await page.keyboard.press('Tab');
  const quantity = page.getByLabel('Quantity for new line');
  assert.equal(await quantity.evaluate(control => control === document.activeElement), true);
  await quantity.fill('6');
  await page.keyboard.press('Enter');
  const first = page.getByRole('group', { name: 'Line 1', exact: true });
  assert.match(await first.textContent(), /Charcoal/);

  const source = page.getByLabel('Paste CSV lines');
  const mixed = 'sku,quantity\nFLT-100-L,3\nGSK-20,10\nNO-SUCH-SKU,4';
  await source.fill(mixed);
  await page.getByRole('button', { name: 'Add pasted lines' }).click();
  assert.equal(await source.inputValue(), mixed);
  const second = page.getByRole('group', { name: 'Line 2', exact: true });
  const fourth = page.getByRole('group', { name: 'Line 4', exact: true });
  const invalidQuantity = second.getByRole('textbox', { name: 'Quantity' });
  const unknownSku = fourth.getByRole('textbox', { name: 'Variant SKU' });
  assert.equal(await invalidQuantity.inputValue(), '3');
  assert.equal(await unknownSku.inputValue(), 'NO-SUCH-SKU');
  assert.match(await second.textContent(), /multiples of 6/);
  assert.match(await fourth.textContent(), /Unknown SKU/);
  assert.equal(await invalidQuantity.getAttribute('aria-invalid'), 'true');
  assert.equal(await unknownSku.getAttribute('aria-invalid'), 'true');
  const describedBy = control => control.evaluate(input => input.getAttribute('aria-describedby')
    .split(' ').map(id => document.getElementById(id).textContent).join(' '));
  assert.match(await describedBy(invalidQuantity), /multiples of 6/);
  assert.match(await describedBy(unknownSku), /Unknown SKU/);
  assert.match(await page.getByText('Ready subtotal').textContent(), /\$37\.00/);
  assert.equal(await second.getByText('Enter a quantity in multiples of 6.').isVisible(), true);
  assert.equal(await fourth.getByText('Unknown SKU. Enter a catalog variant SKU.').isVisible(), true);
  if (screenshotDirectory && !enlarged) {
    const { width } = page.viewportSize();
    await page.screenshot({ path: path.join(screenshotDirectory, `quick-order-${width}-errors.png`), fullPage: true });
  }

  const review = page.getByRole('button', { name: 'Check draft' });
  const status = page.locator('#status');
  await review.click();
  assert.match(await status.textContent(), /Correct 2 lines/);
  assert.equal(await invalidQuantity.evaluate(control => control === document.activeElement), true);
  await invalidQuantity.fill('6');
  await unknownSku.fill('GSK-30');
  await review.click();
  assert.match(await status.textContent(), /Draft checked: 4 lines, 26 units, \$71\.20/);
  assert.equal(await invalidQuantity.getAttribute('aria-invalid'), null);
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth), 0);
}

async function checkFile(page) {
  await page.goto(address);
  await page.getByLabel('Choose a CSV file').setInputFiles({
    name: 'bin-sheet.csv',
    mimeType: 'text/csv',
    buffer: Buffer.from('sku,quantity\r\nGSK-20,8\r\nFLT-100-L,\r\n'),
  });
  await page.getByRole('button', { name: 'Read CSV file' }).click();
  const second = page.getByRole('group', { name: 'Line 2', exact: true });
  const missingQuantity = second.getByRole('textbox', { name: 'Quantity' });
  assert.match(await second.textContent(), /bin-sheet\.csv line 3.*Enter a whole quantity/s);
  assert.equal(await missingQuantity.inputValue(), '');
  assert.equal(await missingQuantity.getAttribute('aria-invalid'), 'true');
  assert.match(await page.getByText('Ready subtotal').textContent(), /\$8\.00/);
  await missingQuantity.fill('12');
  await page.getByRole('button', { name: 'Check draft' }).click();
  assert.match(await page.locator('#status').textContent(), /Draft checked: 2 lines, 20 units, \$64\.40/);
}

async function main() {
  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true });
  try {
    console.log(`Chrome ${browser.version()}`);
    for (const [width, enlarged] of [[1000, false], [320, false], [320, true]]) {
      const page = await browser.newPage({ viewport: { width, height: 720 }, reducedMotion: 'reduce' });
      page.setDefaultTimeout(4000);
      const requests = [];
      await page.route(/^https?:/, route => {
        requests.push(route.request().url());
        return route.abort();
      });
      await checkOrder(page, enlarged, process.argv[2]);
      assert.deepEqual(requests, []);
      console.log(`Draft recovery passed at ${width}px and ${enlarged ? '200%' : '100%'} type`);
      if (process.argv[2] && !enlarged) {
        await page.screenshot({ path: path.join(process.argv[2], `quick-order-${width}.png`), fullPage: true });
      }
      await checkFile(page);
      assert.deepEqual(requests, []);
      await page.close();
    }
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
