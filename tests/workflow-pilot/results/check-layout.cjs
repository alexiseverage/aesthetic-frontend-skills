const assert = require('node:assert/strict');

module.exports = async function checkLayout(page, { checkWords = false } = {}) {
  const problems = await page.evaluate(checkWords => {
    const issues = [];
    const boxes = [];
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let node = walker.nextNode(); node; node = walker.nextNode()) {
      const el = node.parentElement;
      if (!node.textContent.trim() || !el.offsetWidth) continue;
      if (el.scrollWidth > el.clientWidth + 1) issues.push(el.innerText);
      const bounds = el.getBoundingClientRect();
      if (checkWords) {
        for (const word of node.textContent.matchAll(/\S+/g)) {
          const fragment = new Range();
          fragment.setStart(node, word.index);
          fragment.setEnd(node, word.index + word[0].length);
          if (fragment.getClientRects().length > 1) issues.push('broken word: ' + word[0]);
        }
      }
      const range = new Range();
      range.selectNodeContents(node);
      for (const box of range.getClientRects()) {
        if (box.left < bounds.left - 1 || box.right > bounds.right + 1 ||
            box.top < bounds.top - 1 || box.bottom > bounds.bottom + 1 ||
            box.left < -1 || box.right > innerWidth + 1) issues.push(node.textContent);
        boxes.push([node.textContent, box]);
      }
    }
    for (const image of document.images) {
      if (image.offsetWidth) boxes.push([image.src, image.getBoundingClientRect()]);
    }
    for (const [i, [label, a]] of boxes.entries()) {
      for (const [other, b] of boxes.slice(i + 1)) {
        if (a.left < b.right - 1 && a.right > b.left + 1 &&
            a.top < b.bottom - 1 && a.bottom > b.top + 1) issues.push([label, other]);
      }
    }
    if (document.documentElement.scrollWidth > innerWidth) issues.push('overflow');
    if (document.getAnimations().length) issues.push('motion');
    return issues;
  }, checkWords);
  assert.deepEqual(problems, []);
};
