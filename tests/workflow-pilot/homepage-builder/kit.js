const fields = {
  title: document.querySelector('#draft-title'),
  note: document.querySelector('#draft-note'),
};
const steps = [...document.querySelectorAll('[data-step]')];
const progress = [...document.querySelectorAll('.steps li')];
const status = document.querySelector('#status');
const chosenLayout = () => document.querySelector('input[name="template"]:checked');

function showStep(name, focusId) {
  steps.forEach((step, index) => {
    const active = step.id === name;
    step.hidden = !active;
    if (active) progress[index].setAttribute('aria-current', 'step');
    else progress[index].removeAttribute('aria-current');
  });
  status.textContent = '';
  document.getElementById(focusId).focus();
}

function on(id, event, action) {
  document.getElementById(id).addEventListener(event, action);
}

on('edit-draft', 'click', () => showStep('draft', 'draft-title'));
on('change-layout', 'click', () => showStep('layout', chosenLayout().id));

on('draft-form', 'submit', event => {
  event.preventDefault();
  document.querySelector('#preview-title').textContent = fields.title.value;
  document.querySelector('#preview-note').textContent = fields.note.value;
  const layout = chosenLayout();
  document.querySelector('#preview-layout').textContent = `${layout.labels[0].textContent.trim()} layout`;
  document.querySelector('#preview-sheet').classList.toggle('night', layout.value === 'night');
  showStep('preview', 'preview-heading');
});

on('return-to-draft', 'click', () => showStep('draft', 'show-preview'));
on('review-export', 'click', () => showStep('export', 'export-heading'));
on('cancel-export', 'click', () => showStep('preview', 'review-export'));

on('download', 'click', () => {
  const page = document.implementation.createHTMLDocument(fields.title.value);
  page.documentElement.lang = 'en';
  const charset = page.createElement('meta');
  charset.setAttribute('charset', 'utf-8');
  const viewport = page.createElement('meta');
  viewport.name = 'viewport';
  viewport.content = 'width=device-width, initial-scale=1';
  const style = page.createElement('style');
  const colors = chosenLayout().value === 'night'
    ? '#e6e9f6;color:#242747;border-color:#595781'
    : '#f3ead1;color:#372818;border-color:#977b42';
  style.textContent = `body{font:100%/1.55 Georgia,serif;max-width:42rem;padding:1rem;margin:1rem auto;overflow-wrap:anywhere;border-top:5px solid;background:${colors}} h1{line-height:1.22} p{white-space:pre-wrap}`;
  page.head.prepend(charset, viewport);
  page.head.append(style);
  const heading = page.createElement('h1');
  heading.textContent = fields.title.value;
  const note = page.createElement('p');
  note.textContent = fields.note.value;
  page.body.append(heading, note);

  const file = new Blob(['<!doctype html>\n', page.documentElement.outerHTML], {type: 'text/html;charset=utf-8'});
  const url = URL.createObjectURL(file);
  const link = document.createElement('a');
  link.href = url;
  link.download = 'moth-watch.html';
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
  status.textContent = 'Local download requested. Draft remains here.';
});
