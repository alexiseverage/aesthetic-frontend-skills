const assert = require("node:assert/strict")
const fs = require("node:fs/promises")
const os = require("node:os")
const path = require("node:path")
const { pathToFileURL } = require("node:url")
const { chromium } = require("@playwright/test")

const board = pathToFileURL(path.join(__dirname, "myspace-crew-board", "index.html")).href

async function activate(page, control) {
  for (let step = 0; step < 12; step += 1) {
    await page.keyboard.press("Tab")
    if (await control.evaluate(element => document.activeElement === element)) {
      assert.notEqual(await control.evaluate(element => getComputedStyle(element).outlineStyle), "none")
      await page.keyboard.press("Enter")
      return
    }
  }
  assert.fail(`Keyboard did not reach ${await control.textContent()}`)
}

async function run() {
  const profile = await fs.mkdtemp(path.join(os.tmpdir(), "afs-myspace-proof-"))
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
        ["image", "media", "font"].includes(route.request().resourceType()) ? route.abort() : route.continue())
      for (const width of [1100, 320]) {
        const page = await context.newPage()
        await page.setViewportSize({ width, height: 800 })
        await page.goto(board)
        if (width === 320) await page.evaluate(() => { document.documentElement.style.fontSize = "200%" })
        await page.getByRole("heading", { name: "Night Relay crew board", exact: true }).waitFor()
        assert(await page.evaluate(() => matchMedia("(prefers-reduced-motion: reduce)").matches))

        const handoff = page.getByText("Use the side entrance on Alder Lane.", { exact: true })
        assert.equal(await handoff.isVisible(), false)
        await activate(page, page.getByRole("link", { name: /Evening Access and Equipment Exchange/ }))
        assert.equal(new URL(page.url()).hash, "#evening-access")
        await activate(page, page.getByText("Read door and equipment notes", { exact: true }))
        assert(await handoff.isVisible())
        assert(await page.getByText("22:15 · Door check", { exact: true }).isVisible())
        assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth))

        if (process.argv[2]) await page.screenshot({ path: `${process.argv[2]}-${width}.png`, fullPage: true })
        await page.close()
        console.log(`${width}px: keyboard route, correct handoff and no horizontal overflow${width === 320 ? " at 200% text size" : ""}.`)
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
