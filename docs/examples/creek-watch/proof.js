const form = document.querySelector('form');
const gauge = document.querySelector('#gauge');
const level = document.querySelector('#level');
const readings = document.querySelector('#readings');
const status = document.querySelector('[role="status"]');
const errors = [
  { field: gauge, text: 'Choose the gauge you read.' },
  { field: level, text: 'Enter the water level as a whole number from 0 to 250.' },
];

function displayError({ field, text }, show) {
  const error = document.getElementById(field.id + '-error');
  error.textContent = show ? text : '';
  error.hidden = !show;
  if (show) {
    field.setAttribute('aria-invalid', 'true');
  } else {
    field.removeAttribute('aria-invalid');
  }
}

for (const error of errors) {
  error.field.addEventListener('input', () => {
    if (error.field.validity.valid) displayError(error, false);
  });
}

form.addEventListener('submit', event => {
  event.preventDefault();
  status.textContent = '';
  const invalid = errors.find(error => !error.field.validity.valid);
  for (const error of errors) displayError(error, error === invalid);
  if (invalid) {
    invalid.field.focus();
    return;
  }

  const row = document.createElement('li');
  const station = document.createElement('span');
  const value = document.createElement('strong');
  station.textContent = gauge.selectedOptions[0].text;
  value.textContent = level.valueAsNumber + ' cm';
  row.append(station, value);
  readings.prepend(row);
  level.value = '';
  status.textContent = 'Reading added to this preview.';
});

form.hidden = false;
