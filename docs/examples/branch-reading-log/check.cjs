const assert = require("node:assert/strict");
const { pathToFileURL } = require("node:url");
const { resolve } = require("node:path");
const { chromium, expect } = require("@playwright/test");

const proof = pathToFileURL(resolve(__dirname, "index.html")).href;

async function tabTo(page, control) {
  for (let i = 0; i < 12; i += 1) {
    if (await control.evaluate(element => element === document.activeElement)) {
      await expect(control).toHaveCSS("outline-style", "solid");
      return;
    }
    await page.keyboard.press("Tab");
  }
  assert.fail("The expected control was unreachable in the keyboard sequence.");
}

async function logDay(page, dayKey, minutes) {
  const day = page.getByRole("combobox", { name: "Reading day" });
  await tabTo(page, day);
  await day.selectOption({ index: dayKey });

  const time = page.getByRole("spinbutton", { name: "Minutes read or listened" });
  await tabTo(page, time);
  await page.keyboard.press("ControlOrMeta+A");
  await page.keyboard.type(String(minutes));
  await tabTo(page, page.getByRole("button", { name: "Log reading day" }));
  await page.keyboard.press("Enter");
}

async function checkLogging(page) {
  await expect(page.getByRole("status", { name: "Reading progress" })).toHaveText(
    "3 of 5 reading days logged. 2 more to go.",
  );
  await expect(page.getByText("Return your tally by October 14.", { exact: true })).toBeVisible();

  await logDay(page, 4, 14);
  await expect(page.getByRole("spinbutton")).toBeFocused();
  await expect(page.getByRole("status", { name: "Reading progress" })).toContainText("3 of 5");

  await logDay(page, 4, 15);
  await expect(page.getByRole("status", { name: "Reading progress" })).toHaveText(
    "4 of 5 reading days logged. 1 more to go.",
  );
  await logDay(page, 4, 25);
  await expect(page.getByRole("alert")).toHaveText("October 8 is already on this log.");
  await expect(page.getByRole("combobox")).toBeFocused();
  await expect(page.getByRole("status", { name: "Reading progress" })).toContainText("4 of 5");

  await logDay(page, 5, 25);
  await expect(page.getByRole("alert", { includeHidden: true })).toBeEmpty();
  await expect(page.getByRole("status", { name: "Reading progress" })).toHaveText(
    "5 of 5 reading days logged. Ready to return.",
  );
  await expect(page.getByRole("list", { name: "Logged dates" }).getByRole("listitem")).toHaveCount(5);
  await expect(page.getByText("October 9 · 25 minutes", { exact: true })).toBeVisible();
  await expect(page.getByText("Return your tally by October 14.", { exact: true })).toBeVisible();
}

async function main() {
  const browser = await chromium.launch({ channel: "chrome", chromiumSandbox: true });
  try {
    const desktop = await browser.newPage({ viewport: { width: 1100, height: 900 }, offline: true });
    await desktop.goto(proof);
    await checkLogging(desktop);

    const phone = await browser.newPage({
      viewport: { width: 320, height: 840 },
      offline: true,
      reducedMotion: "reduce",
      forcedColors: "active",
    });
    await phone.goto(proof);
    await phone.addStyleTag({ content: ":root { font-size: 200% }" });
    await checkLogging(phone);
    assert.equal(await phone.evaluate(() => document.documentElement.scrollWidth), 320);

    const paper = await browser.newPage({ offline: true, javaScriptEnabled: false });
    await paper.goto(proof);
    await expect(paper.getByRole("link", { name: "Use a paper log" })).toBeVisible();
    await paper.getByRole("link", { name: "Use a paper log" }).click();
    await paper.emulateMedia({ media: "print" });
    await expect(paper.getByRole("heading", { name: "Paper reading log" })).toBeVisible();
    await expect(paper.getByRole("list", { name: "Paper dates" }).getByRole("listitem")).toHaveCount(7);
    await expect(paper.getByText("Use a pencil to mark each day you read or listen for at least 15 minutes.", { exact: true })).toBeVisible();
    await expect(paper.getByText("Return your tally by October 14.", { exact: true })).toBeVisible();
    await expect(paper.getByRole("button", { name: "Log reading day" })).toHaveCount(0);
    console.log("Keyboard logging, duplicate prevention, narrow layout and offline paper fallback passed.");
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
