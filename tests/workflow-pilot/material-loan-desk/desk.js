const desk = document.querySelector('.desk');
const dialog = document.querySelector('dialog');
const closeButton = dialog.querySelector('.close');
const reserveButton = dialog.querySelector('.reserve');
const status = document.querySelector('[role="status"]');
const rows = Array.from(document.querySelectorAll('.inventory li'));
const baseline = new URLSearchParams(location.search).get('version') === 'baseline';

let activeRow;
desk.dataset.version = baseline ? 'baseline' : 'revised';
dialog.dataset.version = desk.dataset.version;

for (const row of rows) {
  const button = row.querySelector('button');
  if (!baseline) button.setAttribute('aria-expanded', 'false');

  button.addEventListener('click', () => {
    activeRow = row;
    const name = button.textContent;
    const isReserved = row.dataset.reserved === 'true';
    dialog.querySelector('h2').textContent = name;
    dialog.querySelector('.ticket').textContent = `Bay ${row.dataset.bay} · ${row.dataset.duration}`;
    dialog.querySelector('.tool-note').textContent = row.dataset.note;
    dialog.querySelector('.reservation').textContent = isReserved ? 'Reserved on this desk' : '';
    reserveButton.disabled = isReserved;
    const rowBounds = row.getBoundingClientRect();
    dialog.showModal();
    if (!baseline) {
      const dialogTop = dialog.offsetTop;
      const pivot = rowBounds.top + rowBounds.height / 2 - dialogTop;
      dialog.style.setProperty('--trigger-height', `${pivot}px`);
      button.setAttribute('aria-expanded', 'true');
      row.dataset.open = 'true';
    }
    closeButton.focus();
  });
}

function closeDetails() {
  const button = activeRow.querySelector('button');
  activeRow.removeAttribute('data-open');
  if (!baseline) button.setAttribute('aria-expanded', 'false');
  dialog.close();
  button.focus();
}

closeButton.addEventListener('click', closeDetails);
dialog.addEventListener('cancel', event => {
  event.preventDefault();
  closeDetails();
});
reserveButton.addEventListener('click', () => {
  const name = activeRow.querySelector('button').textContent;
  activeRow.dataset.reserved = 'true';
  activeRow.querySelector('.row-state').textContent = 'Reserved';
  status.textContent = `Reserved · ${name} · Bay ${activeRow.dataset.bay}`;
  closeDetails();
});
