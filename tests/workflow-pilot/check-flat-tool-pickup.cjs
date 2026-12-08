const assert = require("node:assert/strict")
const { pathToFileURL } = require("node:url")
const { join } = require("node:path")
const { chromium } = require("@playwright/test")

const specimen = pathToFileURL(join(__dirname, "flat-tool-pickup/index.html"))

async function checkPickup(page, variant) {
  const url = new URL(specimen)
  url.searchParams.set("variant", variant)
  await page.goto(url.href)
  await page.addStyleTag({ content: "html { font-size: 200% }" })
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320)

  const first = page.getByRole("radio", { name: /10:00/ })
  const courtyard = page.getByRole("radio", { name: /14:30/ })
  const reserve = page.getByRole("button", { name: "Reserve this pickup" })
  await reserve.click()
  assert.equal(await page.locator("form").first().evaluate((form) => form.checkValidity()), false)
  assert.equal(await page.getByRole("status").textContent(), "")
  await page.reload()
  await page.addStyleTag({ content: "html { font-size: 200% }" })
  await page.keyboard.press("Tab")
  assert.equal(await first.evaluate((element) => element === document.activeElement), true)
  await page.keyboard.press("ArrowDown")
  assert.equal(await courtyard.isChecked(), true)
  assert.equal(await courtyard.evaluate((element) => element.matches(":focus-visible")), true)
  assert.equal(await courtyard.evaluate((element) => getComputedStyle(element.closest("label")).outlineWidth), "3px")

  await page.keyboard.press("Tab")
  const trigger = variant === "flat-2" ? page.locator("#open-guide") : page.locator("summary")
  assert.equal(await trigger.evaluate((element) => element === document.activeElement), true)
  await page.keyboard.press("Enter")
  assert.equal(await page.getByText(/Enter from Larch Street/).filter({ visible: true }).isVisible(), true)
  if (variant === "flat-2") {
    assert.equal(await page.getByRole("dialog").isVisible(), true)
    assert.equal(await page.getByRole("button", { name: "Close directions" }).evaluate((element) => element === document.activeElement), true)
    await page.keyboard.press("Escape")
    assert.equal(await page.getByRole("dialog").isVisible(), false)
    assert.equal(await trigger.evaluate((element) => element === document.activeElement), true)
  } else {
    assert.equal(await page.locator("details").getAttribute("open"), "")
    await page.keyboard.press("Enter")
  }
  assert.equal(await courtyard.isChecked(), true)
  await page.keyboard.press("Tab")
  assert.equal(await reserve.evaluate((element) => element === document.activeElement), true)
  await page.keyboard.press("Enter")
  assert.equal(await page.getByRole("status").textContent(), "Pickup reserved for 14:30–15:00.")
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320)
}

async function main() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true })
  try {
    const page = await browser.newPage({ viewport: { width: 320, height: 820 }, reducedMotion: "reduce" })
    await checkPickup(page, "flat")
    await checkPickup(page, "flat-2")
    await page.emulateMedia({ forcedColors: "active", reducedMotion: "reduce" })
    await checkPickup(page, "flat")
    await checkPickup(page, "flat-2")
    console.log(`Chrome ${browser.version()}: both variants pass at 320px, 200% text, reduced motion and forced colors`)
  } finally {
    await browser.close()
  }
}

main().catch((error) => {
  console.error(error)
  process.exitCode = 1
})
