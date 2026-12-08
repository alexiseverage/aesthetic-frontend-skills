const assert = require("node:assert/strict")
const { readFile } = require("node:fs/promises")
const { join } = require("node:path")
const { pathToFileURL } = require("node:url")
const { chromium, expect } = require("@playwright/test")

const fixture = join(__dirname, "../../knowledge/aesthetics/school-fall-festival/event-guide.html")

async function checkGuide() {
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
    const markup = await readFile(fixture, "utf8")
    const stress = "<style>:root { font-size: 200%; filter: grayscale(1); } [data-map] { display: none; }</style>"
    const url = pathToFileURL(fixture).href
    await page.route(url, route => route.fulfill({
      contentType: "text/html",
      body: markup.replace("</head>", stress + "</head>"),
    }))
    await page.goto(url, { timeout: 5000 })
    await expect(page.locator("html")).toHaveCSS("font-size", "32px")
    await expect(page.getByText("Free admission")).toBeVisible()

    const guideLink = page.getByRole("link", { name: "Find a booth" })
    await page.keyboard.press("Tab")
    await expect(guideLink).toBeFocused()
    await page.keyboard.press("Enter")
    await expect(page.getByRole("heading", { name: "Booth directory" })).toBeFocused()

    const booth = page.getByRole("article", { name: "Cardboard Lanterns and Leaf Rubbings" })
    const directions = booth.getByText("Directions to the craft room", { exact: true })
    const route = booth.getByText(/Step-free route from the East Entrance/)
    await expect(booth.getByText("2 activity tickets")).toBeVisible()
    await expect(booth.getByText("1:30–3:00 p.m.")).toBeVisible()
    await expect(booth.getByText("C2 · Craft room")).toBeVisible()
    await expect(route).toBeHidden()

    await page.keyboard.press("Tab")
    await expect(directions).toBeFocused()
    assert(await directions.evaluate(element => element.matches(":focus-visible")))
    await page.keyboard.press("Enter")
    await expect(route).toBeVisible()
    await expect(directions).toBeFocused()
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320)
    await page.keyboard.press("Space")
    await expect(route).toBeHidden()

    await page.setViewportSize({ width: 1120, height: 850 })
    await page.unroute(url)
    await page.goto(url, { timeout: 5000 })
    await expect(page.getByRole("figure", { name: "Festival sketch" }).getByText("C2", { exact: true })).toBeVisible()
    await expect(booth.getByText("C2 · Craft room")).toBeVisible()
    assert.deepEqual(requests, [])
    console.log("School fair guide passed keyboard directions, 320 px reflow at 200% text, no-script fallback, and matching map and directory codes.")
  } finally {
    await browser.close()
  }
}

checkGuide().catch(error => {
  console.error(error)
  process.exitCode = 1
})
