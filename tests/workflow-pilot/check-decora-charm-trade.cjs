const assert = require("node:assert/strict")
const path = require("node:path")
const { pathToFileURL } = require("node:url")
const { chromium } = require("@playwright/test")

const proof = pathToFileURL(path.join(__dirname, "results/decora-kei/charm-trade.html")).href

async function activate(page, name) {
  const button = page.getByRole("button", { name, exact: true })
  for (let presses = 0; presses < 28; presses++) {
    if (await button.evaluate(element => element === document.activeElement)) {
      assert(await button.evaluate(element => getComputedStyle(element).outlineStyle !== "none"))
      await page.keyboard.press("Enter")
      return
    }
    await page.keyboard.press("Tab")
  }
  assert.fail("Keyboard could not reach " + name)
}

async function check(browser, width, enlarged) {
  const page = await browser.newPage({
    viewport: { width, height: 900 },
    reducedMotion: enlarged ? "reduce" : "no-preference",
  })
  await page.goto(proof)
  if (enlarged) await page.evaluate(() => { document.documentElement.style.fontSize = "200%" })

  const pink = "Strawberry clip"
  const blue = "Blue glow-in-the-dark flower charm"
  await activate(page, "Add " + pink)
  await activate(page, "Add " + blue)
  await activate(page, "Move " + blue + " earlier")

  const trade = page.getByRole("region", { name: "Your trade" })
  assert.deepEqual(await trade.getByRole("listitem").getByRole("strong").allTextContents(), [blue, pink])
  await activate(page, "Make offer")
  const offer = page.getByRole("region", { name: "Offer text" })
  assert.match(await offer.innerText(), /Blue glow-in-the-dark flower charm → Strawberry clip/)

  if (process.env.DECORA_CAPTURE_DIR) {
    await page.screenshot({path: path.join(process.env.DECORA_CAPTURE_DIR, width + ".png"), fullPage: true})
  }

  await activate(page, "Remove " + blue)
  assert.deepEqual(await trade.getByRole("listitem").getByRole("strong").allTextContents(), [pink])
  assert.equal(await page.getByRole("button", { name: "Add " + blue }).isEnabled(), true)
  assert.equal(await offer.isVisible(), false)
  await activate(page, "Make offer")
  assert.match(await offer.innerText(), /Strawberry clip/)
  assert(!((await offer.innerText()).includes(blue)))
  assert(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth))
  await page.close()
}

async function main() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true })
  try {
    await check(browser, 1120, false)
    await check(browser, 320, true)
  } finally {
    await browser.close()
  }
}

main().catch(error => {
  console.error(error)
  process.exitCode = 1
})
