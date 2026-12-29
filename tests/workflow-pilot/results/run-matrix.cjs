const { chromium } = require('@playwright/test');

async function runMatrix({ artwork, modes, inspect }) {
  const browser = await chromium.launch({ chromiumSandbox: true });
  try {
    for (const width of [1080, 320]) {
      for (const { enlarged, reducedMotion } of modes) {
        for (const fallback of [false, true]) {
          const page = await browser.newPage({ viewport: { width, height: 800 }, reducedMotion });
          page.setDefaultTimeout(3000);
          if (fallback) await page.route(artwork, route => route.abort());
          await inspect(page, { width, enlarged, fallback, reducedMotion });
          await page.close();
          console.log('OK', width, enlarged ? '200%' : '100%', fallback ? 'blocked' : 'art', reducedMotion);
        }
      }
    }
  } finally {
    await browser.close();
  }
}

module.exports = runMatrix;
