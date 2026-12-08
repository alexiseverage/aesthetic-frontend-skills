// Usage: node check-y2k-probe.cjs BASELINE_PROJECT REVISED_PROJECT OUTPUT_DIRECTORY
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, expect } = require('@playwright/test');

async function checkLoanDesk(page) {
  for (const value of ['Creek probe', 'Spring probe', '0–35 °C', '15–50 °C']) {
    await expect(page.getByText(value, { exact: true })).toBeVisible();
  }

  const input = page.getByLabel('Expected water temperature (°C)');
  const submit = page.getByRole('button', { name: 'Check compatibility' });
  const status = page.getByRole('status');

  await page.keyboard.press('Tab');
  await expect(input).toBeFocused();
  await page.keyboard.press('Tab');
  await expect(submit).toBeFocused();
  const focusOutline = await submit.evaluate(element => getComputedStyle(element).outlineStyle);
  assert.notEqual(focusOutline, 'none');
  const duration = await submit.evaluate(element => getComputedStyle(element).transitionDuration);
  assert.equal(duration, '0s');

  await page.keyboard.press('Enter');
  await expect(status).toContainText(/enter the expected water temperature/i);
  await expect(input).toHaveAttribute('aria-invalid', 'true');

  await input.focus();
  await page.keyboard.type(await input.getAttribute('type') === 'number' ? '-' : 'oops');
  await page.keyboard.press('Enter');
  await expect(status).toContainText(/enter a valid temperature/i);

  const cases = [
    ['-0.1', /neither/i],
    ['0', /^Compatible: Creek probe\.$/],
    ['14.9', /^Compatible: Creek probe\.$/],
    ['15', /^Compatible: Creek probe, Spring probe\.$/],
    ['15.5', /^Compatible: Creek probe, Spring probe\.$/],
    ['35', /^Compatible: Creek probe, Spring probe\.$/],
    ['35.1', /^Compatible: Spring probe\.$/],
    ['50', /^Compatible: Spring probe\.$/],
    ['50.1', /neither/i],
  ];
  for (const [temperature, message] of cases) {
    await input.fill(temperature);
    await page.keyboard.press('Enter');
    await expect(status).toHaveText(message);
  }

  await input.fill('');
  await input.focus();
  await page.keyboard.type('15,5');
  await page.keyboard.press('Enter');
  const decimalComma = { value: await input.inputValue(), result: await status.innerText() };
  await input.fill('25');
  await page.keyboard.press('Enter');
  return decimalComma;
}

async function measureReflow(page) {
  return page.evaluate(() => {
    const overflow = document.documentElement.scrollWidth - document.documentElement.clientWidth;
    const clipped = [...document.querySelectorAll('h1, .probe h2, .probe strong, label, button')]
      .filter(element => element.scrollWidth - element.clientWidth > 1)
      .map(element => element.textContent.trim());
    return { overflow, clipped };
  });
}

async function review(browser, project, prefix) {
  const page = await browser.newPage({ viewport: { width: 1100, height: 800 }, reducedMotion: 'reduce' });
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  const address = pathToFileURL(path.resolve(project, 'index.html')).href;
  try {
    await page.goto(address);
    await page.screenshot({ path: `${prefix}-desktop.png`, fullPage: true });
    await page.setViewportSize({ width: 320, height: 800 });
    const phone = await measureReflow(page);
    assert.deepEqual(phone, { overflow: 0, clipped: [] });

    const decimalComma = await checkLoanDesk(page);
    await page.screenshot({ path: `${prefix}-phone.png`, fullPage: true });

    await page.addStyleTag({ content: '.lens { visibility: hidden !important; }' });
    await page.screenshot({ path: `${prefix}-without-lens.png`, fullPage: true });

    await page.getByText('Creek probe', { exact: true }).first().evaluate(element => {
      element.textContent = 'Messsonde für flache, langsam fließende Gewässer';
    });
    await page.locator('label[for="temperature"]').evaluate(element => {
      element.textContent = 'Erwartete Wassertemperatur am Messort (in Grad Celsius)';
    });
    await page.getByRole('button', { name: 'Check compatibility' }).evaluate(element => {
      element.textContent = 'Kompatibilität der Messsonden prüfen';
    });
    await page.addStyleTag({ content: 'html { font-size: 200% !important; }' });
    const longLabels = await measureReflow(page);
    await page.screenshot({ path: `${prefix}-large-type.png`, fullPage: true });
    assert.deepEqual(errors, []);

    return { phone, decimalComma, longLabels };
  } finally {
    await page.close();
  }
}

async function main() {
  const [baseline, revised, output] = process.argv.slice(2);
  assert.ok(baseline && revised && output, 'Supply both projects and an output directory');
  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true });
  try {
    console.log('Chrome', browser.version());
    console.log('Baseline', await review(browser, baseline, path.join(output, 'baseline')));
    console.log('Revised', await review(browser, revised, path.join(output, 'revised')));
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
