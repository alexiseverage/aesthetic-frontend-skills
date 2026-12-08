const assert = require("node:assert/strict")
const fs = require("node:fs/promises")
const os = require("node:os")
const path = require("node:path")
const { pathToFileURL } = require("node:url")
const { chromium } = require("@playwright/test")

const proof = path.resolve(__dirname, "early-internet-notebook")
const notebook = pathToFileURL(path.join(proof, "index.html")).href
const crossing = pathToFileURL(path.join(proof, "mill-crossing.html")).href

async function keyboardLink(page, name) {
  const link = page.getByRole("link", { name, exact: true })
  for (let tab = 0; tab < 12; tab += 1) {
    await page.keyboard.press("Tab")
    if (await link.evaluate(element => document.activeElement === element)) {
      assert.notEqual(await link.evaluate(element => getComputedStyle(element).outlineStyle), "none")
      await page.keyboard.press("Enter")
      return
    }
  }
  assert.fail(`Could not reach ${name} by keyboard`)
}

async function checkPage(page, title, width, largeText) {
  await page.getByRole("heading", { name: title, exact: true }).waitFor()
  if (largeText) await page.evaluate(() => { document.documentElement.style.fontSize = "200%" })
  assert((await page.evaluate(() => document.documentElement.scrollWidth)) <= width)
}

async function run() {
  const profile = await fs.mkdtemp(path.join(os.tmpdir(), "afs-homepage-proof-"))
  try {
    const context = await chromium.launchPersistentContext(profile, {
      channel: "chrome",
      chromiumSandbox: true,
      headless: true,
      javaScriptEnabled: false,
      reducedMotion: "reduce",
    })
    try {
      await context.route("**/*", route =>
        route.request().resourceType() === "image" ? route.abort() : route.continue())
      for (const width of [1000, 320]) {
        const page = await context.newPage()
        await page.setViewportSize({ width, height: 800 })
        const largeText = width === 320
        await page.goto(notebook)
        await checkPage(page, "Mill Brook notebook", width, largeText)
        assert(await page.getByText("I start here after hard rain", { exact: false }).isVisible())
        if (process.argv[2]) await page.screenshot({ path: `${process.argv[2]}-${width}.png`, fullPage: true })
        await keyboardLink(page, "Mill Road crossing")
        await checkPage(page, "Mill Road crossing", width, largeText)

        const direct = await context.newPage()
        await direct.setViewportSize({ width, height: 800 })
        await direct.goto(crossing)
        await checkPage(direct, "Mill Road crossing", width, largeText)
        assert(await direct.getByText("Field note by Rowan Vale", { exact: false }).isVisible())
        await keyboardLink(direct, "Back to Rowan’s notebook")
        await checkPage(direct, "Mill Brook notebook", width, largeText)
        await keyboardLink(direct, "Nell’s downstream notebook")
        await checkPage(direct, "Downstream notebook", width, largeText)
        assert(await direct.getByText("Kept by Nell Ortiz", { exact: false }).isVisible())
        await direct.close()
        await page.close()
        console.log(`${width}px: keyboard route, deep-link return, onward keeper and no horizontal overflow${largeText ? " at 200% text size" : ""}; scripts and images disabled, reduced motion enabled.`)
      }
    } finally {
      await context.close()
    }
  } finally {
    await fs.rm(profile, { recursive: true, force: true })
  }
}

run().catch(error => {
  console.error(error.message)
  process.exitCode = 1
})
