const assert = require("node:assert/strict")
const path = require("node:path")
const { pathToFileURL } = require("node:url")
const { chromium } = require("@playwright/test")

const proofPath = path.join(__dirname, "../../knowledge/aesthetics/vintage-halloween-postcard/night-post.html")

async function main() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true })
  try {
    const page = await browser.newPage({
      viewport: { width: 320, height: 900 },
      reducedMotion: "reduce",
    })
    const remote = []
    page.on("request", request => {
      if (/^https?:/.test(request.url())) remote.push(request.url())
    })
    await page.goto(pathToFileURL(proofPath).href)
    await page.addStyleTag({ content: ":root { font-size: 200%; } [data-art] { display: none; }" })
    assert.equal(await page.locator("html").evaluate(element => getComputedStyle(element).fontSize), "32px")
    const details = page.getByText("Read message and address for the rooftop moth lantern watch", { exact: true })
    const recipient = page.getByText("After-Dark Pollinator Correspondence Desk", { exact: true })
    const message = page.getByText(/Tie a blue ribbon/)
    const heading = page.getByRole("heading", { name: "Lanterns for the moths" })

    assert(await heading.isVisible())
    assert.equal(await recipient.isVisible(), false)
    assert.equal(await message.isVisible(), false)
    await page.keyboard.press("Tab")
    assert(await details.evaluate(control => control === document.activeElement && control.matches(":focus-visible")))
    assert(await details.evaluate(control => control.getBoundingClientRect().height >= 44))
    await page.keyboard.press("Enter")
    assert(await message.isVisible())
    assert(await recipient.isVisible())
    assert(await details.evaluate(control => control === document.activeElement))
    assert(await heading.isVisible())
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth))
    await page.keyboard.press("Space")
    assert.equal(await message.isVisible(), false)
    assert.equal(await recipient.isVisible(), false)
    assert.deepEqual(remote, [])
    const plain = await browser.newPage({ viewport: { width: 320, height: 900 }, javaScriptEnabled: false })
    await plain.goto(pathToFileURL(proofPath).href)
    await plain.keyboard.press("Tab")
    await plain.keyboard.press("Enter")
    assert(await plain.getByText("After-Dark Pollinator Correspondence Desk", { exact: true }).isVisible())
    console.log("Keyboard sequence passed at 320 px with 200% text, reduced motion and art hidden. Opening also passed with scripts disabled.")
  } finally {
    await browser.close()
  }
}

main().catch(error => {
  console.error(error)
  process.exitCode = 1
})
