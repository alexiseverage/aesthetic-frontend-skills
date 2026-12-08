const assert = require("node:assert/strict")
const fs = require("node:fs/promises")
const http = require("node:http")
const os = require("node:os")
const path = require("node:path")
const { chromium } = require("@playwright/test")

const [projectPath, screenshotPrefix] = process.argv.slice(2)
if (!projectPath || !screenshotPrefix) {
  process.exitCode = 2
  console.error("Usage: node check-88x31-badge-webring.cjs PROJECT SCREENSHOT_PREFIX")
  return
}
const project = path.resolve(projectPath)
const north = "North Wheel Bench"
const rain = "Rain Garden Frame Shop"
const cargo = "Library Cargo Bike Workbench"
const members = [north, rain, cargo]

const contentTypes = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".png": "image/png",
}
const server = http.createServer(async (request, response) => {
  const address = new URL(request.url, "http://localhost")
  const filename = path.resolve(project, `.${address.pathname === "/" ? "/index.html" : address.pathname}`)
  if (filename.startsWith(project + path.sep) && contentTypes[path.extname(filename)]) {
    try {
      response.setHeader("Content-Type", contentTypes[path.extname(filename)])
      if (address.searchParams.has("images-off")) {
        response.setHeader("Content-Security-Policy", "img-src 'none'")
      }
      response.end(await fs.readFile(filename))
      return
    } catch (error) {
      if (error.code !== "ENOENT") {
        response.writeHead(500).end()
        return
      }
    }
  }
  response.writeHead(404).end()
})

async function tabTo(page, target) {
  for (let i = 0; i < 16; i++) {
    await page.keyboard.press("Tab")
    if (await target.evaluate(element => element === document.activeElement)) {
      assert(await target.evaluate(element => getComputedStyle(element).outlineStyle !== "none"))
      return
    }
  }
  assert.fail(`Tab did not reach ${await target.innerText()}`)
}

async function travel(page, target) {
  await tabTo(page, target)
  const [response] = await Promise.all([
    page.waitForNavigation(),
    page.keyboard.press("Enter"),
  ])
  assert.equal(response?.status(), 200)
}

async function checkPage(page, name, width) {
  assert.equal(await page.getByRole("heading", { level: 1 }).innerText(), name)
  const actual = await page.evaluate(() => document.documentElement.scrollWidth)
  assert(actual <= width, `Page scroll width of ${actual} exceeds ${width} on ${name}`)
  assert(await page.getByText("The Spoke & Spanner Ring", { exact: true }).isVisible())
}

