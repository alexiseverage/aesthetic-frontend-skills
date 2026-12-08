const bundles = [
  {code: 'CC-4171', title: 'Quayside flood markers', desk: 'Desk A · North Annex', sheets: 4},
  {code: 'CC-4182', title: 'North embankment accessibility survey and revised approach drawings', desk: 'Desk B · North Annex', sheets: 12},
  {code: 'CC-4196', title: 'Footpath lighting register', desk: 'Desk C · North Annex', sheets: 7},
];
const recorded = new Set();
const register = document.querySelector('.records');
const details = document.querySelector('.detail-content');
const receipt = document.querySelector('.receipt');

if (new URLSearchParams(location.search).get('version') === 'baseline') {
  document.documentElement.classList.add('baseline');
}

function element(tag, content, className) {
  const node = document.createElement(tag);
  node.textContent = content;
  if (className) node.className = className;
  return node;
}

function field(label, value) {
  const row = element('div', '');
  row.append(element('dt', label), element('dd', value));
  return row;
}

const triggers = bundles.map(bundle => {
  const row = element('li', '');
  const trigger = element('button', bundle.title);
  trigger.type = 'button';
  trigger.setAttribute('aria-pressed', 'false');
  const code = element('span', bundle.code, 'code');
  const state = element('span', '', 'selection');
  row.append(code, trigger, state);
  register.append(row);
  trigger.addEventListener('click', () => {
    showRecord(bundle, trigger);
    details.querySelector('h3').focus();
  });
  return {trigger, state};
});

function showRecord(bundle, selected) {
  for (const {trigger, state} of triggers) {
    const active = trigger === selected;
    trigger.setAttribute('aria-pressed', String(active));
    state.textContent = active ? 'Open record' : '';
  }

  const heading = element('h3', bundle.title);
  heading.tabIndex = -1;
  const records = element('dl', '', 'fields');
  const complete = recorded.has(bundle.code);
  records.append(
    field('Accession', bundle.code),
    field('Destination counter', bundle.desk),
    field('Sheets in bundle', bundle.sheets),
    field('Status', complete ? 'Handoff recorded' : 'Awaiting handoff')
  );

  const confirm = element('button', 'Confirm handoff', 'confirm');
  confirm.type = 'button';
  confirm.disabled = complete;
  confirm.addEventListener('click', () => {
    recorded.add(bundle.code);
    showRecord(bundle, selected);
    receipt.textContent = 'Handoff recorded for ' + bundle.code + ' at ' + bundle.desk + '.';
    selected.focus();
  });

  details.replaceChildren(heading, records, confirm);
}
