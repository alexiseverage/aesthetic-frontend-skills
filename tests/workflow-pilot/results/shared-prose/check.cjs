// Usage: node check.cjs SCREENSHOT_DIRECTORY
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, expect } = require('@playwright/test');

async function check() {
  const browser = await chromium.launch({ chromiumSandbox: true });
  try {
    for (const width of [1100, 320]) {
      for (const size of [100, 200]) {
        const page = await browser.newPage({
          viewport: { width, height: 800 }, reducedMotion: 'reduce',
        });
        const tap = key => page.keyboard.press(key);
        const inspect = async name => {
          const problems = await page.evaluate(() => {
            const issues = [];
            for (const el of document.querySelectorAll('html, main, section, details, summary, button, h2, span, p, textarea')) {
              if (el.clientWidth && el.scrollWidth > el.clientWidth + 1) issues.push(el.outerHTML);
            }
            for (const el of document.querySelectorAll('summary, button')) {
              if (el.clientHeight && el.getBoundingClientRect().height < 44) issues.push(el.innerText);
            }
            for (const marker of document.querySelectorAll('summary i')) {
              const label = marker.previousElementSibling.getBoundingClientRect();
              if (label.right > marker.getBoundingClientRect().left) issues.push(marker.parentNode.innerText);
            }
            return issues;
          });
          assert.deepEqual(problems, []);
          await page.screenshot({ path: path.join(process.argv[2], name + '-' + width + '-' + size + '.png'), fullPage: true });
        };
        const open = async file => {
          await page.goto(pathToFileURL(path.join(__dirname, file)).href);
          await page.addStyleTag({ content: 'html { font-size: ' + size + '% }' });
        };

        await open('teams.html');
        const recipient = 'NorthGalleryLightingCoordinator';
        const member = page.getByRole('button', { name: new RegExp(recipient) });
        await tap('Tab');
        await tap('Tab');
        await expect(member).toBeFocused();
        await tap('Enter');
        await expect(member).toHaveAttribute('aria-pressed', 'true');
        await expect(member).toContainText('Selected');
        await inspect('teams');
        const heading = page.getByRole('heading', { name: new RegExp(recipient) });
        await expect(heading).toContainText('Away — checking Gallery 3');
        await expect(heading).toBeFocused();
        await tap('Tab');
        await expect(page.getByRole('textbox')).toBeFocused();
        await page.keyboard.type('Ready');
        await tap('Tab');
        await tap('Space');
        await expect(page.getByRole('status')).toContainText('Saved');
        await inspect('reply');
        await tap('Tab');
        await tap('Enter');
        await expect(member).toBeFocused();
        await tap('Enter');
        await expect(page.getByRole('textbox')).toHaveValue('Ready');

        await open('rooms.html');
        await tap('Tab');
        await tap('Enter');
        await tap('Tab');
        await tap('Space');
        const rooms = page.locator('details[open]');
        await expect(rooms).toHaveCount(2);
        await expect(rooms.first()).toContainText('North annex rehearsal room with adjustable piano bench');
        await expect(rooms.first()).toContainText('Collect the key');
        await expect(rooms.last()).toContainText('Use the west lift');
        await inspect('rooms');
        await tap('Enter');
        await expect(rooms).toHaveCount(1);
        await expect(rooms.first()).toContainText('Collect the key');
        await page.close();
        console.log(width, size, 'passed');
      }
    }
  } finally {
    await browser.close();
  }
}
check().catch(error => { console.error(error); process.exitCode = 1; });