async function inspect(context, origin, { label, width, stress }) {
  const page = await context.newPage()
  await page.setViewportSize({ width, height: 840 })
  if (stress) {
    // Block source files and data URLs on every document while keeping all links unchanged.
    await page.route("**/*.html", async route => {
      const response = await route.fetch({ url: `${route.request().url()}?images-off` })
      await route.fulfill({ response })
    })
    await page.emulateMedia({ reducedMotion: "reduce" })
  }
  const newPage = async () => {
    if (stress) await page.evaluate(() => { document.documentElement.style.fontSize = "200%" })
    if (stress) assert(await page.evaluate(() => matchMedia("(prefers-reduced-motion: reduce)").matches))
  }
  await page.goto(`${origin}/index.html`)
  await newPage()
  await checkPage(page, rain, width)

  await travel(page, page.getByRole("link", { name: /^Next / }))
  await newPage()
  await checkPage(page, cargo, width)
  await travel(page, page.getByRole("link", { name: /^Next / }))
  await newPage()
  await checkPage(page, north, width)
  await travel(page, page.getByRole("link", { name: /^Next / }))
  await newPage()
  await checkPage(page, rain, width)

  await travel(page, page.getByRole("link", { name: /^Previous / }))
  await newPage()
  await checkPage(page, north, width)
  await travel(page, page.getByRole("link", { name: /^Previous / }))
  await newPage()
  await checkPage(page, cargo, width)
  await travel(page, page.getByRole("link", { name: /^Previous / }))
  await newPage()
  await checkPage(page, rain, width)

  const summary = page.locator("summary", { hasText: "Member notebooks" })
  await tabTo(page, summary)
  const directory = summary.locator("xpath=..")
  if (await directory.getAttribute("open") !== null) await page.keyboard.press("Space")
  assert.equal(await directory.getAttribute("open"), null)
  await page.keyboard.press("Space")
  assert.notEqual(await directory.getAttribute("open"), null)
  const visibleLinks = directory.getByRole("link")
  assert.equal(await visibleLinks.count(), members.length)
  for (const [index, member] of members.entries()) {
    const link = visibleLinks.nth(index)
    assert((await link.innerText()).trim().startsWith(member))
    assert(await link.isVisible())
    assert.equal(await link.getAttribute("aria-current"), member === rain ? "page" : null)
  }

  const images = await visibleLinks.locator("img").evaluateAll(elements =>
    elements.map(img => ({ width: img.naturalWidth, height: img.naturalHeight })))
  assert.equal(images.length, members.length)
  for (const image of images) assert.deepEqual(image, stress ? { width: 0, height: 0 } : { width: 88, height: 31 })
  const interiorWordBreaks = await page.locator("h1, summary, details li a").evaluateAll(elements => {
    const broken = []
    for (const element of elements) {
      const walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT)
      for (let node = walker.nextNode(); node; node = walker.nextNode()) {
        for (const match of node.data.matchAll(/\p{L}{4,}/gu)) {
          const range = document.createRange()
          range.setStart(node, match.index)
          range.setEnd(node, match.index + match[0].length)
          if (range.getClientRects().length > 1) broken.push(match[0])
        }
      }
    }
    return broken
  })
  await page.screenshot({ path: `${screenshotPrefix}-${label}.png`, fullPage: true })

  await travel(page, directory.getByRole("link", { name: cargo, exact: true }))
  await newPage()
  await checkPage(page, cargo, width)
  assert.equal(await page.locator('a[aria-current="page"]').count(), 1)
  assert((await page.locator('a[aria-current="page"]').textContent()).includes(cargo))
  const badgeDownload = page.locator("a[download]")
  let verifiedDownload = false
  if (await badgeDownload.count()) {
    await tabTo(page, badgeDownload)
    const [download] = await Promise.all([
      page.waitForEvent("download"),
      page.keyboard.press("Enter"),
    ])
    assert.match(download.suggestedFilename(), /\.png$/)
    assert.equal(await download.failure(), null)
    await download.delete()
    verifiedDownload = true
  }
  console.log(JSON.stringify({
    label,
    width,
    textSize: stress ? "200%" : "100%",
    images: stress ? "blocked by CSP" : "three 88×31 originals",
    keyboard: "Next and Previous loops, directory disclosure and member jump passed",
    interiorWordBreaks,
    verifiedDownload,
  }))
  await page.close()
}

async function run() {
  const profile = await fs.mkdtemp(path.join(os.tmpdir(), "afs-badge-pilot-"))
  try {
    await new Promise(resolve => server.listen(0, "127.0.0.1", resolve))
    const { port } = server.address()
    const origin = `http://127.0.0.1:${port}`
    const context = await chromium.launchPersistentContext(profile, {
      channel: "chrome",
      chromiumSandbox: true,
      headless: true,
    })
    try {
      await inspect(context, origin, { label: "desktop", width: 1200, stress: false })
      await inspect(context, origin, { label: "phone", width: 320, stress: false })
      await inspect(context, origin, { label: "fallback", width: 320, stress: true })
    } finally {
      await context.close()
    }
  } finally {
    server.close()
    await fs.rm(profile, { recursive: true, force: true })
  }
}

run().catch(error => {
  console.error(error)
  process.exitCode = 1
})
