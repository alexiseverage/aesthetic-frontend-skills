const assert = require("node:assert/strict")
const path = require("node:path")
const { pathToFileURL } = require("node:url")
const { chromium } = require("@playwright/test")

const proofPath = process.env.STORYBOOK_PROOF || path.join(__dirname, "results/storybook-gothic/weir-reading.html")
const proof = pathToFileURL(proofPath).href
const bell = "The Iron Bell Below the Waterline"
const gate = "The Keeping of the Blackthorn Gate"

async function check(browser, width, preferences) {
  const page = await browser.newPage({ viewport: { width, height: 900 }, ...preferences })
  const remoteRequests = []
  page.on("request", request => {
    if (/^https?:/.test(request.url())) remoteRequests.push(request.url())
  })
  await page.goto(proof)

  if (width === 320) {
    await page.addStyleTag({ content: "html { font-size: 200%; } [data-ornament] { display: none; }" })
  }

  await page.keyboard.press("Tab")
  assert.equal(await page.evaluate(() => document.activeElement.value), "bell")
  await page.keyboard.press("ArrowDown")
  assert.equal(await page.getByRole("radio", { name: gate }).isChecked(), true)
  await page.keyboard.press("Tab")
  assert.equal(await page.getByRole("button", { name: "Keep reading choice" }).evaluate(button => button.matches(":focus-visible")), true)
  await page.keyboard.press("Enter")
  assert.match(await page.getByRole("status").innerText(), new RegExp(gate))
  assert.match(await page.getByRole("status").innerText(), /Seven in the evening/)
  await page.getByRole("radio", { name: bell }).focus()
  await page.keyboard.press("Space")
  await page.keyboard.press("Tab")
  await page.keyboard.press("Enter")
  const result = await page.getByRole("status").innerText()
  assert.match(result, new RegExp(bell))
  assert.match(result, /Half past six/)
  assert.doesNotMatch(result, new RegExp(gate))
  assert.deepEqual(remoteRequests, [])
  assert(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth))
  for (const label of await page.locator("label").all()) {
    assert(await label.evaluate(element => element.scrollWidth <= element.clientWidth))
  }

  if (process.env.STORYBOOK_CAPTURE_DIR) {
    await page.screenshot({ path: path.join(process.env.STORYBOOK_CAPTURE_DIR, width + ".png"), fullPage: true })
  }
  await page.close()
}

async function main() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true })
  try {
    await check(browser, 1120, {})
    await check(browser, 320, { reducedMotion: "reduce" })
    console.log("Storybook Gothic reading selection passed at 1120px and at 320px with 200% text, ornament hidden and reduced motion")
  } finally {
    await browser.close()
  }
}

main().catch(error => {
  console.error(error)
  process.exitCode = 1
})
