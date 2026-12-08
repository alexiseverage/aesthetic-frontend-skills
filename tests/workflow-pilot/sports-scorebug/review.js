const harbor = 'Harbor Athletic';
const northbank = 'Northbank Sporting Club';
const moments = [
  { clock: '06:42', harborScore: 2, northbankScore: 1, possession: harbor },
  { clock: '06:37', harborScore: 2, northbankScore: 1, possession: northbank },
  { clock: '06:31', harborScore: 2, northbankScore: 2, possession: harbor },
];

const controls = document.querySelector('.moments');
const buttons = controls.querySelectorAll('button');
const harborScore = document.querySelector('#harbor-score');
const northbankScore = document.querySelector('#northbank-score');
const clock = document.querySelector('#clock');
const possession = document.querySelector('#possession');
const announcement = document.querySelector('.announcement');

function showMoment(index) {
  const moment = moments[index];
  const [minutes, seconds] = moment.clock.split(':').map(Number);

  harborScore.textContent = moment.harborScore;
  northbankScore.textContent = moment.northbankScore;
  clock.textContent = moment.clock;
  clock.setAttribute('aria-label', `${minutes} minutes ${seconds} seconds`);
  possession.textContent = moment.possession;
  announcement.textContent =
    `${harbor} ${moment.harborScore}, ${northbank} ${moment.northbankScore}. ` +
    `Period 2, ${minutes} minutes and ${seconds} seconds remaining. Possession: ${moment.possession}.`;
  buttons.forEach((button, buttonIndex) => {
    button.setAttribute('aria-pressed', String(buttonIndex === index));
  });
}

buttons.forEach((button, index) => button.addEventListener('click', () => showMoment(index)));
controls.hidden = false;
