const stock = new Map([
  ['FLT-100-C', { name: 'Workshop extractor filter cartridge, Charcoal', pack: 6, cents: 450 }],
  ['FLT-100-L', { name: 'Workshop extractor filter cartridge, Lime', pack: 6, cents: 470 }],
  ['GSK-20', { name: 'Collar gasket, 20 mm', pack: 1, cents: 100 }],
  ['GSK-30', { name: 'Collar gasket, 30 mm', pack: 1, cents: 150 }],
]);

const money = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' });
const dollars = cents => money.format(cents / 100);
const lines = document.querySelector('#lines');
const template = document.querySelector('#line-template');
const status = document.querySelector('#status');
const importResult = document.querySelector('#import-result');
const manual = document.querySelector('#manual');
const variant = document.querySelector('#variant');
const source = document.querySelector('#source');
const fileInput = document.querySelector('#file');
let nextLine = 1;

function terms(item) {
  return `${dollars(item.cents)} per unit. ${item.pack > 1 ? `Case of ${item.pack} units.` : 'Order by the unit.'}`;
}

function addLine(sku, count, origin) {
  const fragment = template.content.cloneNode(true);
  const row = fragment.querySelector('li');
  const number = nextLine++;
  row.querySelector('legend').textContent = `Line ${number}`;
  row.querySelector('.origin').textContent = origin;
  row.querySelector('.sku').value = sku;
  row.querySelector('.count').value = count;
  const skuError = row.querySelector('.sku-error');
  const quantityError = row.querySelector('.qty-error');
  const rules = row.querySelector('.terms');
  skuError.id = `sku-error-${number}`;
  quantityError.id = `qty-error-${number}`;
  rules.id = `pack-${number}`;
  row.querySelector('.sku').setAttribute('aria-describedby', skuError.id);
  row.querySelector('.count').setAttribute('aria-describedby', `${rules.id} ${quantityError.id}`);
  row.querySelector('.remove').setAttribute('aria-label', `Remove line ${number}`);
  lines.append(fragment);
}

function setError(control, message, text) {
  message.textContent = text;
  if (text) control.setAttribute('aria-invalid', 'true');
  else control.removeAttribute('aria-invalid');
}

function updateDraft() {
  const used = new Set();
  let correct = 0;
  let units = 0;
  let cents = 0;
  for (const row of lines.children) {
    const sku = row.querySelector('.sku');
    const quantity = row.querySelector('.count');
    const item = stock.get(sku.value.trim().toUpperCase());
    const count = Number(quantity.value);
    let skuError = '';
    let quantityError = '';

    if (!item) skuError = 'Unknown SKU. Enter a catalog variant SKU.';
    else if (used.has(item)) skuError = 'Duplicate SKU. Edit the first line or choose another variant.';
    if (item) used.add(item);

    if (!/^\d+$/.test(quantity.value.trim()) || count < 1 || count > 999) {
      quantityError = 'Enter a whole quantity from 1 to 999.';
    } else if (item && count % item.pack) {
      quantityError = `Enter a quantity in multiples of ${item.pack}.`;
    }

    const ready = !skuError && !quantityError;
    setError(sku, row.querySelector('.sku-error'), skuError);
    setError(quantity, row.querySelector('.qty-error'), quantityError);
    row.querySelector('.name').textContent = item?.name ?? 'Unmatched stock line';
    row.querySelector('.terms').textContent = item ? terms(item) : '';
    row.querySelector('.amount-value').textContent = ready ? dollars(item.cents * count) : 'Needs correction';
    if (ready) {
      correct++;
      units += count;
      cents += item.cents * count;
    }
  }
  const errors = lines.children.length - correct;
  document.querySelector('#empty').hidden = lines.children.length > 0;
  document.querySelector('#subtotal').textContent = dollars(cents);
  document.querySelector('#ready').textContent = `${correct} ready · ${errors} to correct`;
  return { correct, errors, units, cents };
}

function importRows(text, origin) {
  const records = text.replace(/^\uFEFF/, '').split(/\r?\n/)
    .map((line, index) => ({ line, number: index + 1 }))
    .filter(({ line }) => line.trim());
  if (/^sku\s*,\s*(quantity|qty)$/i.test(records[0]?.line.trim())) records.shift();
  if (!records.length) {
    importResult.textContent = 'Enter at least one SKU and quantity.';
    return;
  }
  const malformed = records.find(({ line }) => line.includes('"') || line.split(',').length > 2);
  if (malformed) {
    importResult.textContent = `Use two unquoted columns on ${origin} line ${malformed.number}. Draft lines were kept.`;
    return;
  }
  for (const { line, number } of records) {
    const [sku, count = ''] = line.split(',');
    addLine(sku.trim(), count.trim(), `${origin} line ${number}`);
  }
  const { errors } = updateDraft();
  status.textContent = '';
  importResult.textContent = `Added ${records.length} lines to the draft. ${errors} to correct.`;
}

variant.addEventListener('change', () => {
  const item = stock.get(variant.value);
  document.querySelector('#variant-terms').textContent = item ? `${item.name}. ${terms(item)}` : '';
});

manual.addEventListener('submit', event => {
  event.preventDefault();
  addLine(variant.value, manual.elements.quantity.value, 'Manual entry');
  updateDraft();
  status.textContent = `Added line ${nextLine - 1} to the draft.`;
});

document.querySelector('#import').addEventListener('submit', event => {
  event.preventDefault();
  importRows(source.value, 'Paste');
});

document.querySelector('#read-file').addEventListener('click', async () => {
  const [file] = fileInput.files;
  if (!file) {
    importResult.textContent = 'Choose a CSV file first.';
    fileInput.focus();
    return;
  }
  try {
    const text = await file.text();
    source.value = text;
    importRows(text, file.name);
  } catch {
    importResult.textContent = 'The CSV file could not be read. Draft lines were kept.';
  }
});

lines.addEventListener('input', () => {
  status.textContent = '';
  importResult.textContent = '';
  updateDraft();
});

lines.addEventListener('click', event => {
  if (!event.target.matches('.remove')) return;
  const row = event.target.closest('li');
  const next = row.nextElementSibling ?? row.previousElementSibling;
  row.remove();
  updateDraft();
  status.textContent = 'Draft line removed.';
  (next?.querySelector('.remove') ?? variant).focus();
});

document.querySelector('#review').addEventListener('click', () => {
  const { correct, errors, units, cents } = updateDraft();
  if (errors) {
    status.textContent = `Correct ${errors} ${errors === 1 ? 'line' : 'lines'} before checking the draft.`;
    lines.querySelector('[aria-invalid="true"]').focus();
  } else if (correct) {
    status.textContent = `Draft checked: ${correct} lines, ${units} units, ${dollars(cents)}.`;
  } else {
    status.textContent = 'Add a line before checking the draft.';
    variant.focus();
  }
});

updateDraft();
document.querySelector('.workspace').hidden = false;
