const assert = require("node:assert/strict");
const { resolve } = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium, expect } = require("@playwright/test");

const example = pathToFileURL(resolve(__dirname, "index.html")).href;
const serviceName = "Reparación de cierres y cremalleras";

async function checkCounter() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true });
  try {
    const page = await browser.newPage({
      viewport: { width: 320, height: 900 },
      reducedMotion: "reduce",
    });
    await page.goto(example);
    await page.addStyleTag({ content: ":root { font-size: 200% } [aria-hidden=true] { display: none }" });
    await expect(page.locator("html")).toHaveAttribute("lang", "es-MX");
    await expect(page.locator("html")).toHaveCSS("font-size", "32px");

    const services = page.getByRole("navigation", { name: "Servicios del taller" });
    const link = services.getByRole("link", { name: serviceName });
    await page.keyboard.press("Tab");
    await expect(link).toBeFocused();
    await expect(link).toHaveCSS("outline-style", "solid");
    await page.keyboard.press("Enter");
    await page.waitForURL(url => url.hash === "#cierres");

    const detail = page.getByRole("region", { name: serviceName });
    await expect(detail.getByRole("heading", { name: serviceName })).toBeFocused();
    await expect(detail.getByText("Martes a sábado, 10:00–14:00")).toBeVisible();
    await expect(detail.getByText("Mostrador 2, entrada por el pasaje")).toBeVisible();
    await expect(detail.getByText("Trae la prenda limpia para revisar el cierre.")).toBeVisible();
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320);

    await page.setViewportSize({ width: 1280, height: 900 });
    await page.reload();
    await expect(services.getByRole("link")).toHaveCount(2);
    await services.getByRole("link", { name: "Ajustes y composturas de ropa" }).click();
    await expect(page.getByRole("region", { name: "Ajustes y composturas de ropa" })
      .getByText("Jueves a sábado, 16:00–18:00")).toBeVisible();
    console.log("Repair counter: both services work, including keyboard and no-artwork reflow at 320 px with enlarged text.");
  } finally {
    await browser.close();
  }
}

checkCounter().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
