const form = document.querySelector('form');
const { quality, autoplay } = form.elements;
const saved = JSON.parse(localStorage.getItem('listening-room') || 'null');

if (saved) {
  quality.value = saved.quality;
  autoplay.checked = saved.autoplay;
}

form.addEventListener('submit', (event) => {
  event.preventDefault();
  localStorage.setItem('listening-room', JSON.stringify({
    quality: quality.value,
    autoplay: autoplay.checked,
  }));
  form.querySelector('output').textContent = 'Preferences saved.';
});
