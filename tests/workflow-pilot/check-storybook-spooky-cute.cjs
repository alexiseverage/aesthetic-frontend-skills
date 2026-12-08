const assert = require("node:assert/strict")
const path = require("node:path")
const { pathToFileURL } = require("node:url")
const { chromium } = require("@playwright/test")

const proofPath = process.env.STORYBOOK_SPOOKY_PROOF ||
  path.join(__dirname, "results/storybook-spooky-cute/little-library.html")

async function check(browser, width, increasedText) {
  const page = await browser.newPage({
    viewport: { width, height: 900 },
    reducedMotion: increasedText ? "reduce" : "no-preference",
  })
  const remoteRequests = []
  page.on("request", request => {
    if (/^https?:/.test(request.url())) remoteRequests.push(request.url())
  })
  await page.goto(pathToFileURL(proofPath).href)
  if (increasedText) {
    await page.addStyleTag({ content: "html { font-size: 200%; } [data-scene] { display: none; }" })
  }

  const next = page.getByRole("button", { name: "Next page" })
  const previous = page.getByRole("button", { name: "Previous page" })
  const clue = page.getByText("Read the clue", { exact: true })
  const reveal = page.getByText(/The loose return-slot flap/)
  const heading = page.getByRole("heading", { level: 2 })

  assert.equal(await heading.innerText(), "A tap after closing")
  assert(await previous.isDisabled())
  assert.equal(await next.evaluate(button => button.offsetHeight >= 44), true)
  if (process.env.STORYBOOK_SPOOKY_CAPTURE) {
    await page.screenshot({
      path: path.join(process.env.STORYBOOK_SPOOKY_CAPTURE, `opening-${width}.png`),
      fullPage: true,
    })
  }

  await next.focus()
  await page.keyboard.press("Enter")
  assert.equal(await heading.innerText(), "At the return slot")
  assert(await heading.evaluate(element => element === document.activeElement))
  assert.equal(await reveal.isVisible(), false)
  await page.keyboard.press("Tab")
  assert(await clue.evaluate(element => element.matches(":focus-visible")))
  await page.keyboard.press("Space")
  assert(await reveal.isVisible())
  await page.keyboard.press("Enter")
  assert.equal(await reveal.isVisible(), false)
  await next.focus()
  await page.keyboard.press("Enter")
  assert.equal(await heading.innerText(), "Back on the shelf")
  assert.match(await page.getByRole("status").innerText(), /Page 3 of 3/)
  assert.equal(await page.getByText(/The book is home/).isVisible(), true)
  assert(await next.isDisabled())
  if (width === 1120 && process.env.STORYBOOK_SPOOKY_CAPTURE) {
    await page.screenshot({
      path: path.join(process.env.STORYBOOK_SPOOKY_CAPTURE, "ending-1120.png"),
      fullPage: true,
    })
  }
  await previous.focus()
  await page.keyboard.press("Enter")
  assert.equal(await heading.innerText(), "At the return slot")
  assert.equal(await reveal.isVisible(), false)
  assert(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth))
  assert.deepEqual(remoteRequests, [])
  if (increasedText) {
    const plain = await browser.newPage({
      viewport: { width, height: 900 },
      javaScriptEnabled: false,
    })
    await plain.goto(pathToFileURL(proofPath).href)
    assert.equal(await plain.getByRole("heading", { level: 2 }).count(), 3)
    assert(await plain.getByText(/The book is home/).isVisible())
    assert.equal(await plain.getByRole("navigation", { name: "Turn pages" }).count(), 0)
    await plain.close()
  }
  await page.close()
}

async function main() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true })
  try {
    await check(browser, 1120, false)
    await check(browser, 390, false)
    await check(browser, 320, true)
    console.log("Storybook Spooky Cute reading and optional reveal passed at 1120px, 390px and 320px with 200% text, reduced motion and art hidden.")
  } finally {
    await browser.close()
  }
}

main().catch(error => {
  console.error(error)
  process.exitCode = 1
})
