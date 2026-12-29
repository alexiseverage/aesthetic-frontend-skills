// Optional rehearsal. Run with a local @playwright/test installation.
const { strict: assert } = require('node:assert')
const { pathToFileURL } = require('node:url')
const { chromium } = require('@playwright/test')

async function review(browser, width, enlarged) {
  const page = await browser.newPage({ viewport: { width, height: 844 }, reducedMotion: 'reduce' })
  await page.goto(pathToFileURL(__dirname + '/program.html').href)
  if (enlarged) {
    await page.addStyleTag({ content: 'html { font-size: 200% }' })
    await page.locator('button strong').first().evaluate(node => {
      node.textContent = 'An evening with the intercontinental chamber orchestra'
    })
  }
  const choice = await page.locator('button strong').first().textContent()
  const status = page.getByRole('status')
  const tab = async (label, reverse = false) => {
    await page.keyboard.press(reverse ? 'Shift+Tab' : 'Tab')
    assert.ok((await page.locator(':focus').innerText()).includes(label), label)
    assert.ok(await page.locator(':focus-visible').count())
  }
  await tab('Draft')
  await tab('Venue')
  await tab('Director')
  await tab('Result')
  assert.match(await status.innerText(), /2 unresolved/)
  await tab('Director', true)
  await tab('Venue', true)
  if (width === 340) await page.screenshot({ path: __dirname + '/before.png', fullPage: true })
  await page.keyboard.press('Enter')
  assert.ok((await page.locator(':focus').innerText()).includes('Venue'))
  assert.match(await status.innerText(), /1 unresolved.+price/)
  await tab('Director')
  await tab('Result')
  assert.ok((await page.locator(':focus').innerText()).includes(choice))
  assert.match(await status.innerText(), /1 unresolved.+price/)
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth))
  if (width === 340 || enlarged) {
    await page.screenshot({ path: __dirname + (enlarged ? '/large.png' : '/after.png'), fullPage: true })
  }
  await tab('Director', true)
  await page.keyboard.press('Enter')
  await tab('Result')
  assert.match(await page.locator(':focus').innerText(), /Strings after sunset/)
  assert.match(await status.innerText(), /1 unresolved.+price/)
  await tab('Director', true)
  await tab('Venue', true)
  await tab('Draft', true)
  assert.match(await status.innerText(), /Strings after sunset/)
  await page.close()
}

async function run() {
  const browser = await chromium.launch({ chromiumSandbox: true })
  try {
    for (const width of [320, 340, 380]) await review(browser, width, false)
    await review(browser, 320, true)
    console.log('Passed', browser.version())
  } finally {
    await browser.close()
  }
}
run().catch(error => { console.error(error); process.exitCode = 1 })
