const form = document.querySelector('form');
const status = form.querySelector('[role=status]');

if (new URLSearchParams(location.search).get('reading') === 'baseline') {
  document.body.classList.add('baseline');
}

form.addEventListener('submit', event => {
  event.preventDefault();
  const appointment = form.querySelector('input:checked');
  const reservedTicket = appointment.closest('label');

  for (const label of form.querySelectorAll('.availability')) {
    label.textContent = label.closest('label') === reservedTicket ? 'Reserved' : 'Available';
  }

  status.textContent = `Drop-off reserved for Saturday at ${appointment.value} a.m.`;
});
