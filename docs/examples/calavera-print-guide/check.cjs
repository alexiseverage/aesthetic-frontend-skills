const assert = require('node:assert/strict');
const { resolve } = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, expect } = require('@playwright/test');

async function checkGuide() {
  const browser = await chromium.launch({ channel: 'chrome', chromiumSandbox: true });
  try {
    const page = await browser.newPage({
      viewport: { width: 320, height: 800 },
      reducedMotion: 'reduce',
    });
    await page.goto(pathToFileURL(resolve(__dirname, 'index.html')).href);
    await page.addStyleTag({ content: 'html { font-size: 200% } .print { display: none }' });
    await expect(page.locator('html')).toHaveAttribute('lang', 'es-MX');

    const index = page.getByRole('navigation', { name: 'Índice de obras' });
    await page.keyboard.press('Tab');
    await expect(index.getByRole('link', { name: 'Mesa para quien vuelve' })).toBeFocused();
    await page.keyboard.press('Tab');
    await expect(index.getByRole('link', { name: /^Camino de regreso/ })).toBeFocused();
    await page.keyboard.press('Enter');
    await page.waitForURL(url => url.hash === '#camino');

    const work = page.getByRole('article', { name: /^Camino de regreso/ });
    const heading = work.getByRole('heading');
    await expect(heading).toBeFocused();
    await expect(heading).toHaveCSS('outline-style', 'solid');
    await expect(work.getByText(/Taller de la Esquina y Grupo de Memoria/)).toBeVisible();
    await expect(work.getByText(/Las líneas inclinadas recuerdan/)).toBeVisible();
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320);
    console.log('Exhibit guide: keyboard navigation, work credit, and 320 px reflow pass with artwork hidden.');
  } finally {
    await browser.close();
  }
}

checkGuide().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
