const assert = require("node:assert/strict")
const { readFile } = require("node:fs/promises")
const { join } = require("node:path")
const { pathToFileURL } = require("node:url")
const { chromium, expect } = require("@playwright/test")

const fixture = join(__dirname, "../../knowledge/aesthetics/spooky-science-lab/specimen-desk.html")

async function checkSpecimenDesk() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true })
  try {
    const page = await browser.newPage({
      viewport: { width: 320, height: 900 },
      javaScriptEnabled: false,
      reducedMotion: "reduce",
    })
    const requests = []
    page.on("request", request => {
      if (/^https?:/.test(request.url())) requests.push(request.url())
    })
    const url = pathToFileURL(fixture).href
    const markup = await readFile(fixture, "utf8")
    await page.route(url, route => route.fulfill({
      contentType: "text/html",
      body: markup.replace("</head>", "<style>:root { font-size: 200%; filter: grayscale(1); } [data-specimen-art] { display: none; }</style></head>"),
    }))
    await page.goto(url)
    await expect(page.locator("html")).toHaveCSS("font-size", "32px")
    await expect(page.getByText("Fictional paper specimen. Screen-only sorting activity.")).toBeVisible()
    await expect(page.getByText("A single line forks into two smaller lines.")).toBeVisible()
    await expect(page.getByRole("heading", { name: "1. Inspect specimen M-07" })).toBeVisible()
    const dots = page.getByRole("radio", { name: "Separate dots" })
    const branches = page.getByRole("radio", { name: "Branching lines" })
    const check = page.getByText("3. Check the reference record", { exact: true })
    const result = page.getByText("Reference classification: Branching lines.", { exact: true })
    await expect(result).toBeHidden()

    await page.keyboard.press("Tab")
    await expect(dots).toBeFocused()
    await page.keyboard.press("ArrowDown")
    await expect(branches).toBeFocused()
    await expect(branches).toBeChecked()
    await page.keyboard.press("Tab")
    await expect(check).toBeFocused()
    assert(await check.evaluate(element => element.matches(":focus-visible")))
    await page.keyboard.press("Enter")
    await expect(result).toBeVisible()
    await expect(branches).toBeChecked()
    await expect(check).toBeFocused()
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320)
    await page.keyboard.press("Space")
    await expect(result).toBeHidden()

    await page.keyboard.press("Shift+Tab")
    await expect(branches).toBeFocused()
    await page.keyboard.press("ArrowUp")
    await expect(dots).toBeChecked()
    await page.keyboard.press("Tab")
    await page.keyboard.press("Enter")
    await expect(dots).toBeChecked()
    await expect(result).toBeVisible()
    assert.deepEqual(requests, [])
    console.log("Specimen desk passed keyboard sorting and record reveal at 320 px, 200% type, grayscale, and with artwork and scripts disabled.")
  } finally {
    await browser.close()
  }
}

checkSpecimenDesk().catch(error => {
  console.error(error)
  process.exitCode = 1
})
